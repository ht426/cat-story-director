#!/usr/bin/env python3
"""Shared utilities for Cat Story Director scripts (Python 3.10+ stdlib only)."""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_ROOT.parent.parent

VALID_SHOT_STATUSES = (
    "planned",
    "image_pending",
    "image_generated",
    "image_approved",
    "video_pending",
    "video_generated",
    "video_approved",
    "rejected",
    "completed",
)

IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp")


def configure_stdio() -> None:
    """Ensure UTF-8 stdout/stderr on Windows consoles."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def load_json(path: Path) -> Any:
    """Load JSON tolerating UTF-8 BOM."""
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save_json(path: Path, data: Any) -> None:
    """Save formatted UTF-8 JSON with trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def to_posix(path: Path | str) -> str:
    return str(path).replace("\\", "/")


def load_registry(kind: str) -> dict[str, Any]:
    """Load styles/stories/narratives registry.json."""
    reg_path = SKILL_ROOT / kind / "registry.json"
    if not reg_path.exists():
        raise FileNotFoundError(f"Registry not found: {reg_path}")
    return load_json(reg_path)


def find_module(kind: str, module_id: str) -> dict[str, Any] | None:
    reg = load_registry(kind)
    for mod in reg.get("modules", []):
        if mod.get("id") == module_id:
            return mod
    return None


def resolve_modules(style_id: str, story_type_id: str, narrative_mode_id: str) -> dict[str, Any]:
    """Validate and resolve active modules across the 3 independent registries."""
    errors: list[str] = []
    style = find_module("styles", style_id)
    story = find_module("stories", story_type_id)
    narrative = find_module("narratives", narrative_mode_id)

    if not style or style.get("status") != "implemented":
        errors.append(f"Visual style '{style_id}' is not implemented in styles/registry.json.")
    if not story or story.get("status") != "implemented":
        errors.append(f"Story type '{story_type_id}' is not implemented in stories/registry.json.")
    if not narrative or narrative.get("status") != "implemented":
        errors.append(f"Narrative mode '{narrative_mode_id}' is not implemented in narratives/registry.json.")

    if style and story:
        compat_stories = style.get("compatible_stories")
        if compat_stories is not None and story_type_id not in compat_stories:
            errors.append(f"Style '{style_id}' is not marked compatible with story type '{story_type_id}'.")
    if style and narrative:
        compat_narr = style.get("compatible_narratives")
        if compat_narr is not None and narrative_mode_id not in compat_narr:
            errors.append(f"Style '{style_id}' is not marked compatible with narrative mode '{narrative_mode_id}'.")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "style": style,
        "story": story,
        "narrative": narrative,
    }


def check_ffmpeg() -> tuple[str, str]:
    """Verify ffmpeg and ffprobe are available in PATH."""
    ffmpeg_bin = shutil.which("ffmpeg")
    ffprobe_bin = shutil.which("ffprobe")
    if not ffmpeg_bin or not ffprobe_bin:
        raise RuntimeError(
            "FFmpeg and FFprobe must be installed and in PATH. "
            "Windows: winget install Gyan.FFmpeg | macOS: brew install ffmpeg | Linux: sudo apt install ffmpeg"
        )
    return ffmpeg_bin, ffprobe_bin


def _parse_fps(rate_str: str | None) -> float:
    if not rate_str or rate_str == "0/0":
        return 30.0
    if "/" in rate_str:
        num_s, den_s = rate_str.split("/", 1)
        try:
            num, den = float(num_s), float(den_s)
            if num > 0 and den > 0:
                return round(num / den, 3)
        except ValueError:
            return 30.0
    try:
        val = float(rate_str)
        return round(val, 3) if val > 0 else 30.0
    except ValueError:
        return 30.0


