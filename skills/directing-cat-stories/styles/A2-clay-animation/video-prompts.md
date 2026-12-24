# A2 Adaptive Video Prompt Guide (Google Flow Native Audio-Video)

Treat the 8 dimensions below as an **adaptive creative checklist** tailored specifically for **handcrafted stop-motion clay animation**. Generate each shot's Flow prompt dynamically from `project.json` (`aspect_ratio`, `narrative_mode_id`, `audio.narration_source`) and shot complexity:

- **Auto-adapt orientation**: Use `Vertical 9:16` or `Horizontal 16:9` matching `project.json["video"]["aspect_ratio"]`.
- **Stop-Motion Cadence**: Explicitly specify `"tactile handcrafted stop-motion clay animation with charming subtle stepped frame-by-frame motion cadence"` so Flow preserves authentic puppet physics instead of turning the scene into slippery smooth CGI.
- **Narration & Lip-Sync Guard (especially with `N2`)**:
  - When paired with `N2` (`flow_native`), keep on-screen clay cats **closed-mouth** (acting with wide eyes, twitching ears, sculpted brow shifts, and body language—never lip-syncing the narrator!) and paste the project's exact locked `narrator_voice_profile` verbatim inside `Audio Direction`.
  - When paired with `N2` (`voiceover_track`), request **100% pure miniature foley & comedic SFX** with `"No spoken dialogue, no voiceover narration, no background music"`.
- **Tactile Clay Guards**: Always reinforce matte plasticine texture, visible subtle fingerprints, rounded clay mitten paws (no human fingers), and zero melting/warping clay faces.

## Reference 8-Dimension Blueprint

```text
Subject: {character_name}, handcrafted matte stop-motion clay puppet of an anthropomorphic {breed} cat with {immutable_clay_colors_markings_and_face}, rounded clay mitten paws, wearing miniature {outfit}.
Scene: Handcrafted miniature diorama of {location}, {time_of_day}, filled with tactile handmade props ({key_props_and_layout}).
Action: {clear_physical_beats_with_comedic_timing_anticipation_and_expressive_eye_brow_shifts_achievable_in_shot_duration}.
Camera: {orientation_and_ratio} {shot_size}, {camera_angle}, {purposeful_macro_camera_movement}, 85mm macro lens, shallow miniature tilt-shift depth of field.
Lighting: {practical_tabletop_studio_lighting_and_color_contrast}, crisp physical contact shadows, authentic matte plasticine thumbprint texture.
Audio Direction: {tactile_miniature_foley_and_ambient_bed}; {expressive_non_verbal_cat_squeak_or_sigh_if_needed}; {locked_offscreen_narrator_voiceover_OR_no_spoken_voice}. No background music.
Continuity: Preserve {character_name}'s exact matte clay colors, thumbprint texture, facial proportions, rounded clay mitten paws, miniature {outfit}, and {props} from the starting frame.
Constraints: Tactile handcrafted stop-motion clay animation with charming subtle stepped motion cadence only—NOT glossy 3D CGI, NOT photorealistic real fur. {shot_specific_guards}. On-screen characters keep mouths closed during off-screen narration. No clay face melting, no morphing, no human fingers, no extra limbs, no floating props, no flicker, no text, no baked subtitles, no watermarks, no background music.
```
