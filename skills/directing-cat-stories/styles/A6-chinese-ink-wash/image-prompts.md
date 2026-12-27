# A6 Chinese Ink Wash — Image Prompt Guidelines

## Core Prompt Architecture
Build every `A6` image prompt around authentic raw xuan rice paper, wet-on-wet sumi ink diffusion, and restrained mineral pigment accents:

1. **Medium Anchor**: Always lead with `"Traditional Chinese ink-wash animation cinema still (Shanghai Animation Film Studio xieyi shuimo aesthetic), painted on warm textured raw xuan rice paper with visible paper fibers, wet-on-wet sumi ink washes (five shades of black ink), expressive dry-brush calligraphy outlines, misty negative space, and restrained traditional mineral pigment accents..."`
2. **Locked Character Identity**: Explicitly pass the approved character reference image(s) (`characters/CHAR_*_ref.jpg`) to `image-generator` and restate each cat's exact sumi fur wash, eye color, classical silk robe color, and signature visual clue/prop.
3. **Focal Color Storytelling**: Keep 80% of the frame in rich monochrome sumi ink washes, misty slate greys, and warm xuan-paper negative space so strategic mineral pops—cinnabar vermilion (`朱砂`), pale Song celadon (`天青`), and warm amber lantern gold—command the viewer's eye immediately.
4. **Full-Bleed Cinema Frame & Zero Text**: Explicitly forbid outer scroll borders or wooden frames on full-bleed `16:9`/`9:16` shots, and strictly forbid readable calligraphy characters, garbled seal script, or letters on hanging scrolls, books, boxes, or medallions.
5. **Subtitle-Safe Lower Band**: Keep the lower `15%` (`16:9`) or `24%` (`9:16`) calm and uncluttered (dark ink table edge, diffused mist wash, or dark robe folds) for crisp bilingual subtitles.

## Required Negative Constraints
- `No outer scroll frame border, no 3D CGI, no glossy plastic, no photorealistic fur, no clay, no pixel art, no paper cutout layers, no glossy modern anime airbrush, no readable Chinese or English text/calligraphy characters, no garbled seal script, no speech bubbles, no logos, no watermarks, no human fingers.`
