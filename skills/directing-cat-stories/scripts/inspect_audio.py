#!/usr/bin/env python3
"""Inspect native audio streams and loudness across all project video clips."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from _common import check_ffmpeg, configure_stdio, load_json, probe_media, resolve_existing_clip, to_posix

MEAN_RE = re.compile(r"mean_volume:\s*([-\d.]+)\s*dB")
MAX_RE = re.compile(r"max_volume:\s*([-\d.]+)\s*dB")


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Inspect native audio presence and volume levels in shot clips.")
    p.add_argument("project_dir", help="Path to the project directory")
    return p.parse_args(argv)


def measure_volume(ffmpeg_bin: str, clip_path: Path) -> tuple[float | None, float | None]:
    res = subprocess.run(
        [ffmpeg_bin, "-hide_banner", "-i", str(clip_path), "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    mean_m = MEAN_RE.search(res.stderr)
    max_m = MAX_RE.search(res.stderr)
    mean_db = float(mean_m.group(1)) if mean_m else None
    max_db = float(max_m.group(1)) if max_m else None
    return mean_db, max_db


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    ffmpeg_bin, _ = check_ffmpeg()
    project_dir = Path(args.project_dir).resolve()
    sb_doc = load_json(project_dir / "storyboard.json")

    results = []
    missing_audio = []
    near_silent = []
    missing_clips = []

    for sh in sb_doc.get("shots", []):
        sid = sh["shot_id"]
        clip_p = resolve_existing_clip(project_dir, sh)
        if clip_p is None:
            missing_clips.append(sid)
            results.append({"shot_id": sid, "clip_exists": False, "has_audio": False})
            continue

        meta = probe_media(clip_p)
        if not meta["has_audio"]:
            missing_audio.append(sid)
            results.append(
                {
                    "shot_id": sid,
                    "clip_exists": True,
                    "clip_file": to_posix(clip_p.relative_to(project_dir)),
                    "has_audio": False,
                    "duration_sec": meta["duration_sec"],
                }
            )
            continue

        mean_db, max_db = measure_volume(ffmpeg_bin, clip_p)
        is_silent = mean_db is not None and mean_db < -60.0
        if is_silent:
            near_silent.append(sid)
        results.append(
            {
                "shot_id": sid,
                "clip_exists": True,
                "clip_file": to_posix(clip_p.relative_to(project_dir)),
                "has_audio": True,
                "audio_codec": meta["audio_codec"],
                "sample_rate": meta["audio_sample_rate"],
                "channels": meta["audio_channels"],
                "duration_sec": meta["duration_sec"],
                "mean_volume_db": mean_db,
                "max_volume_db": max_db,
                "near_silent": is_silent,
            }
        )

    out = {
        "all_clips_have_audio": len(missing_clips) == 0 and len(missing_audio) == 0,
        "missing_clips": missing_clips,
        "missing_audio": missing_audio,
        "near_silent": near_silent,
        "shots": results,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if not missing_audio else 1


if __name__ == "__main__":
    raise SystemExit(main())
