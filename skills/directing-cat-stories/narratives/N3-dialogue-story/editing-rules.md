# N3 Dialogue Story — Editing & Pacing Rules

- **Shot-Reverse-Shot Cadence**: Default to clean `hard_cut` transitions between conversational exchanges (use `soft_dip` only across major time skips such as "6:00 PM -> Next Morning").
- **Clean Reaction Tail**: Preserve `0.8s–1.4s` after the speaker's final word in each shot so listeners see a micro-reaction (smug smirk, calm nod, panicked sweat) before cutting to the reply.
- **Audio Continuity**: Normalize spoken dialogue across clips so soft-spoken characters and booming managers sit at comfortable, balanced playback loudness without jarring volume jumps.
- **Non-Destructive Swaps**: Switching subtitles (`--only-subtitles`), swapping BGM (`--bgm`), or plugging in custom multi-character voiceovers (`audio/vo_shot_XX.*` + `--mute-clip-audio`) reuses existing video clips with zero Flow credits spent.
