# Repository & Project File Guide / 仓库与项目文件职责规范

This guide defines the exact purpose, ownership, and lifecycle of every directory and file in **Cat Story Director** (`cat-story-director`), both inside the open-source repository and inside each generated drama project under `projects/<project_name>/`.

本规范明确说明 **Cat Story Director** 开源仓库以及每个短剧工作区（`projects/<项目名>/`）中**每一个目录和文件的具体用途、维护角色与是否可自动重建**。

---

## 1. Repository Root / 仓库根目录

| Path | Role / 职责 | Tracked in Git? |
| :--- | :--- | :---: |
| `.agents/skills.json` | Antigravity skill discovery manifest pointing to `skills/`. Lets Antigravity auto-discover `directing-cat-stories` upon opening the repo. / Antigravity Skill 自动发现注册表，打开仓库即可自动加载核心 Skill。 | Yes |
| `.gitignore` | Excludes Python caches (`__pycache__/`), virtualenvs, temp files, and local generated projects (`projects/`). / 忽略 Python 缓存、临时文件与本地生成的大体积项目目录 `projects/`。 | Yes |
| `LICENSE` | MIT open-source license. / MIT 开源许可证。 | Yes |
| `README.md` | Primary English open-source homepage (overview, verified V0.1–V0.6 demos, `6×6×5 = 180` module gallery, installation, usage, FAQ). / 英文开源主文档。 | Yes |
| `README_CN.md` | Primary Simplified Chinese open-source homepage. / 简体中文开源主文档。 | Yes |
| `ROADMAP.md` | Versioned release milestones and planned expansion across Visual Styles, Story Types, and Narrative Modes. / 版本迭代路线图与后续规划。 | Yes |
| `CHANGELOG.md` | Chronological release log of implemented features and verified production boundaries. / 版本更新日志。 | Yes |

---

## 2. Documentation, Examples & Tests / 文档、示例与自动化测试

