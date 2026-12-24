# Character Design & Consistency Engine

Visual consistency across 6–10 shots determines whether an AI cat drama feels like a real short film or a random slideshow.

## 1. Character Bible Schema (`character_bible.json`)

Every speaking or recurring cat receives a unique `character_id` (`CHAR_MOM`, `CHAR_DAD`, `CHAR_SON_CHILD`, `CHAR_SON_ADULT`) with:

- **Identity**: `name`, `breed`, `age_stage`, `gender`, `family_role`
- **Anatomy & Coat**: `fur_color`, `tabby_pattern`, `facial_features`, `eye_color`, `ear_shape`, `body_proportions`
- **Wardrobe & Props**: `outfit`, `accessories`
- **Behavior**: `personality`, `signature_gestures`
- **Immutable Traits (`immutable_traits`)**: A short bullet list of visual anchors that MUST NEVER change across shots (e.g., `"distinct white diamond patch on chest"`, `"small notch on left ear tip"`, `"warm amber eyes"`, `"dark navy knit cardigan"`).
- **Reference Assets (`reference_images`)**: Relative paths to verified generated portraits (`characters/CHAR_MOM_ref.jpg`, optional expression or turnaround sheets).

## 2. Multi-Age & Wardrobe Transitions

For stories spanning years (common in `S1` Family Drama):
- Create linked profiles using `linked_character_id` (e.g., `CHAR_SON_CHILD` age 6 -> `CHAR_SON_ADULT` age 22).
- Carry forward at least **two unmistakable genetic identity markers** across ages (such as a specific ear notch, distinctive facial blaze, chest fur patch, and exact eye color).
- Record deliberate wardrobe or age changes per shot inside `storyboard.json["shots"][i]["character_states"]` so changes are intentional and traceable, never accidental drift.

## 3. Reference-Image First Rule

- Generate primary and key supporting character reference images **first** using Antigravity's built-in `image-generator` subagent.
- Inspect every character reference with `read_file` before generating storyboard frames. Reject and regenerate any portrait showing human fingers, cartoonish/plastic fur, deformed ears, or text overlays.
- Always pass the verified local reference image path(s) into subsequent `image-generator` calls—never rely solely on repeated text descriptions.
- If a multi-character shot involves two or more cats, pass all relevant confirmed character reference paths and explicitly bind each cat's position (left/right/foreground/background) and wardrobe in the prompt.