def probe_media(file_path: Path) -> dict[str, Any]:
    """Probe a video or audio file via ffprobe."""
    _, ffprobe_bin = check_ffmpeg()
    res = subprocess.run(
        [
            ffprobe_bin,
            "-v",
            "quiet",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(file_path),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if res.returncode != 0 or not res.stdout.strip():
        raise RuntimeError(f"ffprobe failed for {file_path}: {res.stderr.strip()}")

    data = json.loads(res.stdout)
    streams = data.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    fmt = data.get("format", {})

    duration = 0.0
    for cand in (fmt.get("duration"), v.get("duration") if v else None, a.get("duration") if a else None):
        if cand is not None:
            try:
                val = float(cand)
                if val > 0:
                    duration = round(val, 3)
                    break
            except ValueError:
                pass

    return {
        "path": to_posix(file_path),
        "duration_sec": duration,
        "has_video": v is not None,
        "width": int(v["width"]) if v and v.get("width") else 0,
        "height": int(v["height"]) if v and v.get("height") else 0,
        "fps": _parse_fps(v.get("avg_frame_rate") or v.get("r_frame_rate")) if v else 0.0,
        "video_codec": v.get("codec_name") if v else None,
        "has_audio": a is not None,
        "audio_codec": a.get("codec_name") if a else None,
        "audio_sample_rate": int(a["sample_rate"]) if a and a.get("sample_rate") else None,
        "audio_channels": int(a["channels"]) if a and a.get("channels") else None,
    }


def resolve_existing_frame(project_dir: Path, shot: dict[str, Any]) -> Path | None:
    """Locate an existing storyboard frame file for a shot."""
    declared = shot.get("frame_file")
    if declared:
        p = project_dir / declared
        if p.exists() and p.is_file() and p.stat().st_size > 0:
            return p
    shot_id = shot.get("shot_id", "")
    frames_dir = project_dir / "frames"
    for ext in IMAGE_EXTS:
        cand = frames_dir / f"{shot_id}{ext}"
        if cand.exists() and cand.is_file() and cand.stat().st_size > 0:
            return cand
    return None


def resolve_existing_clip(project_dir: Path, shot: dict[str, Any]) -> Path | None:
    """Locate an existing video clip file for a shot."""
    declared = shot.get("clip_file")
    if declared:
        p = project_dir / declared
        if p.exists() and p.is_file() and p.stat().st_size > 0:
            return p
    shot_id = shot.get("shot_id", "")
    cand = project_dir / "clips" / f"{shot_id}.mp4"
    if cand.exists() and cand.is_file() and cand.stat().st_size > 0:
        return cand
    return None


def detect_fonts() -> dict[str, Any]:
    """Detect clean CJK and Latin sans-serif fonts on Windows, macOS, or Linux."""
    system = platform.system().lower()
    found_files: set[str] = set()

    if system == "windows":
        fonts_dir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
        if fonts_dir.exists():
            try:
                found_files = {p.name.lower() for p in fonts_dir.iterdir()}
            except OSError:
                found_files = set()

        zh_candidates = [
            ("Microsoft YaHei", ("msyh.ttc", "msyhbd.ttc")),
            ("DengXian", ("deng.ttf", "dengb.ttf")),
            ("SimHei", ("simhei.ttf",)),
            ("Noto Sans SC", ("notosanssc-vf.ttf", "notosanssc-regular.otf")),
        ]
        en_candidates = [
            ("Arial", ("arial.ttf", "arialbd.ttf")),
            ("Segoe UI", ("segoeui.ttf",)),
            ("Microsoft YaHei", ("msyh.ttc",)),
        ]
        font_zh = "Microsoft YaHei"
        zh_verified = False
        for name, files in zh_candidates:
            if any(f in found_files for f in files):
                font_zh = name
                zh_verified = True
                break
        font_en = "Arial"
        en_verified = False
        for name, files in en_candidates:
            if any(f in found_files for f in files):
                font_en = name
                en_verified = True
                break
        return {
            "platform": system,
            "font_zh": font_zh,
            "font_en": font_en,
            "zh_verified": zh_verified,
            "en_verified": en_verified,
        }

    if system == "darwin":
        return {
            "platform": system,
            "font_zh": "PingFang SC",
            "font_en": "Helvetica Neue",
            "zh_verified": Path("/System/Library/Fonts/PingFang.ttc").exists(),
            "en_verified": Path("/System/Library/Fonts/HelveticaNeue.ttc").exists(),
        }

    # Linux via fc-list if present
    fc_list = shutil.which("fc-list")
    available = ""
    if fc_list:
        res = subprocess.run([fc_list, ":family"], capture_output=True, text=True, check=False)
        available = res.stdout
    for cand in ("Noto Sans CJK SC", "WenQuanYi Micro Hei", "Source Han Sans SC", "Droid Sans Fallback"):
        if cand.lower() in available.lower():
            return {
                "platform": system,
                "font_zh": cand,
                "font_en": "DejaVu Sans",
                "zh_verified": True,
                "en_verified": "dejavu sans" in available.lower(),
            }
    return {
        "platform": system,
        "font_zh": "Noto Sans CJK SC",
        "font_en": "DejaVu Sans",
        "zh_verified": False,
        "en_verified": False,
    }