| Path | Role / 职责 |
| :--- | :--- |
| `docs/logo.png` | Cute cat-director banner logo displayed at the top of `README.md` and `README_CN.md` (Nano Banana). / 项目顶部可爱猫咪导演横幅 Logo（Nano Banana 生成）。 |
| `docs/architecture_cn.jpg` | Clean editorial Simplified Chinese 4-layer architecture graphic embedded in `README_CN.md`. / 简体中文四层系统架构图（Nano Banana 生成）。 |
| `docs/architecture_en.jpg` | Clean editorial English 4-layer architecture graphic embedded in `README.md` and `docs/architecture.md`. / 英文四层系统架构图（Nano Banana 生成）。 |
| `docs/demo_preview.gif` | 5.4s auto-playing vertical highlight GIF extracted from the verified V0.1 premiere cut for README showcase. / 从 V0.1 首发真实成片剪辑的 5.4 秒高潮预览动图。 |
| `docs/demo_showcase.jpg` | 2-row visual showcase wall pairing the 4 locked Character Bible portraits with 4 burned-subtitle final frames (V0.1). / V0.1 4 角色定妆一致性 + 4 帧双语字幕成片展示墙。 |
| `docs/demo_v02_preview.gif` | 5.45s auto-playing vertical highlight GIF extracted from the verified V0.2 clay comedy cut for README showcase. / 从 V0.2 黏土搞笑真实成片剪辑的 5.45 秒预览动图。 |
| `docs/demo_v02_showcase.jpg` | 2×4 visual showcase wall pairing 2 locked clay puppet states + 2 frames with 4 burned-subtitle final frames (V0.2). / V0.2 黏土角色状态一致性 + 双语字幕成片展示墙。 |
| `docs/demo_v03_preview.gif` | 5.45s auto-playing `16:9` widescreen highlight GIF extracted from the verified V0.3 cozy watercolor workplace cut. / 从 V0.3 治愈手绘 `16:9` 职场短片剪辑的 5.45 秒预览动图。 |
| `docs/demo_v03_showcase.jpg` | Visual showcase wall pairing 3 locked watercolor character portraits with 4 burned-subtitle `16:9 @ 24 FPS` final frames (V0.3). / V0.3 三角色水彩定妆一致性 + `16:9` 双语字幕成片展示墙。 |
| `docs/demo_v04_preview.gif` | 5.4s auto-playing `9:16` vertical highlight GIF (`1.79 MB`) extracted from the verified V0.4 16-bit pixel Christmas cut. / 从 V0.4 圣诞像素短剧剪辑的 5.4 秒预览动图。 |
| `docs/demo_v04_showcase.jpg` | 2×4 visual showcase wall pairing 2 locked 16-bit pixel portraits + 2 frames with 4 burned-subtitle final frames (V0.4). / V0.4 16-bit 像素角色定妆一致性 + 双语字幕成片展示墙。 |
| `docs/demo_v05_preview.gif` | 5.5s auto-playing `16:9` widescreen highlight GIF (`1.91 MB`) extracted from the verified V0.5 paper-cutout silent short. / 从 V0.5 立体剪纸灯箱无声短片剪辑的 5.5 秒预览动图。 |
| `docs/demo_v05_showcase.jpg` | Editorial showcase wall pairing 2 locked cardstock shadow-box portraits + craft frame with 4 real exported `16:9 @ 24 FPS` 0-subtitle silent frames (V0.5). / V0.5 立体剪纸角色定妆一致性 + `16:9` 无字幕纯无声成片展示墙。 |
| `docs/demo_v06_preview.gif` | 5.6s auto-playing `16:9` widescreen highlight GIF (`1.75 MB`) extracted from the verified V0.6 Chinese ink-wash mystery short. / 从 V0.6 中式水墨悬疑短片剪辑的 5.6 秒预览动图。 |
| `docs/demo_v06_showcase.jpg` | Editorial showcase wall pairing 2 locked xieyi ink-wash portraits + macro clue proof with 4 real exported `16:9 @ 24 FPS` `warm_gold` bilingual subtitle frames (V0.6). / V0.6 中式水墨角色定妆一致性 + `16:9` 暖金双语字幕成片展示墙。 |
| `docs/architecture.md` | System architecture, 3-dimension decoupling design, data flow, and contributor guide for adding new modules. / 系统架构与模块扩展开发指南。 |
| `docs/file-guide.md` | This canonical file-by-file responsibility reference. / 本文档：全仓库及项目文件职责规范。 |
| `examples/he-left-his-family/` | Clean reproducible V0.1 premiere demo (`A1 + S1 + N1`, `9:16 30fps`: `README.md`, `story.md`, `character_bible.json`, `storyboard.json`). / V0.1 首发案例干净复现配置。 |
| `examples/chef-orange-noodles/` | Clean reproducible V0.2 premiere demo (`A2 + S2 + N2`, `9:16 30fps`: `README.md`, `story.md`, `character_bible.json`, `storyboard.json`). / V0.2 黏土搞笑旁白案例干净复现配置。 |
| `examples/logged-off-at-six/` | Clean reproducible V0.3 premiere demo (`A3 + S3 + N3`, `16:9 24fps`: `README.md`, `story.md`, `character_bible.json`, `storyboard.json`). / V0.3 治愈手绘职场对白案例干净复现配置。 |
| `examples/christmas-pixel-parcel/` | Clean reproducible V0.4 Christmas demo (`A4 + S4 + N4`, `9:16 24fps`: `README.md`, `story.md`, `character_bible.json`, `storyboard.json`). / V0.4 圣诞像素混合叙事案例干净复现配置。 |
| `examples/scrap-paper-tailor/` | Clean reproducible V0.5 silent paper-cutout demo (`A5 + S5 + N5`, `16:9 24fps`: `README.md`, `story.md`, `character_bible.json`, `storyboard.json`). / V0.5 立体剪纸灯箱纯无声逆袭案例干净复现配置。 |
| `examples/vermilion-seal/` | Clean reproducible V0.6 Chinese ink-wash mystery demo (`A6 + S6 + N3`, `16:9 24fps`: `README.md`, `story.md`, `character_bible.json`, `storyboard.json`). / V0.6 中式水墨悬疑反转案例干净复现配置。 |
| `tests/test_pipeline.py` | 12 end-to-end automated unit & integration tests (`A1`–`A6`, `S1`–`S6`, `N1`–`N5` registries, cross-combos, FFmpeg assembly, silent-clip protection, `16:9`/`9:16 @ 24/30 FPS`, bilingual `warm_gold` ASS burning, 0-subtitle silent export, BGM ducking, `N2`–`N5` voice/Foley workbenches & 3-stem custom voiceover export). / 12 项端到端自动化集成测试套件。 |

