#!/usr/bin/env python3
"""Validate exported MP4 videos, subtitles, cover, and publishing pack; update quality_report.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from _common import configure_stdio, load_json, probe_media, save_json, to_posix


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Validate final exported videos and deliverables.")
    p.add_argument("project_dir", help="Path to the project directory")
    return p.parse_args(argv)


def _check_video(path: Path, expected_w: int, expected_h: int, expected_fps: float) -> dict:
    if not path.exists():
        return {"exists": False, "passed": False, "errors": [f"Missing file: {to_posix(path)}"]}
    meta = probe_media(path)
    errs = []
    if not meta["has_video"]:
        errs.append("Missing video stream")
    if meta["width"] != expected_w or meta["height"] != expected_h:
        errs.append(f"Resolution {meta['width']}x{meta['height']} != expected {expected_w}x{expected_h}")
    if abs(meta["fps"] - expected_fps) > 0.5:
        errs.append(f"FPS {meta['fps']} != expected {expected_fps}")
    if meta["video_codec"] != "h264":
        errs.append(f"Video codec '{meta['video_codec']}' != expected 'h264'")
    if not meta["has_audio"]:
        errs.append("Missing audio stream")
    elif meta["audio_codec"] != "aac":
        errs.append(f"Audio codec '{meta['audio_codec']}' != expected 'aac'")
    if meta["duration_sec"] <= 0:
        errs.append("Invalid duration <= 0")
    return {"exists": True, "passed": len(errs) == 0, "meta": meta, "errors": errs}


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    project_dir = Path(args.project_dir).resolve()
    cfg = load_json(project_dir / "project.json")

    vid_cfg = cfg.get("video", {})
    exp_w = int(vid_cfg.get("width", 1080))
    exp_h = int(vid_cfg.get("height", 1920))
    exp_fps = float(vid_cfg.get("fps", 30))

    sub_cfg = cfg.get("subtitles", {})
    sub_enabled = bool(sub_cfg.get("enabled", True))
    sub_mode = str(sub_cfg.get("mode") or "bilingual") if sub_enabled else "none"

    clean_res = _check_video(project_dir / "output" / "final_clean.mp4", exp_w, exp_h, exp_fps)

    sub_video_map = {
        "bilingual": ("final_bilingual.mp4", ["subtitles/subtitles_zh.srt", "subtitles/subtitles_en.srt", "subtitles/subtitles_bilingual.srt", "subtitles/subtitles_bilingual.ass"]),
        "zh": ("final_zh.mp4", ["subtitles/subtitles_zh.srt", "subtitles/subtitles_zh.ass"]),
        "en": ("final_en.mp4", ["subtitles/subtitles_en.srt", "subtitles/subtitles_en.ass"]),
    }

    sub_vid_name: str | None = None
    sub_vid_res: dict | None = None
    missing_subs: list[str] = []
    if sub_mode in sub_video_map:
        sub_vid_name, req_subs = sub_video_map[sub_mode]
        sub_vid_res = _check_video(project_dir / "output" / sub_vid_name, exp_w, exp_h, exp_fps)
        missing_subs = [s for s in req_subs if not (project_dir / s).exists() or (project_dir / s).stat().st_size == 0]

    cover_exists = any((project_dir / "output" / f"cover{ext}").exists() for ext in (".png", ".jpg", ".jpeg"))
    pub_exists = (project_dir / "output" / "publishing.md").exists()

    errors = []
    if not clean_res["passed"]:
        errors.extend([f"final_clean.mp4: {e}" for e in clean_res["errors"]])
    if sub_vid_name and sub_vid_res and not sub_vid_res["passed"]:
        errors.extend([f"{sub_vid_name}: {e}" for e in sub_vid_res["errors"]])
    if missing_subs:
        errors.append(f"Missing subtitle file(s): {', '.join(missing_subs)}")
    if not cover_exists:
        errors.append("Missing cover image (output/cover.png or output/cover.jpg)")
    if not pub_exists:
        errors.append("Missing output/publishing.md")

    passed = len(errors) == 0

    qr_path = project_dir / "quality_report.json"
    qr = load_json(qr_path) if qr_path.exists() else {"project_name": cfg.get("project_name"), "gates": {}}
    qr.setdefault("gates", {})
    if sub_mode == "none":
        qr["gates"]["subtitles"] = {
            "status": "skipped",
            "notes": ["Subtitles disabled by project config (mode=none)."],
        }
    else:
        qr["gates"]["subtitles"] = {
            "status": "passed" if not missing_subs else "failed",
            "notes": [] if not missing_subs else [f"Missing: {', '.join(missing_subs)}"],
        }
    final_cut_entry: dict = {
        "status": "passed" if passed else "failed",
        "notes": errors,
        "final_clean": clean_res.get("meta"),
    }
    if sub_vid_name and sub_vid_res:
        final_cut_entry[Path(sub_vid_name).stem] = sub_vid_res.get("meta")
    qr["gates"]["final_cut"] = final_cut_entry
    save_json(qr_path, qr)

    payload: dict = {
        "passed": passed,
        "subtitle_mode": sub_mode,
        "final_clean": clean_res,
        "missing_subtitles": missing_subs,
        "cover_exists": cover_exists,
        "publishing_exists": pub_exists,
        "errors": errors,
    }
    if sub_vid_name and sub_vid_res:
        payload[Path(sub_vid_name).stem] = sub_vid_res

    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
