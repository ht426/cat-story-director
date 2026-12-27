#!/usr/bin/env python3
"""Render storyboard.md, studio-grade standalone storyboard.html workbench, and per-shot prompt files."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

from _common import (
    configure_stdio,
    load_json,
    resolve_existing_clip,
    resolve_existing_frame,
    save_json,
    to_posix,
)


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Render Markdown storyboard, HTML workbench, and prompt text files.")
    p.add_argument("project_dir", help="Path to the project directory")
    return p.parse_args(argv)


def _esc(val: object) -> str:
    return html.escape("" if val is None else str(val))


def _resolve_bgm_file(project_dir: Path, cfg: dict) -> Path | None:
    audio_cfg = cfg.get("audio", {})
    raw = audio_cfg.get("bgm_file")
    if raw:
        p = Path(str(raw))
        cand = p if p.is_absolute() else (project_dir / p)
        if cand.exists() and cand.is_file():
            return cand
    audio_dir = project_dir / "audio"
    if audio_dir.exists() and audio_dir.is_dir():
        for ext in ("*.mp3", "*.wav", "*.m4a", "*.flac", "*.ogg"):
            matches = [
                m
                for m in sorted(audio_dir.glob(ext))
                if not m.stem.lower().startswith(("narration", "vo_"))
            ]
            if matches:
                return matches[0]
    return None


def _resolve_narration_file(project_dir: Path, cfg: dict) -> Path | None:
    audio_cfg = cfg.get("audio", {})
    raw = audio_cfg.get("narration_file")
    if raw:
        p = Path(str(raw))
        cand = p if p.is_absolute() else (project_dir / p)
        if cand.exists() and cand.is_file():
            return cand
    audio_dir = project_dir / "audio"
    if audio_dir.exists() and audio_dir.is_dir():
        for ext in ("mp3", "wav", "m4a", "flac", "ogg"):
            cand = audio_dir / f"narration.{ext}"
            if cand.exists() and cand.is_file():
                return cand
    return None


def _build_narration_script_text(cfg: dict, sb_doc: dict) -> str:
    shots = sb_doc.get("shots", [])
    voice_profile = str(cfg.get("audio", {}).get("narrator_voice_profile") or "").strip()
    if not voice_profile:
        for sh in shots:
            n = sh.get("narration")
            if isinstance(n, dict) and n.get("voice_profile"):
                voice_profile = str(n.get("voice_profile")).strip()
                break
    lines = [
        f"# Narration Script — {sb_doc.get('title_zh') or cfg.get('project_name')} / {sb_doc.get('title_en') or ''}",
        f"Voice Profile: {voice_profile or 'Warm witty deadpan storyteller, crisp close-mic studio presence'}",
        f"Narration Source: {cfg.get('audio', {}).get('narration_source') or 'flow_native'}",
        "",
    ]
    for sh in shots:
        sid = sh.get("shot_id", "")
        n = sh.get("narration")
        if isinstance(n, dict):
            txt = str(n.get("text") or "").strip()
            timing = str(n.get("timing") or "0.3s - 4.8s").strip()
            if txt:
                lines.append(f"[{sid} | {timing}] {txt}")
            else:
                lines.append(f"[{sid} | silent visual beat]")
        elif isinstance(n, str) and n.strip():
            lines.append(f"[{sid}] {n.strip()}")
        else:
            lines.append(f"[{sid} | silent visual beat]")
    return "\n".join(lines)


def _build_narration_manifest(cfg: dict, sb_doc: dict) -> dict:
    shots = sb_doc.get("shots", [])
    audio_cfg = cfg.get("audio", {})
    default_lang = str(audio_cfg.get("dialogue_lang") or "en")
    voice_profile = str(audio_cfg.get("narrator_voice_profile") or "").strip()
    if not voice_profile:
        for sh in shots:
            n = sh.get("narration")
            if isinstance(n, dict) and n.get("voice_profile"):
                voice_profile = str(n.get("voice_profile")).strip()
                break
    manifest_shots = []
    for sh in shots:
        sid = str(sh.get("shot_id") or "")
        n = sh.get("narration")
        est_dur = float(sh.get("estimated_duration_sec") or 6.0)
        start_off = float(sh.get("narration_start_offset_sec") if sh.get("narration_start_offset_sec") is not None else 0.35)
        if isinstance(n, dict):
            txt = str(n.get("text") or "").strip()
            lang = str(n.get("language") or default_lang)
            timing = str(n.get("timing") or "0.3s - 4.2s").strip()
        elif isinstance(n, str):
            txt = n.strip()
            lang = default_lang
            timing = "0.3s - 4.2s"
        else:
            txt = ""
            lang = default_lang
            timing = ""
        manifest_shots.append(
            {
                "shot_id": sid,
                "language": lang,
                "text": txt,
                "timing": timing,
                "start_offset_sec": start_off,
                "max_duration_sec": round(max(1.0, est_dur - start_off - 0.3), 2),
                "output_path": f"audio/vo_{sid}.wav",
            }
        )
    return {
        "project_name": cfg.get("project_name"),
        "default_language": default_lang,
        "narration_source": str(audio_cfg.get("narration_source") or "flow_native"),
        "voice_profile": voice_profile or "Off-screen calm, deep British male documentary narrator, dry deadpan BBC voice",
        "full_track_output_path": "audio/narration.wav",
        "shots": manifest_shots,
    }


def _build_dialogue_script_text(cfg: dict, chars: list[dict], sb_doc: dict) -> str:
    shots = sb_doc.get("shots", [])
    char_map = {str(c.get("character_id")): c for c in chars if c.get("character_id")}
    lines = [
        f"# Dialogue Script — {sb_doc.get('title_zh') or cfg.get('project_name')} / {sb_doc.get('title_en') or ''}",
        f"Voice Source: {cfg.get('audio', {}).get('narration_source') or 'flow_native'}",
        "",
        "## Cast Voice Bible",
    ]
    for c in chars:
        cid = c.get("character_id", "")
        vp = str(c.get("voice_profile") or "Distinct natural animated character voice").strip()
        lines.append(f"- {cid} ({c.get('name_zh', '')} / {c.get('name', '')}): {vp}")
    lines.append("")
    lines.append("## Per-Shot Spoken Lines")
    for sh in shots:
        sid = sh.get("shot_id", "")
        dlg = sh.get("dialogue")
        if isinstance(dlg, dict):
            spk = str(dlg.get("speaker_id") or "").strip()
            spk_name = char_map.get(spk, {}).get("name") or spk or "Speaker"
            txt = str(dlg.get("line") or dlg.get("text") or "").strip()
            timing = str(dlg.get("timing") or "0.4s - 4.4s").strip()
            if txt:
                lines.append(f"[{sid} | {spk_name} ({spk}) | {timing}] \"{txt}\"")
            else:
                lines.append(f"[{sid} | silent visual reaction]")
        elif isinstance(dlg, str) and dlg.strip():
            lines.append(f"[{sid}] \"{dlg.strip()}\"")
        else:
            lines.append(f"[{sid} | silent visual reaction]")
    return "\n".join(lines)


def _build_dialogue_manifest(cfg: dict, chars: list[dict], sb_doc: dict) -> dict:
    shots = sb_doc.get("shots", [])
    audio_cfg = cfg.get("audio", {})
    default_lang = str(audio_cfg.get("dialogue_lang") or "en")
    char_map = {str(c.get("character_id")): c for c in chars if c.get("character_id")}
    cast_voices = {
        str(c.get("character_id")): {
            "name": c.get("name", ""),
            "name_zh": c.get("name_zh", ""),
            "voice_profile": str(c.get("voice_profile") or "").strip(),
        }
        for c in chars
        if c.get("character_id")
    }
    manifest_shots = []
    for sh in shots:
        sid = str(sh.get("shot_id") or "")
        est_dur = float(sh.get("estimated_duration_sec") or 6.0)
        start_off = float(sh.get("narration_start_offset_sec") if sh.get("narration_start_offset_sec") is not None else 0.4)
        dlg = sh.get("dialogue")
        if isinstance(dlg, dict):
            spk = str(dlg.get("speaker_id") or "").strip()
            txt = str(dlg.get("line") or dlg.get("text") or "").strip()
            lang = str(dlg.get("language") or default_lang)
            timing = str(dlg.get("timing") or "0.4s - 4.4s").strip()
            vp = str(dlg.get("voice_profile") or char_map.get(spk, {}).get("voice_profile") or "").strip()
        elif isinstance(dlg, str):
            spk = ""
            txt = dlg.strip()
            lang = default_lang
            timing = "0.4s - 4.4s"
            vp = ""
        else:
            spk = ""
            txt = ""
            lang = default_lang
            timing = ""
            vp = ""
        manifest_shots.append(
            {
                "shot_id": sid,
                "speaker_id": spk,
                "speaker_name": char_map.get(spk, {}).get("name", "") if spk else "",
                "voice_profile": vp,
                "language": lang,
                "line": txt,
                "timing": timing,
                "start_offset_sec": start_off,
                "max_duration_sec": round(max(1.0, est_dur - start_off - 0.3), 2),
                "output_path": f"audio/vo_{sid}.wav",
            }
        )
    return {
        "project_name": cfg.get("project_name"),
        "narrative_mode_id": str(cfg.get("narrative_mode_id") or "N3"),
        "default_language": default_lang,
        "voice_source": str(audio_cfg.get("narration_source") or "flow_native"),
        "cast_voices": cast_voices,
        "shots": manifest_shots,
    }


def _build_hybrid_voice_script_text(cfg: dict, chars: list[dict], sb_doc: dict) -> str:
    shots = sb_doc.get("shots", [])
    char_map = {str(c.get("character_id")): c for c in chars if c.get("character_id")}
    narr_vp = str(cfg.get("audio", {}).get("narrator_voice_profile") or "").strip()
    lines = [
        f"# Hybrid Voice Script (Narrator + Dialogue) — {sb_doc.get('title_zh') or cfg.get('project_name')} / {sb_doc.get('title_en') or ''}",
        f"Voice Source: {cfg.get('audio', {}).get('narration_source') or 'flow_native'}",
        "",
        "## Voice Bible",
        f"- NARRATOR: {narr_vp or 'Warm nostalgic storybook narrator, gentle unhurried neutral English'}",
    ]
    for c in chars:
        cid = c.get("character_id", "")
        vp = str(c.get("voice_profile") or "Distinct natural character voice").strip()
        lines.append(f"- {cid} ({c.get('name_zh', '')} / {c.get('name', '')}): {vp}")
    lines.append("")
    lines.append("## Per-Shot Voice Cue Sheet")
    for sh in shots:
        sid = sh.get("shot_id", "")
        narr = sh.get("narration")
        dlg = sh.get("dialogue")
        narr_txt = str(narr.get("text") or "").strip() if isinstance(narr, dict) else (narr.strip() if isinstance(narr, str) else "")
        dlg_txt = str(dlg.get("line") or dlg.get("text") or "").strip() if isinstance(dlg, dict) else (dlg.strip() if isinstance(dlg, str) else "")
        if narr_txt:
            timing = str(narr.get("timing") or "0.5s - 4.2s").strip() if isinstance(narr, dict) else "0.5s - 4.2s"
            lines.append(f"[{sid} | NARRATOR | {timing}] \"{narr_txt}\"")
        elif dlg_txt:
            spk = str(dlg.get("speaker_id") or "").strip() if isinstance(dlg, dict) else ""
            spk_name = char_map.get(spk, {}).get("name") or spk or "Character"
            timing = str(dlg.get("timing") or "0.5s - 4.2s").strip() if isinstance(dlg, dict) else "0.5s - 4.2s"
            lines.append(f"[{sid} | CHARACTER: {spk_name} ({spk}) | {timing}] \"{dlg_txt}\"")
        else:
            lines.append(f"[{sid} | SILENT VISUAL BEAT]")
    return "\n".join(lines)


def _build_hybrid_voice_manifest(cfg: dict, chars: list[dict], sb_doc: dict) -> dict:
    shots = sb_doc.get("shots", [])
    audio_cfg = cfg.get("audio", {})
    default_lang = str(audio_cfg.get("dialogue_lang") or "en")
    narr_vp = str(audio_cfg.get("narrator_voice_profile") or "").strip()
    char_map = {str(c.get("character_id")): c for c in chars if c.get("character_id")}
    cast_voices = {
        str(c.get("character_id")): {
            "name": c.get("name", ""),
            "name_zh": c.get("name_zh", ""),
            "voice_profile": str(c.get("voice_profile") or "").strip(),
        }
        for c in chars
        if c.get("character_id")
    }
    manifest_shots = []
    for sh in shots:
        sid = str(sh.get("shot_id") or "")
        est_dur = float(sh.get("estimated_duration_sec") or 6.0)
        start_off = float(sh.get("narration_start_offset_sec") if sh.get("narration_start_offset_sec") is not None else 0.45)
        narr = sh.get("narration")
        dlg = sh.get("dialogue")
        narr_txt = str(narr.get("text") or "").strip() if isinstance(narr, dict) else (narr.strip() if isinstance(narr, str) else "")
        dlg_txt = str(dlg.get("line") or dlg.get("text") or "").strip() if isinstance(dlg, dict) else (dlg.strip() if isinstance(dlg, str) else "")
        if narr_txt:
            role = "narrator"
            spk = "NARRATOR"
            spk_name = "Narrator"
            txt = narr_txt
            lang = str(narr.get("language") or default_lang) if isinstance(narr, dict) else default_lang
            timing = str(narr.get("timing") or "0.5s - 4.2s").strip() if isinstance(narr, dict) else "0.5s - 4.2s"
            vp = str(narr.get("voice_profile") or narr_vp).strip() if isinstance(narr, dict) else narr_vp
        elif dlg_txt:
            role = "character"
            spk = str(dlg.get("speaker_id") or "").strip() if isinstance(dlg, dict) else ""
            spk_name = char_map.get(spk, {}).get("name", "") if spk else ""
            txt = dlg_txt
            lang = str(dlg.get("language") or default_lang) if isinstance(dlg, dict) else default_lang
            timing = str(dlg.get("timing") or "0.5s - 4.2s").strip() if isinstance(dlg, dict) else "0.5s - 4.2s"
            vp = str(dlg.get("voice_profile") or char_map.get(spk, {}).get("voice_profile") or "").strip() if isinstance(dlg, dict) else ""
        else:
            role = "silent"
            spk = ""
            spk_name = ""
            txt = ""
            lang = default_lang
            timing = ""
            vp = ""
        manifest_shots.append(
            {
                "shot_id": sid,
                "voice_role": role,
                "speaker_id": spk,
                "speaker_name": spk_name,
                "voice_profile": vp,
                "language": lang,
                "text": txt,
                "timing": timing,
                "start_offset_sec": start_off,
                "max_duration_sec": round(max(1.0, est_dur - start_off - 0.3), 2),
                "output_path": f"audio/vo_{sid}.wav",
            }
        )
    return {
        "project_name": cfg.get("project_name"),
        "narrative_mode_id": str(cfg.get("narrative_mode_id") or "N4"),
        "default_language": default_lang,
        "voice_source": str(audio_cfg.get("narration_source") or "flow_native"),
        "narrator_voice_profile": narr_vp,
        "cast_voices": cast_voices,
        "shots": manifest_shots,
    }


def _build_foley_cuesheet_text(cfg: dict, sb_doc: dict) -> str:
    shots = sb_doc.get("shots", [])
    lines = [
        f"# N5 Silent Visual Foley Cue Sheet — {sb_doc.get('title_zh') or cfg.get('project_name')} / {sb_doc.get('title_en') or ''}",
        f"Style: {cfg.get('style_id')} | Story: {cfg.get('story_type_id')} | Narrative: N5 (Silent Visual Story)",
        "Rule: ZERO spoken words, ZERO narration, ZERO dialogue — pure tactile ASMR Foley + full-dynamics instrumental score.",
        "",
        "## Per-Shot Foley Direction",
    ]
    for sh in shots:
        sid = sh.get("shot_id", "")
        beat = str(sh.get("story_beat") or "").upper()
        dur = sh.get("estimated_duration_sec", 6.0)
        foley = str(sh.get("audio_direction") or "Tactile ambient foley only, strictly no speech or music.").strip()
        lines.append(f"[{sid} | {beat} | {dur}s] {foley}")
    return "\n".join(lines)


def _resolve_bgm_prompt(cfg: dict, sb_doc: dict, total_est: float) -> str:
    custom = str(cfg.get("audio", {}).get("bgm_prompt") or "").strip()
    if custom:
        return custom
    dur = max(45, int(round(total_est or cfg.get("video", {}).get("target_duration_seconds", 60))))
    title = sb_doc.get("title_en") or sb_doc.get("title_zh") or cfg.get("project_name") or "cat short drama"
    story_id = str(cfg.get("story_type_id") or "S1")
    style_id = str(cfg.get("style_id") or "A1")
    if story_id == "S6" or style_id == "A6":
        return (
            f"Create a {max(dur, 60)}-second strictly instrumental atmospheric Chinese ink-wash mystery film score "
            f"(NO vocals, NO lyrics, NO singing, NO choir) for the {dur}-second Song-dynasty cat detective thriller '{title}'. "
            "Instrumentation: haunting resonant guqin plucked silk strings, misty bamboo xiao flute, tense expressive bowed erhu swells, "
            "sparse deep low frame-drum heartbeat, and subtle wooden temple-block clapper ticks at 76 BPM. "
            "Emotional arc: open shadowy and enigmatic in midnight Jiangnan rain, tighten suspense steadily through sharp detective interrogation, "
            "suspend breath on a razor-sharp silent pause during the chipped-claw clue reveal, then swell into a stately imperial golden revelation cadence fading into lingering guqin harmonics. "
            "Clean transparent midrange mix leaving generous clarity for spoken English multi-character dialogue."
        )
    if story_id == "S5" or style_id == "A5":
        return (
            f"Create a {max(dur, 60)}-second strictly instrumental sweeping handcrafted shadow-box orchestral cinema score "
            f"(NO vocals, NO lyrics, NO singing, NO choir) for the {dur}-second silent paper-cutout underdog cat short '{title}'. "
            "Instrumentation: glistening celesta and acoustic harp arpeggios, expressive solo violin and warm legato cello, "
            "subtle rhythmic wooden clockwork/scissor-like percussion ticks, and lush warm chamber strings swelling at 92 BPM. "
            "Emotional arc: open delicate and wistful in rainy midnight blue melancholy, gather focused rhythmic momentum through midnight crafting, "
            "drop into a brief hushed suspenseful shadow during the blackout, then soar into a luminous golden starlight orchestral bloom and warm triumphant curtain-call cadence fading cleanly out. "
            "Full dynamic cinema expression designed to shine alongside crisp tactile paper-cut ASMR Foley with zero spoken dialogue."
        )
    if story_id == "S4" or style_id == "A4":
        retro_hint = "nostalgic warm 16-bit retro music-box and acoustic chamber" if style_id == "A4" else "warm cozy festive storybook chamber"
        return (
            f"Create a {max(dur, 60)}-second strictly instrumental {retro_hint} Christmas film score piece "
            f"(NO vocals, NO lyrics, NO singing, NO choir) for the {dur}-second holiday cat short '{title}'. "
            "Instrumentation: delicate twinkling celesta music-box bells, warm intimate felt upright piano, soft pizzicato strings, "
            "gentle acoustic harp arpeggios, and subtle warm sleigh-bell shimmer at 84 BPM. "
            "Emotional arc: begin quiet, frosty, and tender in snowy dusk, pause delicately through a wistful misunderstanding, "
            "bloom warmly during the heartfelt key reveal, and glow into a cozy fireside Christmas homecoming cadence fading softly out. "
            "Clean transparent midrange mix leaving generous space for spoken English narration and character dialogue."
        )
    if story_id == "S3" or style_id == "A3":
        return (
            f"Create a {max(dur, 60)}-second strictly instrumental warm cozy storybook lo-fi jazz and chamber acoustic score "
            f"(NO vocals, NO lyrics, NO singing) for the {dur}-second hand-painted workplace cat short '{title}'. "
            "Instrumentation: warm felt upright piano, mellow fingerpicked acoustic guitar, soft Rhodes electric piano chords, "
            "gentle brushed snare rhythm, and warm upright bass at 88 BPM. "
            "Emotional arc: start with crisp confident golden-hour evening groove, tighten slightly with playful walking bass tension during the office conflict, "
            "and bloom into an uplifting, breezy sunlit major-key turnaround and warm triumphant resolution. "
            "Clean transparent midrange mix leaving generous space for spoken character dialogue."
        )
    if story_id == "S2":
        vibe = "whimsical handcrafted stop-motion comedy" if style_id == "A2" else "playful comedic"
        return (
            f"Create a {max(dur, 60)}-second strictly instrumental {vibe} film score piece "
            f"(NO vocals, NO lyrics, NO singing) for the {dur}-second comedy cat short '{title}'. "
            "Instrumentation: sneaky plucked pizzicato strings, cheeky marimba and wooden percussion clicks, bouncy walking upright bass, and lighthearted clarinet accents at 112 BPM. "
            "Emotional arc: start tiptoeing and mischievously confident, playfully escalate energy through clumsy comic mishaps, "
            "hit a cheeky brief dramatic pause before the climax, and finish with a crisp deadpan comedic staccato cadence. "
            "Clean acoustic mix leaving plenty of midrange clarity for off-screen narration and tactile foley."
        )
    return (
        f"Create a {max(dur, 60)}-second strictly instrumental cinematic film score piece "
        f"(NO vocals, NO lyrics, NO singing, NO drums, NO percussion) for the {dur}-second family drama short film '{title}'. "
        "Instrumentation: intimate solo felt piano, warm expressive solo cello, and soft delicate chamber strings in D minor at 68 BPM. "
        "Emotional arc: begin quiet and melancholic with sparse solo piano, gently build warmth through the middle act with tender cello, "
        "swell into a heartfelt bittersweet string-and-piano peak for the emotional twist, and resolve softly into lingering piano chords fading out cleanly. "
        "Clean acoustic mix that leaves space for subtle ambient sound effects and quiet dialogue."
    )


def _render_markdown(cfg: dict, story_text: str, chars: list[dict], shots: list[dict]) -> str:
    lines: list[str] = [
        f"# {cfg.get('project_name')} — Storyboard",
        "",
        f"- **Modules**: `{cfg.get('style_id')}` + `{cfg.get('story_type_id')}` + `{cfg.get('narrative_mode_id')}`",
        f"- **Format**: `{cfg['video']['width']}x{cfg['video']['height']}` (`{cfg['video']['aspect_ratio']}`), `{cfg['video']['fps']} FPS`",
        f"- **Flow Mode**: `{cfg['flow']['mode']}` | **Subtitles**: `{cfg['subtitles']['mode']}`",
        "",
        "## Shot Overview",
        "",
        "| Shot | Beat | Duration | Characters | Status | Bilingual Subtitles |",
        "| :--- | :--- | :---: | :--- | :--- | :--- |",
    ]
    for sh in shots:
        sub = f"{sh.get('subtitle_zh') or '—'} / {sh.get('subtitle_en') or '—'}"
        lines.append(
            f"| `{sh['shot_id']}` ({sh.get('title', '')}) | {sh.get('story_beat', '')} | "
            f"{sh.get('estimated_duration_sec', '')}s | {', '.join(sh.get('characters', []))} | "
            f"`{sh.get('status', 'planned')}` | {sub} |"
        )
    lines.extend(["", "## Character Bible Summary", ""])
    for ch in chars:
        lines.append(f"- **`{ch['character_id']}` ({ch.get('name_zh', '')} / {ch.get('name', '')})**: {ch.get('outfit', '')}")
    lines.extend(["", "## Per-Shot Details", ""])
    for sh in shots:
        lines.extend(
            [
                f"### {sh['shot_id']} — {sh.get('title', '')} (`{sh.get('status', 'planned')}`)",
                f"- **Scene**: `{sh.get('scene_id', '')}` · **Beat**: `{sh.get('story_beat', '')}` · **Est. Duration**: `{sh.get('estimated_duration_sec', '')}s`",
                f"- **Purpose**: {sh.get('narrative_purpose', '')}",
                f"- **Camera**: {sh.get('shot_size', '')} | {sh.get('camera_angle', '')} | {sh.get('camera_movement', '')}",
                f"- **Action**: {sh.get('action', '')}",
                f"- **Audio Direction**: {sh.get('audio_direction', '')}",
                f"- **Subtitles**: `{sh.get('subtitle_zh') or ''}` / `{sh.get('subtitle_en') or ''}`",
                f"- **Expected Files**: Frame `{sh.get('frame_file', '')}` -> Flow Clip `{sh.get('clip_file', '')}`",
                "",
                "**Image Prompt**:",
                "```text",
                str(sh.get("image_prompt", "")).strip(),
                "```",
                "",
                "**Flow Video Prompt**:",
                "```text",
                str(sh.get("video_prompt", "")).strip(),
                "```",
                "",
            ]
        )
    return "\n".join(lines)


def _render_html(
    project_dir: Path,
    cfg: dict,
    story_text: str,
    chars: list[dict],
    sb_doc: dict,
    quality_report: dict,
) -> str:
    shots = sb_doc.get("shots", [])
    total_shots = len(shots)
    total_est = round(sum(float(sh.get("estimated_duration_sec", 0) or 0) for sh in shots), 1)
    aspect_ratio = str(cfg.get("video", {}).get("aspect_ratio", "9:16"))
    is_landscape = aspect_ratio == "16:9"
    slot_ratio_css = "16 / 9" if is_landscape else "9 / 16"
    slot_ratio_label = "16 : 9" if is_landscape else "9 : 16"
    frames_ready = sum(1 for sh in shots if resolve_existing_frame(project_dir, sh) is not None)
    clips_ready = sum(1 for sh in shots if resolve_existing_clip(project_dir, sh) is not None)
    frame_pct = int(round((frames_ready / total_shots) * 100)) if total_shots else 0
    clip_pct = int(round((clips_ready / total_shots) * 100)) if total_shots else 0

    pending_img = [sh["shot_id"] for sh in shots if resolve_existing_frame(project_dir, sh) is None]
    pending_vid = [sh["shot_id"] for sh in shots if resolve_existing_clip(project_dir, sh) is None]

    bgm_file = _resolve_bgm_file(project_dir, cfg)
    bgm_prompt = _resolve_bgm_prompt(cfg, sb_doc, total_est)
    if bgm_file is not None:
        try:
            bgm_rel = to_posix(bgm_file.relative_to(project_dir))
        except ValueError:
            bgm_rel = to_posix(bgm_file)
        bgm_status_html = f'<span class="chip glass"><span class="dot ok"></span>已加载 · {_esc(bgm_rel)}</span>'
        bgm_player_html = (
            f'<div style="margin:10px 0 12px;"><audio controls preload="metadata" style="width:100%;height:38px;" '
            f'src="{_esc(bgm_rel)}"></audio></div>'
        )
    else:
        bgm_status_html = '<span class="chip subtle">可选 · 默认仅使用 Flow 原生音效</span>'
        bgm_player_html = ""

    active_narr_id = str(cfg.get("narrative_mode_id") or "")
    has_narration_mode = active_narr_id == "N2" or (active_narr_id != "N4" and any(sh.get("narration") for sh in shots))
    narration_script_text = _build_narration_script_text(cfg, sb_doc) if has_narration_mode else ""
    narration_file = _resolve_narration_file(project_dir, cfg) if has_narration_mode else None
    if has_narration_mode:
        narr_src = str(cfg.get("audio", {}).get("narration_source") or "flow_native")
        if narration_file is not None:
            try:
                narr_rel = to_posix(narration_file.relative_to(project_dir))
            except ValueError:
                narr_rel = to_posix(narration_file)
            narr_status_html = f'<span class="chip glass"><span class="dot ok"></span>已加载独立旁白 · {_esc(narr_rel)}</span>'
            narr_player_html = (
                f'<div style="margin:10px 0 12px;"><audio controls preload="metadata" style="width:100%;height:38px;" '
                f'src="{_esc(narr_rel)}"></audio></div>'
            )
        else:
            narr_status_html = f'<span class="chip subtle">N2 模式 · {_esc(narr_src)}</span>'
            narr_player_html = ""
        narration_nav_html = '<a href="#narration">旁白脚本</a>'
        narration_section_html = f"""
  <details id="narration" class="accordion">
    <summary><span>N2 旁白解说脚本与配音台（Narration Workbench）</span>{narr_status_html}</summary>
    <div class="accordion-body">
      {narr_player_html}
      <div class="steps-grid" style="margin-bottom:12px;">
        <div class="step-item"><span class="step-num">1</span><strong>默认英文原生旁白（flow_native · 零工具直出）</strong>：默认英文（8–10 词精炼句 + 严格禁音乐指令），实测 Flow 可直接输出清晰英文旁白 + 音效。</div>
        <div class="step-item"><span class="step-num">2</span><strong>自定义配音接入（voiceover_track · BYO Plug-In）</strong>：支持麦克风自录、Google AI Studio、ElevenLabs、剪映、MiniMax 或本地 TTS 脚本读取 <code>prompts/narration_manifest.json</code>，导出单文件 <code>audio/narration.mp3|.wav</code> 或按镜 <code>audio/vo_shot_XX.wav|.mp3</code>（如需静音替换原音加 <code>--mute-clip-audio</code>），<code>compose_video.py</code> 自动对齐并三轨混音。</div>
      </div>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:8px;">
        <span style="font-size:12px;color:var(--muted);">已同步写入 <code>prompts/narration_script.txt</code> 与 <code>prompts/narration_manifest.json</code></span>
        <button class="btn primary" style="padding:7px 14px;font-size:12px;" onclick="copyText('narration-script-text', this)">Copy Narration Script</button>
      </div>
      <pre class="prompt-pre" id="narration-script-text">{_esc(narration_script_text)}</pre>
    </div>
  </details>
