#!/usr/bin/env python3
"""Verify character images, storyboard frames, and Flow video clips on disk."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from _common import (
    configure_stdio,
    load_json,
    probe_media,
    resolve_existing_clip,
    resolve_existing_frame,
    save_json,
    to_posix,
)


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Validate generated image and video assets on disk.")
    p.add_argument("project_dir", help="Path to the project directory")
    p.add_argument("--sync-state", action="store_true", help="Synchronize shot statuses in storyboard.json and project.json")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    project_dir = Path(args.project_dir).resolve()

    cfg = load_json(project_dir / "project.json")
    chars_doc = load_json(project_dir / "character_bible.json")
    sb_doc = load_json(project_dir / "storyboard.json")

    char_report = []
    missing_char_refs = []
    for ch in chars_doc.get("characters", []):
        cid = ch["character_id"]
        refs = ch.get("reference_images") or []
        existing = [r for r in refs if (project_dir / r).exists() and (project_dir / r).stat().st_size > 0]
        if not existing:
            missing_char_refs.append(cid)
        char_report.append({"character_id": cid, "existing_refs": existing, "ready": bool(existing)})

    shot_reports = []
    missing_frames = []
    missing_clips = []
    silent_clips = []
    corrupt_clips = []

    for sh in sb_doc.get("shots", []):
        sid = sh["shot_id"]
        frame_p = resolve_existing_frame(project_dir, sh)
        clip_p = resolve_existing_clip(project_dir, sh)

        if frame_p is None:
            missing_frames.append(sid)
        else:
            sh["frame_file"] = to_posix(frame_p.relative_to(project_dir))

        clip_meta = None
        if clip_p is None:
            missing_clips.append(sid)
        else:
            sh["clip_file"] = to_posix(clip_p.relative_to(project_dir))
            try:
                clip_meta = probe_media(clip_p)
                if not clip_meta["has_video"] or clip_meta["duration_sec"] <= 0:
                    corrupt_clips.append(sid)
                if not clip_meta["has_audio"]:
                    silent_clips.append(sid)
            except Exception as exc:
                corrupt_clips.append(sid)
                clip_meta = {"error": str(exc)}

        if args.sync_state:
            cur = sh.get("status", "planned")
            if clip_p is not None and sid not in corrupt_clips:
                if cur not in ("video_approved", "completed", "rejected"):
                    sh["status"] = "video_generated"
            elif frame_p is not None:
                if cur not in ("image_approved", "video_pending", "rejected"):
                    sh["status"] = "image_generated"
            else:
                if cur in ("image_generated", "image_approved", "video_generated", "video_approved", "completed"):
                    sh["status"] = "image_pending"

        shot_reports.append(
            {
                "shot_id": sid,
                "status": sh.get("status"),
                "frame_exists": frame_p is not None,
                "frame_file": sh.get("frame_file"),
                "clip_exists": clip_p is not None,
                "clip_file": sh.get("clip_file"),
                "clip_meta": clip_meta,
            }
        )

    all_frames_ready = len(missing_frames) == 0
    all_clips_ready = len(missing_clips) == 0 and len(corrupt_clips) == 0

    if args.sync_state:
        save_json(project_dir / "storyboard.json", sb_doc)
        state = cfg.setdefault("state", {})
        if all_clips_ready:
            state["stage"] = "clips_ready"
        elif all_frames_ready:
            state["stage"] = "frames_ready"
        elif len(missing_char_refs) == 0:
            state["stage"] = "characters_ready"
        save_json(project_dir / "project.json", cfg)

    out = {
        "project_name": cfg.get("project_name"),
        "characters_ready": len(missing_char_refs) == 0,
        "missing_character_refs": missing_char_refs,
        "all_frames_ready": all_frames_ready,
        "missing_frames": missing_frames,
        "all_clips_ready": all_clips_ready,
        "missing_clips": missing_clips,
        "corrupt_clips": corrupt_clips,
        "silent_clips": silent_clips,
        "characters": char_report,
        "shots": shot_reports,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if not corrupt_clips else 1


if __name__ == "__main__":
    raise SystemExit(main())
