# N2 Subtitle Rules (Narrated Bilingual Sync)

1. **Verbatim Spoken Match (English Default)**: Every narrated shot's English (`EnLine`) and Chinese (`ZhLine`) subtitles MUST stay faithful to the actual spoken English narrator line (or explicit Chinese narration when requested), while always keeping Simplified Chinese on top and natural idiomatic English below in `bilingual` mode.
2. **Concise Punchy Line Length**: Keep each `6s` shot's narration to `8–14` English words (and `12–22` Simplified Chinese characters in `subtitle_zh`) so the voiceover finishes comfortably inside `4.5s` with breathing room before the cut.
3. **Witty Idiomatic Localization**: Translate the **joke, irony, and tone**—not rigid literal dictionary words (e.g., `"减肥计划，大获全胜。"` -> `"The diet plan: an absolute triumph."`).
4. **Breathing Room on Pure Visual Beats**: If one shot is a pure silent freeze-frame gag (zero narration), leave subtitles empty so the visual reaction hits cleanly before the next narrated punchline.
5. **Tight Cut Margins**: Set `subtitle_start_offset_sec` to align with voice entry (`~0.3s`) and `subtitle_end_offset_sec` at least `0.4s` before the shot cut.
