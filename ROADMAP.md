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
| **V0.4+** | Visual Style & Story Expansion | Additional Visual Style and Story Type modules added incrementally via `styles/registry.json` & `stories/registry.json` (announced per release) | Planned |
| **V0.5+** | Narrative & Editing Expansion | Additional Narrative Mode modules, character turnaround tools, and richer editing/pacing controls via `narratives/registry.json` (announced per release) | Planned |
| **V0.6+** | Workflow & Automation | Enhanced Google Flow and audio workflows wherever platform rules and browser security allow | Planned |
| **V1.0** | Cat Story Director | Mature, multi-style, multi-genre AI cat short-drama production system | Planned |

---

## Independent Dimension Libraries (Published Modules)

### 1. Visual Style Library (`styles/`)

| ID | Visual Style | Release | Status |
| :--- | :--- | :--- | :--- |
| `A1` | Cinematic Photorealistic Cats | V0.1 | **Implemented** |
| `A2` | Clay Animation (Handmade Stop-Motion) | V0.2 | **Implemented** |
| `A3` | Cozy Illustration (Hand-Painted Watercolor & Gouache) | V0.3 | **Implemented** |
| *TBA* | *Additional styles added incrementally per release* | *Upcoming* | *Planned* |

### 2. Story Type Library (`stories/`)

| ID | Story Type | Release | Status |
| :--- | :--- | :--- | :--- |
| `S1` | Family Drama & Emotional Twist | V0.1 | **Implemented** |
| `S2` | Comedy & Daily Antics | V0.2 | **Implemented** |
| `S3` | Workplace Story | V0.3 | **Implemented** |
| *TBA* | *Additional story types added incrementally per release* | *Upcoming* | *Planned* |

### 3. Narrative Mode Library (`narratives/`)

| ID | Narrative Mode | Release | Status |
| :--- | :--- | :--- | :--- |
| `N1` | Visual-First Storytelling | V0.1 | **Implemented** |
| `N2` | Narrated Storytelling (English Default + BYO Voiceover Plug-in) | V0.2 | **Implemented** |
| `N3` | Dialogue Story (Multi-Character English Default + BYO Multi-Voice Plug-in) | V0.3 | **Implemented** |
| *TBA* | *Additional narrative modes added incrementally per release* | *Upcoming* | *Planned* |
