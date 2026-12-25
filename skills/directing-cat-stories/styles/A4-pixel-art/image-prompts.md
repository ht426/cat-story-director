# A4 Pixel Art — Image Prompt Guidelines

## Core Prompt Architecture
Build every `A4` image prompt around uniform pixel scale and bold atmospheric lighting:

1. **Medium Anchor**: Always lead with `"Crisp 16-bit retro pixel art cinematic illustration, handcrafted SNES/indie pixel film still, sharp uniform square pixel grid, rich hand-dithered shading..."`
2. **Locked Character Identity**: Explicitly pass the approved character reference image(s) (`characters/CHAR_*_ref.jpg`) to `image-generator` and restate each cat's exact fur palette, height proportion, eye color, and signature garment/prop.
3. **Warm vs Cool Pixel Atmosphere**: Contrast cool midnight-blue snow/night skies against glowing amber-gold shop windows, twinkling fairy lights, or fireplace glow, with chunky pixel snowflakes and soft dithered light halos.
4. **Zero Game UI**: Explicitly forbid any RPG dialogue boxes, HUD bars, pixel menus, or retro font text so the frame stays pure cinematic storytelling.
5. **Subtitle-Safe Framing**: Reserve a calm lower `24%` (`9:16`) or `15%` (`16:9`) foreground (snowdrift, wooden doorstep, dark floorboards) for clean bilingual subtitles.

## Required Negative Constraints
- `No video game UI, no HUD, no dialogue boxes, no health bars, no text, no speech bubbles, no watermarks, no 3D CGI, no photorealistic fur, no clay texture, no watercolor paper wash, no smooth vector blur, no human fingers.`
