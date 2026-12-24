---
name: directing-cat-stories
description: >-
  Direct and produce complete vertical AI cat short dramas (story, Character Bible,
  9:16 storyboard, built-in Nano Banana character/shot images, HTML Flow workbench,
  Google Flow native audio-video clips, bilingual Chinese-English subtitles, FFmpeg
  editing, cover, and publishing pack). Use when the user asks to create a cat short
  drama, resume an existing cat story project, regenerate a single shot, revise
  dialogue or bilingual subtitles, or validate and assemble final MP4 exports.
---

# Cat Story Director (`directing-cat-stories`)

**One Idea. One Skill. A Complete Cat Story.**

Produce end-to-end 9:16 vertical AI cat short dramas for TikTok, YouTube Shorts, and Instagram Reels using Google Antigravity's built-in image generator, Google Flow native audio-video generation, zero-dependency Python 3.10+ scripts, and FFmpeg.

## Default V0.1 Configuration

Unless the user explicitly requests overrides, apply these defaults automatically without unnecessary back-and-forth:

- **Visual Style**: `A1` — Cinematic Photorealistic Cats ([styles/registry.json](./styles/registry.json))
- **Story Type**: `S1` — Family Drama & Emotional Twist ([stories/registry.json](./stories/registry.json))
- **Narrative Mode**: `N1` — Visual-First Storytelling ([narratives/registry.json](./narratives/registry.json))
- **Video Format**: `9:16`, `1080x1920`, `30 FPS`, `45–60 seconds`, `6–10 shots`
- **Audio**: Google Flow native audio (`flow_native`, no mandatory third-party TTS/SFX/BGM APIs); optional single full-length instrumental BGM (`audio/bgm.mp3`) mixed cleanly with fade-in/out & dialogue ducking
- **Subtitles**: Bilingual Simplified Chinese (top) + English (bottom), exporting both `final_bilingual.mp4` and `final_clean.mp4`
- **Flow Mode**: `manual` default (powered by local `storyboard.html` workbench); `browser` is optional/experimental and falls back to `manual`

> When only one module combination (`A1 + S1 + N1`) is registered as `"implemented"`, load it directly without making the user pick from unavailable options.
> On Windows, if bare `python` hits the Windows Store shim (`Access is denied`), invoke the installed Python 3.10+ interpreter explicitly.

## Skill Directory & File Map

See [docs/file-guide.md](../../docs/file-guide.md) for the complete file-by-file responsibility guide. Inside `skills/directing-cat-stories/`:
- `SKILL.md` — Core orchestration entry point (this file)
- `references/` — 10 on-demand stage runbooks loaded only when entering that stage
- `styles/`, `stories/`, `narratives/` — Three independent extensible creative libraries resolved via `registry.json`
- `scripts/` — 12 zero-dependency Python 3.10+ & FFmpeg automation scripts
- `templates/` — Starter JSON/ASS/prompt schemas copied by `init_project.py` and `generate_subtitles.py`
- `assets/` — Optional shared open-licensed assets only (no copyrighted fonts/audio)

## Modular Loading Protocol

Before authoring creative files, read the active module files resolved via:
- Visual Style: [styles/registry.json](./styles/registry.json) -> `styles/A1-photorealistic/`
- Story Type: [stories/registry.json](./stories/registry.json) -> `stories/S1-family-drama/`
- Narrative Mode: [narratives/registry.json](./narratives/registry.json) -> `narratives/N1-visual-first/`

Read reference guides **on demand** as you enter each stage:
- [Workflow & State Machine](./references/workflow.md)
- [Character Design & Consistency](./references/character-design.md)
- [Storyboard & HTML Workbench](./references/storyboard.md)
- [Built-in Image Generation](./references/image-generation.md)
- [Google Flow Manual & Browser Workflow](./references/flow-workflow.md)
- [Native Audio Handling](./references/native-audio.md)
- [Bilingual Subtitles](./references/subtitles.md)
- [Continuity Management](./references/continuity.md)
- [FFmpeg Editing Engine](./references/editing.md)
- [5-Gate Quality Control](./references/quality-control.md)

## End-to-End Production Workflow

All stages support independent execution, breakpoint resumption, and single-shot regeneration. **Never** regenerate shots already marked `image_approved` or `video_approved` unless explicitly requested by the user.

