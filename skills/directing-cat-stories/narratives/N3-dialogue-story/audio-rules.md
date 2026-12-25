# N3 Dialogue Story — Audio Direction & Multi-Character Voice Rules

## Flow Native Dialogue Prompt Formula (`flow_native`)
Include a strict, explicit `Audio Direction` block in every speaking shot's Flow video prompt:
- **Zero-Music Lock**: `"STRICTLY NO background music, NO musical score, NO instruments."`
- **Speaker Attribution**: Explicitly name the on-screen speaking character AND repeat their exact `voice_profile` from `character_bible.json`, plus confirm any other character visible in frame stays completely silent.
- **Exact Line & Safe Window**: Quote the exact 6–10 word English line inside `0.4s–4.5s` so the final word finishes with at least `1.2s` of breathing room before the `6.0s` cut.
- **Benign Grounded Foley Only**: Soft office ambiance (gentle wall clock tick, laptop lid click, paper folder rustle, teacup clink, subtle footsteps)—never use hazard/explosion audio cues that risk audio safety rejections.

## BYO Multi-Character Dubbing (`voiceover_track`)
- Read `prompts/dialogue_manifest.json` to map each `shot_id` to its `speaker_id` and `voice_profile`.
- Assign a unique voice actor / TTS voice ID per `speaker_id` and save per-shot clips as `audio/vo_shot_01.wav` .. `audio/vo_shot_XX.wav` (or `.mp3`).
- Run `export_project.py projects/<name> --mute-clip-audio` (or set `audio.narration_source = "voiceover_track"` and `audio.mute_clip_audio = true` in `project.json`) to layer all custom per-shot dialogue files onto the exact timeline with optional ducked BGM.

## Optional Full-Length BGM Rules
- Layer ONE cohesive full-length instrumental track (`audio/bgm*.mp3`) during FFmpeg export—never generate per-clip music inside Flow.
- `compose_video.py` automatically ducks BGM (`0.55×`) during every speaking shot so every spoken word stays crystal clear (`-22 dB` to `-14 dB` mean, peak `< -0.5 dB`).
