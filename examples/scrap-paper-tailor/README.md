# V0.5 Demo Example — *The Scrap-Paper Tailor*

**中文片名**：《碎纸片小裁缝》  
**Modules**: `A5` (Paper Cutout · Multi-Layered Backlit Shadow-Box Cardstock) + `S5` (Underdog Story) + `N5` (Silent Visual Story · Pure 0-Subtitle Global Cinema Master)  
**Format**: `16:9` Widescreen (`1920×1080`), `24 FPS` cinema cadence, `7 shots`, `~42 seconds`, `soft_dip` scene transitions, zero spoken dialogue / zero subtitles, tactile paper-cut ASMR Foley (`prompts/foley_cuesheet.txt`) + sweeping pure-instrumental shadow-box orchestral score.

## Included Files
- `story.md` — Complete 5-beat underdog arc (`Hook -> Rejection -> Craft -> Darkness -> Radiance`) following poor patched-paper black cat tailor Kip from rainy dismissal to stealing the City Fashion Showcase during a blackout.
- `character_bible.json` — Two locked `A5` multi-layered cardstock characters (**`CHAR_TAILOR_KIP`** and **`CHAR_DIRECTOR_BLANCHE`**) with immutable paper fiber, silhouette height contrast, patched kraft waistcoat, burgundy velvet-paper gown, and gold-foil prop anchors.
- `storyboard.json` — Complete 7-shot `16:9` widescreen silent storyboard (`status: "planned"`, `dialogue: null`, `narration: null`, `subtitle_zh: ""`, `subtitle_en: ""`) with full-bleed backlit paper-cutout image prompts and strict zero-speech / zero-music tactile ASMR Foley Flow video prompts.

## How to Run This Example Locally

Initialize a fresh `A5 + S5 + N5` `16:9 @ 24 FPS` project (notice `--narrative N5` automatically defaults to `dialogue_mode = "silent"` and `subtitle_mode = "none"`) and copy these three configs in:

```bash
python skills/directing-cat-stories/scripts/init_project.py scrap-paper-tailor --style A5 --story S5 --narrative N5 --aspect-ratio 16:9 --fps 24 --duration 42 --cut-style soft_dip
# Copy examples/scrap-paper-tailor/{story.md,character_bible.json,storyboard.json} into projects/scrap-paper-tailor/
python skills/directing-cat-stories/scripts/validate_config.py projects/scrap-paper-tailor
python skills/directing-cat-stories/scripts/render_storyboard.py projects/scrap-paper-tailor
```

Then open `projects/scrap-paper-tailor/storyboard.html` (which includes the `#silent` Foley Cue Sheet workbench and `prompts/foley_cuesheet.txt`) to generate both shadow-box character refs and all 7 full-bleed `16:9` frames via built-in `image-generator`, render the 7 landscape clips in Google Flow (`Veo 3.1 - Lite`, `16:9`, `720p`, `6s`, `x1`), layer a sweeping 60s pure-instrumental orchestral BGM (`audio/bgm_lyria.mp3` at `bgm_volume: 0.36`), and run `export_project.py projects/scrap-paper-tailor` to export the pure global silent master `output/final_clean.mp4`.
