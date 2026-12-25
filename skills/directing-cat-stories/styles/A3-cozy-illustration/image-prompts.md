# A3 Cozy Illustration — Image Prompt Guidelines

## Core Prompt Architecture
Build every `A3` image prompt dynamically around the active aspect ratio (`16:9` widescreen or `9:16` vertical) and shot complexity:

1. **Medium Anchor**: Always lead with `"Hand-painted 2D watercolor and gouache storybook illustration on textured cold-press cotton paper, warm colored-pencil linework, theatrical hand-drawn animated film still..."`
2. **Locked Character Identity**: Explicitly pass the approved character reference image(s) (`characters/CHAR_*_ref.jpg`) to `image-generator` and restate each character's immutable fur markings, eye color, build, outfit, and signature accessory so watercolor styling stays 100% consistent across all shots.
3. **Painted Setting & Atmospheric Light**: Specify warm/cool color contrast (e.g., golden 6:00 PM sunset pouring through tall office windows vs cool blue midnight overtime desk lamps), hand-painted props, and layered foreground/midground/background depth.
4. **Expression & Pose Clarity**: Design readable storybook silhouettes and clear mid-action poses with open space for upcoming Flow dialogue/gesture motion.
5. **Subtitle-Safe Framing**: Keep the bottom `15%` (`16:9`) or `24%` (`9:16`) calm and uncluttered for burned bilingual subtitles.

## Character Reference Sheet Prompt Pattern
- Full-body standing portrait centered on a softly washed warm cream watercolor paper background with light atmospheric studio corner hints (never harsh white void), full ears-to-paws silhouette visible, soft sepia ink lines, luminous painted eyes, signature outfit and prop clearly readable.

## Required Negative Constraints (Weave Naturally)
- `No 3D CGI, no glossy plastic shading, no photorealistic fur, no clay/plasticine texture, no flat vector clipart, no human fingers, no speech bubbles, no text, no subtitles, no watermarks.`
