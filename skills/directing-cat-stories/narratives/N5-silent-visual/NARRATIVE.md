# Narrative Mode N5 — Silent Visual Story (`纯无对白视觉叙事`)

## Core Philosophy
Pure, borderless, **zero-dialogue, zero-narration visual cinema** inspired by *Wall-E*'s opening act, Chaplin, and classic Pixar/Ghibli wordless shorts. By removing every spoken word and subtitle barrier, a single `N5` master film speaks instantaneously to audiences in Tokyo, New York, Paris, São Paulo, and Shanghai alike—carrying 100% of its storytelling through unmistakable silhouette acting, lighting shifts, tactile ASMR Foley, and a sweeping full-dynamics instrumental cinema score.

## Core Rules (Verified for `Veo 3.1 - Lite` & Global Silent Masters)
1. **Strict Zero-Speech Architecture**:
   - Every shot MUST keep `"dialogue": null`, `"narration": null`, `"subtitle_zh": ""`, and `"subtitle_en": ""`.
   - Zero lip-sync risk, zero voice-consistency drift, zero language localization cost—100% Flow clip usability on visual acting & clean Foley alone.
2. **Tactile ASMR Foley First (`flow_native`)**:
   - Let Google Flow focus its entire native audio capacity on razor-sharp, atmospheric physical Foley (scissor snips through cardstock, paper rustle, soft rain tapping, tiny brass switch click, quiet gasps, warm crowd applause) while explicitly locking out ALL speech, narration, singing, and background music inside each shot clip.
   - `render_storyboard.py` auto-exports `prompts/foley_cuesheet.txt` plus a dedicated **N5 Silent Visual & Foley Cue Workbench** (`#silent`) inside `storyboard.html` so creators can also layer or swap custom Foley stems effortlessly.
3. **Sweeping Full-Dynamics Instrumental Score**:
   - Because there is zero speech to duck around, the full-length instrumental BGM (`audio/bgm_lyria.mp3` or `audio/bgm.mp3`) becomes the emotional co-director—mixed prominently (`audio.bgm_volume = 0.34–0.40`, no speech ducking needed) to swell organically from fragile rainy melancholy through rhythmic crafting momentum into an unforgettable orchestral bloom.
4. **Pure Clean Cinema Export (`subtitle_mode = "none"` Default)**:
   - `init_project.py --narrative N5` automatically defaults to `audio.dialogue_mode = "silent"`, `subtitles.mode = "none"`, and `subtitles.enabled = false`, delivering a crisp, uncluttered `output/final_clean.mp4` pure cinema master (creators can still opt into `--subtitle-mode bilingual` if they want poetic title cards).
