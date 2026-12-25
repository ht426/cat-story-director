# Narrative Mode N3 — Dialogue Story (`角色对白叙事`)

## Core Philosophy
Tell the entire short drama through **crisp, character-driven spoken dialogue exchanges** across two or three distinct cat characters—relying on sharp subtext, contrasting character voices, expressive lip-synced acting, and classic cinema **shot-reverse-shot** editing rather than off-screen narration.

## Core Rules (Verified for `Veo 3.1 - Lite` & BYO Custom Dubbing)
1. **English (`en`) Default for Native Flow Dialogue**: Just like `N2`, `N3` defaults to **English (`en`)** for `flow_native` generation because short 6–10 word English lines achieve near-100% verbatim pronunciation and crisp animated lip-sync inside 6-second Google Flow clips.
2. **One Speaker Per Shot (Shot-Reverse-Shot Rule)**:
   - NEVER cram two characters trading 2–3 lines inside a single 6-second Flow clip (causes swapped voices, broken lip-sync, and end-of-clip truncation).
   - Assign **exactly ONE primary speaking character per shot** (`dialogue.speaker_id`), delivering **ONE punchy line (`6–10` English words, `0.4s–4.5s`)**, while any listener in frame reacts silently with eyebrows, ears, or posture.
   - Alternate shots cleanly (`Boss -> Intern -> Client -> Boss -> Intern -> Client -> Intern`) so the cut rhythm feels like a real animated film conversation.
3. **Locked Per-Character Voice Profiles (`character_bible.json`)**:
   - Every speaking character MUST define a `voice_profile` in `character_bible.json` with distinctly separated pitch, warmth, accent/cadence, and attitude (e.g., pompous deep gravelly baritone manager vs calm, warm, crystal-clear young female intern vs crisp poised alto VIP client) so voices never blend together across cuts.
4. **Dual Voice Architecture (`flow_native` Default + Multi-Character BYO Dubbing Plug-in)**:
   - **Default (`flow_native`)**: Google Flow synthesizes each character's lip-synced spoken line + gentle room foley directly (zero extra tools or API keys).
   - **BYO Multi-Character Dubbing (`voiceover_track`)**: `render_storyboard.py` automatically exports a human-readable `prompts/dialogue_script.txt` AND a machine-readable `prompts/dialogue_manifest.json` (each shot tagged with `speaker_id`, `speaker_name`, `voice_profile`, `language`, `line`, `start_offset_sec`, `max_duration_sec`, and drop-in path `audio/vo_shot_XX.wav`). Creators can voice each character with any TTS/voice-acting engine (ElevenLabs multi-voice, Edge-TTS, CosyVoice, Fish Speech, Gemini TTS, or human actors) in ANY language, drop `audio/vo_shot_XX.*` into `audio/`, and mix cleanly via `export_project.py --mute-clip-audio`.
5. **No Off-Screen Narrator**: Keep storytelling 100% inside the characters' spoken lines and visual acting—never fall back to `N2` narrator voiceover.
