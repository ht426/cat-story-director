# N1 Subtitle Rules (Bilingual Default)

1. **Dialogue Fidelity**: Whenever a shot contains spoken dialogue, both `subtitle_zh` and `subtitle_en` must accurately reflect the actual spoken words in the generated Flow clip.
2. **Sparse Emotional Subtitles**: On silent/non-dialogue shots, include short narrative captions **only** when they clarify a time skip, hidden thought, or emotional turn—leave pure visual breathing shots without subtitles when the image speaks loudly on its own.
3. **Never Redundantly Narrate**: Avoid writing `"他打开了门"` while the viewer is literally watching him open the door. Write the subtext instead (`"十六年后，那扇门再次被推开。"` / `"Sixteen years later, the door opened again."`).
4. **Concise Mobile Cadence**: Keep each subtitle entry readable in 2.2–4.0 seconds, with Simplified Chinese on top (`ZhLine`) and natural idiomatic English below (`EnLine`).