"""
    else:
        narration_nav_html = ""
        narration_section_html = ""

    has_dialogue_mode = str(cfg.get("narrative_mode_id") or "") == "N3"
    if has_dialogue_mode:
        dlg_src = str(cfg.get("audio", {}).get("narration_source") or "flow_native")
        dlg_script_text = _build_dialogue_script_text(cfg, chars, sb_doc)
        dialogue_nav_html = '<a href="#dialogue">对白脚本</a>'
        dialogue_section_html = f"""
  <details id="dialogue" class="accordion">
    <summary><span>N3 多角色对白脚本与配音台（Dialogue Workbench）</span><span class="chip subtle">N3 模式 · {_esc(dlg_src)}</span></summary>
    <div class="accordion-body">
      <div class="steps-grid" style="margin-bottom:12px;">
        <div class="step-item"><span class="step-num">1</span><strong>默认英文多角色原生对白（flow_native · 1 镜 1 人正反打）</strong>：每个镜头锁定 1 位主说话角色（6–10 词精炼英文短台词 + 角色专属声线描述 + 严禁自带配乐），保证口型与角色音色分离清晰。</div>
        <div class="step-item"><span class="step-num">2</span><strong>多角色自定义配音接入（voiceover_track · BYO Multi-Voice）</strong>：读取 <code>prompts/dialogue_manifest.json</code>（含每位角色 <code>speaker_id</code> 与声线档案），用任意配音工具/真人录制按镜导出 <code>audio/vo_shot_XX.wav|.mp3</code>，运行 <code>export_project.py --mute-clip-audio</code> 即可自动对齐并混音。</div>
      </div>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:8px;">
        <span style="font-size:12px;color:var(--muted);">已同步写入 <code>prompts/dialogue_script.txt</code> 与 <code>prompts/dialogue_manifest.json</code></span>
        <button class="btn primary" style="padding:7px 14px;font-size:12px;" onclick="copyText('dialogue-script-text', this)">Copy Dialogue Script</button>
      </div>
      <pre class="prompt-pre" id="dialogue-script-text">{_esc(dlg_script_text)}</pre>
    </div>
  </details>
