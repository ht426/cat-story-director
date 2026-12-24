#!/usr/bin/env python3
"""Burn an ASS subtitle file into a clean master MP4 cleanly across Windows/macOS/Linux."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from _common import check_ffmpeg, configure_stdio, probe_media, to_posix


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Burn ASS subtitles onto a video via FFmpeg libass.")
    p.add_argument("input_video", help="Path to clean input MP4")
    p.add_argument("ass_file", help="Path to .ass subtitle file")
    p.add_argument("output_video", help="Path to burned output MP4")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    ffmpeg_bin, _ = check_ffmpeg()

    in_path = Path(args.input_video).resolve()
    ass_path = Path(args.ass_file).resolve()
    out_path = Path(args.output_video).resolve()

    if not in_path.exists():
        print(f"Error: input video not found: {in_path}", file=sys.stderr)
        return 1
    if not ass_path.exists():
        print(f"Error: ASS subtitle file not found: {ass_path}", file=sys.stderr)
        return 1

    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Run with cwd=ass_path.parent so `-vf ass=<filename>` avoids Windows drive-letter colon escaping bugs.
    cmd = [
        ffmpeg_bin,
        "-y",
        "-loglevel",
        "error",
        "-i",
        str(in_path),
        "-vf",
        f"ass={ass_path.name}",
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        str(out_path),
    ]
    res = subprocess.run(
        cmd,
        cwd=str(ass_path.parent),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if res.returncode != 0 or not out_path.exists():
        print(f"FFmpeg burn_subtitles failed:\n{res.stderr}", file=sys.stderr)
        return 1

    meta = probe_media(out_path)
    print(
        json.dumps(
            {
                "status": "ok",
                "output_video": to_posix(out_path),
                "ass_file": to_posix(ass_path),
                "resolution": f"{meta['width']}x{meta['height']}",
                "fps": meta["fps"],
                "duration_sec": meta["duration_sec"],
                "has_audio": meta["has_audio"],
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
