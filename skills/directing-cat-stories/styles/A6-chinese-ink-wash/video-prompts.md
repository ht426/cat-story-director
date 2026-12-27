# A6 Chinese Ink Wash — Google Flow Video Prompt Guidelines

## Keeping Authentic 2D Chinese Ink-Wash Consistency in Google Flow (`Veo 3.1 - Lite`)
Video models naturally try to turn painted ink washes into smooth 3D CGI unless locked explicitly:

1. **Shuimo Brushwork Lock Anchor**: Lead with `"Traditional 2D Chinese ink-wash (shuimo) animation cinema, authentic hand-painted sumi ink washes on textured raw xuan rice paper with visible dry-brush calligraphy outlines, drifting misty negative space, and subtle mineral pigment accents, 24fps painterly ink animation throughout."`
2. **Poetic Ink-Wash Motion**: Favor serene, deliberate camera moves (slow subtle push-in, gentle lateral glide across mist) so Veo animates slanting ink-wash raindrops, swaying warm lantern halos, softly fluttering silk sleeves, unfurling bamboo folding fans, blinking ink-brushed eyes, and clean character lip-sync without breaking paper grain or inflating flat brushwork into 3D volume.
3. **Dialogue & Audio Hygiene (`N3` / `N4` / `N2`)**:
   - Always start `Audio Direction` with `"STRICTLY NO background music, NO musical score, NO instruments."`
   - Keep spoken lines concise (`6–10` English words, `0.5s–4.2s`), repeat the SINGLE speaking character's locked `voice_profile`, confirm any other cat in frame stays completely silent, and use gentle atmospheric foley ONLY (soft steady rain on tiled pavilion eaves, gentle silk robe rustle, crisp bamboo fan unfurling, faint distant rolling thunder).
   - Avoid harsh/violent trigger words (`blade`, `blood`, `weapon`, `fire`, `slam`, `scream`, `gravelly`).
4. **Constraints**: Explicitly forbid `"inflating 2D Chinese ink wash into 3D CGI, photorealistic fur, clay, pixel art, or glossy anime; dissolving xuan rice paper texture; accidental calligraphy characters or text; auto-generated subtitles; watermarks; or unsolicited background music."`
