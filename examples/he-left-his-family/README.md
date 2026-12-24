# Premiere Demo Example — *He Left His Family. Years Later, He Came Back.*

**中文片名**：《猫爸爸离开妻儿，多年后却重新找上门》
**Modules**: `A1` (Cinematic Photorealistic Cats) + `S1` (Family Drama & Emotional Twist) + `N1` (Visual-First Storytelling)
**Format**: `9:16` (`1080×1920`), `30 FPS`, `8 shots`, `~56 seconds`, bilingual `zh-CN` + `en` subtitles.

## Included Files
- `story.md` — Complete 5-beat narrative outline (`Hook -> Conflict -> Struggle -> Twist -> Payoff`) and symbolic prop anchor (the cracked brass-rimmed wooden wristwatch).
- `character_bible.json` — Four linked characters (`CHAR_MOM`, `CHAR_SON_CHILD` -> `CHAR_SON_ADULT` sharing the left-ear V-notch & white chest patch, and `CHAR_DAD`) with immutable visual traits.
- `storyboard.json` — Complete 8-shot production storyboard with 9:16 A1 image prompts, structured 8-part Google Flow video prompts (`Audio Direction` included), continuity links, and bilingual subtitles.

## How to Run This Example Locally

Copy these three files into a fresh project created with `init_project.py`:

```bash
python skills/directing-cat-stories/scripts/init_project.py he-left-his-family
# Copy examples/he-left-his-family/{story.md,character_bible.json,storyboard.json} into projects/he-left-his-family/
python skills/directing-cat-stories/scripts/validate_config.py projects/he-left-his-family
python skills/directing-cat-stories/scripts/render_storyboard.py projects/he-left-his-family
```

Then open `projects/he-left-his-family/storyboard.html` to generate character/shot frames via Antigravity's built-in `image-generator`, animate clips in Google Flow, and run `export_project.py projects/he-left-his-family`.
