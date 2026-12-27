# Changelog

All notable changes to **Cat Story Director** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and Semantic Versioning.

## [0.6.0] - 2026-12-27

### Added
- **Two New Orthogonal Creative Modules** (unlocking **`6 × 6 × 5 = 180`** mix-and-match combinations across all 5 complete narrative modes `N1`–`N5` with zero architectural rewrites):
  - **Visual Style `A6`** (`styles/A6-chinese-ink-wash/`): Chinese Ink Wash (`中式水墨国风`) — traditional Song-dynasty / Shanghai Animation Film Studio xieyi sumi ink-wash cinema on raw xuan rice paper, wet-on-wet ink diffusion (`墨分五色`), misty negative space, restrained mineral accents (cinnabar vermilion, celadon jade, indigo, lantern gold), and strict zero-garbled-calligraphy / zero-3D-drift rules.
  - **Story Type `S6`** (`stories/S6-mystery-twist/`): Mystery & Plot Twist (`悬疑反转`) — 5-beat fair-play detective arc (`Hook -> Clue -> Suspect -> Counter-Clue -> Twist`), Shot-1 planted visual clue discipline, red herring misdirection, macro proof close-up, and rewatchable identity reversal.
- **Script & Workbench Updates (`A6` / `S6`)**:
  - `init_project.py` adds the `S6` beat arc (`Hook -> Clue -> Suspect -> Counter-Clue -> Twist`).
  - `render_storyboard.py` auto-generates 60s strictly instrumental Chinese guqin/xiao/erhu mystery film score prompts for `A6`/`S6` and adds `S6` beat chip styles (`beat-clue`, `beat-suspect`, `beat-counter_clue`, `beat-red_herring`, `beat-reversal`).
  - `export_project.py` adds `A6`/`S6` hashtags (`#ChineseInkWash`, `#Shuimo`, `#CatMystery`, `#PlotTwist`, `#中式水墨`, `#悬疑反转`).
- **Verified V0.6 Chinese Ink-Wash Mystery Demo** (`examples/vermilion-seal/`): *The Vermilion Seal* / 《雨夜朱砂印》 (`A6 + S6 + N3`) — 2 locked Nano Banana xieyi ink-wash portraits (Inspector Mo · Master Qing) + 7 full-bleed `16:9` frames (`9/9` visual pass, zero garbled calligraphy on folding fan & imperial medallion), 7 Google Flow `Veo 3.1 - Lite` (`16:9`, `720p`, `6s`, `x1`) English dialogue clips (`40 Flow credits total`, 1 clean retry on `shot_06`, listen-verified 7/7 verbatim sync across two distinct male voices with authentic 2D ink-wash retention), `60.05s` Google Lyria guqin/xiao/erhu score (*Bamboo and Bitter Ink*, `-19.1 dB` mean / `-0.9 dB` peak at `48 kHz`), `42.2s` `1920×1080 @ 24 FPS` `warm_gold` bilingual + clean masters, plus `docs/demo_v06_preview.gif` (`1.75 MB`) and `docs/demo_v06_showcase.jpg`.
- **Expanded Automated Integration Test Suite** (`tests/test_pipeline.py`): Expanded from `11` to `12` tests (`test_12_v06_modules_a6_s6_n3_ink_mystery_dialogue`) verifying `A6`/`S6` registries, cross-combinations, `16:9 @ 24 FPS` `warm_gold` initialization, guqin BGM & `dialogue_manifest.json` generation, standard `48 kHz` AAC verification, and full bilingual export.

## [0.5.0] - 2026-12-26

### Added
- **Three New Orthogonal Creative Modules** (completing all 5 core narrative modes `N1`–`N5` and unlocking **`5 × 5 × 5 = 125`** mix-and-match combinations with zero architectural rewrites):
  - **Visual Style `A5`** (`styles/A5-paper-cutout/`): Paper Cutout (`立体剪纸灯箱动画`) — handcrafted multi-layered backlit shadow-box colored cardstock dioramas, physical drop shadows, golden LED backlight perforations, and strict anti-3D-inflation / zero-text rules.
  - **Story Type `S5`** (`stories/S5-underdog-story/`): Underdog Story (`穷猫逆袭`) — 5-beat craft-driven triumph arc (`Hook -> Rejection -> Craft -> Darkness -> Radiance`) turning humble scraps into a breathtaking showcase reversal.
  - **Narrative Mode `N5`** (`narratives/N5-silent-visual/`): Silent Visual Story (`纯无对白视觉叙事`) — borderless pure visual pantomime with zero spoken words, zero narration, zero lip-sync risk, crisp tactile ASMR Foley, sweeping full-dynamics instrumental score, and automatic `subtitle_mode = "none"` global silent master export.
