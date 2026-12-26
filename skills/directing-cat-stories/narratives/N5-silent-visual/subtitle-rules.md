# N5 Silent Visual Story — Zero-Subtitle Cinema Rules

- **Default Clean Global Master (`subtitle_mode = "none"`)**: Pure silent visual storytelling needs ZERO subtitles—keeping the full cinema frame (`16:9` widescreen or `9:16` vertical) 100% unobstructed so viewers worldwide immerse directly in lighting, pantomime, and craft texture.
- **Pipeline Behavior**:
  - `init_project.py --narrative N5` automatically sets `subtitles.mode = "none"`, `subtitles.enabled = false`, and `subtitles.languages = []` unless the user explicitly passes `--subtitle-mode`.
  - Every shot in `storyboard.json` keeps `"dialogue": null`, `"narration": null`, `"subtitle_zh": ""`, and `"subtitle_en": ""`.
  - `export_project.py` skips subtitle burning cleanly (`gates.subtitles.status = "skipped"`) and delivers `output/final_clean.mp4` as the primary global cinema master.
- **Visual Clarity Replaces Subtitles**: Every dramatic turn must be legible on mute—use unmistakable prop close-ups, lighting color shifts, and expressive eye/ear reactions instead of explanatory text.