---

## 3. Core Skill (`skills/directing-cat-stories/`) / 核心导演 Skill 目录

### 3.1 Entry Point & On-Demand Runbooks / 核心入口与 10 份按需参考手册

| Path | Loaded When / 何时按需读取 | Purpose / 核心职责 |
| :--- | :--- | :--- |
| `SKILL.md` | Always when triggered | Core director orchestrator: 3 confirmation gates, modular loading protocol, 7-stage pipeline, integrity rules. / 核心调度入口：3 道导演确认关卡、模块加载、7 阶段流程与防造假铁律。 |
| `references/workflow.md` | Stage 1 / Resuming | Complete 12-stage state machine, per-shot lifecycle statuses, breakpoint resumption, single-shot fix rules. / 状态机、断点续作与单镜头重拍规范。 |
| `references/character-design.md` | Stage 2 / Stage 4 | Character Bible schema, immutable visual traits, multi-age identity linking, reference image strategy. / 角色档案字段、不可变特征与跨龄一致性规则。 |
| `references/storyboard.md` | Stage 3 | 6–10 shot pacing, 9:16/16:9 safe zones, storyboard JSON schema, HTML workbench & BGM card contract. / 分镜结构、安全区构图与 HTML 工作台规范。 |
| `references/image-generation.md` | Stage 4 | Antigravity built-in `image-generator` (Nano Banana) workflow, reference-image reuse, retry on 503. / 内置生图调用、参考图复用与限流重试规范。 |
| `references/flow-workflow.md` | Stage 5 | Structured 8-part Flow video prompt format, Manual Mode tutorial, verified `Veo 3.1 - Lite` settings & Browser Mode hybrid boundaries. / Google Flow 8 段式视频提示词、手动模式教程与浏览器辅助边界。 |
| `references/native-audio.md` | Stage 5 / Stage 6 | Per-shot `Audio Direction` rules, native audio verification, 3-tier optional full-length BGM sourcing & cinema mixing rules. / 原生音效、音轨质检与三档可选配乐混音规范。 |
| `references/subtitles.md` | Stage 6 | Bilingual Simplified Chinese + English subtitle rules, dialogue verification, ASS typography & Windows safe rendering. / 中英文双语字幕文案、字号排版与烧录规范。 |
| `references/continuity.md` | Stage 3–6 | Cross-shot character/wardrobe/prop/lighting state tracking and FFmpeg tail-frame extraction. / 跨镜头角色/道具/光影连续性与尾帧接续规范。 |
| `references/editing.md` | Stage 6 | Target MP4 specs (`1080×1920` / `1920×1080`, `30 FPS`, H.264/AAC), smart non-stretching crop, audio normalization, non-destructive multi-version export. / FFmpeg 自动剪辑规格、响度统一与多版本导出规范。 |
| `references/quality-control.md` | All 5 QC Gates | 5-gate inspection checklists (`script`, `images`, `videos`, `subtitles`, `final_cut`) and targeted recovery rules. / 5 道质量验收关卡与局部返工标准。 |

### 3.2 Three Independent Extensible Libraries / 三大独立可扩展维度库

