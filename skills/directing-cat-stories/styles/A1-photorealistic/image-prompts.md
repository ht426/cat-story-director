# A1 Adaptive Image Prompt Guide (Built-in Nano Banana / `image-generator`)

Generate each image prompt **dynamically** from the confirmed `project.json["video"]["aspect_ratio"]`, Character Bible traits, and actual scene composition rather than copying fixed boilerplate:

- **Aspect Ratio & Safe Zone**:
  - For **`9:16` vertical**: set `{aspect_ratio_and_orientation}` = `9:16 vertical`, keep faces/key props in the middle 55% safe zone, and leave the **bottom 20–25%** clean for bilingual subtitles and platform UI overlays.
  - For **`16:9` horizontal**: set `{aspect_ratio_and_orientation}` = `16:9 horizontal widescreen`, compose across cinematic rule-of-thirds, and leave the **bottom 12–15%** clean for bilingual subtitles.
- **Character References**: Keep primary Character Bible portraits in vertical portrait framing (`3:4` or `9:16`) regardless of final video aspect ratio so ears, facial markings, whiskers, paws, and outfits stay sharp and uncropped.
- **Always enforce**: Live-action cinematic photography (never cartoon/3D plastic), authentic furry cat paws (no human fingers), and zero embedded text, subtitles, or watermarks.

## 1. Character Bible Primary Reference Blueprint
```text
Photorealistic vertical live-action cinema character portrait of an anthropomorphic {breed} cat ({age_stage}, {gender}). Ultra-detailed realistic {fur_color} fur with {tabby_pattern} markings, {facial_features}, {eye_color} eyes, {ear_shape} ears, delicate whiskers, and authentic furry cat paws (strictly furry cat paws, NO human fingers). Wearing {outfit} and {accessories}. Standing upright with {posture_and_expression} inside {neutral_grounded_setting}. Natural cinematic {lighting}, shot on 50mm cinema lens, shallow depth of field, subtle 35mm film grain. Photorealistic live-action movie still—NOT cartoon, NOT 3D plastic. NO text, NO labels, NO watermarks, NO collage.
```

## 2. Adaptive Storyboard Frame Blueprint (Reusing Confirmed Character Ref)
```text
Using the exact character reference image(s) at {reference_image_paths}, preserve the exact fur pattern, facial features, eye color, ear shape, furry cat paws, and wardrobe of {character_names}.

Generate a {aspect_ratio_and_orientation} live-action cinematic movie still ({shot_size}, {camera_angle}):
- Action & Expression: {action_and_expression}
- Setting & Props: {location_and_props}
- Lighting & Palette: {lighting_and_color}
- Composition: {safe_zone_framing_adapted_to_9_16_or_16_9}
- Camera: {lens} cinema lens, natural depth of field, authentic 35mm film grain.

Strict constraints: Photorealistic cinema photography only (NOT cartoon/3D). Strictly furry cat paws (NO human hands/fingers). Zero text, zero subtitles, zero watermarks.
```

## 3. Adaptive High-Impact Cover Blueprint
```text
Using the confirmed character reference image(s) at {reference_image_paths}, create a dramatic {aspect_ratio_and_orientation} live-action cinema poster still (NO TEXT): {dramatic_emotional_hook_composition}, intense expressive feline eyes catching warm vs cool rim light, atmospheric depth, 50mm cinema lens, crisp focus on emotional conflict, clean negative space for optional platform title overlay. Zero text, zero watermarks.
```
