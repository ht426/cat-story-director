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
  <img src="https://img.shields.io/badge/V0.6-A1--A6%20%C2%B7%20S1--S6%20%C2%B7%20N1--N5-a78bfa.svg?style=flat-square" alt="V0.6 Modules"/>
  <img src="https://img.shields.io/badge/Tests-12%2F12%20Passing-22c55e.svg?style=flat-square" alt="Tests Passing"/>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README_CN.md">简体中文</a> · <a href="#live-demo--style-gallery">Live Demo</a> · <a href="#quick-install--starter-prompts">Quick Install</a> · <a href="#system-architecture">Architecture</a> · <a href="ROADMAP.md">Roadmap</a> · <a href="docs/file-guide.md">File Guide</a>
</p>

---

## Overview

**Cat Story Director** (`directing-cat-stories`) turns a single natural-language idea into a complete AI cat short drama ready for TikTok, YouTube Shorts, Instagram Reels, Douyin, or YouTube (`9:16` vertical `1080×1920` default, plus `16:9` widescreen `1920×1080` and `24/30 FPS`).

**Zero extra API keys · Zero `pip install` · 3 Interactive Director Gates · `6×6×5 = 180` Modular Combos (All 5 Core Narrative Modes Complete) · Native Flow Audio + Narration, Multi-Character Dialogue, Hybrid Voice & Pure Silent ASMR Foley + BYO Custom Dubbing · `9:16` & `16:9 @ 24/30 FPS` · Optional Cinema BGM · Bilingual ASS or Pure 0-Subtitle Global Masters.**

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

---

<table>
  <tr>
    <td width="290" align="center" valign="top">
      <img src="docs/demo_v02_preview.gif" alt="V0.2 Clay Comedy Demo 5.45s Highlight Preview GIF" width="260" /><br/>
      <sub><b>Verified V0.2 Premiere Cut (5.45s Loop)</b><br/><i>Chef Orange's 5-Star Instant Noodles</i></sub>
    </td>
    <td valign="top">
      <h3>Verified V0.2 End-to-End Production Report</h3>
      <p>Second verified short drama showcasing V0.2's new claymation visual style, slapstick comedy arc, and English deadpan documentary narration. Reproducible configs live in <a href="examples/chef-orange-noodles/"><code>examples/chef-orange-noodles/</code></a>:</p>
      <ul>
        <li><b>Modules Loaded</b>: <code>A2</code> Clay Animation + <code>S2</code> Comedy &amp; Daily Antics + <code>N2</code> Narrated Storytelling (English default)</li>
        <li><b>Clay Character Bible &amp; Frames</b>: Built-in Nano Banana generated 2 locked plasticine puppet states (Clean Chef + Post-Explosion Soot &amp; Ear-Noodle State preserving right-ear cream notch &amp; thumbprint texture) + 7 vertical <code>9:16</code> stop-motion diorama frames</li>
        <li><b>English Narrated Audio-Video</b>: Google Flow <code>Veo 3.1 - Lite</code> (<code>720p</code> · <code>6s</code> · <code>x1</code>) rendered all 7 stereo 48kHz English narrated clips (<b>35 Flow credits total</b>, 7/7 first-try zero errors, verified 7/7 verbatim English line sync with zero competing Flow music)</li>
        <li><b>Full-Length Comedy BGM</b>: <code>59.8s</code> Google Lyria playful instrumental score (<i>The Copper Pot Shuffle</i>) mixed via <code>compose_video.py</code> (EBU R128 loudnorm, fade-in/out, <code>0.55×</code> narration ducking, measured <code>-19.9 dB</code> mean / <code>-0.9 dB</code> peak)</li>
        <li><b>Deliverables</b>: <code>42.1s</code> <code>1080×1920 @ 30 FPS</code> bilingual MP4 + clean master MP4 + SRT/ASS + cover + publishing pack + offline HTML workbench (including <code>prompts/narration_manifest.json</code> for BYO custom dubbing)</li>
      </ul>
    </td>
  </tr>
</table>

