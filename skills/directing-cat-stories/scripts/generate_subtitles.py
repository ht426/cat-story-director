#!/usr/bin/env python3
"""Generate synchronized Chinese, English, and bilingual SRT/ASS subtitle files."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from _common import SKILL_ROOT, configure_stdio, detect_fonts, load_json, to_posix


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate SRT and styled ASS bilingual subtitles from project timeline.")
    p.add_argument("project_dir", help="Path to the project directory")
    p.add_argument("--font-zh", default=None, help="Override Chinese font name (default: auto-detect)")
    p.add_argument("--font-en", default=None, help="Override English font name (default: auto-detect)")
    p.add_argument("--zh-size", type=int, default=None, help="Chinese font size (default: from project.json or 54)")
    p.add_argument("--en-size", type=int, default=None, help="English font size (default: from project.json or 36)")
    p.add_argument("--margin-v", type=int, default=None, help="Bottom vertical margin for English line (default: 260)")
    p.add_argument("--style-preset", choices=("cinema", "warm_gold", "compact"), default=None, help="Override ASS style preset")
    return p.parse_args(argv)


STYLE_PRESETS = {
    "cinema": {"zh_primary_colour": "&H00FFFFFF", "en_primary_colour": "&H00EAEAEA", "scale": 1.0},
    "warm_gold": {"zh_primary_colour": "&H00B8E2FF", "en_primary_colour": "&H00E8F1F8", "scale": 1.0},
    "compact": {"zh_primary_colour": "&H00FFFFFF", "en_primary_colour": "&H00EAEAEA", "scale": 0.85},
}


def _fmt_srt(sec: float) -> str:
    ms_total = max(0, int(round(sec * 1000)))
    h = ms_total // 3600000
    m = (ms_total % 3600000) // 60000
    s = (ms_total % 60000) // 1000
    ms = ms_total % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _fmt_ass(sec: float) -> str:
    cs_total = max(0, int(round(sec * 100)))
    h = cs_total // 360000
    m = (cs_total % 360000) // 6000
    s = (cs_total % 6000) // 100
    cs = cs_total % 100
    return f"{h:d}:{m:02d}:{s:02d}.{cs:02d}"


def _ass_escape(text: str) -> str:
    return text.replace("\\", r"\\").replace("{", r"\{").replace("}", r"\}").replace("\n", r"\N").strip()


def _write_srt(path: Path, entries: list[tuple[float, float, str]]) -> None:
    blocks = []
    for idx, (st, ed, text) in enumerate(entries, start=1):
        blocks.append(f"{idx}\n{_fmt_srt(st)} --> {_fmt_srt(ed)}\n{text}\n")
    path.write_text("\n".join(blocks), encoding="utf-8")


def _write_ass(
    path: Path,
    header: str,
    dialogues: list[tuple[float, float, str, str]],
) -> None:
    lines = [header.rstrip()]
    for st, ed, style, text in dialogues:
        lines.append(f"Dialogue: 0,{_fmt_ass(st)},{_fmt_ass(ed)},{style},,0,0,0,,{_ass_escape(text)}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    project_dir = Path(args.project_dir).resolve()

    cfg = load_json(project_dir / "project.json")
    sb_doc = load_json(project_dir / "storyboard.json")
    sub_cfg = cfg.get("subtitles", {})

    font_info = detect_fonts()
    cfg_zh = sub_cfg.get("font_zh")
    cfg_en = sub_cfg.get("font_en")
    font_zh = args.font_zh or (cfg_zh if cfg_zh and cfg_zh != "auto" else font_info["font_zh"])
    font_en = args.font_en or (cfg_en if cfg_en and cfg_en != "auto" else font_info["font_en"])
    preset_name = args.style_preset or str(sub_cfg.get("style_preset") or "cinema")
    preset = STYLE_PRESETS.get(preset_name, STYLE_PRESETS["cinema"])
    scale = float(preset["scale"])
    zh_size = args.zh_size or max(28, int(round(int(sub_cfg.get("zh_size", 54)) * scale)))
    en_size = args.en_size or max(20, int(round(int(sub_cfg.get("en_size", 36)) * scale)))
    margin_v_en = args.margin_v or int(sub_cfg.get("margin_v", 260))
    margin_v_zh = margin_v_en + en_size + 24

    # Prefer realized output/timeline.json from compose_video.py for exact sync
    timeline_path = project_dir / "output" / "timeline.json"
    timeline_map: dict[str, dict] = {}
    timeline_source = "storyboard_estimated"
    if timeline_path.exists():
        tl = load_json(timeline_path)
        for item in tl.get("shots", []):
            timeline_map[item["shot_id"]] = item
        timeline_source = "output/timeline.json"

    zh_entries: list[tuple[float, float, str]] = []
    en_entries: list[tuple[float, float, str]] = []
    bi_srt_entries: list[tuple[float, float, str]] = []
    bi_ass_entries: list[tuple[float, float, str, str]] = []
    zh_ass_entries: list[tuple[float, float, str, str]] = []
    en_ass_entries: list[tuple[float, float, str, str]] = []

    cursor = 0.0
    for sh in sb_doc.get("shots", []):
        sid = sh["shot_id"]
        if sid in timeline_map:
            shot_start = float(timeline_map[sid]["start_sec"])
            shot_end = float(timeline_map[sid]["end_sec"])
            shot_dur = max(0.1, shot_end - shot_start)
        else:
            shot_dur = max(0.1, float(sh.get("estimated_duration_sec", 5.0)))
            shot_start = cursor
            shot_end = cursor + shot_dur
        cursor = shot_end

        text_zh = (sh.get("subtitle_zh") or "").strip()
        text_en = (sh.get("subtitle_en") or "").strip()
        if not text_zh and not text_en:
            continue

        off_st = float(sh.get("subtitle_start_offset_sec") if sh.get("subtitle_start_offset_sec") is not None else 0.35)
        off_ed = float(
            sh.get("subtitle_end_offset_sec")
            if sh.get("subtitle_end_offset_sec") is not None
            else max(off_st + 1.0, shot_dur - 0.3)
        )
        st = min(shot_end - 0.15, shot_start + max(0.0, off_st))
        ed = min(shot_end - 0.05, shot_start + max(off_st + 0.4, off_ed))
        if ed <= st:
            st = shot_start
            ed = max(shot_start + 0.5, shot_end)

        if text_zh:
            zh_entries.append((st, ed, text_zh))
            bi_ass_entries.append((st, ed, "ZhLine", text_zh))
            zh_ass_entries.append((st, ed, "ZhLine", text_zh))
        if text_en:
            en_entries.append((st, ed, text_en))
            bi_ass_entries.append((st, ed, "EnLine", text_en))
            en_ass_entries.append((st, ed, "EnLine", text_en))
        if text_zh and text_en:
            bi_srt_entries.append((st, ed, f"{text_zh}\n{text_en}"))
        elif text_zh or text_en:
            bi_srt_entries.append((st, ed, text_zh or text_en))

    sub_dir = project_dir / "subtitles"
    sub_dir.mkdir(parents=True, exist_ok=True)

    zh_srt = sub_dir / "subtitles_zh.srt"
    en_srt = sub_dir / "subtitles_en.srt"
    bi_srt = sub_dir / "subtitles_bilingual.srt"
    bi_ass = sub_dir / "subtitles_bilingual.ass"
    zh_ass = sub_dir / "subtitles_zh.ass"
    en_ass = sub_dir / "subtitles_en.ass"

    _write_srt(zh_srt, zh_entries)
    _write_srt(en_srt, en_entries)
    _write_srt(bi_srt, bi_srt_entries)

    vid_cfg = cfg.get("video", {})
    play_res_x = int(vid_cfg.get("width", 1080))
    play_res_y = int(vid_cfg.get("height", 1920))

    ass_tpl = (SKILL_ROOT / "templates" / "subtitle-style.ass").read_text(encoding="utf-8-sig")
    header = ass_tpl.format(
        title=sb_doc.get("title_en") or cfg.get("project_name", "Cat Story"),
        play_res_x=play_res_x,
        play_res_y=play_res_y,
        font_zh=font_zh,
        font_en=font_en,
        zh_size=zh_size,
        en_size=en_size,
        zh_primary_colour=preset["zh_primary_colour"],
        en_primary_colour=preset["en_primary_colour"],
        margin_v_zh=margin_v_zh,
        margin_v_en=margin_v_en,
    )
    _write_ass(bi_ass, header, bi_ass_entries)
    _write_ass(zh_ass, header, zh_ass_entries)
    _write_ass(en_ass, header, en_ass_entries)

    warnings = []
    if not font_info["zh_verified"] and args.font_zh is None:
        warnings.append(f"Could not verify system CJK font '{font_zh}'; check rendered frame for missing glyphs.")

    print(
        json.dumps(
            {
                "status": "ok",
                "timeline_source": timeline_source,
                "fonts": {"zh": font_zh, "en": font_en, "platform": font_info["platform"]},
                "entry_counts": {"zh": len(zh_entries), "en": len(en_entries), "bilingual": len(bi_srt_entries)},
                "files": {
                    "subtitles_zh_srt": to_posix(zh_srt),
                    "subtitles_en_srt": to_posix(en_srt),
                    "subtitles_bilingual_srt": to_posix(bi_srt),
                    "subtitles_bilingual_ass": to_posix(bi_ass),
                    "subtitles_zh_ass": to_posix(zh_ass),
                    "subtitles_en_ass": to_posix(en_ass),
                },
                "warnings": warnings,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