"""
    else:
        dialogue_nav_html = ""
        dialogue_section_html = ""

    has_hybrid_mode = active_narr_id == "N4"
    if has_hybrid_mode:
        hyb_src = str(cfg.get("audio", {}).get("narration_source") or "flow_native")
        hyb_script_text = _build_hybrid_voice_script_text(cfg, chars, sb_doc)
        hybrid_nav_html = '<a href="#hybrid">混合配音</a>'
        hybrid_section_html = f"""
  <details id="hybrid" class="accordion">
    <summary><span>N4 混合叙事脚本与配音台（Hybrid Narrator + Dialogue Workbench）</span><span class="chip subtle">N4 模式 · {_esc(hyb_src)}</span></summary>
    <div class="accordion-body">
      <div class="steps-grid" style="margin-bottom:12px;">
        <div class="step-item"><span class="step-num">1</span><strong>默认英文混合原生人声（flow_native · 每镜单声部）</strong>：开场/转折/结尾用温情英文画外旁白，冲突高潮切角色英文对白（严格遵守 1 镜 1 声部，避免 6s 串音）。</div>
        <div class="step-item"><span class="step-num">2</span><strong>自定义多角色+旁白配音接入（voiceover_track · BYO Multi-Role）</strong>：读取 <code>prompts/hybrid_voice_manifest.json</code>（逐镜标记 <code>voice_role: narrator | character</code> 与声线），按镜导出 <code>audio/vo_shot_XX.wav|.mp3</code>，运行 <code>export_project.py --mute-clip-audio</code> 自动三轨混音。</div>
      </div>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:8px;">
        <span style="font-size:12px;color:var(--muted);">已同步写入 <code>prompts/hybrid_voice_script.txt</code> 与 <code>prompts/hybrid_voice_manifest.json</code></span>
        <button class="btn primary" style="padding:7px 14px;font-size:12px;" onclick="copyText('hybrid-script-text', this)">Copy Hybrid Script</button>
      </div>
      <pre class="prompt-pre" id="hybrid-script-text">{_esc(hyb_script_text)}</pre>
    </div>
  </details>
