# A1 Adaptive Video Prompt Guide (Google Flow Native Audio-Video)

Treat the 8 dimensions below as an **adaptive creative checklist**—not a rigid fill-in-the-blank template. Generate each shot's Flow prompt dynamically based on the actual project settings and shot needs:

- **Auto-adapt orientation**: Pull `{orientation_and_ratio}` directly from `project.json["video"]["aspect_ratio"]` (`Vertical 9:16` or `Horizontal 16:9`).
- **Auto-adapt density & phrasing**:
  - For quiet atmospheric beats or tight close-ups (or Flow models that respond best to concise cinema prose), keep the prompt focused and omit redundant scene repetition.
  - For multi-character action, prop handoffs, or key spoken lines, spell out clear chronological beats (achievable in `4–8s`), spatial positions, and exact `speaker + language + line + timing`.
- **Auto-adapt audio & constraints**:
  - Omit spoken-dialogue cues on dialogue-free shots; keep `No background music` on per-shot clips so spliced shots never clash in tempo or key.
  - Emphasize `furry cat paws, no human fingers` whenever paws are visible or touch props, and explicitly lock key props (watch, bowl, letter, umbrella) whenever they appear in the shot.

## Reference 8-Dimension Blueprint

```text
Subject: {character_name}, anthropomorphic {breed} cat ({age_stage}) with {immutable_fur_and_face_traits}, furry cat paws, wearing {outfit}.
Scene: {location}, {time_of_day}, {weather}, {key_props_and_layout}.
Action: {clear_chronological_beats_achievable_in_shot_duration_with_natural_expression_shift}.
Camera: {orientation_and_ratio} {shot_size}, {camera_angle}, {purposeful_subtle_movement}, {lens_choice} cinema lens, shallow depth of field.
Lighting: {motivated_light_sources_and_emotional_color_contrast}, fine fur catching rim light, subtle 35mm film grain.
Audio Direction: {ambient_bed}; {synchronized_physical_foley}; {natural_cat_vocalization_or_breath}; {optional_short_key_dialogue_with_speaker_language_exact_line_and_timing}. No background music.
Continuity: Keep {character_name}'s exact fur markings, face, furry cat paws, {outfit}, and {props} consistent with the starting frame and previous shot.
Constraints: Photorealistic live-action movie footage only. {shot_specific_guards_e.g._no_human_fingers_no_disappearing_props}. No face morphing, no fur color drift, no outfit changes, no extra limbs, no flicker, no text, no baked subtitles, no watermarks, no unsolicited dialogue, no background music.
```
