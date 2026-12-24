# 5-Gate Quality Control Engine

Quality checks combine automated Python/FFprobe inspection, Gemini visual inspection (`read_file`), and user confirmation where subjective judgment or audio verification is needed. Never assume scripts alone catch visual defects.

## Gate 1 — Script & Storyboard QC
- [ ] First 1–3 seconds deliver an immediate emotional or visual hook (no slow exposition).
- [ ] Protagonist goal and core conflict/comedic setup are immediately legible—even with sound & subtitles muted (per `stories/<active_story_path>/quality-rules.md`).
- [ ] Every shot advances plot or emotion; zero repetitive filler shots.
- [ ] Emotional twist is foreshadowed earlier and lands with clear logic and payoff.
- [ ] `validate_config.py <project_dir>` exits `0` with zero errors.

## Gate 2 — Image QC (Characters & Storyboard Frames)
Inspect every generated image via `read_file`:
- [ ] Matches the active Visual Style (`styles/<active_style_path>/quality-rules.md` — e.g., `A1` photorealistic fur & live-action lighting, or `A2` matte plasticine stop-motion clay texture & miniature diorama scale).
- [ ] Character fur markings, eye color, ear shape, and wardrobe match `character_bible.json` `immutable_traits`.
- [ ] Authentic furry cat paws (no human fingers, no extra limbs, no deformed anatomy).
- [ ] 9:16 framing keeps faces/action in safe middle zone and leaves bottom ~20–25% clear for subtitles.
- [ ] Zero embedded text, watermarks, or garbled signs.

## Gate 3 — Flow Video & Native Audio QC
Run `validate_assets.py <project_dir>` and `inspect_audio.py <project_dir>`, plus visual playback/frame check:
- [ ] No face morphing, fur color shift, outfit drift, limb distortion, or sudden disappearing props.
- [ ] Natural motion without severe flicker or chaotic camera whips.
- [ ] Valid native audio stream present (`has_audio: true`, non-silent), synchronized with action, and free of unwanted background music.
- [ ] Any spoken dialogue matches intended tone and wording (or subtitles updated to match actual spoken audio).

## Gate 4 — Bilingual Subtitle QC
Inspect generated `.srt`/`.ass` files and a burned test frame via `read_file`:
- [ ] Simplified Chinese is typo-free and emotionally concise; English is natural and idiomatic (never literal word-for-word).
- [ ] Dialogue subtitles match actual spoken audio verbatim; non-dialogue subtitles enhance emotion without describing obvious actions.
- [ ] Timestamps match `output/timeline.json` accurately.
- [ ] Crisp font rendering with zero missing characters (`□`), readable dark outline, no clipping, and no overlap with faces or platform UI.

## Gate 5 — Final Cut & Publishing Pack QC
Run `validate_video.py <project_dir>`:
- [ ] `output/final_clean.mp4` and `output/final_bilingual.mp4` verified (`1080x1920`, `30fps`, `H.264`, `AAC`, playable, audio intact).
- [ ] All subtitle files exported (`subtitles_zh.srt`, `subtitles_en.srt`, `subtitles_bilingual.srt`, `subtitles_bilingual.ass`).
- [ ] `output/cover.png` and `output/publishing.md` complete and honest to the actual video content.
- [ ] `quality_report.json` reflects real verified results—never fabricated passes.
