# Narrative Mode N2 — Narrated Storytelling（旁白解说叙事）

**ID**: `N2` · **Status**: Implemented (V0.2)

## Core Principle

**Let one consistent off-screen narrator voice thread the whole story while the on-screen cats act purely through expression and body language.**

Paired with `S2` Comedy, `N2` unlocks deadpan documentary irony (a grave, dignified narrator praising a hopelessly clumsy cat). Paired with `S1` Family Drama, `N2` delivers warm, intimate storybook narration.

## Default N2 Language & BYO Voiceover Architecture (Battle-Tested)

- **Default Narration Language (`en`, Always English by Default)**: Real-world testing on Google Flow `Veo 3.1 - Lite` proved that concise **English** narration (`8–10` words per `6s` shot + strict `"STRICTLY NO background music, NO musical score, NO instruments"` + benign foley) achieves **7/7 first-try word-perfect diction, zero cutoff, and global Shorts/TikTok/Reels reach** (while still burning crisp Chinese-top / English-bottom bilingual subtitles). By contrast, long continuous Mandarin sentences inside 6s Flow clips frequently suffer Chinese mispronunciation and truncation—so English is always the default for `N2`.
- **Mode 1 — Zero-Tool English Flow Native (`flow_native`, Default)**: Works everywhere Google Flow works with zero extra tools or third-party TTS setup.
- **Mode 2 — Bring-Your-Own Voiceover / Custom Dubbing Plug-In (`voiceover_track`)**: Any creator or developer can plug in **their own dubbing method** (microphone recording, Google AI Studio TTS, ElevenLabs, CapCut, MiniMax, local TTS CLI, or a custom script in English, Chinese, or any language) using the auto-generated machine-readable contract **`prompts/narration_manifest.json`** and dropping either `audio/narration.*` or per-shot `audio/vo_shot_XX.*` into `audio/`, then letting `compose_video.py` handle alignment, loudness leveling, and 3-stem BGM ducking automatically.

## Core N2 Guardrails

1. **Narrator Voice Bible (Mandatory Lock)**:
   Define one explicit `narrator_voice_profile` in `project.json` (gender, age range, vocal warmth/timbre, delivery style, language/accent, close-mic studio presence) and reuse it verbatim across every narrated shot.
2. **Show-vs-Tell Irony Rule (Never Redundantly Describe the Screen)**:
   - **Bad (boring)**: `"橘猫打开了冰箱门。"` *(while the viewer is literally watching it open the fridge)*
   - **Good (engaging)**: `"它坚信，今夜之后，猫界潜行史将被彻底改写。"` *(contrasts grand inner delusion with goofy clay reality!)*
3. **Closed-Mouth On-Screen Acting**:
   - On-screen cats act with eyes, brows, ears, paws, and posture—**keeping mouths closed** while the narrator speaks so Flow never produces awkward accidental lip-sync.
   - Optional short non-verbal sounds (a startled meow, soft purr, sigh, or comedic squeak) are welcome in pauses between narrator lines.
4. **Short Breathable Lines**:
   - Write `12–22` Chinese characters (or `8–15` English words) per `6s` shot so the narrator finishes cleanly at least `0.8s` before each cut—never racing or getting clipped mid-word.
