<p align="center">
  <img src="docs/logo.png" alt="Cat Story Director Logo" width="640" />
</p>

<p align="center">
  <strong>One Idea. One Skill. A Complete Cat Story.</strong><br/>
  An open-source AI Cat Short-Drama Director Skill for <strong>Google Antigravity</strong>.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-amber.svg?style=flat-square" alt="MIT License"/></a>
  <img src="https://img.shields.io/badge/Platform-Google%20Antigravity-38bdf8.svg?style=flat-square" alt="Google Antigravity"/>
  <img src="https://img.shields.io/badge/Python-3.10%2B%20Zero--Dep-10b981.svg?style=flat-square" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/FFmpeg-Auto%20Edit%20%26%20ASS-fb7185.svg?style=flat-square" alt="FFmpeg"/>
  <img src="https://img.shields.io/badge/V0.1-A1%20%C2%B7%20S1%20%C2%B7%20N1-a78bfa.svg?style=flat-square" alt="V0.1 Modules"/>
  <img src="https://img.shields.io/badge/Tests-6%2F6%20Passing-22c55e.svg?style=flat-square" alt="Tests Passing"/>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README_CN.md">简体中文</a> · <a href="#live-demo--style-gallery">Live Demo</a> · <a href="#quick-install--starter-prompts">Quick Install</a> · <a href="#system-architecture">Architecture</a> · <a href="ROADMAP.md">Roadmap</a> · <a href="docs/file-guide.md">File Guide</a>
</p>

---

## Overview

**Cat Story Director** (`directing-cat-stories`) turns a single natural-language idea into a complete AI cat short drama ready for TikTok, YouTube Shorts, Instagram Reels, Douyin, or YouTube (`9:16` vertical `1080×1920` default, plus `16:9` widescreen `1920×1080` and `24/30 FPS`).

**Zero extra API keys · Zero `pip install` · 3 Interactive Director Gates · Multi-Age Character Consistency · Native Flow Audio + Optional Cinema BGM · Bilingual ASS Subtitles.**

---

## Live Demo & Style Gallery

