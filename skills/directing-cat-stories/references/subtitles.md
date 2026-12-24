# Bilingual Subtitle Engine Reference

All V0.1 short dramas default to **bilingual Simplified Chinese + English subtitles** authored by Gemini and burned during FFmpeg post-production (never baked by image or video models).

## 1. Supported Subtitle Modes & Style Presets

- **Modes (`subtitles.mode`)**:
  - `bilingual` *(default)*: Simplified Chinese on top, natural English below (`output/final_bilingual.mp4`).
  - `zh`: Simplified Chinese only (`output/final_zh.mp4`).
  - `en`: English only (`output/final_en.mp4`).
  - `none`: Clean video only (`output/final_clean.mp4`, skipping subtitle generation & burning).
- **Style Presets (`subtitles.style_preset`)**:
  - `cinema` *(default)*: Pure white Chinese (`&H00FFFFFF`) + soft off-white English (`&H00EAEAEA`) with crisp dark outline & shadow.
  - `warm_gold`: Warm champagne gold Chinese (`&H00B8E2FF`) + warm off-white English (`&H00E8F1F8`) for atmospheric night/emotional dramas.
  - `compact`: Same clean cinema palette scaled to `0.85×` font size to maximize unobstructed frame space.

`export_project.py` always preserves `output/final_clean.mp4` alongside the selected subtitle export so changing modes or presets via `--only-subtitles` never regenerates video.

## 2. Content & Verification Rules

- **Spoken dialogue shots**: Subtitles MUST match the **actual audio** generated in `clips/<shot_id>.mp4`. If generated speech differs slightly from the draft script, update `subtitle_zh` and `subtitle_en` in `storyboard.json` before burning. If audio transcription is ambiguous, ask the user to confirm the exact spoken line.
- **Visual-only shots**: Add short, emotionally resonant narrative lines only when they heighten subtext or time-skip clarity—never narrate obvious actions the viewer already sees, and leave silent breathing shots without subtitles when appropriate.
- **Translation quality**:
  - Simplified Chinese (`zh-CN`), concise and emotionally natural.
  - Natural idiomatic English—never stiff word-for-word literal translation.
  - Keep lines short enough to read comfortably in 2–4 seconds on mobile (`<= 18` Chinese characters / `<= 52` English characters per line).

## 3. Visual Styling & Safe Area (`1080x1920` Vertical)

Verified on Windows, macOS, and Linux via FFmpeg `libass` (`ass` filter):
- **Two distinct ASS styles** (`PlayResX: 1080`, `PlayResY: 1920`):
  - `ZhLine`: Top line, sans-serif CJK font (`Microsoft YaHei` on Windows, `PingFang SC` on macOS, `Noto Sans CJK SC` on Linux), `54pt`, **Bold**, pure white (`&H00FFFFFF`), dark outline (`3px`, `&H00101010`), subtle drop shadow (`1.5px`), bottom-center aligned (`Alignment=2`), `MarginV=320`.
  - `EnLine`: Bottom line, clean sans-serif (`Arial` / `Helvetica Neue` / `Noto Sans`), `36pt`, regular weight, soft off-white (`&H00EAEAEA`), dark outline (`2.5px`), shadow (`1.5px`), bottom-center aligned (`Alignment=2`), `MarginV=260`.
- **Platform Safe Zone**: `MarginV=260–320` sits cleanly above TikTok / YouTube Shorts / Reels caption bars while keeping faces and hands unobstructed.
- **Exported files** (`subtitles/`):
  - `subtitles_zh.srt`
  - `subtitles_en.srt`
  - `subtitles_bilingual.srt`
  - `subtitles_bilingual.ass` (plus optional `subtitles_zh.ass` / `subtitles_en.ass`)
- **Windows Path Note**: `burn_subtitles.py` runs FFmpeg with `cwd=ass_path.parent` and `-vf ass=<filename>` so Windows drive colons (`D:\`) never break `libass` path parsing.
