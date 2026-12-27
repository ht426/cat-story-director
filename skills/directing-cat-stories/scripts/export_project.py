#!/usr/bin/env python3
"""End-to-end post-production export orchestrator for Cat Story Director."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from _common import configure_stdio, load_json, resolve_modules, save_json, to_posix

SCRIPTS_DIR = Path(__file__).resolve().parent


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Compose clean master, generate/burn bilingual subtitles, validate, and export.")
    p.add_argument("project_dir", help="Path to the project directory")
    p.add_argument("--only-subtitles", action="store_true", help="Skip recomposing final_clean.mp4; re-render subtitles only")
    p.add_argument("--bgm", default=None, help="Optional full-length background music path")
    p.add_argument("--bgm-volume", type=float, default=None, help="BGM relative volume (default: 0.22)")
    p.add_argument("--narration", default=None, help="Optional full-length external narration audio path")
    p.add_argument("--mute-clip-audio", action="store_true", help="Mute original clip audio and use external narration/BGM stems only")
    p.add_argument("--allow-silent", action="store_true", help="Allow silent clips when composing")
    p.add_argument("--export-zh", action="store_true", help="Also export output/final_zh.mp4")
    p.add_argument("--export-en", action="store_true", help="Also export output/final_en.mp4")
    return p.parse_args(argv)


def _run_step(script_name: str, step_args: list[str]) -> subprocess.CompletedProcess:
    cmd = [sys.executable, str(SCRIPTS_DIR / script_name), *step_args]
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)


def _ensure_publishing_pack(project_dir: Path, cfg: dict, sb_doc: dict) -> Path:
    pub_path = project_dir / "output" / "publishing.md"
    if pub_path.exists() and pub_path.stat().st_size > 0:
        return pub_path
    title_zh = sb_doc.get("title_zh") or cfg.get("project_name")
    title_en = sb_doc.get("title_en") or cfg.get("project_name")
    shots = sb_doc.get("shots", [])
    style_id = str(cfg.get("style_id") or "A1")
    story_id = str(cfg.get("story_type_id") or "S1")
    narrative_id = str(cfg.get("narrative_mode_id") or "N1")
    mods = resolve_modules(style_id, story_id, narrative_id)
    style_zh = mods["style"]["name_zh"] if mods["style"] else style_id
    style_en = mods["style"]["name"] if mods["style"] else style_id
    story_zh = mods["story"]["name_zh"] if mods["story"] else story_id
    story_en = mods["story"]["name"] if mods["story"] else story_id
    narr_zh = mods["narrative"]["name_zh"] if mods["narrative"] else narrative_id
    narr_en = mods["narrative"]["name"] if mods["narrative"] else narrative_id
    orientation_zh = "横屏" if cfg.get("video", {}).get("aspect_ratio") == "16:9" else "竖屏"
    orientation_en = "Horizontal widescreen" if cfg.get("video", {}).get("aspect_ratio") == "16:9" else "Vertical"
    if story_id == "S6" or style_id == "A6":
        hashtags = "`#CatStory` `#ChineseInkWash` `#Shuimo` `#CatMystery` `#PlotTwist` `#中式水墨` `#国风猫咪短剧` `#悬疑反转`"
    elif story_id == "S5" or style_id == "A5":
        hashtags = "`#CatStory` `#PaperCutout` `#ShadowBox` `#SilentShort` `#UnderdogCat` `#立体剪纸灯箱` `#无声动画短片` `#穷猫逆袭`"
    elif story_id == "S4" or style_id == "A4":
        hashtags = "`#CatStory` `#PixelArt` `#ChristmasCat` `#16BitAnimation` `#HolidayShort` `#像素动画` `#圣诞猫咪短剧`"
    elif story_id == "S3" or style_id == "A3":
        hashtags = "`#CatStory` `#CozyIllustration` `#CatWorkplace` `#WatercolorAnimation` `#AICatShort` `#治愈系手绘` `#职场猫猫`"
    elif story_id == "S2" or style_id == "A2":
        hashtags = "`#CatStory` `#ClayAnimation` `#CatComedy` `#StopMotion` `#AICatShort` `#黏土动画` `#猫咪搞笑日常`"
    else:
        hashtags = "`#CatStory` `#AICatShort` `#CatDrama` `#ShortFilm` `#猫咪短剧` `#情感反转`"
    sub_cfg = cfg.get("subtitles", {})
    sub_mode = str(sub_cfg.get("mode") or "bilingual")
    sub_enabled = bool(sub_cfg.get("enabled", True))
    if not sub_enabled or sub_mode == "none":
        deliverables_block = (
            f"- Clean Silent Master MP4: `output/final_clean.mp4`\n"
            f"- Cover: `output/cover.png`\n"
            f"- Shot Count: {len(shots)}\n"
        )
    else:
        deliverables_block = (
            f"- Bilingual MP4: `output/final_bilingual.mp4`\n"
            f"- Clean MP4: `output/final_clean.mp4`\n"
            f"- Cover: `output/cover.png`\n"
            f"- Subtitles: `subtitles/subtitles_zh.srt`, `subtitles/subtitles_en.srt`, `subtitles/subtitles_bilingual.srt`, `subtitles/subtitles_bilingual.ass`\n"
            f"- Shot Count: {len(shots)}\n"
        )
    content = (
        f"# Publishing Pack — {title_zh} / {title_en}\n\n"
        f"## Suggested Titles\n"
        f"- **中文标题**：{title_zh}\n"
        f"- **English Title**: {title_en}\n\n"
        f"## Descriptions\n"
        f"- **中文简介**：用 Cat Story Director（`{style_id}` {style_zh} + `{story_id}` {story_zh} + `{narrative_id}` {narr_zh}）制作的{orientation_zh}猫咪短剧。\n"
        f"- **English Description**: {orientation_en} {style_en.lower()} cat short ({story_en}, {narr_en}) produced with Cat Story Director ({style_id} + {story_id} + {narrative_id}).\n\n"
        f"## Recommended Hashtags\n"
        f"{hashtags}\n\n"
        f"## Exported Deliverables\n"
        f"{deliverables_block}"
    )
    pub_path.parent.mkdir(parents=True, exist_ok=True)
    pub_path.write_text(content, encoding="utf-8")
    return pub_path


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    project_dir = Path(args.project_dir).resolve()

    cfg = load_json(project_dir / "project.json")
    sb_doc = load_json(project_dir / "storyboard.json")
    clean_mp4 = project_dir / "output" / "final_clean.mp4"

    # 1. Sync & verify assets
    r_val = _run_step("validate_assets.py", [str(project_dir), "--sync-state"])
    if r_val.returncode != 0:
        print(f"validate_assets failed:\n{r_val.stdout}\n{r_val.stderr}", file=sys.stderr)
        return 1

    # 2. Compose clean master (unless --only-subtitles with existing clean master)
    if not (args.only_subtitles and clean_mp4.exists()):
        comp_args = [str(project_dir), "--output", str(clean_mp4)]
        if args.bgm:
            comp_args.extend(["--bgm", args.bgm])
        if args.bgm_volume is not None:
            comp_args.extend(["--bgm-volume", str(args.bgm_volume)])
        if args.narration:
            comp_args.extend(["--narration", args.narration])
        if args.mute_clip_audio:
            comp_args.append("--mute-clip-audio")
        if args.allow_silent:
            comp_args.append("--allow-silent")
        r_comp = _run_step("compose_video.py", comp_args)
        if r_comp.returncode != 0:
            print(f"compose_video failed:\n{r_comp.stdout}\n{r_comp.stderr}", file=sys.stderr)
            return 1

    # 3 & 4. Generate SRT/ASS and burn primary subtitle version based on project.json subtitles.mode
    sub_cfg = cfg.get("subtitles", {})
    sub_enabled = bool(sub_cfg.get("enabled", True))
    sub_mode = str(sub_cfg.get("mode") or "bilingual")

    primary_sub_outputs: dict[str, str] = {}
    extra_exports: dict[str, str] = {}

    if sub_enabled and sub_mode != "none":
        r_sub = _run_step("generate_subtitles.py", [str(project_dir)])
        if r_sub.returncode != 0:
            print(f"generate_subtitles failed:\n{r_sub.stdout}\n{r_sub.stderr}", file=sys.stderr)
            return 1

        if sub_mode == "bilingual":
            bi_mp4 = project_dir / "output" / "final_bilingual.mp4"
            r_burn = _run_step(
                "burn_subtitles.py",
                [str(clean_mp4), str(project_dir / "subtitles" / "subtitles_bilingual.ass"), str(bi_mp4)],
            )
            if r_burn.returncode != 0:
                print(f"burn_subtitles (bilingual) failed:\n{r_burn.stdout}\n{r_burn.stderr}", file=sys.stderr)
                return 1
            primary_sub_outputs["final_bilingual"] = to_posix(bi_mp4)
        elif sub_mode == "zh":
            zh_mp4 = project_dir / "output" / "final_zh.mp4"
            r_zh = _run_step("burn_subtitles.py", [str(clean_mp4), str(project_dir / "subtitles" / "subtitles_zh.ass"), str(zh_mp4)])
            if r_zh.returncode != 0:
                print(f"burn_subtitles (zh) failed:\n{r_zh.stderr}", file=sys.stderr)
                return 1
            primary_sub_outputs["final_zh"] = to_posix(zh_mp4)
        elif sub_mode == "en":
            en_mp4 = project_dir / "output" / "final_en.mp4"
            r_en = _run_step("burn_subtitles.py", [str(clean_mp4), str(project_dir / "subtitles" / "subtitles_en.ass"), str(en_mp4)])
            if r_en.returncode != 0:
                print(f"burn_subtitles (en) failed:\n{r_en.stderr}", file=sys.stderr)
                return 1
            primary_sub_outputs["final_en"] = to_posix(en_mp4)

        if args.export_zh and "final_zh" not in primary_sub_outputs:
            zh_mp4 = project_dir / "output" / "final_zh.mp4"
            r_zh = _run_step("burn_subtitles.py", [str(clean_mp4), str(project_dir / "subtitles" / "subtitles_zh.ass"), str(zh_mp4)])
            if r_zh.returncode != 0:
                print(f"burn_subtitles (zh) failed:\n{r_zh.stderr}", file=sys.stderr)
                return 1
            extra_exports["final_zh"] = to_posix(zh_mp4)

        if args.export_en and "final_en" not in primary_sub_outputs:
            en_mp4 = project_dir / "output" / "final_en.mp4"
            r_en = _run_step("burn_subtitles.py", [str(clean_mp4), str(project_dir / "subtitles" / "subtitles_en.ass"), str(en_mp4)])
            if r_en.returncode != 0:
                print(f"burn_subtitles (en) failed:\n{r_en.stderr}", file=sys.stderr)
                return 1
            extra_exports["final_en"] = to_posix(en_mp4)

    # 5. Ensure cover image (extract hook frame from clean master if not generated separately)
    cover_png = project_dir / "output" / "cover.png"
    cover_jpg = project_dir / "output" / "cover.jpg"
    if not cover_png.exists() and not cover_jpg.exists():
        r_cov = _run_step("extract_frame.py", [str(clean_mp4), str(cover_png), "--at", "1.5"])
        if r_cov.returncode != 0:
            print(f"cover extract_frame failed:\n{r_cov.stderr}", file=sys.stderr)
            return 1

    # 6. Ensure publishing.md exists
    pub_path = _ensure_publishing_pack(project_dir, cfg, sb_doc)

    # 7. Final validation
    r_vv = _run_step("validate_video.py", [str(project_dir)])
    if r_vv.returncode != 0:
        print(f"validate_video failed:\n{r_vv.stdout}\n{r_vv.stderr}", file=sys.stderr)
        return 1

    # 8. Mark state exported & refresh HTML workbench
    cfg = load_json(project_dir / "project.json")
    cfg.setdefault("state", {})["stage"] = "exported"
    save_json(project_dir / "project.json", cfg)
    _run_step("render_storyboard.py", [str(project_dir)])

    print(
        json.dumps(
            {
                "status": "ok",
                "project_dir": to_posix(project_dir),
                "subtitle_mode": sub_mode if sub_enabled else "none",
                "outputs": {
                    "final_clean": to_posix(clean_mp4),
                    **primary_sub_outputs,
                    "cover": to_posix(cover_png if cover_png.exists() else cover_jpg),
                    "publishing": to_posix(pub_path),
                    **extra_exports,
                },
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