### V0.2 Clay Puppet Consistency & English Narration Subtitle Wall

<p align="center">
  <img src="docs/demo_v02_showcase.jpg" alt="V0.2 Clay Character States and Burned Bilingual Final Cut Showcase" width="100%" />
</p>
<p align="center"><sub>Top: 2 locked Nano Banana clay puppet states (Clean · Soot &amp; Ear-Noodle) + 2 storyboard frames ｜ Bottom: Real exported V0.2 final frames with burned Chinese + English subtitles</sub></p>

---

<table>
  <tr>
    <td width="380" align="center" valign="top">
      <img src="docs/demo_v03_preview.gif" alt="V0.3 Cozy Watercolor 16:9 Demo 5.45s Highlight Preview GIF" width="360" /><br/>
      <sub><b>Verified V0.3 Premiere Cut (16:9 · 24 FPS · 5.45s Loop)</b><br/><i>The Intern Who Logged Off at Six</i></sub>
    </td>
    <td valign="top">
      <h3>Verified V0.3 End-to-End Production Report (<code>16:9</code> Widescreen Cinema)</h3>
      <p>Third verified short film showcasing V0.3's hand-painted watercolor style, relatable workplace anti-overtime reversal, and 3-character English shot-reverse-shot dialogue in <code>16:9</code> <code>24 FPS</code> cinema format. Reproducible configs live in <a href="examples/logged-off-at-six/"><code>examples/logged-off-at-six/</code></a>:</p>
      <ul>
        <li><b>Modules Loaded</b>: <code>A3</code> Cozy Illustration + <code>S3</code> Workplace Story + <code>N3</code> Dialogue Story (English multi-character default)</li>
        <li><b>Watercolor Cast &amp; Widescreen Frames</b>: Built-in Nano Banana generated 3 locked storybook portraits (Intern Miso · Director Percy · Client Clara) with distinct voice profiles + 7 <code>16:9</code> watercolor frames (including next-morning sleepless Percy &amp; 3-cat ensemble finale)</li>
        <li><b>Multi-Character English Dialogue</b>: Google Flow <code>Veo 3.1 - Lite</code> (<code>16:9</code> · <code>720p</code> · <code>6s</code> · <code>x1</code>) rendered all 7 stereo 48kHz dialogue clips (<b>35 Flow credits total</b>, verified 7/7 verbatim English speech sync across 3 distinct character voices with zero 3D drift)</li>
        <li><b>Cozy Lo-Fi Jazz BGM &amp; Transitions</b>: <code>60.1s</code> Google Lyria instrumental score (<i>Notebook Sketches</i>) mixed via <code>compose_video.py</code> with <code>soft_dip</code> overnight transition, EBU R128 loudnorm, and dialogue ducking (measured <code>-20.0 dB</code> mean / <code>-0.8 dB</code> peak)</li>
        <li><b>Deliverables</b>: <code>42.1s</code> <code>1920×1080 @ 24 FPS</code> bilingual MP4 + clean master MP4 + SRT/ASS + cover + publishing pack + offline HTML workbench (including multi-voice <code>prompts/dialogue_manifest.json</code> for BYO custom dubbing)</li>
      </ul>
    </td>
  </tr>
</table>

### V0.3 Watercolor Character Consistency & `16:9` Dialogue Subtitle Wall

<p align="center">
  <img src="docs/demo_v03_showcase.jpg" alt="V0.3 Cozy Watercolor Cast and Burned 16:9 Bilingual Final Cut Showcase" width="100%" />
</p>
<p align="center"><sub>Top: 3 locked Nano Banana watercolor portraits (Intern Miso · Director Percy · Client Clara) ｜ Bottom: Real exported <code>16:9 @ 24 FPS</code> final frames with burned Chinese + English subtitles</sub></p>

---

