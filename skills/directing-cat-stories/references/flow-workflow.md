# Google Flow Video Generation Workflow

Google Flow (`https://flow.google.com/`, also reachable via `https://labs.google/fx/tools/flow`) is the V0.1 video engine for animating storyboard frames with synchronized native audio.

## 1. Adaptive 8-Dimension Video Prompt Strategy

Every shot's `video_prompt` (rendered to `prompts/<shot_id>_video.txt` and copyable in `storyboard.html`) is **generated dynamically** for that specific shot rather than pasted from a rigid fill-in-the-blank form. Use these 8 dimensions as an adaptive checklist—automatically matching `project.json["video"]["aspect_ratio"]` (`9:16` vertical or `16:9` horizontal), adjusting detail density to the shot and target Flow model, omitting dialogue cues on silent shots, and targeting constraints to real in-frame risks:

1. **Subject**: Character identity, fur markings, age stage, outfit, immutable traits.
2. **Scene**: Location, time of day, weather, spatial layout, key props.
3. **Action**: Clear chronological motion beats, facial expression shift, prop interaction (keep achievable within 4–8 seconds!).
4. **Camera**: Shot size, angle, simple purposeful movement (e.g., slow push-in, gentle handheld breathing, static lock-off).
5. **Lighting**: Light direction, color contrast (warm tungsten vs cool rain dusk), shadows, mood.
6. **Audio Direction**: Ambient soundscape, physical foley (footsteps, rain, door creak, bowl set down), cat vocalizations, and any short key dialogue (specifying exact speaker, language, wording, and timing). Explicitly avoid per-shot background music.
7. **Continuity**: Fixed wardrobe, fur pattern, props, and spatial orientation carried from the previous shot.
8. **Constraints**: No morphing face/fur/outfit, no human fingers, no extra limbs, no disappearing props, no flicker, no text/subtitles/watermarks, no unsolicited dialogue or background music.

## 2. Manual Mode (Default & Fully Supported in V0.1)

Manual Mode is the most reliable workflow across all accounts and browser security environments:

1. Open `projects/<name>/storyboard.html` in any browser.
2. Open [Google Flow](https://flow.google.com/) and create or open your project (`新建项目` / `+ New project`).
3. Click **`设置触发器`** (Settings pill) in Flow's bottom prompt bar:
   - **`模式` (Mode)**: `视频` (Video)
   - **`宽高比` (Aspect Ratio)**: `9:16` or `16:9` (matching `project.json`)
   - **`视频类型` (Video Type)**:
     - **`帧` (Frames)** -> attach `frames/<shot_id>.jpg|png` as **`开始`** (Start frame) — best for faithful animation of a composed storyboard frame.
     - **`素材` (Ingredients)** -> attach character/frame reference(s) when introducing a new angle or multi-reference shot.
   - **`选择模型系列` (Model)**: Pick a currently available native-audio video model (verified on `Veo 3.1 - Lite`: supports `9:16` / `16:9`, `720p`, `4s / 6s / 8s`, `x1`, `5 credits/shot`, `0` extra credits to download `720p 原始尺寸` MP4 with 48 kHz stereo native audio; always check live duration & credit preview before generating).
   - **`输出数量` (Outputs)**: `x1` (conserves credits) or `x2` if comparing takes.
4. For each pending shot in `storyboard.html`:
   - Upload `projects/<name>/frames/<shot_id>.jpg|png` into Flow,
   - Click **Copy Video Prompt** in `storyboard.html` and paste into Flow's prompt input,
   - Click **`开始生成`** (Generate), review playback & native audio,
   - Download the MP4 (`720p 原始尺寸` / highest available) and save it as:
     `projects/<name>/clips/<shot_id>.mp4`
5. Tell Antigravity `"Clips are ready"` (or `"检查素材并合成成片"`). The agent runs `validate_assets.py --sync-state` and `inspect_audio.py`, then proceeds to subtitles and FFmpeg assembly.

## 3. Browser Mode (Experimental — Verified Hybrid Workflow & Boundaries)

Based on live testing on `flow.google.com`:
- **Upload Boundary**: Antigravity's built-in browser blocks automated local file uploads (`setInputFiles`) on `flow.google.com` as a protected host.
- **Verified Hybrid Pattern**: When the user asks for browser-assisted generation, ask the user to bulk-upload all `frames/shot_XX.jpg` **once** into Flow's asset library (`资源列表` -> `上传`). Once uploaded, the browser agent can select each frame from `资源列表`, paste the verbatim prompt, generate sequentially in gentle batches (`<= 2` shots per batch, leaving `结束` empty), and download `720p 原始尺寸` MP4s cleanly.
- **Anti-Bot & Safety Policy**: Repeated automated generation clicks can trigger Flow's unusual-activity check. **Never** click `开始生成` or `重试` twice on a failed/flagged shot, and **never** bypass sign-in, file-upload security checks, CAPTCHAs, or quota limits. If blocked, fall back to **Manual Mode** with `storyboard.html` immediately.