### Stage 1 — Brief Confirmation (Director Gate 1) & Project Initialization
- **New project — Director Gate 1 (Brief & Dynamic Format Choices)**: Before writing the script, present a compact choice check (always marking recommended defaults first so users can accept in one reply or override anything):
  1. **Aspect ratio & FPS**: `9:16` vertical (`1080×1920`, recommended for TikTok / Shorts / Reels) vs `16:9` horizontal widescreen (`1920×1080`); frame rate `30 FPS` (recommended smooth social) vs `24 FPS` (cinema film look),
  2. **Target duration & pacing**: `55–60s` (`8–10` shots, recommended full emotional arc) / `45s` (`6–7` shots) / `30s` (`4–5` tight shots) / custom seconds,
  3. **Dialogue & voice strategy**: `sparse` (`1–2` high-impact spoken lines in `zh-CN` or `en`, recommended) vs `silent` (zero spoken lines—pure visual + foley + subtitles, zero lip-sync risk for global Shorts),
  4. **Subtitle mode & style preset**: `bilingual` (default `zh+en`) / `zh` (Chinese only) / `en` (English only) / `none` (clean subtitle-free); style preset `cinema` (classic white + dark outline, default) / `warm_gold` (warm champagne gold for night dramas) / `compact` (smaller clean type),
  5. **Optional BGM preference**: `pure Flow native audio` (default, ideal for adding trending platform music) vs `full-length instrumental BGM` (Lyria / local MP3 mixed with fade-in/out & dialogue ducking).
  Once confirmed, run [init_project.py](./scripts/init_project.py) with the chosen flags (`--aspect-ratio`, `--fps`, `--duration`, `--dialogue-mode`, `--dialogue-lang`, `--subtitle-mode`, `--subtitle-style`, `--cut-style`, `--cover-mode`) and record `state.user_confirmed_brief = true`.
- **Existing project**: Inspect `projects/<project_name>/project.json` and run [validate_assets.py](./scripts/validate_assets.py) with `--sync-state` to resume from the exact next unfinished stage.

### Stage 2 — Story, Script, Character Bible & Director Gate 2
1. Read `stories/S1-family-drama/STORY.md`, `narratives/N1-visual-first/NARRATIVE.md`, and `styles/A1-photorealistic/STYLE.md`.
2. **Offer 2–3 distinct story / twist directions** (e.g., restrained bittersweet hope vs tear-jerking emotional peak vs satisfying turnaround) when the user starts from a broad theme, or refine their specific premise directly.
3. Write the approved original script to `projects/<name>/story.md` (`Hook -> Conflict -> Struggle -> Twist -> Payoff`) and populate `projects/<name>/character_bible.json` with unique Character IDs (`CHAR_*`) and immutable visual traits.
4. **Director Gate 2 — Story, Twist & Character Confirmation**: Present the 5-beat story, key dialogue (or silent beats), symbolic prop, pacing, and Character Bible lineup, and explicitly confirm before drafting the shot-by-shot storyboard. Record `state.user_confirmed_story = true` upon approval.

### Stage 3 — Storyboard Planning & Director Gate 3
1. Author `projects/<name>/storyboard.json` (purposeful shots with continuity fields, per-shot durations matching the approved target seconds, dynamically tailored image and Flow video prompts generated from the active style/narrative guides and `project.json` aspect ratio `9:16` or `16:9` using the 8 video dimensions as an adaptive checklist rather than a fixed fill-in-the-blank template, and draft subtitles matching `subtitles.mode`).
2. Validate config & module compatibility:
   ```bash
   python skills/directing-cat-stories/scripts/validate_config.py projects/<name>
   ```
3. Render `storyboard.md`, `storyboard.html`, and `prompts/*.txt`:
   ```bash
   python skills/directing-cat-stories/scripts/render_storyboard.py projects/<name>
   ```
4. **Director Gate 3 — Storyboard, Production Mode, Cut Style & Cover Confirmation**: Present the per-shot duration table and clickable `storyboard.html`, and confirm remaining production choices before spending bulk image or Flow credits:
   - **Flow workflow**: `manual` (recommended, 100% reliable via `storyboard.html`) vs `browser` (hybrid bulk-upload assisted),
   - **Cut / transition style**: `hard_cut` (natural cinema cuts, recommended) vs `soft_dip` (`0.35s` gentle fade-to-black dip across scene/time-skip boundaries),
   - **Cover strategy**: `extract_frame` (free auto-extracted frame from final cut, recommended) vs `ai_poster` (dedicated built-in Nano Banana high-impact poster).
   Update `project.json` (`flow.mode`, `editing.cut_style`, `editing.cover_mode`) and record `state.user_confirmed_plan = true` upon approval.

### Stage 4 — Character References & Storyboard Images (Built-in Image Generator)
Read [Built-in Image Generation](./references/image-generation.md).
1. Generate primary and key supporting character references via Antigravity's built-in `image-generator` subagent (Nano Banana), save to `projects/<name>/characters/<CHAR_ID>_ref.<ext>`, and visually inspect via `read_file`.
2. Generate each 9:16 storyboard frame by explicitly passing the confirmed character reference image path(s) to `image-generator`, saving to `projects/<name>/frames/<shot_id>.<ext>`.
3. Visually inspect every frame against `styles/A1-photorealistic/quality-rules.md`; mark approved shots `image_approved` or regenerate failed shots individually.
4. Refresh the HTML workbench via [render_storyboard.py](./scripts/render_storyboard.py).