| Directory | Registry File | Implemented Modules & Files (V0.1–V0.6) | Purpose / 职责 |
| :--- | :--- | :--- | :--- |
| `styles/` | `styles/registry.json` | `A1-photorealistic/`, `A2-clay-animation/`, `A3-cozy-illustration/`, `A4-pixel-art/`, `A5-paper-cutout/`, & `A6-chinese-ink-wash/` (`STYLE.md`, `image-prompts.md`, `video-prompts.md`, `quality-rules.md`) | Controls **how the video looks** (`A1` photorealistic, `A2` stop-motion clay, `A3` watercolor, `A4` 16-bit pixel, `A5` paper cutout, or `A6` Chinese ink wash). / 视觉风格库：决定画面质感、角色风格与生图/视频视觉规则。 |
| `stories/` | `stories/registry.json` | `S1-family-drama/`, `S2-comedy-daily/`, `S3-workplace-story/`, `S4-holiday-special/`, `S5-underdog-story/`, & `S6-mystery-twist/` (`STORY.md`, `templates.md`, `examples.md`, `quality-rules.md`) | Controls **what story is told** (`S1` Family Drama, `S2` Comedy, `S3` Workplace, `S4` Holiday Special, `S5` Underdog, or `S6` Mystery Twist). / 故事题材库：决定剧情结构、情绪/喜剧/职场/节日/逆袭/悬疑节奏与反转设计。 |
| `narratives/` | `narratives/registry.json` | `N1-visual-first/`, `N2-narrated-story/`, `N3-dialogue-story/`, `N4-hybrid-story/`, & `N5-silent-visual/` (`NARRATIVE.md`, `audio-rules.md`, `subtitle-rules.md`, `editing-rules.md`) | Controls **how the story is communicated** (`N1` Visual-First, `N2` Narrated, `N3` Dialogue, `N4` Hybrid, or `N5` Silent Visual Story). / 叙事方式库：决定对白/旁白/混合/纯无声密度、声画配合、字幕与剪辑节奏。 |

### 3.3 Templates & Shared Assets / 模板与共享资产

| Path | Used By / 调用方 | Purpose / 职责 |
| :--- | :--- | :--- |
| `templates/project.json` | `init_project.py` | Starter project configuration schema (video format, audio/BGM settings, subtitle styling, state machine). / 新建项目配置模板。 |
| `templates/character.json` | `init_project.py` | Starter Character Bible schema (`CHAR_*` fields and immutable visual traits). / 角色档案 JSON 模板。 |
| `templates/storyboard.json` | `init_project.py` | Starter storyboard JSON schema with all required per-shot & continuity fields. / 分镜表 JSON 模板。 |
| `templates/subtitle-style.ass` | `generate_subtitles.py` | Cinema dual-line ASS subtitle template (`ZhLine` top bold + `EnLine` bottom clean sans-serif). / 双语电影字幕 ASS 样式模板。 |
| `templates/video-prompt.md` | Agent (Stage 3) | Structured 8-part Google Flow video prompt reference template. / Google Flow 8 段式视频提示词模板。 |
| `assets/README.md` | Maintainers | Licensing rules for shared assets (no copyrighted fonts or proprietary stock audio in git). / 共享资产合规说明（严禁提交侵权字体或音频）。 |

### 3.4 Twelve Zero-Dependency Automation Scripts (`skills/directing-cat-stories/scripts/`) / 12 个自动化脚本

All scripts use Python 3.10+ standard library only (zero `pip install`) plus local `ffmpeg` / `ffprobe`.

