# Changelog

All notable changes to **Cat Story Director** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and Semantic Versioning.

## [0.1.0] - 2026-12-23

### Implemented
- **Core Antigravity Skill** (`skills/directing-cat-stories/SKILL.md`) registered via `.agents/skills.json` for automatic workspace discovery.
- **Three Independent Modular Libraries** backed by `registry.json` loaders:
  - Visual Style `A1` (`A1-photorealistic`): Cinematic Photorealistic Cats specification, image/video prompt templates, and quality rules.
  - Story Type `S1` (`S1-family-drama`): Family Drama & Emotional Twist (`Hook -> Conflict -> Struggle -> Twist -> Payoff`) guide, templates, examples, and quality rules.
  - Narrative Mode `N1` (`N1-visual-first`): Visual-First Storytelling rules for sparse high-impact dialogue, native audio, bilingual subtitles, and pacing.
- **Reference Runbooks** (`references/`): workflow, character design, storyboard, built-in image generation, Google Flow manual/browser workflow, native audio, bilingual subtitles, continuity, editing, and 5-gate quality control.
- **Zero-Dependency Python 3.10+ Automation Scripts** (`scripts/`):
  - `init_project.py`, `validate_config.py`, `render_storyboard.py` (Markdown + standalone local HTML Storyboard Workbench + per-shot prompt files), `validate_assets.py`, `extract_frame.py`, `inspect_audio.py`, `generate_subtitles.py` (SRT + styled dual-line ASS), `compose_video.py` (9:16 1080x1920 30fps smart crop + native audio loudness normalization + optional BGM), `burn_subtitles.py`, `validate_video.py`, and `export_project.py`.
- **Automated Verification Suite** (`tests/test_pipeline.py`) covering registry loading, config validation, HTML workbench generation, FFmpeg assembly, bilingual ASS subtitle burning, silent-clip protection, and full project export.
- **Cinema-Grade Optional BGM Mixer & HTML Workbench BGM Card**:
  - Upgraded `compose_video.py` with EBU R128 loudness leveling on BGM, smooth `1.2s` fade-in and `2.5s` fade-out, automatic `0.55×` ducking during shots with spoken `dialogue`, non-halving `amix=normalize=0` + `alimiter`, and fixed relative `project.json` `audio.bgm_file` path resolution.
  - Upgraded `render_storyboard.py` with an Optional BGM Workbench Card (`prompts/bgm_score.txt`, inline `<audio>` preview, one-click `Copy BGM Prompt`, and 3-tier BGM guide).
- **Canonical File Responsibility Guide (`docs/file-guide.md`)**: Documented every repository file, reference manual, script, template, and generated `projects/<name>/` artifact; synced into `README.md`, `README_CN.md`, `docs/architecture.md`, and `SKILL.md`.
- **Premiere Demo Verified End-to-End** (`examples/he-left-his-family/`): *He Left His Family. Years Later, He Came Back.* (`A1 + S1 + N1`) — completed full real production pipeline from 4 Nano Banana character refs and 8 vertical storyboard frames to 8 Google Flow (`Veo 3.1 - Lite`) native-audio clips (40 Flow credits total), optional Google Lyria 60s instrumental BGM mix, and verified `50.2s` `1080×1920 @ 30fps` `final_bilingual.mp4` + `final_clean.mp4` + `SRT`/`ASS` + `cover.png` + `publishing.md`.
- **Interactive Director Confirmation Gates & Dual Aspect Ratio Support**: Added 3 explicit pre-generation confirmation gates (Brief/Aspect Ratio/Duration, Story/Characters, Storyboard/Timing) plus `9:16` vertical and `16:9` horizontal support in `init_project.py`, `generate_subtitles.py`, and `render_storyboard.py`.

### Experimental / Known Boundaries
- **Google Flow Browser Mode**: Documented with real-world platform boundaries (automated local file uploads on `flow.google.com` are restricted by browser security and repeated automated clicks may trigger anti-bot checks). **Manual Mode + HTML Storyboard Workbench** is the default, fully supported V0.1 workflow.
- **Built-in Image Generation (`image-generator`)**: Verified for A1 photorealistic character generation; transient server capacity responses (HTTP 503) are handled cleanly via resumable per-shot retry state.
