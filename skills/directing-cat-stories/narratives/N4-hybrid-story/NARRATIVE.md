# Narrative Mode N4 — Hybrid Story (`混合叙事`)

## Core Philosophy
Combine the **storybook framing power of off-screen narration (`N2`)** with the **emotional immediacy of spoken character dialogue (`N3`)** inside one seamless cinema short: let a warm off-screen narrator establish the world, bridge time or mood shifts, and deliver the resonant closing epilogue, while handing the central confrontation and emotional reveal directly to the characters' own voices.

## Core Rules (Verified for `Veo 3.1 - Lite` & BYO Multi-Role Dubbing)
1. **English (`en`) Default**: Defaults to concise, crystal-clear **English (`en`)** (`7–10` words per 6-second shot, `0.4s–4.3s`) for near-100% verbatim Flow speech reliability.
2. **Strict `1 Voice Role Per Shot` Rule**:
   - Every shot MUST assign **either** an off-screen **Narrator** (`narration` populated, `dialogue: null`) **or** ONE on-screen **Character** (`dialogue` populated with `speaker_id`, `narration: null`)—or remain a silent visual beat.
   - NEVER combine off-screen narration AND on-screen character dialogue inside the same 6-second Flow clip (prevents voice collision, broken lip-sync, and word truncation).
3. **Clean Role Separation (`project.json` + `character_bible.json`)**:
   - Lock the off-screen narrator timbre in `project.json` (`audio.narrator_voice_profile`), clearly contrasted in pitch/gender/cadence from the speaking characters' `voice_profile` entries in `character_bible.json`.
   - Typical 7-shot Hybrid Arc: `shot_01` (Narrator) -> `shot_02` (Narrator) -> `shot_03`–`shot_06` (Character Dialogue Climax) -> `shot_07` (Narrator Epilogue).
4. **Dual Voice Architecture (`flow_native` Default + Open BYO Multi-Role Plug-in)**:
   - **Default (`flow_native`)**: Google Flow renders each shot's narrator or character voice cleanly with zero extra tools or API keys.
   - **BYO Multi-Role Dubbing (`voiceover_track`)**: `render_storyboard.py` auto-exports `prompts/hybrid_voice_script.txt` AND machine-readable `prompts/hybrid_voice_manifest.json` (each shot explicitly tagged with `voice_role: "narrator" | "character" | "silent"`, `speaker_id`, `voice_profile`, `language`, `text`, timing, and `output_path: "audio/vo_shot_XX.wav"`). Creators can voice narrator and characters with any TTS/voice-acting workflow in any language and mix cleanly via `export_project.py --mute-clip-audio`.
