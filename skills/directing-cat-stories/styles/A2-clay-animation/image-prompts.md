# A2 Adaptive Image Prompt Guide (Built-in Nano Banana / `image-generator`)

Generate each image prompt **dynamically** from `project.json["video"]["aspect_ratio"]`, Character Bible traits, and scene staging rather than copying boilerplate verbatim:

- **Aspect Ratio & Safe Zone**:
  - For **`9:16` vertical**: set `{aspect_ratio_and_orientation}` = `9:16 vertical`, keep puppet head/eyes/props inside the middle 55% safe zone, and leave the **bottom 20–25%** uncluttered for bilingual subtitles and platform UI overlays.
  - For **`16:9` horizontal**: set `{aspect_ratio_and_orientation}` = `16:9 horizontal widescreen`, compose across clean miniature diorama staging, and leave the **bottom 12–15%** clear for subtitles.
- **Character References**: Generate primary Character Bible portraits in vertical framing (`3:4` or `9:16`) on a clean warm tabletop diorama backdrop so clay color, sculpted markings, thumbprint texture, eye shape, and felt outfit stay unmistakably clear.
- **Always enforce**: Matte handcrafted stop-motion plasticine clay with subtle thumbprints, miniature felt/yarn fabrics, rounded clay mitten paws (NO human fingers), macro shallow depth of field, and zero embedded text, subtitles, or watermarks.

## 1. Character Bible Primary Reference Blueprint
```text
Handcrafted stop-motion clay animation vertical character portrait of an anthropomorphic {breed} cat puppet ({age_stage}, {gender}). Sculpted from matte {fur_color} plasticine clay with {tabby_pattern} clay stripe inlays, subtle authentic sculptor thumbprints and fine clay tool marks, {facial_features}, oversized glossy {eye_color} eyes with expressive sculpted brow ridges, {ear_shape} clay ears, fine miniature whiskers, and stubby rounded clay mitten paws (strictly rounded clay paws, NO human fingers). Dressed in handcrafted miniature {outfit} and {accessories} with visible felt/yarn texture. Standing upright on a miniature wooden tabletop studio floor with {posture_and_expression} against {neutral_miniature_setting}. Warm practical tabletop studio lighting, crisp contact shadows, shot on 85mm macro lens with shallow miniature depth of field. Physical handmade claymation puppet photograph—NOT glossy 3D CGI, NOT photorealistic real fur, NOT 2D cartoon. NO text, NO labels, NO watermarks, NO collage.
```

## 2. Adaptive Storyboard Frame Blueprint (Reusing Confirmed Clay Character Ref)
```text
Using the exact clay puppet reference image(s) at {reference_image_paths}, preserve the exact sculpted clay colors, markings, facial proportions, eye/brow style, rounded clay mitten paws, and miniature felt wardrobe of {character_names}.

Generate a {aspect_ratio_and_orientation} handcrafted stop-motion claymation still ({shot_size}, {camera_angle}):
- Action & Expression: {action_and_expression}
- Miniature Diorama & Props: {location_and_props} (all handcrafted from matte clay, balsa wood, felt, ceramic, and cardboard)
- Lighting & Palette: {lighting_and_color}, practical tabletop studio lights, grounded physical contact shadows
- Composition: {safe_zone_framing_adapted_to_9_16_or_16_9}
- Camera: 85mm macro cinema lens, authentic miniature tilt-shift shallow depth of field.

Strict constraints: Physical matte plasticine clay stop-motion look with subtle thumbprints only (NOT glossy CGI plastic, NOT real-cat photorealistic fur). Strictly rounded clay mitten paws (NO human fingers). Zero text, zero subtitles, zero watermarks.
```

## 3. Adaptive High-Impact Cover Blueprint
```text
Using the confirmed clay puppet reference image(s) at {reference_image_paths}, create a vibrant, expressive {aspect_ratio_and_orientation} stop-motion claymation poster still (NO TEXT): {high_contrast_comedic_or_dramatic_hero_pose}, exaggerated glossy clay eyes and sculpted brow expression lit by dramatic practical miniature lighting, rich handmade diorama props in soft macro bokeh, visible matte plasticine thumbprint texture, clean negative space for optional title overlay. Zero text, zero watermarks.
```