<table>
  <tr>
    <td width="290" align="center" valign="top">
      <img src="docs/demo_v04_preview.gif" alt="V0.4 16-Bit Pixel Christmas Demo 5.4s Highlight Preview GIF" width="260" /><br/>
      <sub><b>Verified V0.4 Premiere Cut (9:16 · 24 FPS · 5.4s Loop)</b><br/><i>The Last Christmas Parcel</i></sub>
    </td>
    <td valign="top">
      <h3>Verified V0.4 End-to-End Production Report (<code>16-Bit Pixel</code> Christmas Special)</h3>
      <p>Fourth verified short drama showcasing V0.4's retro 16-bit pixel art cinema, heartwarming Christmas twist, and hybrid narrator-plus-dialogue storytelling. Reproducible configs live in <a href="examples/christmas-pixel-parcel/"><code>examples/christmas-pixel-parcel/</code></a>:</p>
      <ul>
        <li><b>Modules Loaded</b>: <code>A4</code> Pixel Art (16-Bit) + <code>S4</code> Holiday Special (Christmas) + <code>N4</code> Hybrid Story (English narrator framing + character dialogue climax)</li>
        <li><b>16-Bit Pixel Cast &amp; Frames</b>: Built-in Nano Banana generated 2 locked SNES-grade pixel portraits (Kitten Pip · Baker Arthur) + 7 vertical <code>9:16</code> pixel frames (bookending the exact same snowy corner bakery exterior in <code>shot_01</code> and <code>shot_07</code>)</li>
        <li><b>Hybrid English Audio-Video</b>: Google Flow <code>Veo 3.1 - Lite</code> (<code>9:16</code> · <code>720p</code> · <code>6s</code> · <code>x1</code>) rendered all 7 stereo 48kHz clips (<b>35 Flow credits total</b>, 7/7 first-try zero errors, verified 7/7 verbatim English sync across Narrator, Arthur, and Pip with crisp 16-bit pixel retention)</li>
        <li><b>Holiday Music-Box BGM</b>: <code>60.1s</code> Google Lyria pure instrumental Christmas score (<i>The Unopened Gift</i>) mixed via <code>compose_video.py</code> (EBU R128 loudnorm, fade-in/out, voice ducking, measured <code>-19.8 dB</code> mean / <code>-1.1 dB</code> peak)</li>
        <li><b>Deliverables</b>: <code>42.1s</code> <code>1080×1920 @ 24 FPS</code> bilingual MP4 + clean master MP4 + SRT/ASS + cover + publishing pack + offline HTML workbench (including multi-role <code>prompts/hybrid_voice_manifest.json</code> for BYO custom dubbing)</li>
      </ul>
    </td>
  </tr>
</table>

### V0.4 16-Bit Pixel Consistency & Hybrid Voice Subtitle Wall

<p align="center">
  <img src="docs/demo_v04_showcase.jpg" alt="V0.4 16-Bit Pixel Cast and Burned Bilingual Final Cut Showcase" width="100%" />
</p>
<p align="center"><sub>Top: 2 locked Nano Banana 16-bit pixel portraits (Kitten Pip · Baker Arthur) + 2 storyboard frames ｜ Bottom: Real exported V0.4 final frames with burned Chinese + English subtitles</sub></p>

---