| Script | Input | Output / Effect | When to Run / 使用时机 |
| :--- | :--- | :--- | :--- |
| `_common.py` | Shared library (not run directly) | Registry loader, BOM-safe JSON I/O, FFmpeg/FFprobe wrappers, CJK font detection, path helpers. / 公共工具库（注册表解析、UTF-8 BOM 兼容读写、FFmpeg 封装、系统字体检测）。 | Imported by all scripts |
| `init_project.py` | `<project_name>`, `--style`, `--story`, `--narrative`, `--aspect-ratio`, `--fps`, `--duration`, `--dialogue-mode`, `--dialogue-lang`, `--subtitle-mode`, `--subtitle-style`, `--cut-style`, `--cover-mode`, `--flow-mode` | Creates `projects/<name>/` directory tree and starter JSON/Markdown files configured with all user choices (auto-applies `N2` English narration defaults when `--narrative N2`). / 按用户选定的模块组合、画幅、帧率、对白/旁白、字幕样式、转场和封面策略初始化标准项目目录。 | Stage 1 (after Gate 1) |
| `validate_config.py` | `<project_dir>` | Validates `project.json`, module registries/compatibility, `character_bible.json`, `storyboard.json`, and `N2`–`N5` voice / silent visual rules. / 校验模块兼容性、角色引用、分镜数据结构与 `N2`–`N5` 声音/无声规则。 | Stage 3 (before Gate 3) |
| `render_storyboard.py` | `<project_dir>` | Generates `storyboard.md`, standalone `storyboard.html` workbench (BGM + `N2`–`N5` Voice/Foley Workbench cards), `prompts/*.txt`, `foley_cuesheet.txt` (`N5`), and `*_manifest.json` (`N2`–`N4`). / 生成 Markdown 分镜、可视化 HTML 工作台、纯文本提示词、`N5` Foley 单及外部配音标准清单。 | Stage 3 & after any image/clip/BGM/VO update |
| `validate_assets.py` | `<project_dir>`, optional `--sync-state` | Checks all character refs, storyboard frames, and Flow clips on disk; syncs shot statuses & `project.json`. / 盘点角色图、分镜图与视频片段完整度并同步项目状态。 | Stage 4, Stage 5, or resuming any project |
| `extract_frame.py` | `<video>`, `<out_image>`, `--at <sec\|last>` | Extracts an exact frame (e.g., cover hook or previous shot's last frame for continuity). / 从视频抽取指定秒数或最后一帧（用于封面或镜头接续）。 | Stage 5 / Stage 6 |
| `inspect_audio.py` | `<project_dir>` | Verifies every clip has a real non-silent native audio stream (`mean_volume`, `max_volume`, sample rate). / 检测全部 Flow 视频是否含有效立体声原生音轨。 | Stage 5 (once clips are saved) |
| `generate_subtitles.py` | `<project_dir>` | Syncs subtitles to `output/timeline.json` and writes `subtitles_{zh,en,bilingual}.srt` & `.ass`. / 按实际剪辑时间轴导出中/英/双语 SRT 与 ASS 字幕文件。 | Stage 6 (called by `export_project.py`) |
| `compose_video.py` | `<project_dir>`, optional `--bgm`, `--bgm-volume`, `--narration`, `--mute-clip-audio`, `--allow-silent` | Stitches clips to `1080×1920` (or `1920×1080`) `30/24 FPS`, normalizes native audio, optionally mixes 3 stems (custom `audio/narration.*` or per-shot `audio/vo_shot_XX.*` + attenuated Flow foley + normalized BGM with fade-in/out & ducking), writes `output/final_clean.mp4` & `output/timeline.json`. / 拼接视频、统一原声响度、支持旁白+音效+BGM 三轨电影级混音，输出纯净母带与精准时间轴。 | Stage 6 (called by `export_project.py`) |
| `burn_subtitles.py` | `<input_mp4>`, `<ass_file>`, `<output_mp4>` | Burns ASS subtitles onto the clean master via FFmpeg `libass` (Windows-safe working-directory execution). / 将 ASS 双语字幕安全烧录到纯净母带。 | Stage 6 (called by `export_project.py`) |
| `validate_video.py` | `<project_dir>` | Probes exported `final_clean.mp4` and `final_bilingual.mp4`, checks resolution/FPS/codecs/audio, updates `quality_report.json`. / 验收最终成片的分辨率、帧率、音视频编码与完整性。 | Stage 6 (called by `export_project.py`) |
| `export_project.py` | `<project_dir>`, optional `--only-subtitles`, `--bgm`, `--narration`, `--mute-clip-audio`, `--export-zh`, `--export-en` | One-command post-production orchestrator calling `validate_assets` -> `compose_video` -> `generate_subtitles` -> `burn_subtitles` -> `extract_frame` (cover) -> `validate_video` -> `render_storyboard`. / 一键后期总控脚本：串联剪辑、三轨混音、字幕烧录、封面、验收与工作台刷新。 | Stage 6 (primary export command) |

---

## 4. Per-Project Workspace (`projects/<project_name>/`) / 单个短剧项目工作区规范

> Every folder under `projects/` is ignored by `.gitignore` so heavy local media never bloats the git repository.

| Path inside `projects/<name>/` | Category / 分类 | Purpose & Lifecycle / 用途与维护说明 |
| :--- | :--- | :--- |
| `project.json` | Source Config / 核心配置 | Project settings (resolution, FPS, active modules `A1–A6` · `S1–S6` · `N1–N5`, optional BGM & BYO voiceover settings, subtitle styling, state machine). Edit here to tune global settings. |
| `story.md` | Source Script / 原创剧本 | Full 5-beat story outline, symbolic props, and emotional arc. |
| `character_bible.json` | Source Config / 角色档案 | Immutable character traits, outfits, age stages, and reference image paths (`characters/*`). |
| `storyboard.json` | Source Script / 分镜主数据 | Single source of truth for all shots: prompts, durations, dialogue, bilingual subtitles, statuses, trim points. |
| `quality_report.json` | State / 质检报告 | Machine- and human-verified status for all 5 QC gates (`script`, `images`, `videos`, `subtitles`, `final_cut`). |
| `storyboard.html` | Auto-Generated / 可视化工作台 | Standalone local browser workbench (rebuilt anytime via `render_storyboard.py`). |
| `storyboard.md` | Auto-Generated / 文本分镜表 | Readable Markdown summary of the storyboard (rebuilt via `render_storyboard.py`). |
| `prompts/` | Auto-Generated / 纯文本提示词 | Per-shot `shot_XX_image.txt`, `shot_XX_video.txt`, `bgm_score.txt`, `foley_cuesheet.txt` (`N5`), plus `narration_manifest.json` (`N2`), `dialogue_manifest.json` (`N3`), or `hybrid_voice_manifest.json` (`N4`) (rebuilt via `render_storyboard.py`). |
| `characters/` | Generated Media / 角色定妆图 | Verified character reference portraits (`CHAR_*_ref.jpg`) generated via built-in `image-generator`. |
| `frames/` | Generated Media / 分镜起始帧 | Verified 9:16 (or 16:9) storyboard starting frames (`shot_01.jpg`–`shot_XX.jpg`) for Google Flow. |
| `clips/` | Generated Media / Flow 原声视频 | Downloaded Google Flow native audio-video clips (`shot_01.mp4`–`shot_XX.mp4`). |
| `audio/` | Optional Media / 可选配乐与配音 | Optional full-length instrumental BGM track (`bgm*.mp3`) and/or `N2` custom voiceover files (`narration.*` or per-shot `vo_shot_XX.*`). Leave empty for pure native-audio export. |
| `subtitles/` | Auto-Generated / 字幕文件 | Synchronized `subtitles_zh.srt`, `subtitles_en.srt`, `subtitles_bilingual.srt`, and `.ass` files (rebuilt via `generate_subtitles.py` or `export_project.py --only-subtitles`). |
| `output/final_bilingual.mp4` | Final Deliverable / 双语主成片 | Ready-to-publish H.264/AAC MP4 with burned Simplified Chinese + English subtitles. |
| `output/final_clean.mp4` | Final Deliverable / 无字幕纯净母带 | Clean subtitle-free master (reused by `--only-subtitles` for instant subtitle edits). |
| `output/cover.png` | Final Deliverable / 视频封面 | High-impact vertical/horizontal cover artwork for platform upload. |
| `output/publishing.md` | Final Deliverable / 发布文案包 | Ready-to-use Chinese & English titles, descriptions, hashtags, and verified production stats. |
| `output/timeline.json` | Auto-Generated / 剪辑时间轴 | Exact realized per-shot timestamps used to keep subtitles frame-accurate. |
