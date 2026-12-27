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

## Available Modules & Default Configuration (V0.6)

Three orthogonal creative libraries are resolved dynamically from `registry.json` and can be freely cross-combined (`6 × 6 × 5 = 180` combinations):

- **Visual Styles** ([styles/registry.json](./styles/registry.json)):
  - `A1` — Cinematic Photorealistic Cats (`电影级超写实拟人猫咪`, default)
  - `A2` — Clay Animation (`手工定格黏土动画`, stop-motion plasticine & miniature dioramas)
  - `A3` — Cozy Illustration (`治愈系手绘绘本`, warm watercolor & gouache hand-painted storybook animation)
  - `A4` — Pixel Art (`复古 16-bit 像素动画`, crisp SNES/indie 16-bit pixel diorama cinema)
  - `A5` — Paper Cutout (`立体剪纸灯箱动画`, multi-layered backlit colored cardstock shadow-box dioramas)
  - `A6` — Chinese Ink Wash (`中式水墨国风`, traditional Song/Shanghai Animation Studio xieyi sumi ink wash & mineral pigment cinema on raw xuan rice paper)
- **Story Types** ([stories/registry.json](./stories/registry.json)):
  - `S1` — Family Drama & Emotional Twist (`家庭情感与反转`, default)
  - `S2` — Comedy & Daily Antics (`搞笑日常`, high-contrast visual gags & punchlines)
  - `S3` — Workplace Story (`职场故事`, relatable office dignity, hustle-culture tension & satisfying reversals)
  - `S4` — Holiday Special (`节日限定故事`, heartwarming seasonal/holiday twists & cozy homecoming arcs)
  - `S5` — Underdog Story (`穷猫逆袭`, humble craft vs elite dismissal, turning scraps into breathtaking triumph)
  - `S6` — Mystery & Plot Twist (`悬疑反转`, fair-play Shot-1 visual clue, red herring misdirection & rewatchable twist reversal)
- **Narrative Modes** ([narratives/registry.json](./narratives/registry.json)):
  - `N1` — Visual-First Storytelling (`弱对白视觉叙事`, default)
  - `N2` — Narrated Storytelling (`旁白解说叙事`, continuous off-screen narrator via `flow_native` or 3-stem `voiceover_track`)
  - `N3` — Dialogue Story (`角色对白叙事`, multi-character shot-reverse-shot English dialogue with per-character voice profiles + BYO multi-voice `prompts/dialogue_manifest.json`)
  - `N4` — Hybrid Story (`混合叙事`, off-screen English narrator framing + character spoken English dialogue climax, 1 voice role per shot + BYO multi-role `prompts/hybrid_voice_manifest.json`)
  - `N5` — Silent Visual Story (`纯无对白视觉叙事`, zero spoken words, zero narration, zero lip-sync risk, pure pantomime + tactile ASMR Foley `prompts/foley_cuesheet.txt` + sweeping full-dynamics instrumental score; auto-defaults to `subtitle_mode = "none"` pure global silent master)
- **Video Format**: `9:16`, `1080x1920`, `30 FPS`, `35–60 seconds`, `6–10 shots` (also supports `16:9` widescreen `1920x1080` and `24 FPS`)
- **Audio**: Google Flow native audio (`flow_native`, no mandatory third-party TTS/SFX/BGM APIs); `N2` additionally supports optional external narrator voiceover (`audio/narration.*` or per-shot `audio/vo_shot_XX.*`) mixed with attenuated foley; optional single full-length instrumental BGM (`audio/bgm.mp3`) mixed cleanly with fade-in/out & voice ducking
- **Subtitles**: Bilingual Simplified Chinese (top) + English (bottom), exporting both `final_bilingual.mp4` and `final_clean.mp4`
- **Flow Mode**: `manual` default (powered by local `storyboard.html` workbench); `browser` is optional/experimental and falls back to `manual`

> Now that multiple implemented modules exist, present the active Style / Story / Narrative options concisely during Director Gate 1 unless the user already specified them.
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

