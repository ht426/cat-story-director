#!/usr/bin/env python3
"""Validate project.json, module registries, character_bible.json, and storyboard.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from _common import (
    VALID_SHOT_STATUSES,
    configure_stdio,
    load_json,
    resolve_modules,
    to_posix,
)


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Validate Cat Story Director project configurations.")
    p.add_argument("project_dir", help="Path to the project directory")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    project_dir = Path(args.project_dir).resolve()

    errors: list[str] = []
    warnings: list[str] = []

    project_json = project_dir / "project.json"
    char_json = project_dir / "character_bible.json"
    sb_json = project_dir / "storyboard.json"

    for req in (project_json, char_json, sb_json):
        if not req.exists():
            errors.append(f"Missing required config file: {to_posix(req)}")

    if errors:
        print(json.dumps({"valid": False, "errors": errors, "warnings": warnings}, ensure_ascii=False, indent=2))
        return 2

    cfg = load_json(project_json)
    chars_doc = load_json(char_json)
    sb_doc = load_json(sb_json)

    # 1. Validate independent dimension modules
    mod_res = resolve_modules(
        str(cfg.get("style_id", "")),
        str(cfg.get("story_type_id", "")),
        str(cfg.get("narrative_mode_id", "")),
    )
    if not mod_res["valid"]:
        errors.extend(mod_res["errors"])

    # 2. Validate video settings
    video = cfg.get("video", {})
    if int(video.get("width", 0)) <= 0 or int(video.get("height", 0)) <= 0:
        errors.append("project.json video.width and video.height must be positive integers.")
    if float(video.get("fps", 0)) <= 0:
        errors.append("project.json video.fps must be positive.")

    # 3. Validate Character Bible
    characters = chars_doc.get("characters", [])
    if not isinstance(characters, list) or len(characters) == 0:
        errors.append("character_bible.json must contain a non-empty 'characters' list.")
    char_ids: set[str] = set()
    char_map: dict[str, dict] = {}
    for idx, ch in enumerate(characters):
        cid = ch.get("character_id")
        if not cid or not isinstance(cid, str):
            errors.append(f"characters[{idx}] missing string 'character_id'.")
            continue
        if cid in char_ids:
            errors.append(f"Duplicate character_id '{cid}' in character_bible.json.")
        char_ids.add(cid)
        char_map[cid] = ch
        for field in ("name", "breed", "fur_color", "outfit", "immutable_traits"):
            if not ch.get(field):
                errors.append(f"Character '{cid}' missing required field '{field}'.")

    # 4. Validate Storyboard
    shots = sb_doc.get("shots", [])
    if not isinstance(shots, list) or len(shots) == 0:
        errors.append("storyboard.json must contain a non-empty 'shots' list.")
    shot_ids: set[str] = set()
    total_est = 0.0
    narrated_count = 0
    dialogue_count = 0
    is_narrated_mode = str(cfg.get("narrative_mode_id") or "") == "N2"
    is_dialogue_mode = str(cfg.get("narrative_mode_id") or "") == "N3"
    is_hybrid_mode = str(cfg.get("narrative_mode_id") or "") == "N4"
    is_silent_mode = str(cfg.get("narrative_mode_id") or "") == "N5"
    audio_cfg = cfg.get("audio", {})
    narration_source = str(audio_cfg.get("narration_source") or "flow_native")
    global_voice_profile = str(audio_cfg.get("narrator_voice_profile") or "").strip()
    for idx, sh in enumerate(shots):
        sid = sh.get("shot_id")
        if not sid or not isinstance(sid, str):
            errors.append(f"shots[{idx}] missing string 'shot_id'.")
            continue
        if sid in shot_ids:
            errors.append(f"Duplicate shot_id '{sid}' in storyboard.json.")
        shot_ids.add(sid)

        status = sh.get("status", "planned")
        if status not in VALID_SHOT_STATUSES:
            errors.append(f"Shot '{sid}' has invalid status '{status}'.")

        est = float(sh.get("estimated_duration_sec", 0) or 0)
        if est <= 0:
            errors.append(f"Shot '{sid}' must have positive estimated_duration_sec.")
        else:
            total_est += est

        for req_field in ("scene_id", "title", "narrative_purpose", "image_prompt", "video_prompt", "audio_direction"):
            if not sh.get(req_field):
                errors.append(f"Shot '{sid}' missing required field '{req_field}'.")

        for cid in sh.get("characters", []):
            if cid not in char_ids:
                errors.append(f"Shot '{sid}' references unknown character_id '{cid}'.")

        if "Audio Direction:" not in str(sh.get("video_prompt", "")) and not sh.get("audio_direction"):
            warnings.append(f"Shot '{sid}' video_prompt does not include an explicit 'Audio Direction:' block.")

        sub_mode = str(cfg.get("subtitles", {}).get("mode") or "bilingual")
        sub_zh = (sh.get("subtitle_zh") or "").strip()
        sub_en = (sh.get("subtitle_en") or "").strip()
        if sub_mode == "bilingual" and bool(sub_zh) != bool(sub_en):
            warnings.append(f"Shot '{sid}' has only one language subtitle populated (expected bilingual pair or both empty).")

        shot_has_narr = False
        narr = sh.get("narration")
        if isinstance(narr, dict):
            narr_text = str(narr.get("text") or "").strip()
            if narr_text:
                shot_has_narr = True
                narrated_count += 1
                if (is_narrated_mode or is_hybrid_mode) and narration_source == "flow_native":
                    vp = str(narr.get("voice_profile") or global_voice_profile).strip()
                    if not vp:
                        warnings.append(f"Shot '{sid}' narration lacks a locked voice_profile (recommended for N2/N4 flow_native consistency).")
            else:
                warnings.append(f"Shot '{sid}' has a narration object with empty 'text'.")
        elif isinstance(narr, str) and narr.strip():
            shot_has_narr = True
            narrated_count += 1

        shot_has_dlg = False
        dlg = sh.get("dialogue")
        if isinstance(dlg, dict):
            dlg_text = str(dlg.get("line") or dlg.get("text") or "").strip()
            speaker_id = str(dlg.get("speaker_id") or "").strip()
            if speaker_id and speaker_id not in char_ids:
                errors.append(f"Shot '{sid}' dialogue references unknown speaker_id '{speaker_id}'.")
            if dlg_text:
                shot_has_dlg = True
                dialogue_count += 1
                if (is_dialogue_mode or is_hybrid_mode) and narration_source == "flow_native":
                    ch_vp = str(char_map.get(speaker_id, {}).get("voice_profile") or "").strip() if speaker_id else ""
                    dlg_vp = str(dlg.get("voice_profile") or ch_vp).strip()
                    if not dlg_vp:
                        warnings.append(
                            f"Shot '{sid}' dialogue speaker '{speaker_id or 'unspecified'}' lacks a locked voice_profile (recommended for N3/N4 multi-character voice separation)."
                        )
        elif isinstance(dlg, str) and dlg.strip():
            shot_has_dlg = True
            dialogue_count += 1

        if is_hybrid_mode and shot_has_narr and shot_has_dlg:
            warnings.append(
                f"Shot '{sid}' has both narration and dialogue simultaneously (N4 Hybrid recommends 1 voice role per 6s shot for clean Flow audio)."
            )
        if is_silent_mode and (shot_has_narr or shot_has_dlg):
            warnings.append(
                f"Shot '{sid}' contains spoken dialogue or narration, but narrative mode is N5 (Silent Visual Story — keep dialogue and narration null)."
            )

    if is_narrated_mode and narrated_count == 0:
        warnings.append("Narrative mode is N2 (Narrated Storytelling) but no shots contain a 'narration' field.")
    if is_dialogue_mode and dialogue_count == 0:
        warnings.append("Narrative mode is N3 (Dialogue Story) but no shots contain a 'dialogue' field.")
    if is_hybrid_mode and (narrated_count == 0 or dialogue_count == 0):
        warnings.append("Narrative mode is N4 (Hybrid Story) but expected both narrated shots and dialogue shots.")

    target_dur = float(video.get("target_duration_seconds", 55) or 55)
    min_rec = 4 if target_dur <= 35 else 6
    max_rec = 6 if target_dur <= 35 else 10
    if len(shots) < min_rec or len(shots) > max_rec:
        warnings.append(f"Shot count is {len(shots)} (recommended range for ~{int(round(target_dur))}s is {min_rec}-{max_rec} shots).")

    report = {
        "valid": len(errors) == 0,
        "project_name": cfg.get("project_name"),
        "modules": {
            "style_id": cfg.get("style_id"),
            "story_type_id": cfg.get("story_type_id"),
            "narrative_mode_id": cfg.get("narrative_mode_id"),
        },
        "character_count": len(characters),
        "shot_count": len(shots),
        "estimated_duration_sec": round(total_est, 2),
        "errors": errors,
        "warnings": warnings,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["valid"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
