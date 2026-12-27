# V0.6 Demo Example — *The Vermilion Seal*

**中文片名**：《雨夜朱砂印》  
**Modules**: `A6` (Chinese Ink Wash · Shanghai Animation Studio Xieyi Shuimo) + `S6` (Mystery & Plot Twist) + `N3` (Dialogue Story · Multi-Character English Shot-Reverse-Shot)  
**Format**: `16:9` Widescreen (`1920×1080`), `24 FPS` cinema cadence, `7 shots`, `~42 seconds`, `hard_cut` detective tension, 2-character English spoken dialogue + `warm_gold` bilingual `zh-CN` & `en` subtitles + Chinese guqin/xiao/erhu pure-instrumental mystery score.

## Included Files
- `story.md` — Complete 5-beat mystery reversal arc (`Hook -> Clue -> Suspect -> Counter-Clue -> Twist`) planting the chipped-claw vermilion pawprint in Shot 1 before exposing Inspector Mo and unveiling Master Qing's Imperial Inspector Medallion in Shot 7, plus locked 2-character `N3` Voice Bible.
- `character_bible.json` — Two locked `A6` xieyi ink-wash characters (**`CHAR_INSPECTOR_MO`** and **`CHAR_MASTER_QING`**) on textured raw xuan rice paper with contrasting indigo/celadon Song silk robes, immutable visual clues (chipped left outer claw + right-cuff cinnabar smudge), and distinct `voice_profile` specs.
- `storyboard.json` — Complete 7-shot `16:9` widescreen mystery storyboard (`status: "planned"`) following the `1 Speaker Per Shot` rule with full-bleed raw xuan-paper ink-wash prompts, strict zero-music English Flow video prompts, and `warm_gold` bilingual subtitles.

## How to Run This Example Locally

Initialize a fresh `A6 + S6 + N3` `16:9 @ 24 FPS` project and copy these three configs in:

```bash
python skills/directing-cat-stories/scripts/init_project.py vermilion-seal --style A6 --story S6 --narrative N3 --aspect-ratio 16:9 --fps 24 --duration 42 --subtitle-style warm_gold
# Copy examples/vermilion-seal/{story.md,character_bible.json,storyboard.json} into projects/vermilion-seal/
python skills/directing-cat-stories/scripts/validate_config.py projects/vermilion-seal
python skills/directing-cat-stories/scripts/render_storyboard.py projects/vermilion-seal
```

Then open `projects/vermilion-seal/storyboard.html` to generate both xieyi ink-wash character refs and all 7 full-bleed `16:9` frames via built-in `image-generator`, render the 7 landscape clips in Google Flow (`Veo 3.1 - Lite`, `16:9`, `720p`, `6s`, `x1`), layer a 60s pure-instrumental guqin/xiao/erhu mystery score (`audio/bgm_lyria.mp3` at `bgm_volume: 0.24`, or plug in your own multi-voice custom dubbing via `prompts/dialogue_manifest.json` + per-shot `audio/vo_shot_XX.*`), and run `export_project.py projects/vermilion-seal`.
