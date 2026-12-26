# N5 Silent Visual Story — Foley & Score Audio Rules

## Flow Native Foley Formula (`flow_native`)
- **Strict Zero-Voice & Zero-Music Lock**: Always start every shot's `Audio Direction` with:
  `"STRICTLY NO spoken words, NO narration, NO voiceover, NO dialogue, NO singing, NO humming, NO background music, NO musical score, NO instruments."`
- **Tactile ASMR Foley Cues**: Specify 2–3 crisp, story-advancing physical sounds per 6-second shot (e.g., `"crisp tailor scissors snipping thick textured cardstock, delicate paper scraps drifting onto a wooden table, gentle warm candle flicker"`).
- **Emotional Human/Feline Reactions Without Words**: Use non-verbal cues only when fitting (`soft delighted intake of breath`, `quiet hushed crowd gasp`, `warm gentle applause`)—never speech, never intelligible words, never laughter tracks.
- **Benign Audio Vocabulary**: Avoid hazard/harsh trigger words (`fire`, `explosion`, `roar`, `slam`, `shatter`, `scream`, `gravelly`, `scoff`) so Flow native audio renders cleanly on the first try.

## Full-Dynamics Instrumental Score Mixing
- Layer a single full-length (`~60s`) strictly instrumental cinema score (`audio/bgm_lyria.mp3`) in `export_project.py` with `audio.background_music = true` and `audio.bgm_volume = 0.34–0.40` (higher than speech-heavy `N2`–`N4` mixes because zero voice ducking is required).
- Keep the final mix balanced around `-18` to `-14 dB` mean loudness with true peak below `-0.5 dB` so both crisp tactile Foley details and sweeping orchestral swells shine together.