"""
    else:
        hybrid_nav_html = ""
        hybrid_section_html = ""

    has_silent_mode = active_narr_id == "N5"
    if has_silent_mode:
        foley_cuesheet_text = _build_foley_cuesheet_text(cfg, sb_doc)
        silent_nav_html = '<a href="#silent">无声 Foley</a>'
        silent_section_html = f"""
  <details id="silent" class="accordion">
    <summary><span>N5 纯无对白视觉与 Foley 音效台（Silent Visual &amp; Foley Cue Workbench）</span><span class="chip subtle">N5 纯无声模式 · 0 台词 0 字幕</span></summary>
    <div class="accordion-body">
      <div class="steps-grid" style="margin-bottom:12px;">
        <div class="step-item"><span class="step-num">1</span><strong>0 对白 0 旁白 · 全球无障碍母版</strong>：所有镜头锁定无口型、无语言壁垒，纯靠肢体表演、光影反转与质感 Foley 讲故事，默认导出纯净无字幕母版 <code>output/final_clean.mp4</code>。</div>
        <div class="step-item"><span class="step-num">2</span><strong>触感 ASMR Foley + 全动态交响配乐</strong>：Flow 专注输出精准物理音效（剪纸、雨滴、开关、掌声），后期叠加完整器乐配乐（推荐 <code>bgm_volume: 0.36</code>），无需人声压低即可拉满电影情绪。</div>
      </div>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:8px;">
        <span style="font-size:12px;color:var(--muted);">已同步写入 <code>prompts/foley_cuesheet.txt</code></span>
        <button class="btn primary" style="padding:7px 14px;font-size:12px;" onclick="copyText('foley-cuesheet-text', this)">Copy Foley Cue Sheet</button>
      </div>
      <pre class="prompt-pre" id="foley-cuesheet-text">{_esc(foley_cuesheet_text)}</pre>
    </div>
  </details>
