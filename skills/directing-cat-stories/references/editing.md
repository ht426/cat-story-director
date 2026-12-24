# Automated Editing Engine Reference

Post-production is fully scriptable, repeatable, and non-destructive using Python 3.10+ and FFmpeg/FFprobe.

## 1. Target Output Specification

- **Resolution**: `1080 x 1920` (`9:16` vertical, default) or `1920 x 1080` (`16:9` horizontal widescreen)
- **Frame Rate**: `30 FPS` (default social video) or `24 FPS` (cinema film look)
- **Video Codec**: H.264 (`libx264`, `-crf 18`, `-preset medium`, `-pix_fmt yuv420p`, `-movflags +faststart`)
- **Audio Codec**: AAC (`192 kbps`, `48 kHz`, stereo)
- **Container**: `.mp4`

## 2. Aspect-Ratio & Cropping Rule

- **Never stretch** a clip to fit `1080x1920`.
- `compose_video.py` normalizes every input clip using `scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p`, preserving true subject proportions across mixed source resolutions.

## 3. Cuts, Audio & Timeline Sync

- **Cut style (`editing.cut_style`)**: `hard_cut` (natural cinema cuts, default) or `soft_dip` (applies gentle `0.35s` fade-to-black dips across scene/time-skip boundaries when `scene_id` changes, plus a `0.5s` ending fade-out). Individual shots may also specify `"transition_in": "fade_black"` in `storyboard.json`.
- **Subtitle modes (`subtitles.mode`)**: `export_project.py` automatically exports `final_bilingual.mp4` (`bilingual`), `final_zh.mp4` (`zh`), `final_en.mp4` (`en`), or clean-only (`none`), while always preserving `output/final_clean.mp4`.
- Optional per-shot `trim_start` and `trim_end` fields in `storyboard.json` let you tighten dead air at the head or tail of any Flow clip without regenerating it.
- Each clip receives a `0.04s` audio edge fade (`afade`) to eliminate cut clicks, and the stitched master track is normalized with EBU R128 `loudnorm=I=-16:TP=-1.5:LRA=11`.
- Optional full-length BGM (`--bgm <file>` or relative `audio.bgm_file` with `background_music: true` in `project.json`) is normalized to `-16 LUFS`, given a `1.2s` fade-in and `2.5s` fade-out, automatically ducked (`0.55x` in `flow_native`, `0.45x` in 3-stem `voiceover_track`) during shots with spoken `dialogue` or `narration`, and mixed via `amix=normalize=0` + `alimiter=limit=0.95` so native ambience and voice stay full-bodied and clip-free.
- Optional `N2` external narration (`--narration <file>`, `audio.narration_file`, or per-shot `audio/vo_<shot_id>.*` when `narration_source == "voiceover_track"`) is normalized to `-16 LUFS`, stereo-aligned via `adelay` for per-shot clips, and mixed cleanly over attenuated Flow foley (`foley_duck_volume`, default `0.55`) and optional ducked BGM.
- `compose_video.py` writes the exact realized per-shot timestamps into `output/timeline.json`. `generate_subtitles.py` reads `output/timeline.json` so every subtitle aligns frame-accurately with the final edited cut.

## 4. Non-Destructive Multi-Version Export (`export_project.py`)

- Standard export: produces `output/final_clean.mp4` + `output/final_bilingual.mp4`.
- Subtitle revision: `export_project.py <project_dir> --only-subtitles` re-generates SRT/ASS files and re-burns `final_bilingual.mp4` directly from `final_clean.mp4`.
- Optional single-language outputs: pass `--export-zh` and/or `--export-en` to produce `output/final_zh.mp4` and `output/final_en.mp4` from the same clean master.