- **Silent Visual & Foley Cue Workbench (`N5`)**:
  - `init_project.py` automatically defaults `--narrative N5` projects to `dialogue_mode = "silent"`, `subtitle_mode = "none"`, `subtitles.enabled = false`, and `languages = []`, and adds the `S5` beat arc (`Hook -> Rejection -> Craft -> Darkness -> Radiance`).
  - `validate_config.py` validates `N5` projects and warns if any shot contains unintended spoken dialogue or narration.
  - `render_storyboard.py` renders a dedicated `#silent` **Silent Visual & Foley Cue Workbench** card in `storyboard.html`, exports `prompts/foley_cuesheet.txt`, adds `S5` beat chip CSS (`beat-rejection`, `beat-craft`, `beat-darkness`, `beat-radiance`), and auto-generates sweeping shadow-box orchestral cinema score prompts for `A5`/`S5`.
  - `export_project.py` adds `A5`/`S5` hashtags and lists `Clean Silent Master MP4: output/final_clean.mp4` accurately in `publishing.md` for `subtitle_mode = "none"` exports.
- **Verified V0.5 Silent Paper-Cutout Demo** (`examples/scrap-paper-tailor/`): *The Scrap-Paper Tailor* / 《碎纸片小裁缝》 (`A5 + S5 + N5`) — 2 locked Nano Banana shadow-box cardstock portraits (Tailor Kip · Director Blanche) + 7 full-bleed `16:9` frames (`9/9` first-try zero regens), 7 Google Flow `Veo 3.1 - Lite` (`16:9`, `720p`, `6s`, `x1`) pure tactile ASMR Foley clips (`35 Flow credits total`, `7/7` first-try zero errors, zero accidental speech), `59.95s` Google Lyria orchestral score (*The Clockmaker's Quiet Hours*, `soft_dip` scene transitions, `-19.0 dB` mean / `-0.9 dB` peak at `48 kHz`), `42.2s` `1920×1080 @ 24 FPS` pure zero-subtitle global silent master (`output/final_clean.mp4`), plus `docs/demo_v05_preview.gif` (`1.91 MB`) and `docs/demo_v05_showcase.jpg`.
- **Expanded Automated Integration Test Suite** (`tests/test_pipeline.py`): Expanded from `10` to `11` tests (`test_11_v05_modules_a5_s5_n5_silent_zero_subtitle_export`) verifying `A5/S5/N5` registries, cross-combinations, `16:9 @ 24 FPS` auto zero-subtitle initialization, `prompts/foley_cuesheet.txt` + `#silent` workbench, `gates.subtitles.status == "skipped"`, and clean `1920×1080 @ 24 FPS` silent export.

### Fixed
- **Broadcast True-Peak Limiting & Standard `48 kHz` AAC Output (`compose_video.py`)**: Disabled `alimiter` auto-makeup gain (`alimiter=limit=0.89:attack=5:release=50:level=disabled`) and added explicit post-`loudnorm` `aresample=48000` so mixed multi-stem exports maintain a strict `-1.0 dB` ceiling and standard `48 kHz` stereo AAC sample rate instead of `loudnorm`'s upsampled `96 kHz`.

## [0.4.0] - 2026-12-26

### Added
- **Three New Orthogonal Creative Modules** (unlocking `4 × 4 × 4 = 64` mix-and-match combinations with zero architectural rewrites):
  - **Visual Style `A4`** (`styles/A4-pixel-art/`): Retro 16-Bit Pixel Art Cinema — crisp uniform SNES/indie square pixel grid, hand-dithered lighting, blocky falling snow/sparkles, strict anti-UI/anti-HUD and anti-3D-smoothing rules.
  - **Story Type `S4`** (`stories/S4-holiday-special/`): Holiday Special — seasonal festive storytelling (`Hook -> Chill -> Misunderstanding -> Reveal -> Warmth`) premiered with a Christmas Eve heartwarming twist.
  - **Narrative Mode `N4`** (`narratives/N4-hybrid-story/`): Hybrid Story — warm off-screen English narrator framing + character spoken English dialogue climax, strictly enforcing **`1 Voice Role Per Shot`** plus open BYO multi-role dubbing.
- **Hybrid Voice Workbench & BYO Multi-Role Plug-in (`N4`)**:
  - `render_storyboard.py` renders a unified `#hybrid` **Hybrid Voice Workbench** card for `N4` projects, exports human-readable `prompts/hybrid_voice_script.txt` and machine-readable `prompts/hybrid_voice_manifest.json` (tagging every shot with `voice_role: "narrator" | "character" | "silent"`, `speaker_id`, `voice_profile`, timing, and `audio/vo_shot_XX.wav` drop-in targets), adds `S4` beat chip CSS, and auto-generates festive 16-bit music-box BGM prompts for `A4`/`S4`.
  - `validate_config.py` validates `N4` projects for both narrated and dialogue shots and warns if a single shot combines both simultaneously.
  - `init_project.py` adds `--dialogue-mode hybrid` and auto-applies `N4` English hybrid defaults + `S4` holiday beat arc.
- **Verified V0.4 Christmas Special Demo** (`examples/christmas-pixel-parcel/`): *The Last Christmas Parcel* / 《雪夜最后一个圣诞包裹》 (`A4 + S4 + N4`) — 2 locked Nano Banana 16-bit pixel portraits (Kitten Pip · Baker Arthur) + 7 vertical `9:16` pixel frames, 7 Google Flow `Veo 3.1 - Lite` (`9:16`, `720p`, `6s`, `x1`) clips (`35 Flow credits total`, 7/7 first-try zero errors, verified 7/7 verbatim English speech across Narrator + Arthur + Pip with crisp 16-bit pixel retention), `60.1s` Google Lyria Christmas score (*The Unopened Gift*, `-19.8 dB` mean / `-1.1 dB` peak), `42.1s` `1080×1920 @ 24 FPS` final bilingual + clean masters, plus `docs/demo_v04_preview.gif` (`1.79 MB`) and `docs/demo_v04_showcase.jpg`.
- **Expanded Automated Integration Test Suite** (`tests/test_pipeline.py`): Expanded from `9` to `10` tests covering `A4/S4/N4` registries, cross-combinations, `9:16 @ 24 FPS` initialization, `N4` hybrid validation, `prompts/hybrid_voice_manifest.json` + `#hybrid` workbench generation, and full `1080×1920 @ 24 FPS` export.
- **Evergreen Modular Architecture Diagrams**: Updated `docs/architecture_en.jpg` and `docs/architecture_cn.jpg` to remove hardcoded release/module codes so the 4-tier diagram stays accurate across all future releases.

## [0.3.0] - 2026-12-25

### Added
- **Three New Orthogonal Creative Modules** (unlocking `3 × 3 × 3 = 27` mix-and-match combinations with zero architectural rewrites):
  - **Visual Style `A3`** (`styles/A3-cozy-illustration/`): Cozy Illustration — hand-painted 2D watercolor & gouache storybook aesthetic on cold-press cotton paper, soft sepia pencil linework, luminous painted eyes, and strict anti-3D/anti-photorealistic drift rules.
  - **Story Type `S3`** (`stories/S3-workplace-story/`): Workplace Story — 5-beat office dignity & reversal arc (`Hook -> Pressure -> Humiliation -> Turnaround -> Triumph`), relatable anti-overtime/credit-stealing templates, and workplace QC rules.
  - **Narrative Mode `N3`** (`narratives/N3-dialogue-story/`): Dialogue Story — **English (`en`) multi-character shot-reverse-shot dialogue** (`1 Speaker Per Shot` rule for crisp 6s Flow lip-sync and voice separation), locked per-character `voice_profile` in `character_bible.json`, and open BYO multi-voice dubbing support.
- **Multi-Character Dialogue Workbench & BYO Multi-Voice Plug-in (`N3`)**:
  - `render_storyboard.py` now renders a dedicated `#dialogue` **Dialogue Workbench** card for `N3` projects, exports human-readable `prompts/dialogue_script.txt` and machine-readable `prompts/dialogue_manifest.json` (mapping every `shot_id` to `speaker_id`, `voice_profile`, `line`, timing, and `audio/vo_shot_XX.wav` drop-in targets), adds `S3` beat chip CSS, and auto-generates cozy lo-fi jazz BGM prompts for `A3`/`S3`.
  - `validate_config.py` validates `N3` dialogue `speaker_id` references against `character_bible.json` and checks locked per-character `voice_profile` entries.
  - `init_project.py` adds `--dialogue-mode dialogue` and auto-applies `N3` English dialogue defaults + `S3` workplace beat arc.
- **First Verified `16:9` Widescreen `24 FPS` Cinema Demo** (`examples/logged-off-at-six/`): *The Intern Who Logged Off at Six* / 《六点准时下班的实习猫》 (`A3 + S3 + N3`) — 3 locked Nano Banana watercolor portraits (Intern Miso · Director Percy · Client Clara) + 7 `16:9` frames, 7 Google Flow `Veo 3.1 - Lite` (`16:9`, `720p`, `6s`, `x1`) English dialogue clips (`35 Flow credits total`, 7/7 verbatim listen-verified across 3 distinct character voices with pure 2D watercolor retention), `60.1s` Google Lyria lo-fi jazz score (*Notebook Sketches*, `soft_dip` overnight cut, `-20.0 dB` mean / `-0.8 dB` peak), `42.1s` `1920×1080 @ 24 FPS` final bilingual + clean masters, plus `docs/demo_v03_preview.gif` and `docs/demo_v03_showcase.jpg`.
- **Expanded Automated Integration Test Suite** (`tests/test_pipeline.py`): Expanded from `8` to `9` tests covering `A3/S3/N3` registries, cross-combinations, `16:9 @ 24 FPS` initialization, `N3` speaker/voice validation, `prompts/dialogue_manifest.json` + `#dialogue` workbench generation, and full `1920×1080 @ 24 FPS` export.

## [0.2.0] - 2026-12-24

### Added
- **Three New Orthogonal Creative Modules** (unlocking `2 × 2 × 2 = 8` mix-and-match combinations with zero changes to core architecture):
  - **Visual Style `A2`** (`styles/A2-clay-animation/`): Handmade Stop-Motion Clay Animation — matte plasticine texture, subtle thumbprint/tool marks, miniature tactile dioramas, multi-state clay puppet locking, and anti-plastic/anti-CGI rules.
  - **Story Type `S2`** (`stories/S2-comedy-daily/`): Comedy & Daily Antics — 5-beat slapstick & deadpan irony arc (`Hook -> Setup -> Escalation -> Chaos -> Punchline`), visual-gag escalation rules, and comedy QC checklist.
  - **Narrative Mode `N2`** (`narratives/N2-narrated-story/`): Narrated Storytelling — **English (`en`) narrator default** with locked Narrator Voice Bible, strict no-music Flow audio rules, verbatim audio-to-subtitle alignment, and dual voiceover architecture (`flow_native` default + `voiceover_track` BYO custom dubbing plug-in).
- **BYO Custom Voiceover / Dubbing Plug-in (`voiceover_track`)**:
  - `render_storyboard.py` now renders a dedicated `#narration` **Narration Workbench** card for `N2` projects and exports both human-readable `prompts/narration_script.txt` and machine-readable `prompts/narration_manifest.json` (timestamps, shot IDs, voice profile, drop-in audio targets).
  - `compose_video.py` and `export_project.py` now support 3-stem audio mixing (single `audio/narration.*` OR per-shot stereo-delayed `audio/vo_shot_XX.*` + attenuated Flow foley + `0.55×` ducked BGM), plus `--narration` and `--mute-clip-audio` / `audio.mute_clip_audio` for clean voiceover replacement without regenerating Flow clips.
  - Filtered BGM auto-discovery so `audio/narration.*` and `audio/vo_*` files are never mistaken for background music.
- **Verified V0.2 Premiere Demo** (`examples/chef-orange-noodles/`): *Chef Orange's 5-Star Instant Noodles* / 《米其林大厨的第一碗泡面》 (`A2 + S2 + N2`) — 2 locked Nano Banana clay puppet states + 7 vertical `9:16` stop-motion frames, 7 Google Flow `Veo 3.1 - Lite` (`720p`, `6s`, `x1`) English narrated clips (`35 Flow credits total`, 7/7 first-try zero errors, verified 7/7 verbatim English line alignment), `59.8s` Google Lyria comedy score (*The Copper Pot Shuffle*, `-19.9 dB` mean / `-0.9 dB` peak), `42.1s` `1080×1920 @ 30 FPS` final bilingual + clean masters, plus `docs/demo_v02_preview.gif` and `docs/demo_v02_showcase.jpg`.
- **Expanded Automated Integration Test Suite** (`tests/test_pipeline.py`): Expanded from `6` to `8` tests covering `A2/S2/N2` registry & cross-compatibility validation, `N2` English defaults, `prompts/narration_manifest.json` generation, and full 3-stem (`vo_shot_XX` + foley + ducked BGM) `--mute-clip-audio` export.

### Learned & Documented (Real-World Production Findings)
- **Veo Native Narration Language & Audio Safety Rules**: Verified on `Veo 3.1 - Lite` (`6s` clips) that concise **English** narration (`8–10` words in `0.3s–4.2s`) paired with explicit `"STRICTLY NO background music"` and benign foley cues (avoiding hazard terms like ignition/flames/eruption/sizzle) achieved **7/7 first-try verbatim accuracy**, whereas dense Mandarin narration inside 6s clips suffered mispronunciation and end-of-clip cutoff. Consequently, `N2` sets English (`en`) as the default Flow narration language and provides the open `voiceover_track` plug-in for any language or external voice engine.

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
