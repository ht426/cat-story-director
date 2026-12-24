# Native Audio Handling Reference

Cat Story Director relies primarily on **Google Flow's native audio generation**—no mandatory external TTS, SFX, or AI music APIs are required. In `N2` Narrated Storytelling mode, `compose_video.py` also supports optional external narrator stems (`audio/narration.*` or per-shot `audio/vo_shot_XX.*`) mixed cleanly over attenuated Flow foley and ducked BGM.

## 1. Per-Shot Audio Direction Rules

Every shot's `video_prompt` MUST include an explicit **Audio Direction** section specifying:
- **Ambient bed**: steady rain on window glass, distant street traffic, ticking wall clock, warm kitchen kettle hum, muffled shop chatter.
- **Physical foley**: wooden door creak, wet paw steps, ceramic bowl set gently on counter, rustling cloth, soft breath or sniffle.
- **Cat vocalizations**: subtle distressed meow, gentle purr, quiet sigh (natural, never cartoonish).
- **Short key dialogue or `N2` off-screen narration**: for `N1` sparse dialogue, specify exact speaker, language, short line, tone, and timing; for `N2` `flow_native`, paste the exact locked `narrator_voice_profile` verbatim and keep on-screen cats closed-mouth; for `N2` `voiceover_track`, request pure foley/SFX with `"No spoken dialogue, no voiceover narration, no background music"`.
- **No per-shot background music**: Explicitly add `"no background music"` in Constraints so spliced shots never clash in tempo, key, or instrumentation.

## 2. Verification & Post-Processing (`inspect_audio.py` & `compose_video.py`)

1. Run `inspect_audio.py <project_dir>` once Flow clips are saved. It verifies every clip has a real audio stream, reports sample rate / channels / mean & max dB, and flags missing or near-silent tracks (`mean_volume < -60 dB`).
2. During assembly (`compose_video.py`):
   - Every clip's native audio is preserved (`48kHz stereo`), smoothed at cut boundaries with short `0.04s` fade-in/fade-out edges (`afade`) to eliminate clicks/pops, and leveled with EBU R128 loudness normalization (`loudnorm=I=-16:TP=-1.5:LRA=11`).
   - If any clip lacks an audio stream, `compose_video.py` **stops with an error** listing the silent clips rather than faking audio. The user must either regenerate those clips with native audio or explicitly pass `--allow-silent`.
3. **Optional Full-Length BGM (3-Tier Zero-Friction Sourcing & Cinema Mix)**:
   - Never ask Flow to generate background music inside individual 6–8s shots (spliced clips will clash in tempo and key). Instead, layer **one continuous 50–60s pure instrumental track** during post-production:
     - **Tier 1 (Default / Zero-Config)**: Export pure Flow native audio and pick a trending track inside TikTok / Douyin / YouTube Shorts at upload time.
     - **Tier 2 (Zero-API-Key Web — Gemini Lyria / Flow Music / Local Track)**: Open the **Optional BGM Card** in `storyboard.html` (or `prompts/bgm_score.txt`), copy the story-tailored pure instrumental prompt into Gemini (`制作音乐` -> `纯音乐`) / Flow Music / Suno, and **have the user click Download manually** to save `projects/<name>/audio/bgm.mp3` (note: do NOT loop browser-agent downloads on `gemini.google.com` because Gemini's ephemeral `blob:` music download URLs expire during per-download permission pauses).
     - **Tier 3 (Optional CLI with `GEMINI_API_KEY`)**: Users with an API key and `gemini-api` CLI can generate straight to disk via `gemini-api music -m lyria-4 -f prompts/bgm_score.txt --out projects/<name>/audio/bgm.mp3`.
   - **Cinema Mixing, 3-Stem BYO Voiceover Plug-In & Clip Mute Rescue in `compose_video.py`**: Pass `--bgm path/to/bgm.mp3 --bgm-volume 0.24` (or set `audio.background_music: true` and relative `audio.bgm_file: "audio/bgm.mp3"` in `project.json`). `compose_video.py` automatically applies EBU R128 loudness leveling (`loudnorm=I=-16:TP=-1.5:LRA=11`) to the BGM, adds a `1.2s` fade-in and `2.5s` fade-out, gently ducks BGM (`0.55x` in `flow_native`, `0.45x` in 3-stem `voiceover_track`) during shots containing spoken `dialogue` or `narration`, and mixes with `amix=normalize=0` + `alimiter=limit=0.95` so native audio loudness is never halved or clipped. For `N2` projects, English `flow_native` works out of the box with zero extra tools; whenever you want to plug in your own voiceover/dubbing tool (mic recording, Google AI Studio, ElevenLabs, CapCut, local TTS, etc.), read `prompts/narration_manifest.json`, set `audio.narration_source = "voiceover_track"`, and drop either `audio/narration.*` (or `--narration <file>`) or per-shot `audio/vo_<shot_id>.*` (stereo-delayed via `adelay`) to mix over gently attenuated Flow foley (`foley_duck_volume`, default `0.55`)—or set `audio.mute_clip_audio: true` (`--mute-clip-audio`) to cleanly silence existing clip audio without re-spending Flow credits.
