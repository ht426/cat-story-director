#!/usr/bin/env python3
"""Initialize a new Cat Story Director project directory and validated config."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from _common import (
    REPO_ROOT,
    SKILL_ROOT,
    configure_stdio,
    load_json,
    resolve_modules,
    save_json,
    to_posix,
)

SUBDIRS = ("characters", "frames", "clips", "prompts", "audio", "subtitles", "output")


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Initialize a Cat Story Director project workspace.")
    p.add_argument("project_name", help="Project slug (e.g., he-left-his-family)")
    p.add_argument("--projects-root", default=str(REPO_ROOT / "projects"), help="Parent directory for projects")
    p.add_argument("--style", default="A1", help="Visual Style ID (default: A1)")
    p.add_argument("--story", default="S1", help="Story Type ID (default: S1)")
    p.add_argument("--narrative", default="N1", help="Narrative Mode ID (default: N1)")
    p.add_argument("--duration", type=int, default=55, help="Target duration in seconds (default: 55)")
    p.add_argument("--aspect-ratio", choices=("9:16", "16:9"), default="9:16", help="Video aspect ratio: 9:16 (vertical) or 16:9 (horizontal)")
    p.add_argument("--fps", type=int, choices=(24, 30), default=30, help="Target frame rate: 30 (default) or 24 (cinema look)")
    p.add_argument("--dialogue-mode", choices=("sparse", "silent"), default="sparse", help="Dialogue strategy: sparse (1-2 key lines) or silent (visual-only)")
    p.add_argument("--dialogue-lang", choices=("zh-CN", "en"), default="zh-CN", help="Spoken dialogue language when dialogue-mode=sparse")
    p.add_argument("--subtitle-mode", choices=("bilingual", "zh", "en", "none"), default="bilingual", help="Subtitle output mode")
    p.add_argument("--subtitle-style", choices=("cinema", "warm_gold", "compact"), default="cinema", help="Subtitle visual preset")
    p.add_argument("--cut-style", choices=("hard_cut", "soft_dip"), default="hard_cut", help="Scene cut style: hard_cut (default) or soft_dip")
    p.add_argument("--cover-mode", choices=("extract_frame", "ai_poster"), default="extract_frame", help="Cover strategy: extract_frame (default) or ai_poster")
    p.add_argument("--flow-mode", choices=("manual", "browser"), default="manual", help="Google Flow mode")
    p.add_argument("--force", action="store_true", help="Overwrite existing project config files")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])

    resolved = resolve_modules(args.style, args.story, args.narrative)
    if not resolved["valid"]:
        print(json.dumps({"status": "error", "errors": resolved["errors"]}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 2

    project_dir = Path(args.projects_root).resolve() / args.project_name
    project_json_path = project_dir / "project.json"
    if project_json_path.exists() and not args.force:
        print(
            json.dumps(
                {
                    "status": "exists",
                    "project_dir": to_posix(project_dir),
                    "message": "Project already exists. Resume it or pass --force to reinitialize.",
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    project_dir.mkdir(parents=True, exist_ok=True)
    for sub in SUBDIRS:
        (project_dir / sub).mkdir(parents=True, exist_ok=True)

    tpl_dir = SKILL_ROOT / "templates"
    project_cfg = load_json(tpl_dir / "project.json")
    project_cfg["project_name"] = args.project_name
    project_cfg["style_id"] = args.style
    project_cfg["story_type_id"] = args.story
    project_cfg["narrative_mode_id"] = args.narrative
    project_cfg["video"]["aspect_ratio"] = args.aspect_ratio
    if args.aspect_ratio == "16:9":
        project_cfg["video"]["width"] = 1920
        project_cfg["video"]["height"] = 1080
        project_cfg["subtitles"]["zh_size"] = 58
        project_cfg["subtitles"]["en_size"] = 36
        project_cfg["subtitles"]["margin_v"] = 64
    else:
        project_cfg["video"]["width"] = 1080
        project_cfg["video"]["height"] = 1920
        project_cfg["subtitles"]["zh_size"] = 54
        project_cfg["subtitles"]["en_size"] = 36
        project_cfg["subtitles"]["margin_v"] = 260
    project_cfg["video"]["fps"] = args.fps
    project_cfg["video"]["target_duration_seconds"] = args.duration
    project_cfg["audio"]["dialogue_mode"] = args.dialogue_mode
    project_cfg["audio"]["dialogue_lang"] = args.dialogue_lang
    project_cfg["subtitles"]["enabled"] = args.subtitle_mode != "none"
    project_cfg["subtitles"]["mode"] = args.subtitle_mode
    project_cfg["subtitles"]["style_preset"] = args.subtitle_style
    lang_map = {"bilingual": ["zh-CN", "en"], "zh": ["zh-CN"], "en": ["en"], "none": []}
    project_cfg["subtitles"]["languages"] = lang_map[args.subtitle_mode]
    project_cfg.setdefault("editing", {})["cut_style"] = args.cut_style
    project_cfg["editing"]["cover_mode"] = args.cover_mode
    project_cfg["flow"]["mode"] = args.flow_mode
    project_cfg["state"]["module_versions"] = {
        "style": resolved["style"]["version"],
        "story_type": resolved["story"]["version"],
        "narrative_mode": resolved["narrative"]["version"],
    }
    save_json(project_json_path, project_cfg)

    story_path = project_dir / "story.md"
    if args.force or not story_path.exists():
        story_path.write_text(
            f"# {args.project_name}\n\n"
            f"- **Visual Style**: {args.style} ({resolved['style']['name']})\n"
            f"- **Story Type**: {args.story} ({resolved['story']['name']})\n"
            f"- **Narrative Mode**: {args.narrative} ({resolved['narrative']['name']})\n\n"
            "## Premise\n\nTODO: Write the original story synopsis and 5-beat arc (Hook -> Conflict -> Struggle -> Twist -> Payoff).\n",
            encoding="utf-8",
        )

    char_path = project_dir / "character_bible.json"
    if args.force or not char_path.exists():
        char_tpl = load_json(tpl_dir / "character.json")
        char_tpl["project_name"] = args.project_name
        char_tpl["style_id"] = args.style
        save_json(char_path, char_tpl)

    sb_path = project_dir / "storyboard.json"
    if args.force or not sb_path.exists():
        sb_tpl = load_json(tpl_dir / "storyboard.json")
        sb_tpl["project_name"] = args.project_name
        sb_tpl["style_id"] = args.style
        sb_tpl["story_type_id"] = args.story
        sb_tpl["narrative_mode_id"] = args.narrative
        save_json(sb_path, sb_tpl)

    qr_path = project_dir / "quality_report.json"
    if args.force or not qr_path.exists():
        save_json(
            qr_path,
            {
                "project_name": args.project_name,
                "gates": {
                    "script": {"status": "pending", "notes": []},
                    "images": {"status": "pending", "notes": []},
                    "videos": {"status": "pending", "notes": []},
                    "subtitles": {"status": "pending", "notes": []},
                    "final_cut": {"status": "pending", "notes": []},
                },
            },
        )

    print(
        json.dumps(
            {
                "status": "ok",
                "project_name": args.project_name,
                "project_dir": to_posix(project_dir),
                "modules": {
                    "style": resolved["style"]["id"],
                    "story_type": resolved["story"]["id"],
                    "narrative_mode": resolved["narrative"]["id"],
                },
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
