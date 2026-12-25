# N4 Hybrid Story — Audio Direction & Multi-Role Voice Rules

## Flow Native Hybrid Prompt Formula (`flow_native`)
- **Zero-Music Lock**: Always start `Audio Direction` with `"STRICTLY NO background music, NO musical score, NO instruments."`
- **Narrator Shots (`voice_role = narrator`)**: State `"Off-screen narrator (no on-screen character moves their mouth to speak)"`, repeat the locked `narrator_voice_profile`, quote the exact 7–10 word English line (`0.5s–4.2s`), and layer soft ambient foley.
- **Character Shots (`voice_role = character`)**: Name the SINGLE speaking character, repeat their exact `voice_profile`, confirm any other cat in frame stays completely silent, and quote the exact 7–9 word English line (`0.5s–4.2s`) with clear lip-sync.
- **Benign Foley Only**: Soft snowy wind, gentle wooden door creak, faint footsteps, porcelain cup clink—avoid harsh/hazard keywords (`fire`, `roar`, `slam`, `gravelly`, `scoff`).

## BYO Multi-Role Dubbing (`voiceover_track`)
- Read `prompts/hybrid_voice_manifest.json` to route `"narrator"` shots to your narrator voice and `"character"` shots to each `speaker_id`'s voice.
- Drop per-shot clips `audio/vo_shot_01.wav` .. `audio/vo_shot_XX.wav` into `audio/` and export with `export_project.py projects/<name> --mute-clip-audio` (with optional full-length ducked BGM).
