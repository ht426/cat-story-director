# Cat Story Director — Architecture & Extension Guide

![Cat Story Director System Architecture](architecture_en.jpg)

## 1. Design Philosophy

Cat Story Director separates **orchestration** (the core Antigravity Skill + Python/FFmpeg automation scripts) from **creative specifications** across three independent dimensions:

1. **Visual Style Library** (`skills/directing-cat-stories/styles/`) — controls *how the film looks* (character anatomy, lighting, lens grammar, visual prompt templates, visual QC).
2. **Story Type Library** (`skills/directing-cat-stories/stories/`) — controls *what story is told* (narrative arc, hook mechanics, conflict escalation, twist rules, emotional payoff).
3. **Narrative Mode Library** (`skills/directing-cat-stories/narratives/`) — controls *how the story is communicated* (visual pacing, audio direction, subtitle rules, editing rhythm).

For a complete file-by-file ownership and lifecycle breakdown of the entire repository and generated `projects/<name>/` workspaces, see [docs/file-guide.md](file-guide.md).

Each dimension has its own `registry.json`. Every project records its active module IDs in `project.json`:

```json
{
  "style_id": "A1",
  "story_type_id": "S1",
  "narrative_mode_id": "N1"
}
```

## 2. Antigravity Discovery

`.agents/skills.json` at the repository root registers `skills/` directly:

```json
{
  "entries": [
    { "path": "skills" }
  ]
}
```

Opening this repository in Google Antigravity automatically discovers `skills/directing-cat-stories/SKILL.md` without copying files or creating symlinks.

## 3. Data Flow & Resumable Project State

```text
User Idea
  -> init_project.py        (project.json, story.md, character_bible.json, storyboard.json)
  -> Gemini + Style/Story/Narrative modules (author story, Character Bible, Storyboard)
  -> Built-in image-generator (characters/*.jpg, frames/shot_XX.png)
  -> render_storyboard.py   (storyboard.md, storyboard.html workbench, prompts/*.txt, foley_cuesheet.txt, narration/dialogue/hybrid_voice_manifest.json)
  -> Google Flow            (clips/shot_XX.mp4 with native audio; optional audio/bgm.* and audio/narration.* or vo_shot_XX.*)
  -> validate_assets.py / inspect_audio.py (verify real files & native audio)
  -> export_project.py      (compose_video [3-stem mix] -> generate_subtitles -> burn_subtitles -> validate_video)
  -> output/final_clean.mp4 + output/final_bilingual.mp4 + subtitles/*.srt|ass + cover.png + publishing.md
```

Every shot tracks its own lifecycle state (`planned -> image_pending -> image_generated -> image_approved -> video_pending -> video_generated -> video_approved -> completed`, plus `rejected`), enabling single-shot regeneration and breakpoint resumption without duplicating approved assets.

## 4. How to Add a New Module (Contributor Guide)

When adding a new Visual Style (e.g., `<style-id>-<slug>`), Story Type (`<story-id>-<slug>`), or Narrative Mode (`<narrative-id>-<slug>`):

1. Create a self-contained directory inside `styles/`, `stories/`, or `narratives/` following the structure of `A1-photorealistic/`–`A6-chinese-ink-wash/`, `S1-family-drama/`–`S6-mystery-twist/`, or `N1-visual-first/`–`N5-silent-visual/`.
2. Include independent spec docs, prompt/story templates, and `quality-rules.md`.
3. Register the module in the corresponding `registry.json` with `id`, `name`, `version`, `path`, `status: "implemented"`, and verified compatibility lists (`compatible_stories`, `compatible_narratives`).
4. Add unit test coverage in `tests/test_pipeline.py` verifying registry resolution and project initialization.
5. Verify a real end-to-end demo clip before marking the module implemented in `README.md`, `README_CN.md`, `ROADMAP.md`, and `CHANGELOG.md`.
