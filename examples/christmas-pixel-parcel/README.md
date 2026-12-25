# V0.4 Demo Example — *The Last Christmas Parcel*

**中文片名**：《雪夜最后一个圣诞包裹》  
**Modules**: `A4` (Pixel Art) + `S4` (Holiday Special · Christmas) + `N4` (Hybrid Story · English narrator + character dialogue)  
**Format**: `9:16` Vertical (`1080×1920`), `24 FPS`, `7 shots`, `~42 seconds`, hybrid English off-screen narration + character spoken dialogue + bilingual `zh-CN` & `en` subtitles + festive pure-instrumental BGM.

## Included Files
- `story.md` — Complete 5-beat holiday arc (`Hook -> Chill -> Misunderstanding -> Reveal -> Warmth`), snowy 16-bit corner bakery setting, and locked `N4` Hybrid Voice Bible (Narrator + Baker Arthur + Kitten Pip).
- `character_bible.json` — Two locked `A4` 16-bit retro pixel art characters (**`CHAR_KITTEN_PIP`** and **`CHAR_BAKER_ARTHUR`**) with immutable pixel traits and distinct `voice_profile` specs.
- `storyboard.json` — Complete 7-shot `9:16` vertical storyboard (`status: "planned"`) following the `1 Voice Role Per Shot` rule (`shot_01/02/07` Narrator; `shot_03/05/06` Arthur; `shot_04` Pip) with crisp 16-bit pixel art prompts, strict no-music Flow video prompts, and bilingual subtitles.

## How to Run This Example Locally

Initialize a fresh `A4 + S4 + N4` `9:16 @ 24 FPS` project and copy these three configs in:

```bash
python skills/directing-cat-stories/scripts/init_project.py christmas-pixel-parcel --style A4 --story S4 --narrative N4 --aspect-ratio 9:16 --fps 24 --duration 42
# Copy examples/christmas-pixel-parcel/{story.md,character_bible.json,storyboard.json} into projects/christmas-pixel-parcel/
python skills/directing-cat-stories/scripts/validate_config.py projects/christmas-pixel-parcel
python skills/directing-cat-stories/scripts/render_storyboard.py projects/christmas-pixel-parcel
```

Then open `projects/christmas-pixel-parcel/storyboard.html` to generate both 16-bit pixel character refs and all 7 `9:16` frames via built-in `image-generator`, render the 7 portrait clips in Google Flow (`Veo 3.1 - Lite`, `9:16`, `720p`, `6s`, `x1`), optionally layer a cozy holiday instrumental BGM (or plug in your own narrator/character dubs via `prompts/hybrid_voice_manifest.json` + per-shot `audio/vo_shot_XX.*`), and run `export_project.py projects/christmas-pixel-parcel`.