### Stage 5 — Google Flow Native Audio-Video Clips
Read [Google Flow Workflow](./references/flow-workflow.md) and [Native Audio](./references/native-audio.md).
- **Manual Mode (Default & Primary)**: Refresh `storyboard.html`, give the user clear per-shot upload/prompt instructions and exact target save paths (`projects/<name>/clips/<shot_id>.mp4`), and pause until the user confirms clips are saved.
- **Browser Mode (Optional/Experimental — Hybrid Bulk-Upload Pattern)**: Because automated local file uploads (`setInputFiles`) are blocked on `flow.google.com`, if the user asks for browser-assisted generation, have them bulk-upload all `frames/shot_XX.jpg` once into Flow's asset library (`资源列表`), then run gentle sequential batches (`<= 2` shots per batch, `Veo 3.1 - Lite`, `720p`, `x1`, Start frame only). **Never** click Generate/Retry twice on an error or bypass sign-in/CAPTCHA/anti-bot gates—fall back to Manual Mode immediately if blocked.
- Once clips are in place, run [validate_assets.py](./scripts/validate_assets.py) (`--sync-state`) and [inspect_audio.py](./scripts/inspect_audio.py). Optionally chain exact tail frames with [extract_frame.py](./scripts/extract_frame.py).

### Stage 6 — Optional Full-Length BGM, Bilingual Subtitles & FFmpeg Export
Read [Bilingual Subtitles](./references/subtitles.md) and [Editing Engine](./references/editing.md).
1. **Verify timing & dialogue**: Check actual Flow clip lengths (e.g., `6.0s` / `8.0s`) and keep every shot's `subtitle_end_offset_sec` at least `0.4s` before the cut boundary; verify spoken dialogue against actual clip audio before locking final subtitles.
2. **Optional Full-Length BGM (3-Tier Zero-Friction Flow)**:
   - *Tier 1 (Default)*: Skip BGM and preserve pure Flow native audio (ideal for adding trending platform music on TikTok/Douyin/Shorts).
   - *Tier 2 (Zero-API-Key Web)*: Use the **Optional BGM card** in `storyboard.html` (or `prompts/bgm_score.txt`) to copy the story-tailored 60s pure instrumental prompt into Gemini (`制作音乐` -> `纯音乐`) / Flow Music / Suno. **Important**: Never loop browser-agent download clicks on `gemini.google.com` music outputs (ephemeral in-memory `blob:` links expire during per-download permission pauses); ask the user to click Download once manually and save to `projects/<name>/audio/bgm.mp3` (or read it from their Downloads folder once saved).
   - *Tier 3 (Optional CLI)*: If the user already configured `GEMINI_API_KEY` and `gemini-api`, run `gemini-api music -m lyria-4 -f prompts/bgm_score.txt --out projects/<name>/audio/bgm.mp3`.
3. Run [export_project.py](./scripts/export_project.py):
   ```bash
   python skills/directing-cat-stories/scripts/export_project.py projects/<name>
   ```
   This composes `output/final_clean.mp4` + exact `output/timeline.json` (automatically mixing `audio.bgm_file` with fade-in/out & dialogue ducking when `background_music: true` or `--bgm <file>` is passed), generates `subtitles_zh.srt`, `subtitles_en.srt`, `subtitles_bilingual.srt`, `subtitles_bilingual.ass`, burns `output/final_bilingual.mp4`, ensures `output/cover.png` & `output/publishing.md`, validates outputs via [validate_video.py](./scripts/validate_video.py), and updates `storyboard.html`.
   - Use `--only-subtitles` to re-render subtitles without recomposing clips.
   - Pass `--export-zh` / `--export-en` for single-language exports, or `--bgm <file> --bgm-volume 0.22` for a full-length background track.

### Stage 7 — Final QC & Publishing Pack
Read [Quality Control](./references/quality-control.md).
1. Visually inspect extracted frames from `output/final_bilingual.mp4` and `output/cover.png` (generate a dedicated high-impact cover via `image-generator` if desired).
2. Finalize bilingual titles, descriptions, hashtags, and production report in `output/publishing.md`. Never auto-publish to social platforms.

## Non-Negotiable Integrity Rules
- Never use SVG, Canvas, or Python drawing to fake AI character or storyboard images.
- Never fabricate native audio or mark missing/failed assets as completed.
- Never require extra API keys or rely on unofficial Flow APIs, third-party TTS, or third-party music/SFX APIs.
- Always update `project.json`, `storyboard.json`, and `quality_report.json` based on real verified files on disk.