"""
    else:
        silent_nav_html = ""
        silent_section_html = ""

    # Character Cards (vertical 3:4 portrait framing with top focus so cat ears & eyes are never cropped)
    char_cards_html: list[str] = []
    for ch in chars:
        refs = ch.get("reference_images") or []
        img_html = (
            '<div class="vf-empty portrait">'
            '<span class="vf-corner tl"></span><span class="vf-corner tr"></span>'
            '<span class="vf-corner bl"></span><span class="vf-corner br"></span>'
            '<div class="vf-icon">CAT</div>'
            '<div class="vf-title">待生成定妆图</div>'
            f'<div class="vf-path">{_esc(refs[0] if refs else "characters/ref.jpg")}</div>'
            "</div>"
        )
        ref_ready = False
        for rel in refs:
            p = project_dir / rel
            if p.exists() and p.is_file():
                img_html = f'<img src="{_esc(to_posix(rel))}" alt="{_esc(ch.get("name", ""))}" loading="lazy"/>'
                ref_ready = True
                break
        status_dot = '<span class="dot ok"></span>已就绪' if ref_ready else '<span class="dot warn"></span>待生图'
        traits = "".join(f"<li>{_esc(t)}</li>" for t in ch.get("immutable_traits", []))
        char_cards_html.append(
            f"""
            <article class="char-card">
              <div class="char-poster">
                {img_html}
                <div class="char-overlay-top">
                  <span class="chip id">{_esc(ch.get("character_id"))}</span>
                  <span class="chip glass">{status_dot}</span>
                </div>
              </div>
              <div class="char-meta">
                <div class="char-title-row">
                  <h3>{_esc(ch.get("name_zh", ""))}</h3>
                  <span class="en-sub">{_esc(ch.get("name", ""))}</span>
                </div>
                <div class="char-age">{_esc(ch.get("age_stage", ""))}</div>
                <p class="meta-line"><span>毛色</span>{_esc(ch.get("fur_color", ""))}</p>
                <p class="meta-line"><span>服装</span>{_esc(ch.get("outfit", ""))}</p>
                {(f'<p class="meta-line"><span>声线</span>{_esc(ch.get("voice_profile", ""))}</p>') if ch.get("voice_profile") else ""}
                <details class="traits-box">
                  <summary>不可变视觉特征 · Immutable Traits ({len(ch.get("immutable_traits", []))})</summary>
                  <ul>{traits}</ul>
                </details>
              </div>
            </article>
            """
        )

    # Shot Cards (2-column cinema board, true 9:16 vertical wells, collapsed tabbed prompt drawer)
    shot_cards_html: list[str] = []
    for idx, sh in enumerate(shots):
        sid = sh["shot_id"]
        status = sh.get("status", "planned")
        beat = (sh.get("story_beat") or "beat").lower()
        frame_p = resolve_existing_frame(project_dir, sh)
        clip_p = resolve_existing_clip(project_dir, sh)
        frame_rel = to_posix(frame_p.relative_to(project_dir)) if frame_p else None
        clip_rel = to_posix(clip_p.relative_to(project_dir)) if clip_p else None

        filter_group = (
            "approved"
            if status in ("image_approved", "video_approved", "completed")
            else (
                "rejected"
                if status == "rejected"
                else ("pending_image" if frame_rel is None else ("pending_video" if clip_rel is None else "approved"))
            )
        )

        frame_well = (
            f'<img src="{_esc(frame_rel)}" alt="{_esc(sid)} frame" loading="lazy"/>'
            if frame_rel
            else (
                '<div class="vf-empty vertical">'
                '<span class="vf-corner tl"></span><span class="vf-corner tr"></span>'
                '<span class="vf-corner bl"></span><span class="vf-corner br"></span>'
                f'<div class="vf-ratio">{slot_ratio_label}</div>'
                '<div class="vf-title">分镜起始帧待生成</div>'
                f'<div class="vf-path">frames/{_esc(sid)}.jpg</div>'
                "</div>"
            )
        )
        clip_well = (
            f'<video controls playsinline preload="metadata" src="{_esc(clip_rel)}"></video>'
            if clip_rel
            else (
                '<div class="vf-empty vertical">'
                '<span class="vf-corner tl"></span><span class="vf-corner tr"></span>'
                '<span class="vf-corner bl"></span><span class="vf-corner br"></span>'
                '<div class="vf-ratio">FLOW MP4</div>'
                '<div class="vf-title">等待 Flow 原声视频</div>'
                f'<div class="vf-path">clips/{_esc(sid)}.mp4</div>'
                "</div>"
            )
        )

        img_prompt_id = f"img-prompt-{idx}"
        vid_prompt_id = f"vid-prompt-{idx}"
        drawer_id = f"drawer-{idx}"
        sub_zh = sh.get("subtitle_zh") or ""
        sub_en = sh.get("subtitle_en") or ""
        sub_block = (
            f'<div class="cinema-sub"><div class="zh">{_esc(sub_zh)}</div><div class="en">{_esc(sub_en)}</div></div>'
            if (sub_zh or sub_en)
            else '<div class="cinema-sub muted-sub"><div class="en">纯视觉镜头 · 无字幕 (Visual Breathing Shot)</div></div>'
        )
        chars_badges = "".join(f'<span class="mini-tag">{_esc(c)}</span>' for c in sh.get("characters", []))

        shot_cards_html.append(
            f"""
            <article class="shot-card" data-group="{_esc(filter_group)}" data-status="{_esc(status)}">
              <div class="shot-top">
                <div class="shot-badges">
                  <span class="chip slate">{_esc(sid.upper())}</span>
                  <span class="chip beat-{_esc(beat)}">{_esc(beat.upper())}</span>
                  <span class="chip subtle">{_esc(sh.get("estimated_duration_sec", ""))}s</span>
                  <span class="chip st-{_esc(status)}">{_esc(status)}</span>
                </div>
                <div class="shot-save-pill" title="Flow 下载后保存路径">保存为 <code>clips/{_esc(sid)}.mp4</code></div>
              </div>

              <div class="shot-title-block">
                <h3>{_esc(sh.get("title", ""))}</h3>
                <p class="shot-purpose">{_esc(sh.get("narrative_purpose", ""))}</p>
                <div class="shot-tags">
                  {chars_badges}
                  <span class="mini-tag cam">{_esc(sh.get("shot_size", ""))} · {_esc(sh.get("camera_movement", ""))}</span>
                </div>
              </div>

              <div class="vertical-stage">
                <div class="stage-slot">
                  <div class="slot-cap"><span>1. 分镜图 Frame</span><span class="slot-file">{_esc(frame_rel or f"frames/{sid}.jpg")}</span></div>
                  <div class="slot-916">{frame_well}</div>
                </div>
                <div class="stage-slot">
                  <div class="slot-cap"><span>2. Flow 原声视频 Clip</span><span class="slot-file">{_esc(clip_rel or f"clips/{sid}.mp4")}</span></div>
                  <div class="slot-916">{clip_well}</div>
                </div>
              </div>

              {sub_block}

              <div class="action-bar">
                <button type="button" class="btn primary" onclick="copyText('{vid_prompt_id}', this)">Copy Video Prompt · 复制视频词</button>
                <button type="button" class="btn" onclick="copyText('{img_prompt_id}', this)">Copy Image Prompt · 复制生图词</button>
                <button type="button" class="btn ghost" onclick="toggleDrawer('{drawer_id}', this)">展开 Prompt 详情</button>
              </div>

              <div id="{drawer_id}" class="prompt-drawer" hidden>
                <div class="drawer-tabs">
                  <button type="button" class="tab-btn active" onclick="switchTab('{drawer_id}', 'vid', this)">Flow Video Prompt</button>
                  <button type="button" class="tab-btn" onclick="switchTab('{drawer_id}', 'img', this)">Image Prompt</button>
                  <button type="button" class="tab-btn" onclick="switchTab('{drawer_id}', 'meta', this)">运镜与连续性</button>
                </div>
                <div class="tab-pane active" data-pane="vid">
                  <pre id="{vid_prompt_id}">{_esc(sh.get("video_prompt", ""))}</pre>
                </div>
                <div class="tab-pane" data-pane="img">
                  <pre id="{img_prompt_id}">{_esc(sh.get("image_prompt", ""))}</pre>
                </div>
                <div class="tab-pane" data-pane="meta">
                  <div class="meta-grid">
                    <div><strong>场景 Location：</strong>{_esc(sh.get("location", ""))}</div>
                    <div><strong>灯光 Lighting：</strong>{_esc(sh.get("lighting", ""))}</div>
                    <div><strong>动作 Action：</strong>{_esc(sh.get("action", ""))}</div>
                    <div><strong>原生音频 Audio：</strong>{_esc(sh.get("audio_direction", ""))}</div>
                    {(f'<div><strong>旁白 Narration：</strong>{_esc(sh["narration"].get("text", "") if isinstance(sh.get("narration"), dict) else sh.get("narration", ""))}</div>') if sh.get("narration") else ""}
                    {(f'<div><strong>对白 Dialogue：</strong>{_esc((sh["dialogue"].get("speaker_id", "") + ": " + (sh["dialogue"].get("line") or sh["dialogue"].get("text") or "")) if isinstance(sh.get("dialogue"), dict) else sh.get("dialogue", ""))}</div>') if sh.get("dialogue") else ""}
                    <div><strong>承接上镜：</strong>{_esc(sh.get("prev_shot_end_state", ""))}</div>
                    <div><strong>衔接下镜：</strong>{_esc(sh.get("next_shot_continuity", ""))}</div>
                  </div>
                </div>
              </div>
            </article>
            """
        )

    gate_pills = []
    for k, v in (quality_report.get("gates") or {}).items():
        st = v.get("status", "pending")
        cls = "ok" if st == "passed" else ("err" if st == "failed" else "warn")
        gate_pills.append(f'<span class="gate-pill"><span class="dot {cls}"></span>{_esc(k)}: {_esc(st)}</span>')

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{_esc(sb_doc.get("title_zh") or cfg.get("project_name"))} — Cat Story Director</title>
<style>
  :root {{
    --bg: #080a0f;
    --surface: #111520;
    --surface-2: #171c2b;
    --surface-3: #1e2538;
    --border: rgba(255, 255, 255, 0.08);
    --border-strong: rgba(255, 255, 255, 0.16);
    --text: #f3f6fb;
    --muted: #93a0b8;
    --dim: #64728c;
    --amber: #f59e0b;
    --amber-soft: rgba(245, 158, 11, 0.14);
    --rose: #fb7185;
    --sky: #38bdf8;
    --ok: #22c55e;
    --err: #ef4444;
    --radius: 16px;
  }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0;
    background:
      radial-gradient(900px 420px at 15% -10%, rgba(245, 158, 11, 0.11), transparent 60%),
      radial-gradient(800px 420px at 90% 0%, rgba(56, 189, 248, 0.09), transparent 60%),
      var(--bg);
    color: var(--text);
    font-family: "Microsoft YaHei", "PingFang SC", "Segoe UI", system-ui, -apple-system, sans-serif;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
  }}

  /* Sticky Top Studio Bar */
  .topbar {{
    position: sticky;
    top: 0;
    z-index: 40;
    backdrop-filter: blur(16px);
    background: rgba(8, 10, 15, 0.84);
    border-bottom: 1px solid var(--border);
  }}
  .topbar-inner {{
    max-width: 1380px;
    margin: 0 auto;
    padding: 12px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 700;
    font-size: 14px;
    letter-spacing: 0.3px;
  }}
  .brand-mark {{
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--amber), var(--rose));
    box-shadow: 0 0 12px rgba(245, 158, 11, 0.7);
  }}
  .nav-links {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  .nav-links a {{
    color: var(--muted);
    text-decoration: none;
    font-size: 13px;
    padding: 5px 11px;
    border-radius: 8px;
    transition: 0.15s;
  }}
  .nav-links a:hover {{ color: var(--text); background: rgba(255,255,255,0.06); }}

  .wrap {{ max-width: 1380px; margin: 0 auto; padding: 26px 24px 80px; }}

  /* Hero Overview Card */
  .hero {{
    background: linear-gradient(145deg, rgba(23, 28, 43, 0.92), rgba(14, 18, 28, 0.96));
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 26px 28px;
    margin-bottom: 24px;
    box-shadow: 0 20px 50px rgba(0,0,0,0.35);
  }}
  .hero-top {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 20px;
    flex-wrap: wrap;
  }}
  .hero h1 {{ margin: 0 0 6px; font-size: 26px; letter-spacing: -0.2px; }}
  .hero .en-title {{ color: var(--muted); font-size: 15px; font-weight: 400; margin-bottom: 14px; }}
  .module-row {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}

  .progress-panel {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 14px;
    margin-top: 20px;
    padding-top: 18px;
    border-top: 1px solid var(--border);
  }}
  .prog-card {{
    background: rgba(8, 10, 15, 0.55);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 12px 14px;
  }}
  .prog-head {{ display: flex; justify-content: space-between; font-size: 12px; color: var(--muted); margin-bottom: 8px; }}
  .prog-head strong {{ color: var(--text); font-size: 13px; }}
  .prog-track {{ height: 6px; background: rgba(255,255,255,0.08); border-radius: 999px; overflow: hidden; }}
  .prog-fill {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--amber), var(--rose)); transition: width 0.3s; }}
  .prog-fill.sky {{ background: linear-gradient(90deg, var(--sky), #818cf8); }}
  .gates-row {{ display: flex; gap: 8px; flex-wrap: wrap; margin-top: 14px; }}
  .gate-pill {{
    display: inline-flex; align-items: center; gap: 6px;
    font-size: 12px; color: var(--muted);
    background: rgba(255,255,255,0.03); border: 1px solid var(--border);
    padding: 4px 10px; border-radius: 999px;
  }}

  /* Chips & Dots */
  .chip {{
    display: inline-flex; align-items: center; gap: 5px;
    padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 600;
    background: var(--surface-3); border: 1px solid var(--border); color: var(--text);
  }}
  .chip.subtle {{ background: rgba(255,255,255,0.04); color: var(--muted); font-weight: 500; }}
  .chip.id {{ background: rgba(56,189,248,0.14); border-color: rgba(56,189,248,0.35); color: #bae6fd; }}
  .chip.glass {{ background: rgba(8,10,15,0.72); backdrop-filter: blur(8px); font-weight: 500; }}
  .chip.slate {{ background: #f8fafc; color: #090b10; border-color: #f8fafc; letter-spacing: 0.4px; font-weight: 800; }}
  .chip.beat-hook {{ background: rgba(251,113,133,0.16); border-color: rgba(251,113,133,0.4); color: #fecdd3; }}
  .chip.beat-conflict {{ background: rgba(245,158,11,0.16); border-color: rgba(245,158,11,0.4); color: #fde68a; }}
  .chip.beat-struggle {{ background: rgba(56,189,248,0.14); border-color: rgba(56,189,248,0.35); color: #bae6fd; }}
  .chip.beat-twist {{ background: rgba(168,85,247,0.18); border-color: rgba(168,85,247,0.42); color: #e9d5ff; }}
  .chip.beat-payoff {{ background: rgba(34,197,94,0.16); border-color: rgba(34,197,94,0.38); color: #bbf7d0; }}
  .chip.beat-setup {{ background: rgba(56,189,248,0.16); border-color: rgba(56,189,248,0.38); color: #bae6fd; }}
  .chip.beat-escalation {{ background: rgba(245,158,11,0.18); border-color: rgba(245,158,11,0.42); color: #fde68a; }}
  .chip.beat-chaos {{ background: rgba(239,68,68,0.18); border-color: rgba(239,68,68,0.42); color: #fecaca; }}
  .chip.beat-punchline {{ background: rgba(34,197,94,0.18); border-color: rgba(34,197,94,0.42); color: #bbf7d0; }}
  .chip.beat-pressure {{ background: rgba(245,158,11,0.18); border-color: rgba(245,158,11,0.42); color: #fde68a; }}
  .chip.beat-humiliation, .chip.beat-crisis {{ background: rgba(239,68,68,0.18); border-color: rgba(239,68,68,0.42); color: #fecaca; }}
  .chip.beat-turnaround {{ background: rgba(168,85,247,0.18); border-color: rgba(168,85,247,0.42); color: #e9d5ff; }}
  .chip.beat-triumph {{ background: rgba(34,197,94,0.18); border-color: rgba(34,197,94,0.42); color: #bbf7d0; }}
  .chip.beat-chill {{ background: rgba(56,189,248,0.16); border-color: rgba(56,189,248,0.38); color: #bae6fd; }}
  .chip.beat-misunderstanding {{ background: rgba(245,158,11,0.18); border-color: rgba(245,158,11,0.42); color: #fde68a; }}
  .chip.beat-reveal {{ background: rgba(168,85,247,0.18); border-color: rgba(168,85,247,0.42); color: #e9d5ff; }}
  .chip.beat-warmth {{ background: rgba(34,197,94,0.18); border-color: rgba(34,197,94,0.42); color: #bbf7d0; }}
  .chip.beat-rejection {{ background: rgba(239,68,68,0.18); border-color: rgba(239,68,68,0.42); color: #fecaca; }}
  .chip.beat-craft {{ background: rgba(245,158,11,0.18); border-color: rgba(245,158,11,0.42); color: #fde68a; }}
  .chip.beat-darkness {{ background: rgba(56,189,248,0.16); border-color: rgba(56,189,248,0.38); color: #bae6fd; }}
  .chip.beat-radiance {{ background: rgba(34,197,94,0.18); border-color: rgba(34,197,94,0.42); color: #bbf7d0; }}
  .chip.beat-clue {{ background: rgba(56,189,248,0.16); border-color: rgba(56,189,248,0.38); color: #bae6fd; }}
  .chip.beat-suspect {{ background: rgba(245,158,11,0.18); border-color: rgba(245,158,11,0.42); color: #fde68a; }}
  .chip.beat-counter_clue, .chip.beat-red_herring {{ background: rgba(239,68,68,0.18); border-color: rgba(239,68,68,0.42); color: #fecaca; }}
  .chip.beat-reversal {{ background: rgba(168,85,247,0.18); border-color: rgba(168,85,247,0.42); color: #e9d5ff; }}
  .chip.st-image_approved, .chip.st-video_approved, .chip.st-completed {{
    background: rgba(34,197,94,0.14); border-color: rgba(34,197,94,0.4); color: #bbf7d0;
  }}
  .chip.st-rejected {{ background: rgba(239,68,68,0.15); border-color: rgba(239,68,68,0.4); color: #fecaca; }}
  .dot {{ width: 7px; height: 7px; border-radius: 50%; display: inline-block; }}
  .dot.ok {{ background: var(--ok); }}
  .dot.warn {{ background: var(--amber); }}
  .dot.err {{ background: var(--err); }}

  /* Accordion Panels (Flow Guide + Story) */
  .accordion {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    margin-bottom: 18px;
    overflow: hidden;
  }}
  .accordion > summary {{
    list-style: none;
    cursor: pointer;
    padding: 14px 20px;
    font-weight: 700;
    font-size: 15px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    user-select: none;
  }}
  .accordion > summary::-webkit-details-marker {{ display: none; }}
  .accordion > summary .hint {{ font-size: 12px; color: var(--muted); font-weight: 400; }}
  .accordion-body {{ padding: 0 20px 18px; border-top: 1px solid var(--border); }}

  .steps-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 12px;
    margin-top: 14px;
  }}
  .step-item {{
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 12px 14px;
    font-size: 13px;
    color: #cbd5e1;
  }}
  .step-num {{
    display: inline-flex; width: 22px; height: 22px; align-items: center; justify-content: center;
    border-radius: 50%; background: var(--amber); color: #090b10; font-weight: 800; font-size: 12px; margin-right: 8px;
  }}
  .story-content {{
    margin-top: 14px;
    white-space: pre-wrap;
    font-size: 14px;
    color: #d6e0ee;
    line-height: 1.7;
  }}

  /* Section Headings */
  .sec-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
    margin: 30px 0 14px;
  }}
  .sec-head h2 {{ margin: 0; font-size: 20px; display: flex; align-items: center; gap: 10px; }}
  .sec-head .count {{ font-size: 13px; color: var(--muted); font-weight: 500; }}

  /* Character Cards (3:4 Vertical Posters) */
  .char-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
    gap: 18px;
  }}
  .char-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    overflow: hidden;
    display: flex;
    flex-direction: column;
    transition: transform 0.18s, border-color 0.18s;
  }}
  .char-card:hover {{ transform: translateY(-2px); border-color: var(--border-strong); }}
  .char-poster {{
    position: relative;
    aspect-ratio: 3 / 4;
    background: #07090d;
    overflow: hidden;
  }}
  .char-poster img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 15%;
    display: block;
  }}
  .char-overlay-top {{
    position: absolute;
    top: 10px;
    left: 10px;
    right: 10px;
    display: flex;
    justify-content: space-between;
    gap: 6px;
  }}
  .char-meta {{ padding: 14px 16px 16px; display: flex; flex-direction: column; gap: 6px; }}
  .char-title-row {{ display: flex; align-items: baseline; gap: 8px; flex-wrap: wrap; }}
  .char-title-row h3 {{ margin: 0; font-size: 17px; }}
  .en-sub {{ font-size: 13px; color: var(--muted); }}
  .char-age {{ font-size: 12px; color: var(--amber); margin-bottom: 2px; }}
  .meta-line {{ margin: 0; font-size: 12.5px; color: #cbd5e1; }}
  .meta-line span {{
    display: inline-block; color: var(--muted); font-weight: 600; margin-right: 6px;
  }}
  .traits-box {{ margin-top: 6px; border-top: 1px solid var(--border); padding-top: 8px; }}
  .traits-box summary {{ cursor: pointer; font-size: 12px; color: var(--sky); user-select: none; }}
  .traits-box ul {{ margin: 8px 0 0; padding-left: 16px; font-size: 12px; color: var(--muted); }}

  /* Filter Pills */
  .filters {{ display: flex; gap: 8px; flex-wrap: wrap; }}
  .filter-btn {{
    background: var(--surface-2);
    color: var(--muted);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 6px 14px;
    font-size: 13px;
    cursor: pointer;
    transition: 0.15s;
  }}
  .filter-btn:hover {{ color: var(--text); border-color: var(--border-strong); }}
  .filter-btn.active {{
    background: var(--amber);
    color: #090b10;
    border-color: var(--amber);
    font-weight: 700;
  }}

  /* 2-Column Cinema Shot Grid */
  .shots-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(560px, 1fr));
    gap: 20px;
  }}
  @media (max-width: 640px) {{
    .shots-grid {{ grid-template-columns: 1fr; }}
  }}
  .shot-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 18px;
    display: flex;
    flex-direction: column;
    gap: 14px;
    transition: border-color 0.18s;
  }}
  .shot-card:hover {{ border-color: var(--border-strong); }}
  .shot-top {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .shot-badges {{ display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }}
  .shot-save-pill {{ font-size: 12px; color: var(--muted); }}
  .shot-title-block h3 {{ margin: 0 0 4px; font-size: 18px; }}
  .shot-purpose {{ margin: 0 0 8px; font-size: 13px; color: var(--muted); }}
  .shot-tags {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  .mini-tag {{
    font-size: 11.5px; color: #cbd5e1; background: rgba(255,255,255,0.04);
    border: 1px solid var(--border); padding: 2px 8px; border-radius: 6px;
  }}
  .mini-tag.cam {{ color: #fde68a; border-color: rgba(245,158,11,0.22); }}

  /* True 9:16 Vertical Media Stage */
  .vertical-stage {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }}
  .stage-slot {{
    background: #0a0d14;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 8px;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }}
  .slot-cap {{
    display: flex; justify-content: space-between; align-items: center;
    font-size: 11.5px; color: var(--muted); padding: 0 2px;
  }}
  .slot-file {{ font-family: Consolas, monospace; color: var(--dim); font-size: 11px; }}
  .slot-916 {{
    position: relative;
    aspect-ratio: {slot_ratio_css};
    max-height: 350px;
    width: 100%;
    margin: 0 auto;
    border-radius: 8px;
    overflow: hidden;
    background: #06080c;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .slot-916 img, .slot-916 video {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }}

  /* Cinema Viewfinder Empty State */
  .vf-empty {{
    position: relative;
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 6px;
    text-align: center;
    padding: 16px;
    background: radial-gradient(circle at center, rgba(255,255,255,0.03), transparent 70%);
  }}
  .vf-corner {{
    position: absolute; width: 12px; height: 12px; border-color: rgba(245,158,11,0.35); border-style: solid; border-width: 0;
  }}
  .vf-corner.tl {{ top: 10px; left: 10px; border-top-width: 2px; border-left-width: 2px; }}
  .vf-corner.tr {{ top: 10px; right: 10px; border-top-width: 2px; border-right-width: 2px; }}
  .vf-corner.bl {{ bottom: 10px; left: 10px; border-bottom-width: 2px; border-left-width: 2px; }}
  .vf-corner.br {{ bottom: 10px; right: 10px; border-bottom-width: 2px; border-right-width: 2px; }}
  .vf-ratio, .vf-icon {{
    font-size: 11px; font-weight: 800; letter-spacing: 1.5px; color: var(--amber);
    background: var(--amber-soft); padding: 3px 9px; border-radius: 999px;
  }}
  .vf-title {{ font-size: 13px; color: #cbd5e1; font-weight: 600; }}
  .vf-path {{ font-family: Consolas, monospace; font-size: 11px; color: var(--dim); word-break: break-all; }}

  /* Movie Subtitle Strip */
  .cinema-sub {{
    background: linear-gradient(180deg, rgba(8,10,15,0.7), rgba(8,10,15,0.95));
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 14px;
    text-align: center;
  }}
  .cinema-sub .zh {{ font-size: 15px; font-weight: 700; color: #ffffff; letter-spacing: 0.3px; }}
  .cinema-sub .en {{ font-size: 12.5px; color: #cbd5e1; margin-top: 2px; }}
  .cinema-sub.muted-sub .en {{ color: var(--dim); }}

  /* Action Bar & Collapsed Tabbed Prompt Drawer */
  .action-bar {{ display: flex; gap: 8px; flex-wrap: wrap; }}
  .btn {{
    background: var(--surface-3);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 8px 13px;
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.15s;
  }}
  .btn:hover {{ border-color: var(--border-strong); background: #263047; }}
  .btn.primary {{
    background: linear-gradient(135deg, #f59e0b, #fb923c);
    color: #090b10;
    border-color: transparent;
    font-weight: 700;
  }}
  .btn.primary:hover {{ filter: brightness(1.06); }}
  .btn.ghost {{ background: transparent; color: var(--muted); margin-left: auto; }}
  .btn.ghost:hover {{ color: var(--text); background: rgba(255,255,255,0.05); }}

  .prompt-drawer {{
    background: #0a0d14;
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
  }}
  .drawer-tabs {{
    display: flex;
    border-bottom: 1px solid var(--border);
    background: rgba(255,255,255,0.02);
  }}
  .tab-btn {{
    flex: 1;
    background: transparent;
    border: none;
    color: var(--muted);
    padding: 9px 10px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    border-bottom: 2px solid transparent;
  }}
  .tab-btn.active {{ color: var(--amber); border-bottom-color: var(--amber); background: rgba(245,158,11,0.06); }}
  .tab-pane {{ display: none; padding: 12px 14px; }}
  .tab-pane.active {{ display: block; }}
  pre {{
    margin: 0;
    white-space: pre-wrap;
    word-break: break-word;
    font-family: Consolas, "SFMono-Regular", monospace;
    font-size: 12px;
    color: #cfd9e8;
    max-height: 240px;
    overflow-y: auto;
    line-height: 1.55;
  }}
  .meta-grid {{ display: grid; gap: 6px; font-size: 12.5px; color: #cbd5e1; }}
  .meta-grid strong {{ color: var(--muted); }}
  code {{
    background: rgba(245, 158, 11, 0.12);
    color: #fde68a;
    padding: 2px 6px;
    border-radius: 5px;
    font-family: Consolas, monospace;
    font-size: 12px;
  }}

  /* Floating Toast */
  #toast {{
    position: fixed;
    bottom: 24px;
    right: 24px;
    background: #f8fafc;
    color: #090b10;
    padding: 10px 16px;
    border-radius: 10px;
    font-size: 13px;
    font-weight: 700;
    box-shadow: 0 12px 30px rgba(0,0,0,0.45);
    opacity: 0;
    transform: translateY(10px);
    pointer-events: none;
    transition: 0.2s;
    z-index: 99;
  }}
  #toast.show {{ opacity: 1; transform: translateY(0); }}
</style>
</head>
<body>
<nav class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <span class="brand-mark"></span>
      <span>Cat Story Director</span>
      <span class="chip subtle">{_esc(cfg.get("style_id"))} · {_esc(cfg.get("story_type_id"))} · {_esc(cfg.get("narrative_mode_id"))}</span>
    </div>
    <div class="nav-links">
      <a href="#guide">Flow 操作步骤</a>
      <a href="#bgm">配乐 BGM</a>
      {narration_nav_html}
      {dialogue_nav_html}
      {hybrid_nav_html}
      {silent_nav_html}
      <a href="#story">完整剧本</a>
      <a href="#characters">角色档案 ({len(chars)})</a>
      <a href="#storyboard">分镜板 ({total_shots})</a>
    </div>
  </div>
</nav>

<main class="wrap">
  <section class="hero">
    <div class="hero-top">
      <div>
        <h1>{_esc(sb_doc.get("title_zh") or cfg.get("project_name"))}</h1>
        <div class="en-title">{_esc(sb_doc.get("title_en") or "")}</div>
        <div class="module-row">
          <span class="chip id">{_esc(cfg["video"]["width"])}×{_esc(cfg["video"]["height"])} ({_esc(cfg["video"]["aspect_ratio"])})</span>
          <span class="chip subtle">{_esc(cfg["video"]["fps"])} FPS</span>
          <span class="chip subtle">预计时长 {total_est}s · {total_shots} 镜头</span>
          <span class="chip subtle">{"纯无对白视觉 · 0 字幕全球母版" if cfg.get("subtitles", {}).get("mode") == "none" else "原生音频 · 中英双语字幕"}</span>
        </div>
      </div>
    </div>

    <div class="progress-panel">
      <div class="prog-card">
        <div class="prog-head"><span>分镜起始帧进度 · Frames</span><strong>{frames_ready} / {total_shots} ({frame_pct}%)</strong></div>
        <div class="prog-track"><div class="prog-fill sky" style="width:{frame_pct}%"></div></div>
      </div>
      <div class="prog-card">
        <div class="prog-head"><span>Flow 原声视频进度 · Clips</span><strong>{clips_ready} / {total_shots} ({clip_pct}%)</strong></div>
        <div class="prog-track"><div class="prog-fill" style="width:{clip_pct}%"></div></div>
      </div>
      <div class="prog-card">
        <div class="prog-head"><span>待生图 · Pending Frames</span><strong>{len(pending_img)}</strong></div>
        <div style="font-size:12px;color:var(--muted);">{_esc(", ".join(pending_img) if pending_img else "全部完成")}</div>
      </div>
      <div class="prog-card">
        <div class="prog-head"><span>待出视频 · Pending Clips</span><strong>{len(pending_vid)}</strong></div>
        <div style="font-size:12px;color:var(--muted);">{_esc(", ".join(pending_vid) if pending_vid else "全部完成")}</div>
      </div>
    </div>
    <div class="gates-row">{"".join(gate_pills)}</div>
  </section>

  <details id="guide" class="accordion">
    <summary><span>Google Flow 手动出片 4 步指南（Manual Mode）</span><span class="hint">点击展开 / 收起</span></summary>
    <div class="accordion-body">
      <div class="steps-grid">
        <div class="step-item"><span class="step-num">1</span>打开 <code>https://flow.google.com/</code>，新建项目，在设置中选 <strong>视频</strong> · <strong>{_esc(aspect_ratio)}</strong> · <strong>帧（Frames）</strong> 与支持原生音频的模型。</div>
        <div class="step-item"><span class="step-num">2</span>上传对应镜头的起始帧图片 <code>frames/shot_XX.jpg</code> 作为 <strong>开始帧</strong>。</div>
        <div class="step-item"><span class="step-num">3</span>在下方分镜卡片点击橙色 <strong>Copy Video Prompt</strong> 一键复制视频提示词并粘贴生成。</div>
        <div class="step-item"><span class="step-num">4</span>下载原生音视频 MP4，按卡片右上角文件名存入 <code>clips/shot_XX.mp4</code>，回到 Antigravity 合成双语成片。</div>
      </div>
    </div>
  </details>

  <details id="bgm" class="accordion">
    <summary><span>可选：全片电影配乐 BGM（Lyria / 本地免版权音乐）</span>{bgm_status_html}</summary>
    <div class="accordion-body">
      {bgm_player_html}
      <div class="steps-grid" style="margin-bottom:12px;">
        <div class="step-item"><span class="step-num">A</span><strong>默认 0 配置</strong>：保留 Flow 纯原生音效，发抖音 / TikTok / Shorts 时直接套平台热门配乐（零版权风险）。</div>
        <div class="step-item"><span class="step-num">B</span><strong>网页一键档（免 API Key）</strong>：复制下方纯器乐 Prompt → 粘贴到 Gemini（制作音乐 · 纯音乐）/ Flow Music / Suno → 自己点下载存为 <code>audio/bgm.mp3</code>。</div>
        <div class="step-item"><span class="step-num">C</span><strong>命令行自动档（需 GEMINI_API_KEY）</strong>：运行 <code>gemini-api music -m lyria-4 -f prompts/bgm_score.txt --out audio/bgm.mp3</code>。</div>
        <div class="step-item"><span class="step-num">D</span><strong>自动电影级混音</strong>：在 <code>project.json</code> 开启 <code>background_music: true</code> 或加 <code>--bgm audio/bgm.mp3</code> 运行 <code>export_project.py</code>（自动淡入淡出 + 对白压低）。</div>
      </div>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:8px;">
        <span style="font-size:12px;color:var(--muted);">已同步写入 <code>prompts/bgm_score.txt</code></span>
        <button class="btn primary" style="padding:7px 14px;font-size:12px;" onclick="copyText('bgm-prompt-text', this)">Copy BGM Prompt</button>
      </div>
      <pre class="prompt-pre" id="bgm-prompt-text">{_esc(bgm_prompt)}</pre>
    </div>
  </details>
{narration_section_html}
{dialogue_section_html}
{hybrid_section_html}
{silent_section_html}
  <details id="story" class="accordion">
    <summary><span>完整故事剧本（story.md）</span><span class="hint">点击展开 / 收起</span></summary>
    <div class="accordion-body">
      <div class="story-content">{_esc(story_text)}</div>
    </div>
  </details>

  <section id="characters">
    <div class="sec-head">
      <h2>角色档案 · Character Bible <span class="count">({len(chars)} 位角色)</span></h2>
    </div>
    <div class="char-grid">{"".join(char_cards_html)}</div>
  </section>

  <section id="storyboard">
    <div class="sec-head">
      <h2>分镜工作台 · Storyboard <span class="count">({total_shots} 个镜头)</span></h2>
      <div class="filters">
        <button class="filter-btn active" onclick="filterShots('all', this)">全部 ({total_shots})</button>
        <button class="filter-btn" onclick="filterShots('pending_image', this)">待生图 ({len(pending_img)})</button>
        <button class="filter-btn" onclick="filterShots('pending_video', this)">待出视频 ({len(pending_vid)})</button>
        <button class="filter-btn" onclick="filterShots('approved', this)">已就绪</button>
        <button class="filter-btn" onclick="filterShots('rejected', this)">已打回</button>
      </div>
    </div>
    <div class="shots-grid" id="shots-container">
      {"".join(shot_cards_html)}
    </div>
  </section>
</main>

<div id="toast">已复制到剪贴板</div>

<script>
function showToast(msg) {{
  const t = document.getElementById('toast');
  t.innerText = msg;
  t.classList.add('show');
  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => t.classList.remove('show'), 1800);
}}
function copyText(elId, btn) {{
  const text = document.getElementById(elId).innerText;
  const done = () => {{
    const prev = btn.innerText;
    btn.innerText = '已复制 ✓';
    showToast('已复制到剪贴板 · Copied');
    setTimeout(() => btn.innerText = prev, 1400);
  }};
  if (navigator.clipboard && navigator.clipboard.writeText) {{
    navigator.clipboard.writeText(text).then(done).catch(() => fallbackCopy(text, done));
  }} else {{
    fallbackCopy(text, done);
  }}
}}
function fallbackCopy(text, cb) {{
  const ta = document.createElement('textarea');
  ta.value = text;
  document.body.appendChild(ta);
  ta.select();
  document.execCommand('copy');
  document.body.removeChild(ta);
  cb();
}}
function toggleDrawer(id, btn) {{
  const el = document.getElementById(id);
  const opening = el.hasAttribute('hidden');
  if (opening) {{
    el.removeAttribute('hidden');
    btn.innerText = '收起 Prompt';
  }} else {{
    el.setAttribute('hidden', '');
    btn.innerText = '展开 Prompt 详情';
  }}
}}
function switchTab(drawerId, paneName, btn) {{
  const drawer = document.getElementById(drawerId);
  drawer.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  drawer.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
  btn.classList.add('active');
  const target = drawer.querySelector(`.tab-pane[data-pane="${{paneName}}"]`);
  if (target) target.classList.add('active');
}}
function filterShots(group, btn) {{
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('.shot-card').forEach(card => {{
    card.style.display = (group === 'all' || card.dataset.group === group) ? '' : 'none';
  }});
}}
</script>
</body>
</html>
"""


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    project_dir = Path(args.project_dir).resolve()

    cfg = load_json(project_dir / "project.json")
    chars_doc = load_json(project_dir / "character_bible.json")
    sb_doc = load_json(project_dir / "storyboard.json")
    story_path = project_dir / "story.md"
    story_text = story_path.read_text(encoding="utf-8-sig") if story_path.exists() else ""
    qr_path = project_dir / "quality_report.json"
    quality_report = load_json(qr_path) if qr_path.exists() else {}

    prompts_dir = project_dir / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)
    for sh in sb_doc.get("shots", []):
        sid = sh["shot_id"]
        (prompts_dir / f"{sid}_image.txt").write_text(str(sh.get("image_prompt", "")).strip() + "\n", encoding="utf-8")
        (prompts_dir / f"{sid}_video.txt").write_text(str(sh.get("video_prompt", "")).strip() + "\n", encoding="utf-8")

    total_est = round(sum(float(sh.get("estimated_duration_sec", 0) or 0) for sh in sb_doc.get("shots", [])), 1)
    bgm_prompt_text = _resolve_bgm_prompt(cfg, sb_doc, total_est)
    if bgm_prompt_text:
        (prompts_dir / "bgm_score.txt").write_text(bgm_prompt_text + "\n", encoding="utf-8")

    active_narr_id = str(cfg.get("narrative_mode_id") or "")
    has_narr = active_narr_id == "N2" or (active_narr_id != "N4" and any(sh.get("narration") for sh in sb_doc.get("shots", [])))
    if has_narr:
        (prompts_dir / "narration_script.txt").write_text(_build_narration_script_text(cfg, sb_doc) + "\n", encoding="utf-8")
        save_json(prompts_dir / "narration_manifest.json", _build_narration_manifest(cfg, sb_doc))

    if active_narr_id == "N3":
        chars_list = chars_doc.get("characters", [])
        (prompts_dir / "dialogue_script.txt").write_text(_build_dialogue_script_text(cfg, chars_list, sb_doc) + "\n", encoding="utf-8")
        save_json(prompts_dir / "dialogue_manifest.json", _build_dialogue_manifest(cfg, chars_list, sb_doc))

    if active_narr_id == "N4":
        chars_list = chars_doc.get("characters", [])
        (prompts_dir / "hybrid_voice_script.txt").write_text(_build_hybrid_voice_script_text(cfg, chars_list, sb_doc) + "\n", encoding="utf-8")
        save_json(prompts_dir / "hybrid_voice_manifest.json", _build_hybrid_voice_manifest(cfg, chars_list, sb_doc))

    if active_narr_id == "N5":
        (prompts_dir / "foley_cuesheet.txt").write_text(_build_foley_cuesheet_text(cfg, sb_doc) + "\n", encoding="utf-8")

    md_path = project_dir / "storyboard.md"
    md_path.write_text(_render_markdown(cfg, story_text, chars_doc.get("characters", []), sb_doc.get("shots", [])), encoding="utf-8")

    html_path = project_dir / "storyboard.html"
    html_path.write_text(
        _render_html(project_dir, cfg, story_text, chars_doc.get("characters", []), sb_doc, quality_report),
        encoding="utf-8",
    )

    print(
        json.dumps(
            {
                "status": "ok",
                "storyboard_md": to_posix(md_path),
                "storyboard_html": to_posix(html_path),
                "prompts_dir": to_posix(prompts_dir),
                "shot_count": len(sb_doc.get("shots", [])),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
