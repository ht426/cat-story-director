# Continuity Management Reference

Continuity always takes priority over flashy camera tricks.

## 1. Per-Shot State Tracking

Every shot in `storyboard.json` explicitly records:
- `characters` & `character_states` (exact age stage, outfit, wet/dry state, emotional beat)
- `location` & `prop_states` (e.g., `"faded wooden watch held in left paw"`, `"steaming noodle bowl on wooden counter"`)
- `lighting` (fixed light direction within the same scene—do not flip window light left-to-right mid-scene)
- `prev_shot_end_state` (where characters, props, and gaze end in the preceding shot)
- `next_shot_continuity` (what the next shot must match on cut)

## 2. Last-Frame Chaining (`extract_frame.py`)

For continuous action across two shots in the same scene and time period:
1. After generating `clips/shot_0N.mp4`, extract its crisp tail frame:
   ```bash
   python skills/directing-cat-stories/scripts/extract_frame.py projects/<name>/clips/shot_0N.mp4 projects/<name>/frames/shot_0N_tail.png --at last
   ```
2. Visually inspect `shot_0N_tail.png` to confirm there is no motion smear or morphing at the tail.
3. Pass `shot_0N_tail.png` alongside the Character Bible reference(s) when generating the next shot's starting frame or uploading to Flow, ensuring exact lighting, prop placement, and posture carry seamlessly across the cut.

## 3. Time-Skip Continuity (Multi-Year Stories)

When jumping across years (e.g., 16 years later in `S1` Family Drama):
- Deliberately shift environment, lighting palette, and wardrobe to signal the passage of time immediately.
- Anchor identity using each character's `immutable_traits` (fur pattern, ear notch, chest mark, eye color) plus a recurring emotional prop (e.g., an old wooden watch, worn scarf, or stitched apron).
