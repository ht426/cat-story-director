# Workflow & State Machine Reference

## Complete Stage Sequence & 3 Interactive Director Gates

1. `brief_confirmed` (**Director Gate 1** — `user_confirmed_brief: true`) — Confirm active creative modules (`A1`/`A2` visual style, `S1`/`S2` story type, `N1`/`N2` narrative mode), aspect ratio (`9:16` vs `16:9`), frame rate (`30` vs `24 FPS`), target duration (`35–60s`), dialogue/narration strategy (`sparse`/`silent`/`narrated`, plus `flow_native` vs `voiceover_track` for `N2`), subtitle mode & style preset (`bilingual`/`zh`/`en`/`none`; `cinema`/`warm_gold`/`compact`), and optional BGM preference.
2. `initialized` — Project folder, `project.json`, starter files created (`init_project.py` with confirmed flags).
3. `story_drafted` — Offer 2–3 tone/twist directions if starting from a broad theme, then author `story.md` and `character_bible.json`.
4. `story_confirmed` (**Director Gate 2** — `user_confirmed_story: true`) — User explicitly approves the script, duration pacing, emotional twist, key dialogue (or silent beats), and Character Bible before writing the full shot-by-shot storyboard.
5. `storyboard_ready` — `storyboard.json` validated (`validate_config.py`), `storyboard.md`, `storyboard.html`, and `prompts/*.txt` generated (`render_storyboard.py`).
6. `plan_confirmed` (**Director Gate 3** — `user_confirmed_plan: true`) — User explicitly approves the per-shot timing table, `storyboard.html`, Flow mode (`manual` vs `browser` hybrid), cut style (`hard_cut` vs `soft_dip`), and cover strategy (`extract_frame` vs `ai_poster`) before bulk image or Flow credit spend.
7. `characters_ready` — Primary and supporting character references generated via `image-generator` and visually verified.
8. `frames_ready` — All storyboard frames generated via `image-generator` (reusing confirmed character refs) and marked `image_approved`.
9. `clips_ready` — All Google Flow native audio-video clips saved in `clips/<shot_id>.mp4`, verified by `validate_assets.py` and `inspect_audio.py`, and marked `video_approved`.
10. `subtitles_verified` — Final spoken dialogue & narrative subtitles checked against actual clip audio and finalized timeline.
11. `exported` — `output/final_clean.mp4`, `output/final_bilingual.mp4`, `subtitles/*.srt|ass`, `output/cover.png`, and `output/publishing.md` exported and validated (`validate_video.py`).
12. `completed` — Final visual & quality checklist passed in `quality_report.json`.

## Per-Shot Lifecycle Statuses

Every shot in `storyboard.json` tracks an explicit `status`:

| Status | Meaning |
| :--- | :--- |
| `planned` | Written in storyboard; no image generated yet |
| `image_pending` | Queued or retrying after a transient image-generation error |
| `image_generated` | Frame saved in `frames/`; awaiting visual QC |
| `image_approved` | Passed visual QC; ready for Google Flow |
| `video_pending` | Prompt prepared for Google Flow; awaiting clip file |
| `video_generated` | Clip saved in `clips/`; awaiting audio/visual QC |
| `video_approved` | Passed video & audio QC; ready for final edit |
| `rejected` | Failed QC; requires targeted regeneration with recorded reason |
| `completed` | Included in verified final export |

## Resumption & Single-Shot Regeneration

- **Resume from breakpoint**: Run `validate_assets.py <project_dir> --sync-state`, inspect `project.json["state"]`, and continue strictly from the first incomplete shot or stage.
- **Protect approved assets**: Never overwrite or regenerate shots already marked `image_approved`, `video_approved`, or `completed` unless the user explicitly targets that shot ID (e.g., *"Regenerate shot_05"*).
- **Single-shot image fix**: Update the shot's `image_prompt` or `notes`, set status to `image_pending`, run `image-generator` with the same confirmed character reference(s), inspect visually, mark `image_approved`, and re-run `render_storyboard.py`.
- **Single-shot video fix**: Replace `clips/<shot_id>.mp4`, run `validate_assets.py --sync-state` + `inspect_audio.py`, then re-run `export_project.py` (never regenerate untouched shots).
- **Subtitle-only fix**: Edit subtitles in `storyboard.json` and run `export_project.py <project_dir> --only-subtitles` — reuses `output/final_clean.mp4` directly with zero recomposition or video regeneration.
