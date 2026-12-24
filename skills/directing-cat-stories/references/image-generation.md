# Built-in Image Generation Reference

Cat Story Director uses Antigravity's native **`image-generator`** subagent (powered by Nano Banana) for character references, scene references, 9:16 storyboard starting frames, and video covers. No external image API keys are required.

## 1. Verified Capabilities & Rules

- **Native invocation**: Delegate each image request to `invoke_subagent` with `TypeName: "image-generator"` and a clear brief specifying aspect ratio (`9:16`), active Visual Style (`A1`), exact subject details, lighting, camera lens, and strict negative constraints.
- **Reference-image reuse**: Pass the exact local file path(s) of confirmed character reference images (`projects/<name>/characters/<CHAR_ID>_ref.jpg`) inside the prompt so `image-generator` preserves fur markings, facial structure, eye color, and wardrobe across shots.
- **Local archiving**: Immediately copy the generated image from the returned artifact path into the project folder:
  - Characters: `projects/<name>/characters/<CHAR_ID>_ref.<ext>`
  - Storyboard frames: `projects/<name>/frames/<shot_id>.<ext>`
  - Cover: `projects/<name>/output/cover.<ext>`
- **Visual QC mandatory**: Inspect every saved image with `read_file` before marking it `image_approved`.

## 2. Framing for Downstream Video & Subtitles

Every 9:16 storyboard image acts as the visual anchor (Start Frame / Ingredient) for Google Flow:
- Leave clean **motion headroom** where the character will move, turn, or hand over a prop.
- Keep the **bottom 20–25%** of the frame uncluttered (floor, table edge, blurred foreground) so bilingual Chinese-English subtitles never cover faces or key hand gestures.
- **Zero embedded text**: Explicitly forbid text, captions, signs with garbled letters, watermarks, UI overlays, or multi-panel collages.

## 3. Handling Transient Capacity Errors (HTTP 503) & Limits

- During peak load, the built-in image service may return a transient capacity error (`HTTP 503 / UNAVAILABLE`).
- Keep that shot's status at `image_pending`, preserve all already-approved images untouched, wait briefly or retry the failed shot individually later—never restart the whole project.
- **Strict Integrity Rule**: If `image-generator` is unavailable or fails after retry, report the exact failure honestly to the user and pause. **Never** substitute SVG, Canvas, Pillow/matplotlib drawings, or placeholder graphics for AI storyboard images.
