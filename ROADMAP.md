# Cat Story Director Roadmap

**One Idea. One Skill. A Complete Cat Story.**

Cat Story Director uses a **Complete Architecture + Minimal Viable Release + Incremental Modular Expansion** strategy. Three orthogonal libraries—**Visual Styles**, **Story Types**, and **Narrative Modes**—are managed independently via `registry.json` so each future release introduces new creative modules without rewriting the core Skill or scripts.

New styles, story types, and narrative modes are published incrementally as each module is built and verified end-to-end.

---

## Release Milestones

| Version | Codename | Focus | Status |
| :--- | :--- | :--- | :--- |
| **V0.1** | Foundation | Core Skill, `A1 + S1 + N1`, 3 interactive Director Confirmation Gates, dynamic production options (`9:16`/`16:9`, `24`/`30 FPS`, subtitles, transitions, cover, optional cinema BGM mix), built-in image generation, Flow Manual Mode + HTML Workbench, native audio, bilingual subtitles, FFmpeg export, verified premiere demo | **Released / Verified** |
| **V0.2** | Clay, Comedy & Narration | 3 new orthogonal modules (`A2` Clay Animation, `S2` Comedy & Daily Antics, `N2` Narrated Storytelling with English default + BYO custom voiceover plug-in via `prompts/narration_manifest.json` & 3-stem mixer), `2×2×2 = 8` cross-combinations, `8/8` passing tests, verified V0.2 demo (`examples/chef-orange-noodles/`) | **Released / Verified** |
| **V0.3** | Watercolor, Workplace & Dialogue | 3 new orthogonal modules (`A3` Cozy Illustration, `S3` Workplace Story, `N3` Dialogue Story with per-character voice profiles & multi-voice BYO `prompts/dialogue_manifest.json`), `3×3×3 = 27` cross-combinations, `9/9` passing tests, first verified `16:9` `24 FPS` widescreen cinema demo (`examples/logged-off-at-six/`) | **Released / Verified** |
| **V0.4** | Pixel Art, Holiday Special & Hybrid Voice | 3 new orthogonal modules (`A4` 16-Bit Pixel Art, `S4` Holiday Special, `N4` Hybrid Story combining off-screen English narration + character dialogue with BYO `prompts/hybrid_voice_manifest.json`), `4×4×4 = 64` cross-combinations, `10/10` passing tests, verified Christmas pixel demo (`examples/christmas-pixel-parcel/`) | **Released / Verified** |
| **V0.5** | Paper Cutout, Underdog & Silent Cinema | 3 new orthogonal modules (`A5` Paper Cutout backlit shadow-box, `S5` Underdog Story, `N5` Silent Visual Story completing all 5 core narrative modes `N1`–`N5` with `prompts/foley_cuesheet.txt` & auto 0-subtitle master), `5×5×5 = 125` cross-combinations, broadcast `-1.0 dB` limiter + `48 kHz` audio fix, `11/11` passing tests, verified `16:9 @ 24 FPS` silent demo (`examples/scrap-paper-tailor/`) | **Released / Verified** |
| **V0.6** | Chinese Ink Wash & Mystery Twist | 2 new orthogonal modules (`A6` Chinese Ink Wash xieyi shuimo, `S6` Mystery & Plot Twist fair-play detective arc), `6×6×5 = 180` cross-combinations, `12/12` passing tests, verified `16:9 @ 24 FPS` `warm_gold` bilingual mystery demo (`examples/vermilion-seal/` reusing `N3` multi-character dialogue) | **Released / Verified** |
| **V0.7+** | Visual Style & Story Expansion | Additional Visual Style and Story Type modules plus character turnaround & editing enhancements added incrementally via `registry.json` (announced per release) | Planned |
| **V0.8+** | Workflow & Automation | Enhanced Google Flow and audio workflows wherever platform rules and browser security allow | Planned |
| **V1.0** | Cat Story Director | Mature, multi-style, multi-genre AI cat short-drama production system | Planned |

---

## Independent Dimension Libraries (Published Modules)

### 1. Visual Style Library (`styles/`)

| ID | Visual Style | Release | Status |
| :--- | :--- | :--- | :--- |
| `A1` | Cinematic Photorealistic Cats | V0.1 | **Implemented** |
| `A2` | Clay Animation (Handmade Stop-Motion) | V0.2 | **Implemented** |
| `A3` | Cozy Illustration (Hand-Painted Watercolor & Gouache) | V0.3 | **Implemented** |
| `A4` | Pixel Art (16-Bit Retro Cinema) | V0.4 | **Implemented** |
| `A5` | Paper Cutout (Multi-Layered Backlit Shadow-Box) | V0.5 | **Implemented** |
| `A6` | Chinese Ink Wash (Song / Shanghai Animation Xieyi Shuimo) | V0.6 | **Implemented** |
| *TBA* | *Additional styles added incrementally per release* | *Upcoming* | *Planned* |

### 2. Story Type Library (`stories/`)

| ID | Story Type | Release | Status |
| :--- | :--- | :--- | :--- |
| `S1` | Family Drama & Emotional Twist | V0.1 | **Implemented** |
| `S2` | Comedy & Daily Antics | V0.2 | **Implemented** |
| `S3` | Workplace Story | V0.3 | **Implemented** |
| `S4` | Holiday Special (Seasonal & Festive) | V0.4 | **Implemented** |
| `S5` | Underdog Story (`Hook -> Rejection -> Craft -> Darkness -> Radiance`) | V0.5 | **Implemented** |
| `S6` | Mystery & Plot Twist (`Hook -> Clue -> Suspect -> Counter-Clue -> Twist`) | V0.6 | **Implemented** |
| *TBA* | *Additional story types added incrementally per release* | *Upcoming* | *Planned* |

### 3. Narrative Mode Library (`narratives/`)

| ID | Narrative Mode | Release | Status |
| :--- | :--- | :--- | :--- |
| `N1` | Visual-First Storytelling | V0.1 | **Implemented** |
| `N2` | Narrated Storytelling (English Default + BYO Voiceover Plug-in) | V0.2 | **Implemented** |
| `N3` | Dialogue Story (Multi-Character English Default + BYO Multi-Voice Plug-in) | V0.3 | **Implemented** |
| `N4` | Hybrid Story (English Narrator + Character Dialogue + BYO Multi-Role Plug-in) | V0.4 | **Implemented** |
| `N5` | Silent Visual Story (0 Speech · Tactile ASMR Foley · Pure 0-Subtitle Master) | V0.5 | **Implemented (All 5 Core Modes Complete)** |
| *TBA* | *Additional specialized narrative modes added if needed* | *Upcoming* | *Optional* |
