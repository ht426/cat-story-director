# N2 Audio Rules (English Default + BYO Custom Voiceover Plug-In)

`N2` defaults to **English (`en`)** narration and supports **two clean production modes** controlled by `project.json["audio"]["narration_source"]`:

## Mode 1 — `flow_native` (Default — Zero-Extra-Tools English Narration)
Google Flow renders **both** crisp off-screen English narration and synchronized miniature foley inside each clip (verified 7/7 word-perfect on `Veo 3.1 - Lite`):
1. **English Default (`8–10` Words per `6s` Clip)**: Keep every English line short and punchy (`0.3s - 4.2s`) so the narrator finishes cleanly with `>= 1.5s` breathing room before each cut. (Avoid long multi-clause Mandarin narration in Flow `flow_native`; use Mode 2 below if you want Chinese voiceover!)
2. **Strict Anti-Music Header**: Start `Audio Direction` with `"STRICTLY NO background music, NO musical score, NO instruments. Dry studio voiceover and gentle quiet kitchen foley ONLY."` so Flow never sneaks conflicting music fragments into individual clips.
3. **Verbatim Voice Anchor & Benign Foley**: Paste the exact same short `narrator_voice_profile` across all shots (e.g., `"Off-screen calm, deep British male documentary narrator, dry deadpan BBC voice, crisp dry close-mic studio speech"`), keep on-screen cats closed-mouth, and use gentle benign foley words (avoid hazard words like `gas ignition` / `flames` / `sizzle` that can trip Flow's audio filter).
4. **Optional Full-Length BGM Mix**: Layer one continuous instrumental track (`audio/bgm.mp3`) via `compose_video.py`—automatically ducked to `0.55x` during narrated shots.

## Mode 2 — `voiceover_track` (BYO Custom Voiceover / Dubbing Plug-In)
Plug in **any voiceover or dubbing workflow you prefer**—your own microphone recording, Google AI Studio TTS, ElevenLabs, CapCut, MiniMax, Edge/Azure TTS, local open-source TTS, or a custom Python script (in English, Chinese, or any language):
1. **Standard Plug-In Contract (`prompts/narration_manifest.json`)**: `render_storyboard.py` automatically exports `prompts/narration_script.txt` (human-readable) and `prompts/narration_manifest.json` (machine-readable JSON listing every `shot_id`, `language`, `voice_profile`, `text`, `start_offset_sec`, `max_duration_sec`, and target `output_path: "audio/vo_shot_XX.wav"`).
2. **Pure Foley Flow Clips (or Clip Mute Rescue)**:
   - On new projects, instruct Flow `"Tactile foley and ambient room sound only. Strictly no spoken dialogue, no voiceover narration, no background music."`
   - On existing projects with unwanted baked-in clip speech/music, set `audio.mute_clip_audio: true` (or pass `--mute-clip-audio`) to silence clip audio cleanly without spending extra Flow credits.
3. **Drop-In Audio Paths**: Save either:
   - One full-length track at `projects/<name>/audio/narration.mp3` (or `.wav`) referenced in `audio.narration_file` (or passed via `--narration <path>`), **OR**
   - Per-shot tracks at `projects/<name>/audio/vo_shot_01.wav`..`vo_shot_XX.wav` (`.mp3`/`.wav`/`.m4a`/`.flac`/`.ogg`), automatically stereo-aligned via FFmpeg `adelay`.
4. **3-Stem Cinema Mixing (`compose_video.py`)**: Flow foley (attenuated to `foley_duck_volume`, default `0.55`, or muted when `mute_clip_audio: true`) + EBU R128 normalized voiceover (`-16 LUFS`) + optional BGM ducked to `0.45x` under narration, combined via `amix=normalize=0` + `alimiter=limit=0.95`.
