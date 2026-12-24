# Storyboard Engine & HTML Workbench Reference

## 1. Shot Design Principles

- Aim for **6–10 shots** for a 45–60 second vertical short drama (average 5–8 seconds per shot, aligned with Google Flow model clip lengths).
- Every shot MUST advance the story—no filler establishing shots or repetitive reaction beats.
- Design for **9:16 vertical framing (`1080x1920`)**:
  - Keep faces, eyes, and key props in the **middle 55% safe zone** (avoid top 12% platform header overlay and bottom 25% TikTok/Shorts caption + bilingual subtitle zone).
  - Leave clear motion room in the direction characters walk, turn, or reach.

## 2. Required Per-Shot Fields (`storyboard.json`)

Each entry in `storyboard.json["shots"]` includes:
- `scene_id`, `shot_id` (e.g., `shot_01`), `title`, `story_beat` (`hook | conflict | struggle | twist | payoff`), `narrative_purpose`, `estimated_duration_sec`
- `characters` (list of `character_id`), `character_states` (age/outfit/emotion per character), `location`, `prop_states`
- `action`, `expression`
- `shot_size`, `camera_angle`, `camera_movement`, `lighting`, `color_palette`, `composition`
- `image_prompt`, `video_prompt`, `audio_direction`, `dialogue` (`{speaker, language, text, timing}` or `null`)
- `subtitle_zh`, `subtitle_en`, `subtitle_start_offset_sec`, `subtitle_end_offset_sec` (offsets within the shot, recalculated onto exact global timestamps by `generate_subtitles.py`)
- `prev_shot_end_state`, `next_shot_continuity`
- `status`, `frame_file`, `clip_file`, `trim_start`, `trim_end`, `notes`

## 3. HTML Storyboard Workbench (`storyboard.html`)

Running `render_storyboard.py <project_dir>` generates:
- `storyboard.md` — Clean Markdown overview for code review or GitHub.
- `prompts/<shot_id>_image.txt`, `prompts/<shot_id>_video.txt`, and `prompts/bgm_score.txt` — Plain-text per-shot prompts plus a story-tailored optional full-length instrumental BGM prompt.
- `storyboard.html` — Lightweight, self-contained local workbench (zero external CDNs, zero backend server) enabling the user to:
  - Read the complete story and browse Character Bible reference portraits,
  - Copy the optional full-length BGM prompt (`Copy BGM Prompt`) and preview any saved `audio/bgm.*` track inline,
  - Filter shots by status (`All`, `Pending Image`, `Pending Video`, `Approved`, `Rejected`),
  - Inspect each shot's generated frame image and preview completed MP4 clips inline,
  - Copy Image or Video prompts with a single click (`Copy Video Prompt`),
  - See exact Flow Manual Mode save paths (`clips/shot_01.mp4`) and live QC results.

Always re-run `render_storyboard.py <project_dir>` after generating images, adding clips, or updating quality reports so the HTML workbench stays synchronized with disk.
