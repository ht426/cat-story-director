# V0.3 Demo Example — *The Intern Who Logged Off at Six*

**中文片名**：《六点准时下班的实习猫》  
**Modules**: `A3` (Cozy Illustration) + `S3` (Workplace Story) + `N3` (Dialogue Story · English multi-character default)  
**Format**: `16:9` Widescreen (`1920×1080`), `24 FPS` cinema cadence, `7 shots`, `~42 seconds`, 3-character English shot-reverse-shot dialogue + bilingual `zh-CN` & `en` subtitles + cozy instrumental lo-fi jazz BGM.

## Included Files
- `story.md` — Complete 5-beat workplace arc (`Hook -> Pressure -> Humiliation -> Turnaround -> Triumph`), sunlit hand-painted boutique studio setting, and locked 3-character `N3` Cast Voice Bible.
- `character_bible.json` — Three locked `A3` watercolor & gouache storybook characters (**`CHAR_INTERN_MISO`**, **`CHAR_BOSS_PERCY`**, **`CHAR_CLIENT_CLARA`**) with immutable visual anchors and distinct `voice_profile` specs.
- `storyboard.json` — Complete 7-shot `16:9` widescreen storyboard (`status: "planned"`) following the `1 Speaker Per Shot` rule with `A3` watercolor image prompts, strict no-music English `N3` Flow video prompts, and bilingual subtitles.

## How to Run This Example Locally

Initialize a fresh `A3 + S3 + N3` `16:9 @ 24 FPS` project and copy these three configs in:

```bash
python skills/directing-cat-stories/scripts/init_project.py logged-off-at-six --style A3 --story S3 --narrative N3 --aspect-ratio 16:9 --fps 24 --duration 42 --cut-style soft_dip
# Copy examples/logged-off-at-six/{story.md,character_bible.json,storyboard.json} into projects/logged-off-at-six/
python skills/directing-cat-stories/scripts/validate_config.py projects/logged-off-at-six
python skills/directing-cat-stories/scripts/render_storyboard.py projects/logged-off-at-six
```

Then open `projects/logged-off-at-six/storyboard.html` to generate all 3 watercolor character refs and 7 `16:9` frames via built-in `image-generator`, render the 7 landscape clips in Google Flow (`Veo 3.1 - Lite`, `16:9`, `720p`, `6s`, `x1`), optionally layer a cozy instrumental lo-fi jazz BGM (or plug in your own multi-character custom dubbing via `prompts/dialogue_manifest.json` + per-shot `audio/vo_shot_XX.*`), and run `export_project.py projects/logged-off-at-six`.