<table>
  <tr>
    <td width="380" align="center" valign="top">
      <img src="docs/demo_v05_preview.gif" alt="V0.5 Paper Cutout Shadow-Box 16:9 Demo 5.5s Highlight Preview GIF" width="360" /><br/>
      <sub><b>Verified V0.5 Premiere Cut (16:9 · 24 FPS · 5.5s Loop · 0 Subtitles)</b><br/><i>The Scrap-Paper Tailor</i></sub>
    </td>
    <td valign="top">
      <h3>Verified V0.5 End-to-End Production Report (<code>16:9</code> Backlit Paper-Cutout Silent Cinema)</h3>
      <p>Fifth verified short film showcasing V0.5's handcrafted multi-layered backlit shadow-box paper cutout style, underdog triumph arc, and borderless pure silent visual storytelling (completing all 5 core narrative modes <code>N1</code>–<code>N5</code>). Reproducible configs live in <a href="examples/scrap-paper-tailor/"><code>examples/scrap-paper-tailor/</code></a>:</p>
      <ul>
        <li><b>Modules Loaded</b>: <code>A5</code> Paper Cutout (Shadow-Box Diorama) + <code>S5</code> Underdog Story + <code>N5</code> Silent Visual Story (0 spoken words, 0 subtitles default)</li>
        <li><b>Cardstock Cast &amp; Widescreen Frames</b>: Built-in Nano Banana generated 2 locked layered cardstock portraits (Tailor Kip · Director Blanche) + 7 full-bleed <code>16:9</code> shadow-box frames (<b>9/9 first-try verified</b>, zero outer mat borders, zero text on the Golden Scissors emblem)</li>
        <li><b>Pure Tactile ASMR Foley Clips</b>: Google Flow <code>Veo 3.1 - Lite</code> (<code>16:9</code> · <code>720p</code> · <code>6s</code> · <code>x1</code>) rendered all 7 stereo 48kHz Foley clips (<b>35 Flow credits total</b>, 7/7 first-try zero errors: crisp atelier paper rustle, rainy door latch, rhythmic golden scissor snips, blackout relay clicks, brass toggle switch + awe crowd gasp, and warm curtain-call applause with zero unintended speech)</li>
        <li><b>Sweeping Shadow-Box Orchestral Score</b>: <code>59.95s</code> Google Lyria pure instrumental orchestral score (<i>The Clockmaker's Quiet Hours</i>) mixed full-dynamics via <code>compose_video.py</code> with <code>soft_dip</code> scene transitions and broadcast <code>-1.0 dB</code> true-peak limiting (measured <code>-19.0 dB</code> mean / <code>-0.9 dB</code> peak at <code>48 kHz</code>)</li>
        <li><b>Deliverables</b>: <code>42.2s</code> <code>1920×1080 @ 24 FPS</code> pure global silent master MP4 (<code>output/final_clean.mp4</code>) + cover + publishing pack + offline HTML workbench (including <code>prompts/foley_cuesheet.txt</code> &amp; <code>#silent</code> Foley workbench)</li>
      </ul>
    </td>
  </tr>
</table>

### V0.5 Paper-Cutout Cast Consistency & `16:9` Silent Cinema Wall

<p align="center">
  <img src="docs/demo_v05_showcase.jpg" alt="V0.5 Paper Cutout Shadow-Box Cast and 16:9 Silent Final Cut Showcase" width="100%" />
</p>
<p align="center"><sub>Top: 2 locked Nano Banana shadow-box portraits (Tailor Kip · Director Blanche) + Midnight Starlight Coat craft frame ｜ Bottom: Real exported V0.5 <code>16:9 @ 24 FPS</code> pure 0-subtitle silent cinema frames</sub></p>

---

<table>
  <tr>
    <td width="380" align="center" valign="top">
      <img src="docs/demo_v06_preview.gif" alt="V0.6 Chinese Ink Wash 16:9 Mystery Demo 5.6s Highlight Preview GIF" width="360" /><br/>
      <sub><b>Verified V0.6 Premiere Cut (16:9 · 24 FPS · 5.6s Loop · Warm Gold Subtitles)</b><br/><i>The Vermilion Seal</i></sub>
    </td>
    <td valign="top">
      <h3>Verified V0.6 End-to-End Production Report (<code>16:9</code> Chinese Ink-Wash Mystery Twist)</h3>
      <p>Sixth verified short film showcasing V0.6's traditional Chinese xieyi ink-wash aesthetic (Shanghai Animation Studio brushwork on raw xuan paper) and fair-play locked-room plot twist paired with existing <code>N3</code> multi-character English dialogue. Reproducible configs live in <a href="examples/vermilion-seal/"><code>examples/vermilion-seal/</code></a>:</p>
      <ul>
        <li><b>Modules Loaded</b>: <code>A6</code> Chinese Ink Wash (Xieyi Shuimo) + <code>S6</code> Mystery &amp; Plot Twist + <code>N3</code> Dialogue Story (English shot-reverse-shot + <code>warm_gold</code> bilingual subtitles)</li>
        <li><b>Xuan-Paper Cast &amp; Clue Continuity</b>: Built-in Nano Banana generated 2 locked sumi ink-wash portraits (Inspector Mo · Master Qing) + 7 full-bleed <code>16:9</code> frames (<b>9/9 visual pass</b>, planting the chipped-claw vermilion pawprint in <code>shot_01</code>, matching Mo's chipped left claw &amp; wet red cuff stain in <code>shot_05</code>, and keeping the ink-plum fan &amp; golden medallion 100% text-free)</li>
        <li><b>2-Character Detective Dialogue</b>: Google Flow <code>Veo 3.1 - Lite</code> (<code>16:9</code> · <code>720p</code> · <code>6s</code> · <code>x1</code>) rendered all 7 stereo 48kHz clips (<b>40 Flow credits total</b>, 1 clean retry on <code>shot_06</code>; listen-verified 7/7 verbatim English sync across Mo's deep British baritone &amp; Qing's smooth velvet tenor with zero 3D drift and zero competing Flow music)</li>
        <li><b>Guqin / Xiao / Erhu Suspense Score</b>: <code>60.05s</code> Google Lyria pure instrumental Chinese mystery score (<i>Bamboo and Bitter Ink</i>) mixed via <code>compose_video.py</code> with <code>0.55×</code> dialogue ducking and broadcast <code>-1.0 dB</code> true-peak limiting (measured <code>-19.1 dB</code> mean / <code>-0.9 dB</code> peak at <code>48 kHz</code>)</li>
        <li><b>Deliverables</b>: <code>42.2s</code> <code>1920×1080 @ 24 FPS</code> <code>warm_gold</code> bilingual MP4 + clean master MP4 + SRT/ASS + cover + publishing pack + offline HTML workbench (including <code>prompts/dialogue_manifest.json</code> for BYO custom dubbing)</li>
      </ul>
    </td>
  </tr>
</table>

### V0.6 Chinese Ink-Wash Consistency & `16:9` Mystery Subtitle Wall

<p align="center">
  <img src="docs/demo_v06_showcase.jpg" alt="V0.6 Chinese Ink Wash Cast and Burned 16:9 Warm Gold Bilingual Final Cut Showcase" width="100%" />
</p>
<p align="center"><sub>Top: 2 locked Nano Banana xieyi ink-wash portraits (Inspector Mo · Master Qing) + Macro Chipped-Claw Clue Proof ｜ Bottom: Real exported V0.6 <code>16:9 @ 24 FPS</code> frames with burned <code>warm_gold</code> Chinese + English subtitles</sub></p>

### Style & Module Gallery (V0.6 · `6 × 6 × 5 = 180` Mix-and-Match Combinations)

> We follow a **strict no-spoiler release policy**: each new visual style, story type, or narrative mode is added to the gallery only after a real end-to-end demo is verified. Because all three dimensions are decoupled, `A1`–`A6`, `S1`–`S6`, and `N1`–`N5` (all 5 core narrative modes complete) freely cross-combine into **180 verified combinations** (e.g., `A6 + S1 + N5` silent Chinese ink-wash family drama or `A4 + S6 + N4` 16-bit pixel detective thriller).

| Module Combo | Visual Style | Story Type | Narrative Mode | Status | Verified Demo |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **`A1 + S1 + N1`** | `A1` Cinematic Photorealistic Cats | `S1` Family Drama & Emotional Twist | `N1` Visual-First Storytelling | **V0.1 Verified** | [examples/he-left-his-family/](examples/he-left-his-family/) |
| **`A2 + S2 + N2`** | `A2` Clay Animation (Stop-Motion) | `S2` Comedy & Daily Antics | `N2` Narrated Storytelling (English default + BYO dubbing) | **V0.2 Verified** | [examples/chef-orange-noodles/](examples/chef-orange-noodles/) |
| **`A3 + S3 + N3`** | `A3` Cozy Illustration (Watercolor) | `S3` Workplace Story | `N3` Dialogue Story (Multi-Character English + BYO multi-voice) | **V0.3 Verified** | [examples/logged-off-at-six/](examples/logged-off-at-six/) |
| **`A4 + S4 + N4`** | `A4` Pixel Art (16-Bit Retro) | `S4` Holiday Special (Christmas) | `N4` Hybrid Story (Narrator + Dialogue + BYO multi-role) | **V0.4 Verified** | [examples/christmas-pixel-parcel/](examples/christmas-pixel-parcel/) |
| **`A5 + S5 + N5`** | `A5` Paper Cutout (Backlit Shadow-Box) | `S5` Underdog Story | `N5` Silent Visual Story (0 Speech · Tactile Foley · 0-Subtitle Master) | **V0.5 Verified** | [examples/scrap-paper-tailor/](examples/scrap-paper-tailor/) |
| **`A6 + S6 + N3`** | `A6` Chinese Ink Wash (Xieyi Shuimo) | `S6` Mystery & Plot Twist | `N3` Dialogue Story (2-Character Detective Duel + `warm_gold` Subs) | **V0.6 Verified** | [examples/vermilion-seal/](examples/vermilion-seal/) |
| *Cross-Combos* | `A1` / `A2` / `A3` / `A4` / `A5` / `A6` | `S1` / `S2` / `S3` / `S4` / `S5` / `S6` | `N1` / `N2` / `N3` / `N4` / `N5` | **Supported (`180` combos)** | Select any mix at Gate 1 |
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

# 3. Create a V0.2 Clay Animation Comedy with deadpan English narration
Make a 45-second vertical Clay Animation (A2) comedy short (S2) with deadpan English documentary narration (N2) about an overly dramatic orange cat chef cooking instant noodles like a Michelin dish.

# 4. Create a V0.3 16:9 24 FPS Watercolor Workplace Drama with multi-character English dialogue
Make a 42-second 16:9 widescreen 24 FPS Cozy Illustration (A3) workplace story (S3) with multi-character English dialogue (N3) about a calm intern cat who logs off at six sharp and outshines her overtime-obsessed boss.

# 5. Create a V0.4 16-bit Pixel Art Christmas Special with hybrid English narration + dialogue
Make a 42-second 9:16 vertical 24 FPS 16-bit Pixel Art (A4) Christmas holiday special (S4) with hybrid English narration and character dialogue (N4) about a shivering kitten returning a grumpy baker cat's lost shop key on Christmas Eve.

# 6. Create a V0.5 16:9 24 FPS Backlit Paper-Cutout Underdog Silent Short (0 subtitles, global cinema)
Make a 42-second 16:9 widescreen 24 FPS Paper Cutout shadow-box (A5) underdog triumph story (S5) using pure Silent Visual Storytelling (N5, zero dialogue, zero subtitles, tactile ASMR Foley + orchestral score) about a poor scrap-paper tailor cat whose backlit starlight coat saves a blacked-out fashion showcase.

# 7. Create a V0.6 16:9 24 FPS Chinese Ink-Wash Locked-Room Mystery Twist with English Dialogue
Make a 42-second 16:9 widescreen 24 FPS Chinese Ink Wash (A6) mystery plot-twist thriller (S6) with multi-character English dialogue (N3) and warm_gold bilingual subtitles about a Song-dynasty constable cat accusing a scholar cat of stealing the jade seal, until a chipped-claw vermilion pawprint exposes the constable himself.

# 8. Resume / Single-shot fix / Zero-credit subtitle edit / Plug in your own custom dubbing
Resume my unfinished cat story project / Regenerate only shot_05 while keeping character identity locked / Switch subtitles to warm_gold Chinese-only and re-export / Mix my custom voiceover audio/narration.mp3 or audio/vo_shot_XX.wav into the final cut.
```

---

## System Architecture

### 4-Layer Connected Architecture

<p align="center">
  <img src="docs/architecture_en.jpg" alt="Cat Story Director System Architecture" width="100%" />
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
| **Gate 1: Brief & Format** | Visual / Story / Narrative Modules | `A1`–`A6` (Photorealistic / Clay / Watercolor / 16-Bit Pixel / Paper Cutout / Chinese Ink Wash); `S1`–`S6` (Family / Comedy / Workplace / Holiday / Underdog / Mystery Twist); `N1`–`N5` (Visual-First / Narrated / Dialogue / Hybrid / Silent Visual) — **`180` combos** |
| **Gate 1: Brief & Format** | Aspect Ratio & FPS | `9:16` vertical (`1080×1920`) / `16:9` widescreen (`1920×1080`); `30 FPS` / `24 FPS` cinema look |
| **Gate 1: Brief & Format** | Target Duration & Pacing | `55–60s` (`8–10` shots) / `42–45s` (`6–7` shots) / `30s` (`4–5` shots) / custom |
| **Gate 1: Brief & Format** | Dialogue & Narration Voice Plan | `N1`: `sparse`/`silent`; `N2`: English narrator (`narration_manifest.json`); `N3`: Multi-character English dialogue (`dialogue_manifest.json`); `N4`: Hybrid English narrator + dialogue (`hybrid_voice_manifest.json`); `N5`: **Pure Silent Visual** (0 speech, tactile ASMR Foley `prompts/foley_cuesheet.txt`, auto `subtitle_mode = "none"`) |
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
├── examples/
│   ├── he-left-his-family/             # V0.1 verified demo configs (A1 + S1 + N1, 9:16 30fps)
│   ├── chef-orange-noodles/            # V0.2 verified demo configs (A2 + S2 + N2, 9:16 30fps)
│   ├── logged-off-at-six/              # V0.3 verified demo configs (A3 + S3 + N3, 16:9 24fps)
│   ├── christmas-pixel-parcel/         # V0.4 verified demo configs (A4 + S4 + N4, 9:16 24fps)
│   ├── scrap-paper-tailor/             # V0.5 verified demo configs (A5 + S5 + N5, 16:9 24fps silent)
│   └── vermilion-seal/                 # V0.6 verified demo configs (A6 + S6 + N3, 16:9 24fps mystery)
├── tests/test_pipeline.py              # 12 end-to-end automated integration tests (unittest)
├── projects/<project_name>/            # Local per-drama workspaces (gitignored)
└── skills/directing-cat-stories/       # Core Antigravity Skill package
    ├── SKILL.md                        # Core director orchestrator entry point
    ├── references/                     # 10 on-demand stage manuals
    ├── styles/                         # Visual Style library (A1 · A2 · A3 · A4 · A5 · A6)
    ├── stories/                        # Story Type library (S1 · S2 · S3 · S4 · S5 · S6)
    ├── narratives/                     # Narrative Mode library (N1 · N2 · N3 · N4 · N5)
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
   - *(Optional · `N2`/`N3`/`N4` BYO Custom Dubbing · `N5` Silent Foley)* Open the **Narration** (`N2`), **Dialogue** (`N3`), **Hybrid Voice** (`N4`), or **Silent Foley Cue** (`N5`, exporting `prompts/foley_cuesheet.txt`) workbench card in `storyboard.html` (or read `prompts/*_manifest.json`), plug in your own custom dubbing via `audio/narration.mp3` or per-shot `audio/vo_shot_01.wav`–`vo_shot_XX.wav`, and `export_project.py` automatically mixes 3 stems with broadcast `-1.0 dB` true-peak limiting. Use `--mute-clip-audio` if replacing already-spoken Flow clips.
4. **One-Command Export & Tests**:

```bash
# Full export (compose + loudnorm + optional BGM/voiceover 3-stem mix + subtitles + cover + validation)
python skills/directing-cat-stories/scripts/export_project.py projects/<name>

# Replace narration/dialogue with your own custom voiceover track(s) (0 Flow credits)
python skills/directing-cat-stories/scripts/export_project.py projects/<name> --narration audio/narration.mp3 --mute-clip-audio

# Instant subtitle-only re-burn on top of final_clean.mp4 (0 Flow credits)
python skills/directing-cat-stories/scripts/export_project.py projects/<name> --only-subtitles

# Run all 12 automated integration tests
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
