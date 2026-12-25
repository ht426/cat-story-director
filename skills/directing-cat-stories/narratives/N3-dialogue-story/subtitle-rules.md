# N3 Dialogue Story — Bilingual Subtitle Rules

- **Verbatim Dialogue Sync**: Every spoken line MUST match the actual realized audio verbatim. Listen to every Flow clip (or custom `vo_shot_XX.*` track) before final export and adjust `subtitle_en` / `subtitle_zh` if a word differs.
- **Natural Idiomatic Bilingual Translation**:
  - Top line (`ZhLine`): Crisp, colloquial Simplified Chinese capturing the character's personality and workplace tone (e.g., pompous boss snark vs calm intern poise).
  - Bottom line (`EnLine`): Exact verbatim English line spoken on screen.
- **No Cluttered Speaker Prefixes**: Because `N3` uses clear `1 Speaker Per Shot` visual framing, do NOT clutter cinema subtitles with ugly `[Boss]:` prefixes—the visual cut makes the speaker unmistakable.
- **Timing & Safe Margins**:
  - Start subtitle `0.15s` before or right on speech onset (`~0.35s–0.45s`), hold cleanly until `0.3s–0.5s` after the final word, and end at least `0.4s` before the shot cut.
  - Keep every line single-row and concise (`<= 18` Chinese chars, `<= 52` English chars in `16:9`; `<= 16` Chinese / `<= 44` English in `9:16`).