<table>
  <tr>
    <td width="290" align="center" valign="top">
      <img src="docs/demo_preview.gif" alt="Premiere Demo 5.4s Highlight Preview GIF" width="260" /><br/>
      <sub><b>Verified V0.1 Premiere Cut (5.4s Loop)</b><br/><i>He Left His Family. Years Later, He Came Back.</i></sub>
    </td>
    <td valign="top">
      <h3>Verified V0.1 End-to-End Production Report</h3>
      <p>Every frame, clip, audio track, and subtitle below was produced end-to-end with this Skill (no placeholders, no fabricated stats). Reproducible configs live in <a href="examples/he-left-his-family/"><code>examples/he-left-his-family/</code></a>:</p>
      <ul>
        <li><b>Modules Loaded</b>: <code>A1</code> Cinematic Photorealistic Cats + <code>S1</code> Family Drama &amp; Emotional Twist + <code>N1</code> Visual-First Storytelling</li>
        <li><b>Character Bible &amp; Frames</b>: Built-in Nano Banana generated 4 locked character refs (preserving the son's left-ear V-notch across a 16-year age jump) + 8 vertical <code>9:16</code> storyboard frames</li>
        <li><b>Native Audio-Video</b>: Google Flow <code>Veo 3.1 - Lite</code> (<code>720p</code> · <code>x1</code>) rendered all 8 stereo 48kHz native-audio clips (7×6s + 8s twist climax, <b>40 Flow credits total</b>)</li>
        <li><b>Optional Full-Length BGM</b>: <code>60.2s</code> Google Lyria pure instrumental score mixed beneath native audio via <code>compose_video.py</code> (EBU R128 loudnorm, fade-in/out, <code>0.55×</code> dialogue ducking, measured <code>-21.9 dB</code> mean / <code>-0.5 dB</code> peak)</li>
        <li><b>Deliverables</b>: <code>50.2s</code> <code>1080×1920 @ 30 FPS</code> bilingual MP4 + clean master MP4 + SRT/ASS + cover + publishing pack + offline HTML workbench</li>
      </ul>
    </td>
  </tr>
</table>

### Character Consistency & Burned Bilingual Subtitles Wall

<p align="center">
  <img src="docs/demo_showcase.jpg" alt="Character Bible Reference Portraits and Burned Bilingual Final Cut Showcase" width="100%" />
</p>
<p align="center"><sub>Top: 4 locked Nano Banana Character Bible portraits (Cat Mom · 6yo Son · 22yo Son · Cat Dad) ｜ Bottom: Real exported final frames with burned Chinese + English subtitles</sub></p>

### V0.1 Style & Module Gallery

> We follow a **strict no-spoiler release policy**: each new visual style, story type, or narrative mode is added to the gallery only after a real end-to-end demo is verified.

| Module Combo | Visual Style | Story Type | Narrative Mode | Status | Verified Demo |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **`A1 + S1 + N1`** | `A1` Cinematic Photorealistic Cats | `S1` Family Drama & Emotional Twist | `N1` Visual-First Storytelling | **Implemented & Verified** | [examples/he-left-his-family/](examples/he-left-his-family/) |
| *Upcoming Modules* | *Extensible via `styles/registry.json`* | *Extensible via `stories/registry.json`* | *Extensible via `narratives/registry.json`* | *Added per release* | *Published with real preview* |

---

## Quick Install & Starter Prompts

### Option 1: 1-Command Install (`skills.sh` / Agent Skills Ecosystem)

```bash
npx skills add ht426/cat-story-director --skill directing-cat-stories
```

### Option 2: Open Directly in Google Antigravity (Recommended)

```bash
git clone https://github.com/ht426/cat-story-director.git
```

Open the cloned folder in **Google Antigravity**—`.agents/skills.json` automatically discovers and activates `skills/directing-cat-stories/SKILL.md` (or copy that folder into `~/.gemini/config/skills/directing-cat-stories/`).

### Copy-Paste Starter Prompts

```text
# 1. Create a 60-second vertical emotional family twist cat short (default)
Create a 60-second vertical cat short drama about a single cat mother raising her kitten alone, with a heartwarming twist years later.

# 2. Create a 16:9 widescreen, 24 FPS, silent global YouTube cat drama
Make a 45-second 16:9 widescreen, 24 FPS, silent (zero spoken dialogue) cat family twist short with warm_gold bilingual subtitles.

# 3. Resume / Single-shot fix / Zero-credit subtitle edit
Resume my unfinished cat story project / Regenerate only shot_05 while keeping character identity locked / Switch subtitles to warm_gold Chinese-only and re-export.
```

---

## System Architecture

### 4-Layer Connected Architecture

<p align="center">
  <img src="docs/architecture_en.jpg" alt="Cat Story Director V0.1 System Architecture" width="100%" />
</p>

### Architectural Breakdown

1. **Tier 01 · Director Orchestration (`SKILL.md` + 10 On-Demand Runbooks)**
   - Guides every project through 3 interactive confirmation gates before spending generation credits; 10 stage manuals load on demand to keep context lean.
   - Image and Flow video prompts are **generated dynamically per shot** from `project.json` settings, shot complexity, and target model rather than rigid boilerplate.
2. **Tier 02 · Modular Creative Libraries (`styles/`, `stories/`, `narratives/`)**
   - Visual Style, Story Type, and Narrative Mode are completely decoupled via independent `registry.json` loaders so new modules plug in without modifying core `SKILL.md` or scripts.
3. **Tier 03 · AI Creation & Workbench**
   - Built-in Antigravity `image-generator` (Nano Banana) locks Character Bible portraits and generates adaptive frames; offline `storyboard.html` centralizes progress, clip/BGM previews, and one-click prompt copy; Google Flow renders synchronized native audio-video clips, optionally paired with a 3-tier full-length instrumental BGM workflow.
4. **Tier 04 · Editing & Delivery (12 Zero-Dependency Python Scripts + FFmpeg)**
   - Zero `pip install`; automates native audio checks, smart cropping, hard/soft-dip cuts, EBU R128 loudness leveling, BGM fade-in/out & dialogue ducking, multi-mode ASS subtitle burning, 5-gate QC, and single-shot retry recovery.

### Dynamic User-Selectable Options (3 Director Gates)

Every option provides a smart recommended default for one-click approval while remaining fully customizable and executed end-to-end by the scripts:

| Confirmation Gate | Configurable Option | Choices (Recommended Default First) |
| :--- | :--- | :--- |
| **Gate 1: Brief & Format** | Aspect Ratio & FPS | `9:16` vertical (`1080×1920`) / `16:9` widescreen (`1920×1080`); `30 FPS` / `24 FPS` cinema look |
| **Gate 1: Brief & Format** | Target Duration & Pacing | `55–60s` (`8–10` shots) / `45s` (`6–7` shots) / `30s` (`4–5` shots) / custom |
| **Gate 1: Brief & Format** | Dialogue & Voice Plan | `sparse` (`1–2` key lines in `zh-CN` or `en`) / `silent` (zero spoken lines—zero lip-sync risk for global Shorts) |
| **Gate 1: Brief & Format** | Subtitle Mode & Style Preset | `bilingual` (`zh+en`) / `zh` / `en` / `none`; visual presets `cinema` / `warm_gold` / `compact` |
| **Gate 1: Brief & Format** | Optional Full-Length BGM | Pure Flow native audio (add trending platform music later) / Full-length instrumental BGM (fade-in/out + dialogue ducking) |
| **Gate 2: Story & Cast** | Tone & Twist Direction | Presents 2–3 distinct emotional/twist directions for broad themes before locking `story.md` & `character_bible.json` |
| **Gate 3: Production** | Google Flow Mode | `manual` (`storyboard.html` copy/paste, 100% reliable) / `browser` (hybrid bulk-upload assisted) |
| **Gate 3: Production** | Cut / Transition Style | `hard_cut` (natural cinema cuts) / `soft_dip` (`0.35s` gentle fade-to-black dip across scene/time-skip boundaries) |
| **Gate 3: Production** | Cover Strategy | `extract_frame` (free auto-extracted cover frame) / `ai_poster` (dedicated Nano Banana poster still) |

### Repository Structure

```text
cat-story-director/
├── .agents/skills.json                 # Antigravity automatic skill discovery manifest
├── README.md / README_CN.md            # English & Simplified Chinese open-source homepages
├── ROADMAP.md / CHANGELOG.md / LICENSE # Release roadmap, changelog, and MIT license
├── docs/                               # Logo, 3D architecture diagrams, demo GIF/showcase, architecture & file guides
├── examples/he-left-his-family/        # Clean reproducible premiere demo configs (text/JSON only)
├── tests/test_pipeline.py              # 6 end-to-end automated integration tests (unittest)
├── projects/<project_name>/            # Local per-drama workspaces (gitignored)
└── skills/directing-cat-stories/       # Core Antigravity Skill package
    ├── SKILL.md                        # Core director orchestrator entry point
    ├── references/                     # 10 on-demand stage manuals
    ├── styles/                         # Visual Style library (registry.json + A1-photorealistic/)
    ├── stories/                        # Story Type library (registry.json + S1-family-drama/)
    ├── narratives/                     # Narrative Mode library (registry.json + N1-visual-first/)
    ├── templates/                      # Starter project/character/storyboard/ASS/video-prompt templates
    ├── assets/                         # Shared-asset licensing policy
    └── scripts/                        # 12 zero-dependency Python 3.10+ & FFmpeg automation scripts
```

See [docs/architecture.md](docs/architecture.md) for contributor module guidelines and [docs/file-guide.md](docs/file-guide.md) for the complete file-by-file responsibility reference.

---

## Prerequisites

- **Google Antigravity** (with built-in `image-generator` enabled)
- **Python >= 3.10** (standard library only — **zero `pip install`** required)
- **FFmpeg & FFprobe** installed and available in `PATH` (with `libass` / `libx264` / `aac`)
  - Windows: `winget install Gyan.FFmpeg`
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`
- **Google Flow** account access (`https://flow.google.com/`, using your own account's existing model access/credits)

---

## Production Flow & CLI Commands

1. **Interactive Brief & Storyboarding**: Complete the 3 Director Confirmation Gates to initialize the project and render `storyboard.html`.
2. **Built-in Image Generation**: Generate locked Character Bible portraits first via Nano Banana, then reuse them for each `9:16` or `16:9` storyboard starting frame.
3. **Google Flow Clips (+ Optional BGM)**:
   - Open `projects/<name>/storyboard.html`, click **Copy Video Prompt**, paste into [Google Flow](https://flow.google.com/) (`Video` · `Frames` · `Veo 3.1 - Lite`), and save clips to `clips/<shot_id>.mp4`.
   - *(Optional)* Copy the tailored instrumental prompt from the **BGM** card in `storyboard.html`, generate via Gemini Music / Flow Music / Suno, and save as `audio/bgm.mp3`.
4. **One-Command Export & Tests**:

```bash
# Full export (compose + loudnorm + optional BGM ducking + subtitles + cover + validation)
python skills/directing-cat-stories/scripts/export_project.py projects/<name>

# Instant subtitle-only re-burn on top of final_clean.mp4 (0 Flow credits)
python skills/directing-cat-stories/scripts/export_project.py projects/<name> --only-subtitles

# Run all 6 automated integration tests
python -m unittest discover -s tests -v
```

---

## FAQ

- **Why is Manual Mode the default for Google Flow?**
  Automated local file uploads on `flow.google.com` are restricted by browser security boundaries and repeated automated clicks may trigger anti-bot checks. Pairing Manual Mode with `storyboard.html` keeps the pipeline 100% reliable; when using Browser Mode, bulk-upload all frames once into Flow's asset library first and generate in gentle batches (`<= 2` shots).
- **How do I avoid garbled Chinese subtitles on Windows/Linux?**
  `generate_subtitles.py` automatically detects system CJK fonts (`Microsoft YaHei` on Windows, `PingFang SC` on macOS, `Noto Sans CJK SC` on Linux), and `burn_subtitles.py` executes FFmpeg from the subtitle directory so Windows drive colons never break `libass`.
- **Does regenerating subtitles cost Flow credits?**
  No. Run `export_project.py projects/<name> --only-subtitles` to re-burn subtitles directly onto `output/final_clean.mp4`.

---

## License

Released under the [MIT License](LICENSE).
