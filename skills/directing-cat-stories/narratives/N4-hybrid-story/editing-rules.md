# N4 Hybrid Story — Editing & Pacing Rules

- **Seamless Narrator-to-Dialogue Handoff**: Let narrator shots establish visual mood and cut cleanly (`hard_cut` or gentle scene `soft_dip`) straight into character dialogue close-ups without awkward dead air.
- **Unified Loudness Across Roles**: `compose_video.py` runs EBU R128 loudness normalization so soft childlike kitten voices, deeper elder voices, and warm off-screen narration sit evenly in the mix alongside ducked full-length BGM (`0.55×` during speech).
- **Zero-Credit Iteration**: Adjusting subtitles (`--only-subtitles`), swapping BGM (`--bgm`), or replacing narrator/character voices (`audio/vo_shot_XX.*` + `--mute-clip-audio`) reuses all existing clips at 0 Flow credits.