Before authoring creative files, resolve the active module folder paths dynamically via `registry.json`:
- Visual Style: [styles/registry.json](./styles/registry.json) -> `styles/<active_style_path>/` (`A1-photorealistic`, `A2-clay-animation`, `A3-cozy-illustration`, `A4-pixel-art`, `A5-paper-cutout`, or `A6-chinese-ink-wash`)
- Story Type: [stories/registry.json](./stories/registry.json) -> `stories/<active_story_path>/` (`S1-family-drama`, `S2-comedy-daily`, `S3-workplace-story`, `S4-holiday-special`, `S5-underdog-story`, or `S6-mystery-twist`)
- Narrative Mode: [narratives/registry.json](./narratives/registry.json) -> `narratives/<active_narrative_path>/` (`N1-visual-first`, `N2-narrated-story`, `N3-dialogue-story`, `N4-hybrid-story`, or `N5-silent-visual`)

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
- **New project — Director Gate 1 (Brief, Module Selection & Dynamic Format Choices)**: Before writing the script, present a compact choice check (always marking recommended defaults first so users can accept in one reply or override anything):
  1. **Creative modules (if not already stated)**: Visual Style (`A1` Photorealistic, `A2` Clay Animation, `A3` Cozy Illustration, `A4` Pixel Art, `A5` Paper Cutout, or `A6` Chinese Ink Wash), Story Type (`S1` Family Drama, `S2` Comedy & Daily Antics, `S3` Workplace Story, `S4` Holiday Special, `S5` Underdog Story, or `S6` Mystery & Plot Twist), Narrative Mode (`N1` Visual-First, `N2` Narrated Storytelling, `N3` Dialogue Story, `N4` Hybrid Story, or `N5` Silent Visual Story),
  2. **Aspect ratio & FPS**: `9:16` vertical (`1080×1920`, recommended for TikTok / Shorts / Reels) vs `16:9` horizontal widescreen (`1920×1080`); frame rate `30 FPS` (recommended smooth social) vs `24 FPS` (cinema film look),
  3. **Target duration & pacing**: `55–60s` (`8–10` shots, recommended for `S1` drama) / `42–50s` (`6–8` shots, recommended for `S2`–`S6`) / `30s` (`4–5` tight shots) / custom seconds,
  4. **Dialogue / narration strategy**: `N1` (`sparse`/`silent`); `N2` (English narrator + `prompts/narration_manifest.json`); `N3` (multi-character English dialogue + `prompts/dialogue_manifest.json`); `N4` (**Hybrid English narrator + character dialogue**, strictly 1 voice role per shot + BYO multi-role `prompts/hybrid_voice_manifest.json` + `--mute-clip-audio`); `N5` (**Pure Silent Visual**, zero spoken words, tactile ASMR Foley `prompts/foley_cuesheet.txt` + sweeping full-dynamics instrumental score + `subtitle_mode = "none"` default),
  5. **Subtitle mode & style preset**: `bilingual` (default `zh+en`) / `zh` (Chinese only) / `en` (English only) / `none` (clean subtitle-free); style preset `cinema` (classic white + dark outline, default) / `warm_gold` (warm champagne gold) / `compact` (smaller clean type),
  6. **Optional BGM preference**: `pure Flow native audio` (default, ideal for adding trending platform music) vs `full-length instrumental BGM` (Lyria / local MP3 mixed with fade-in/out & voice ducking).
  Once confirmed, run [init_project.py](./scripts/init_project.py) with the chosen flags (`--style`, `--story`, `--narrative`, `--aspect-ratio`, `--fps`, `--duration`, `--dialogue-mode`, `--dialogue-lang`, `--narration-source`, `--subtitle-mode`, `--subtitle-style`, `--cut-style`, `--cover-mode`) and record `state.user_confirmed_brief = true`.
- **Existing project**: Inspect `projects/<project_name>/project.json` and run [validate_assets.py](./scripts/validate_assets.py) with `--sync-state` to resume from the exact next unfinished stage.

### Stage 2 — Story, Script, Character Bible & Director Gate 2
1. Read the active modules resolved from `registry.json`: `stories/<active_story_path>/STORY.md`, `narratives/<active_narrative_path>/NARRATIVE.md`, and `styles/<active_style_path>/STYLE.md`.
2. **Offer 2–3 distinct story / twist or comedy directions** when the user starts from a broad theme, or refine their specific premise directly.
3. Write the approved original script to `projects/<name>/story.md` (following the active story's 5-beat arc) and populate `projects/<name>/character_bible.json` with unique Character IDs (`CHAR_*`) and immutable visual traits. For `N2`, also lock `audio.narrator_voice_profile` in `project.json`.
4. **Director Gate 2 — Story, Beat Arc & Character Confirmation**: Present the 5-beat story, key dialogue or `N2` narration script, symbolic/comedic props, pacing, and Character Bible lineup, and explicitly confirm before drafting the shot-by-shot storyboard. Record `state.user_confirmed_story = true` upon approval.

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
3. Visually inspect every frame against `styles/<active_style_path>/quality-rules.md`; mark approved shots `image_approved` or regenerate failed shots individually.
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
   This composes `output/final_clean.mp4` + exact `output/timeline.json` (automatically mixing `audio.narration_file` / per-shot `audio/vo_shot_XX.*` in `N2` `voiceover_track` mode and `audio.bgm_file` with fade-in/out & voice ducking when `background_music: true` or `--bgm <file>` is passed), generates `subtitles_zh.srt`, `subtitles_en.srt`, `subtitles_bilingual.srt`, `subtitles_bilingual.ass`, burns `output/final_bilingual.mp4`, ensures `output/cover.png` & `output/publishing.md`, validates outputs via [validate_video.py](./scripts/validate_video.py), and updates `storyboard.html`.
   - Use `--only-subtitles` to re-render subtitles without recomposing clips.
   - Pass `--export-zh` / `--export-en` for single-language exports, `--narration <file>` for an external full-length narrator track, or `--bgm <file> --bgm-volume 0.22` for a full-length background track.

### Stage 7 — Final QC & Publishing Pack
Read [Quality Control](./references/quality-control.md).
1. Visually inspect extracted frames from `output/final_bilingual.mp4` and `output/cover.png` (generate a dedicated high-impact cover via `image-generator` if desired).
2. Finalize bilingual titles, descriptions, hashtags, and production report in `output/publishing.md`. Never auto-publish to social platforms.

## Non-Negotiable Integrity Rules
- Never use SVG, Canvas, or Python drawing to fake AI character or storyboard images.
- Never fabricate native audio or mark missing/failed assets as completed.
- Never require extra API keys or rely on unofficial Flow APIs, third-party TTS, or third-party music/SFX APIs.
- Always update `project.json`, `storyboard.json`, and `quality_report.json` based on real verified files on disk.
