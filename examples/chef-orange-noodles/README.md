# V0.2 Demo Example — *Chef Orange's 5-Star Instant Noodles*

**中文片名**：《米其林大厨的第一碗泡面》  
**Modules**: `A2` (Clay Animation) + `S2` (Comedy & Daily Antics) + `N2` (Narrated Storytelling · English default)  
**Format**: `9:16` (`1080×1920`), `30 FPS`, `7 shots`, `~42 seconds`, English deadpan documentary narration + bilingual `zh-CN` & `en` subtitles.

## Included Files
- `story.md` — Complete 5-beat comedy arc (`Hook -> Setup -> Escalation -> Chaos -> Punchline`), locked miniature clay kitchen diorama, and locked `N2` Narrator Voice Bible.
- `character_bible.json` — Locked stop-motion clay puppet **`CHAR_CHEF_ORANGE`** (`A2` matte plasticine thumbprint texture, right-ear cream notch, clean state + post-explosion soot & ear-noodle state).
- `storyboard.json` — Complete 7-shot `9:16` production storyboard (`status: "planned"`) with `A2` claymation image prompts, strict no-music English `N2` Flow video prompts, and bilingual subtitles.

## How to Run This Example Locally

Initialize a fresh `A2 + S2 + N2` project and copy these three configs in:

```bash
python skills/directing-cat-stories/scripts/init_project.py chef-orange-noodles --style A2 --story S2 --narrative N2 --duration 42
# Copy examples/chef-orange-noodles/{story.md,character_bible.json,storyboard.json} into projects/chef-orange-noodles/
python skills/directing-cat-stories/scripts/validate_config.py projects/chef-orange-noodles
python skills/directing-cat-stories/scripts/render_storyboard.py projects/chef-orange-noodles
```

Then open `projects/chef-orange-noodles/storyboard.html` to generate both clay character state refs and all 7 frames via built-in `image-generator`, render the 7 clips in Google Flow (`Veo 3.1 - Lite`, `720p`, `6s`, `x1`), optionally layer a playful instrumental BGM (or plug in your own custom dubbing via `prompts/narration_manifest.json` + `voiceover_track`), and run `export_project.py projects/chef-orange-noodles`.
