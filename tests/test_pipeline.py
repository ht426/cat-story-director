#!/usr/bin/env python3
"""Automated integration tests for Cat Story Director V0.2 scripts and registries."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "directing-cat-stories" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import _common  # noqa: E402


def run_script(name: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / name), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def make_clip(out_path: Path, width: int, height: int, fps: int, dur: float, with_audio: bool, freq: int = 440) -> None:
    ffmpeg_bin, _ = _common.check_ffmpeg()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg_bin,
        "-y",
        "-loglevel",
        "error",
        "-f",
        "lavfi",
        "-i",
        f"testsrc2=size={width}x{height}:rate={fps}:duration={dur}",
    ]
    if with_audio:
        cmd.extend(["-f", "lavfi", "-i", f"sine=frequency={freq}:duration={dur}"])
    cmd.extend(["-c:v", "libx264", "-pix_fmt", "yuv420p"])
    if with_audio:
        cmd.extend(["-c:a", "aac", "-b:a", "128k"])
    else:
        cmd.append("-an")
    cmd.append(str(out_path))
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"Failed generating synthetic clip {out_path}: {res.stderr}")


class CatStoryDirectorPipelineTests(unittest.TestCase):
    def test_01_registry_resolution_and_rejection(self) -> None:
        ok = _common.resolve_modules("A1", "S1", "N1")
        self.assertTrue(ok["valid"], ok["errors"])
        self.assertEqual(ok["style"]["path"], "A1-photorealistic")
        self.assertEqual(ok["story"]["path"], "S1-family-drama")
        self.assertEqual(ok["narrative"]["path"], "N1-visual-first")

        bad = _common.resolve_modules("UNKNOWN_STYLE", "UNKNOWN_STORY", "UNKNOWN_NARRATIVE")
        self.assertFalse(bad["valid"])
        self.assertGreaterEqual(len(bad["errors"]), 3)

    def test_02_init_rejects_unimplemented_module(self) -> None:
        with tempfile.TemporaryDirectory(prefix="cat-test-bad-") as td:
            res = run_script("init_project.py", "bad-proj", "--projects-root", td, "--style", "UNKNOWN_STYLE")
            self.assertEqual(res.returncode, 2)

    def test_03_full_pipeline_end_to_end(self) -> None:
        with tempfile.TemporaryDirectory(prefix="cat-test-e2e-") as td:
            res_init = run_script("init_project.py", "e2e-demo", "--projects-root", td)
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "e2e-demo"

            # Populate a 3-shot bilingual storyboard
            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            shots = []
            specs = [
                ("shot_01", "hook", "雨夜离开", "Rainy Departure", "那晚之后，他再也没回头。", "After that night, he never looked back."),
                ("shot_02", "struggle", "独自抚养", "Raising Alone", "妈妈从未放弃过他。", "His mother never gave up on him."),
                ("shot_03", "payoff", "重逢决定", "The Return", "直到那天，一切都改变了。", "Until that day, everything changed."),
            ]
            for sid, beat, title_zh, title_en, zh, en in specs:
                sh = json.loads(json.dumps(base_shot))
                sh["shot_id"] = sid
                sh["story_beat"] = beat
                sh["title"] = f"{title_zh} / {title_en}"
                sh["estimated_duration_sec"] = 3.0
                sh["subtitle_zh"] = zh
                sh["subtitle_en"] = en
                sh["subtitle_start_offset_sec"] = 0.3
                sh["subtitle_end_offset_sec"] = 2.6
                sh["frame_file"] = f"frames/{sid}.png"
                sh["clip_file"] = f"clips/{sid}.mp4"
                sh["image_prompt"] = f"Photorealistic 9:16 A1 cat drama frame for {sid}."
                sh["video_prompt"] = f"Subject: Cat Mom.\nAudio Direction: Rain and soft footsteps for {sid}. No background music."
                shots.append(sh)
            sb["shots"] = shots
            _common.save_json(proj_dir / "storyboard.json", sb)

            # Validate config
            res_cfg = run_script("validate_config.py", str(proj_dir))
            self.assertEqual(res_cfg.returncode, 0, res_cfg.stdout + res_cfg.stderr)
            cfg_out = json.loads(res_cfg.stdout)
            self.assertTrue(cfg_out["valid"])

            # Render Markdown, HTML Workbench, and prompt files
            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("Copy Video Prompt", html_text)
            self.assertIn("clips/shot_02.mp4", html_text)
            self.assertTrue((proj_dir / "prompts" / "shot_03_video.txt").exists())

            # Create synthetic clips (shot_02 is landscape 1280x720@24fps to test smart 9:16 crop & 30fps sync;
            # shot_03 starts WITHOUT audio to verify native-audio guard!)
            make_clip(proj_dir / "clips" / "shot_01.mp4", 1080, 1920, 30, 3.0, with_audio=True, freq=440)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 1280, 720, 24, 3.0, with_audio=True, freq=520)
            make_clip(proj_dir / "clips" / "shot_03.mp4", 1080, 1920, 30, 3.0, with_audio=False)

            # Audio inspection must catch missing native audio on shot_03
            res_aud_fail = run_script("inspect_audio.py", str(proj_dir))
            self.assertEqual(res_aud_fail.returncode, 1)
            self.assertIn("shot_03", json.loads(res_aud_fail.stdout)["missing_audio"])

            # compose_video must refuse silent clip without --allow-silent
            res_comp_fail = run_script("compose_video.py", str(proj_dir))
            self.assertEqual(res_comp_fail.returncode, 1)

            # compose_video with --allow-silent must succeed
            res_comp_silent = run_script("compose_video.py", str(proj_dir), "--allow-silent")
            self.assertEqual(res_comp_silent.returncode, 0, res_comp_silent.stderr)

            # Replace shot_03 with native audio clip and run full export + validation
            make_clip(proj_dir / "clips" / "shot_03.mp4", 1080, 1920, 30, 3.0, with_audio=True, freq=600)

            res_ext = run_script(
                "extract_frame.py",
                str(proj_dir / "clips" / "shot_01.mp4"),
                str(proj_dir / "frames" / "shot_01_tail.png"),
                "--at",
                "last",
            )
            self.assertEqual(res_ext.returncode, 0, res_ext.stderr)
            self.assertTrue((proj_dir / "frames" / "shot_01_tail.png").exists())

            res_aud_ok = run_script("inspect_audio.py", str(proj_dir))
            self.assertEqual(res_aud_ok.returncode, 0, res_aud_ok.stderr)

            res_exp = run_script("export_project.py", str(proj_dir), "--export-zh", "--export-en")
            self.assertEqual(res_exp.returncode, 0, res_exp.stdout + res_exp.stderr)

            for expected in (
                proj_dir / "output" / "final_clean.mp4",
                proj_dir / "output" / "final_bilingual.mp4",
                proj_dir / "output" / "final_zh.mp4",
                proj_dir / "output" / "final_en.mp4",
                proj_dir / "output" / "cover.png",
                proj_dir / "output" / "publishing.md",
                proj_dir / "subtitles" / "subtitles_zh.srt",
                proj_dir / "subtitles" / "subtitles_en.srt",
                proj_dir / "subtitles" / "subtitles_bilingual.srt",
                proj_dir / "subtitles" / "subtitles_bilingual.ass",
            ):
                self.assertTrue(expected.exists() and expected.stat().st_size > 0, f"Missing {expected}")

            bi_meta = _common.probe_media(proj_dir / "output" / "final_bilingual.mp4")
            self.assertEqual(bi_meta["width"], 1080)
            self.assertEqual(bi_meta["height"], 1920)
            self.assertAlmostEqual(bi_meta["fps"], 30.0, delta=0.5)
            self.assertEqual(bi_meta["video_codec"], "h264")
            self.assertEqual(bi_meta["audio_codec"], "aac")
            self.assertGreaterEqual(bi_meta["duration_sec"], 8.5)

            # Test --only-subtitles fast re-export
            res_sub_only = run_script("export_project.py", str(proj_dir), "--only-subtitles")
            self.assertEqual(res_sub_only.returncode, 0, res_sub_only.stdout + res_sub_only.stderr)

    def test_04_horizontal_16_9_support(self) -> None:
        with tempfile.TemporaryDirectory(prefix="cat-test-16-9-") as td:
            res_init = run_script("init_project.py", "wide-demo", "--projects-root", td, "--aspect-ratio", "16:9", "--duration", "45")
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "wide-demo"
            cfg = _common.load_json(proj_dir / "project.json")
            self.assertEqual(cfg["video"]["aspect_ratio"], "16:9")
            self.assertEqual(cfg["video"]["width"], 1920)
            self.assertEqual(cfg["video"]["height"], 1080)
            self.assertEqual(cfg["subtitles"]["margin_v"], 64)

            res_sub = run_script("generate_subtitles.py", str(proj_dir))
            self.assertEqual(res_sub.returncode, 0, res_sub.stderr)
            ass_text = (proj_dir / "subtitles" / "subtitles_bilingual.ass").read_text(encoding="utf-8-sig")
            self.assertIn("PlayResX: 1920", ass_text)
            self.assertIn("PlayResY: 1080", ass_text)

            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("16 : 9", html_text)
            self.assertIn("aspect-ratio: 16 / 9", html_text)

    def test_05_bgm_mix_relative_path_and_ducking(self) -> None:
        ffmpeg_bin, _ = _common.check_ffmpeg()
        with tempfile.TemporaryDirectory(prefix="cat-test-bgm-") as td:
            res_init = run_script("init_project.py", "bgm-demo", "--projects-root", td)
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "bgm-demo"

            # Create a 6s synthetic stereo WAV BGM track inside proj_dir/audio/
            bgm_path = proj_dir / "audio" / "bgm.wav"
            bgm_path.parent.mkdir(parents=True, exist_ok=True)
            res_bgm = subprocess.run(
                [ffmpeg_bin, "-y", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=220:duration=6", "-ac", "2", "-ar", "48000", str(bgm_path)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res_bgm.returncode, 0, res_bgm.stderr)

            # Configure relative bgm_file + custom bgm_prompt in project.json
            cfg = _common.load_json(proj_dir / "project.json")
            cfg["audio"]["background_music"] = True
            cfg["audio"]["bgm_file"] = "audio/bgm.wav"
            cfg["audio"]["bgm_volume"] = 0.22
            cfg["audio"]["bgm_prompt"] = "Test felt piano score for family reunion."
            _common.save_json(proj_dir / "project.json", cfg)

            # Create a 2-shot storyboard where shot_01 has spoken dialogue (exercises ducking envelope)
            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            shots = []
            for sid, has_dlg in (("shot_01", True), ("shot_02", False)):
                sh = json.loads(json.dumps(base_shot))
                sh["shot_id"] = sid
                sh["estimated_duration_sec"] = 3.0
                sh["clip_file"] = f"clips/{sid}.mp4"
                sh["dialogue"] = {"speaker": "CHAR_SON", "language": "zh-CN", "text": "爸爸，别走…", "timing": "1.0s - 2.2s"} if has_dlg else None
                shots.append(sh)
            sb["shots"] = shots
            _common.save_json(proj_dir / "storyboard.json", sb)

            make_clip(proj_dir / "clips" / "shot_01.mp4", 720, 1280, 24, 3.0, with_audio=True, freq=440)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 720, 1280, 24, 3.0, with_audio=True, freq=520)

            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            self.assertTrue((proj_dir / "prompts" / "bgm_score.txt").exists())
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("Copy BGM Prompt", html_text)
            self.assertIn("audio/bgm.wav", html_text)

            # Compose WITHOUT passing --bgm flag so relative project.json audio.bgm_file resolution is verified
            res_comp = run_script("compose_video.py", str(proj_dir))
            self.assertEqual(res_comp.returncode, 0, res_comp.stdout + res_comp.stderr)
            meta = _common.probe_media(proj_dir / "output" / "final_clean.mp4")
            self.assertTrue(meta["has_audio"])
            self.assertGreaterEqual(meta["duration_sec"], 5.8)

    def test_06_dynamic_options_zh_24fps_soft_dip_and_none_mode(self) -> None:
        # Sub-test A: 24 FPS + Chinese-only + warm_gold style preset + soft_dip scene transitions + silent dialogue mode
        with tempfile.TemporaryDirectory(prefix="cat-test-dyn-zh-") as td:
            res_init = run_script(
                "init_project.py",
                "dyn-zh",
                "--projects-root",
                td,
                "--fps",
                "24",
                "--duration",
                "30",
                "--dialogue-mode",
                "silent",
                "--subtitle-mode",
                "zh",
                "--subtitle-style",
                "warm_gold",
                "--cut-style",
                "soft_dip",
                "--cover-mode",
                "ai_poster",
            )
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "dyn-zh"
            cfg = _common.load_json(proj_dir / "project.json")
            self.assertEqual(cfg["video"]["fps"], 24)
            self.assertEqual(cfg["audio"]["dialogue_mode"], "silent")
            self.assertEqual(cfg["subtitles"]["mode"], "zh")
            self.assertEqual(cfg["subtitles"]["style_preset"], "warm_gold")
            self.assertEqual(cfg["editing"]["cut_style"], "soft_dip")
            self.assertEqual(cfg["editing"]["cover_mode"], "ai_poster")

            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            shots = []
            for sid, sc_id, zh in (("shot_01", "SC01", "那场雨夜之后。"), ("shot_02", "SC02", "十六年转眼过去。")):
                sh = json.loads(json.dumps(base_shot))
                sh["shot_id"] = sid
                sh["scene_id"] = sc_id
                sh["estimated_duration_sec"] = 3.0
                sh["subtitle_zh"] = zh
                sh["subtitle_en"] = ""
                sh["clip_file"] = f"clips/{sid}.mp4"
                shots.append(sh)
            sb["shots"] = shots
            _common.save_json(proj_dir / "storyboard.json", sb)

            # validate_config must NOT warn about missing English subtitle when mode=zh
            res_cfg = run_script("validate_config.py", str(proj_dir))
            self.assertEqual(res_cfg.returncode, 0, res_cfg.stdout + res_cfg.stderr)
            self.assertFalse(any("one language subtitle" in w for w in json.loads(res_cfg.stdout)["warnings"]))

            make_clip(proj_dir / "clips" / "shot_01.mp4", 720, 1280, 24, 3.0, with_audio=True, freq=440)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 720, 1280, 24, 3.0, with_audio=True, freq=520)

            res_exp = run_script("export_project.py", str(proj_dir))
            self.assertEqual(res_exp.returncode, 0, res_exp.stdout + res_exp.stderr)
            self.assertTrue((proj_dir / "output" / "final_zh.mp4").exists())
            self.assertFalse((proj_dir / "output" / "final_bilingual.mp4").exists())
            zh_meta = _common.probe_media(proj_dir / "output" / "final_zh.mp4")
            self.assertAlmostEqual(zh_meta["fps"], 24.0, delta=0.5)
            zh_ass = (proj_dir / "subtitles" / "subtitles_zh.ass").read_text(encoding="utf-8-sig")
            self.assertIn("&H00B8E2FF", zh_ass)

        # Sub-test B: subtitle-mode=none skips subtitle burning and validates clean master only
        with tempfile.TemporaryDirectory(prefix="cat-test-dyn-none-") as td:
            res_init = run_script("init_project.py", "dyn-none", "--projects-root", td, "--subtitle-mode", "none")
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "dyn-none"
            make_clip(proj_dir / "clips" / "shot_01.mp4", 720, 1280, 30, 3.0, with_audio=True, freq=440)
            res_exp = run_script("export_project.py", str(proj_dir))
            self.assertEqual(res_exp.returncode, 0, res_exp.stdout + res_exp.stderr)
            self.assertTrue((proj_dir / "output" / "final_clean.mp4").exists())
            self.assertFalse((proj_dir / "output" / "final_bilingual.mp4").exists())
            qr = _common.load_json(proj_dir / "quality_report.json")
            self.assertEqual(qr["gates"]["subtitles"]["status"], "skipped")

    def test_07_v02_modules_a2_s2_n2_and_cross_combos(self) -> None:
        for combo in (("A2", "S2", "N2"), ("A1", "S2", "N2"), ("A2", "S1", "N1"), ("A2", "S1", "N2")):
            res = _common.resolve_modules(*combo)
            self.assertTrue(res["valid"], f"Combo {combo} failed: {res['errors']}")

        with tempfile.TemporaryDirectory(prefix="cat-test-v02-") as td:
            res_init = run_script(
                "init_project.py",
                "clay-comedy-demo",
                "--projects-root",
                td,
                "--style",
                "A2",
                "--story",
                "S2",
                "--narrative",
                "N2",
                "--duration",
                "42",
            )
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "clay-comedy-demo"
            cfg = _common.load_json(proj_dir / "project.json")
            self.assertEqual(cfg["style_id"], "A2")
            self.assertEqual(cfg["story_type_id"], "S2")
            self.assertEqual(cfg["narrative_mode_id"], "N2")
            self.assertEqual(cfg["audio"]["dialogue_mode"], "narrated")
            self.assertEqual(cfg["audio"]["dialogue_lang"], "en")
            self.assertEqual(cfg["audio"]["narration_source"], "flow_native")
            self.assertFalse(cfg["audio"]["mute_clip_audio"])
            cfg["audio"]["narrator_voice_profile"] = "Warm deadpan male storyteller, crisp studio close-mic Mandarin"
            _common.save_json(proj_dir / "project.json", cfg)

            story_text = (proj_dir / "story.md").read_text(encoding="utf-8")
            self.assertIn("Punchline", story_text)

            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            shots = []
            for sid, beat, narr_zh, narr_en in (
                ("shot_01", "hook", "凌晨三点，全屋最自律的胖橘出发了。", "At 3 AM, the house's most disciplined chubby cat began."),
                ("shot_02", "punchline", "减肥计划，大获全胜。", "The diet plan: an absolute triumph."),
            ):
                sh = json.loads(json.dumps(base_shot))
                sh["shot_id"] = sid
                sh["story_beat"] = beat
                sh["estimated_duration_sec"] = 3.0
                sh["clip_file"] = f"clips/{sid}.mp4"
                sh["narration"] = {
                    "language": "zh-CN",
                    "voice_profile": cfg["audio"]["narrator_voice_profile"],
                    "text": narr_zh,
                    "timing": "0.3s - 2.4s",
                }
                sh["subtitle_zh"] = narr_zh
                sh["subtitle_en"] = narr_en
                sh["image_prompt"] = f"Handcrafted stop-motion clay animation frame for {sid}."
                sh["video_prompt"] = f"Subject: Clay Orange Cat.\nAudio Direction: Off-screen narrator says {narr_zh}. No background music."
                shots.append(sh)
            sb["shots"] = shots
            _common.save_json(proj_dir / "storyboard.json", sb)

            res_cfg = run_script("validate_config.py", str(proj_dir))
            self.assertEqual(res_cfg.returncode, 0, res_cfg.stdout + res_cfg.stderr)
            self.assertTrue(json.loads(res_cfg.stdout)["valid"])

            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            narr_txt = (proj_dir / "prompts" / "narration_script.txt").read_text(encoding="utf-8")
            self.assertIn("凌晨三点", narr_txt)
            manifest = _common.load_json(proj_dir / "prompts" / "narration_manifest.json")
            self.assertEqual(manifest["default_language"], "en")
            self.assertEqual(manifest["shots"][0]["output_path"], "audio/vo_shot_01.wav")
            bgm_txt = (proj_dir / "prompts" / "bgm_score.txt").read_text(encoding="utf-8")
            self.assertIn("pizzicato", bgm_txt.lower())
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("Copy Narration Script", html_text)
            self.assertIn("beat-punchline", html_text)

            make_clip(proj_dir / "clips" / "shot_01.mp4", 720, 1280, 30, 3.0, with_audio=True, freq=440)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 720, 1280, 30, 3.0, with_audio=True, freq=520)

            res_exp = run_script("export_project.py", str(proj_dir))
            self.assertEqual(res_exp.returncode, 0, res_exp.stdout + res_exp.stderr)
            pub_text = (proj_dir / "output" / "publishing.md").read_text(encoding="utf-8")
            self.assertIn("#ClayAnimation", pub_text)
            self.assertIn("手工定格黏土动画", pub_text)

    def test_08_n2_voiceover_track_three_stem_and_per_shot_vo(self) -> None:
        ffmpeg_bin, _ = _common.check_ffmpeg()

        def make_wav(path: Path, freq: int, dur: float) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            r = subprocess.run(
                [ffmpeg_bin, "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"sine=frequency={freq}:duration={dur}", "-ac", "2", "-ar", "48000", str(path)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r.returncode, 0, r.stderr)

        # Sub-test A: Full-length external narration + Flow native foley + BGM (3-stem mix)
        with tempfile.TemporaryDirectory(prefix="cat-test-vo-full-") as td:
            res_init = run_script(
                "init_project.py",
                "vo-full",
                "--projects-root",
                td,
                "--style",
                "A2",
                "--story",
                "S2",
                "--narrative",
                "N2",
                "--narration-source",
                "voiceover_track",
            )
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "vo-full"

            make_wav(proj_dir / "audio" / "narration.wav", 330, 6.0)
            make_wav(proj_dir / "audio" / "bgm.wav", 220, 6.0)
            cfg = _common.load_json(proj_dir / "project.json")
            cfg["audio"]["narration_file"] = "audio/narration.wav"
            cfg["audio"]["background_music"] = True
            cfg["audio"]["bgm_file"] = "audio/bgm.wav"
            _common.save_json(proj_dir / "project.json", cfg)

            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            shots = []
            for sid in ("shot_01", "shot_02"):
                sh = json.loads(json.dumps(base_shot))
                sh["shot_id"] = sid
                sh["estimated_duration_sec"] = 3.0
                sh["clip_file"] = f"clips/{sid}.mp4"
                sh["narration"] = {"language": "zh-CN", "text": f"旁白 {sid}"}
                shots.append(sh)
            sb["shots"] = shots
            _common.save_json(proj_dir / "storyboard.json", sb)

            make_clip(proj_dir / "clips" / "shot_01.mp4", 720, 1280, 30, 3.0, with_audio=True, freq=440)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 720, 1280, 30, 3.0, with_audio=True, freq=520)

            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("audio/narration.wav", html_text)
            self.assertIn("audio/bgm.wav", html_text)

            res_comp = run_script("compose_video.py", str(proj_dir))
            self.assertEqual(res_comp.returncode, 0, res_comp.stdout + res_comp.stderr)
            comp_out = json.loads(res_comp.stdout)
            self.assertEqual(comp_out["narration_mode"], "single_track")
            meta = _common.probe_media(proj_dir / "output" / "final_clean.mp4")
            self.assertTrue(meta["has_audio"])
            self.assertGreaterEqual(meta["duration_sec"], 5.8)

        # Sub-test B: Per-shot audio/vo_shot_01.wav & vo_shot_02.wav + Flow native foley
        with tempfile.TemporaryDirectory(prefix="cat-test-vo-shot-") as td:
            res_init = run_script(
                "init_project.py",
                "vo-per-shot",
                "--projects-root",
                td,
                "--style",
                "A2",
                "--story",
                "S2",
                "--narrative",
                "N2",
                "--narration-source",
                "voiceover_track",
            )
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "vo-per-shot"

            make_wav(proj_dir / "audio" / "vo_shot_01.wav", 330, 2.0)
            make_wav(proj_dir / "audio" / "vo_shot_02.wav", 390, 2.0)

            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            shots = []
            for sid in ("shot_01", "shot_02"):
                sh = json.loads(json.dumps(base_shot))
                sh["shot_id"] = sid
                sh["estimated_duration_sec"] = 3.0
                sh["clip_file"] = f"clips/{sid}.mp4"
                sh["narration"] = {"language": "zh-CN", "text": f"分镜旁白 {sid}"}
                shots.append(sh)
            sb["shots"] = shots
            _common.save_json(proj_dir / "storyboard.json", sb)

            make_clip(proj_dir / "clips" / "shot_01.mp4", 720, 1280, 30, 3.0, with_audio=True, freq=440)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 720, 1280, 30, 3.0, with_audio=True, freq=520)

            res_comp = run_script("compose_video.py", str(proj_dir))
            self.assertEqual(res_comp.returncode, 0, res_comp.stdout + res_comp.stderr)
            comp_out = json.loads(res_comp.stdout)
            self.assertEqual(comp_out["narration_mode"], "per_shot_tracks")
            meta = _common.probe_media(proj_dir / "output" / "final_clean.mp4")
            self.assertTrue(meta["has_audio"])
            self.assertGreaterEqual(meta["duration_sec"], 5.8)

            # Sub-test C: mute_clip_audio=True with per-shot VO + BGM (rescue mode, zero unconnected pads)
            make_wav(proj_dir / "audio" / "bgm.wav", 220, 6.0)
            cfg = _common.load_json(proj_dir / "project.json")
            cfg["audio"]["mute_clip_audio"] = True
            cfg["audio"]["background_music"] = True
            cfg["audio"]["bgm_file"] = "audio/bgm.wav"
            _common.save_json(proj_dir / "project.json", cfg)
            res_mute = run_script("compose_video.py", str(proj_dir))
            self.assertEqual(res_mute.returncode, 0, res_mute.stdout + res_mute.stderr)
            mute_out = json.loads(res_mute.stdout)
            self.assertTrue(mute_out["mute_clip_audio"])
            self.assertEqual(mute_out["narration_mode"], "per_shot_tracks")
            meta_m = _common.probe_media(proj_dir / "output" / "final_clean.mp4")
            self.assertTrue(meta_m["has_audio"])
            self.assertGreaterEqual(meta_m["duration_sec"], 5.8)

    def test_09_v03_modules_a3_s3_n3_and_dialogue_manifest(self) -> None:
        for combo in (("A3", "S3", "N3"), ("A3", "S1", "N1"), ("A1", "S3", "N3"), ("A2", "S3", "N2")):
            res = _common.resolve_modules(*combo)
            self.assertTrue(res["valid"], f"Combo {combo} failed: {res['errors']}")

        ffmpeg_bin, _ = _common.check_ffmpeg()

        def make_wav(path: Path, freq: int, dur: float) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            r = subprocess.run(
                [ffmpeg_bin, "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"sine=frequency={freq}:duration={dur}", "-ac", "2", "-ar", "48000", str(path)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r.returncode, 0, r.stderr)

        with tempfile.TemporaryDirectory(prefix="cat-test-v03-") as td:
            res_init = run_script(
                "init_project.py",
                "cozy-workplace-demo",
                "--projects-root",
                td,
                "--style",
                "A3",
                "--story",
                "S3",
                "--narrative",
                "N3",
                "--aspect-ratio",
                "16:9",
                "--fps",
                "24",
                "--duration",
                "42",
            )
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "cozy-workplace-demo"
            cfg = _common.load_json(proj_dir / "project.json")
            self.assertEqual(cfg["style_id"], "A3")
            self.assertEqual(cfg["story_type_id"], "S3")
            self.assertEqual(cfg["narrative_mode_id"], "N3")
            self.assertEqual(cfg["video"]["width"], 1920)
            self.assertEqual(cfg["video"]["height"], 1080)
            self.assertEqual(cfg["video"]["fps"], 24)
            self.assertEqual(cfg["audio"]["dialogue_mode"], "dialogue")
            self.assertEqual(cfg["audio"]["dialogue_lang"], "en")

            story_text = (proj_dir / "story.md").read_text(encoding="utf-8")
            self.assertIn("Triumph", story_text)

            cb = _common.load_json(proj_dir / "character_bible.json")
            base_ch = cb["characters"][0]
            boss = json.loads(json.dumps(base_ch))
            boss["character_id"] = "CHAR_BOSS"
            boss["name"] = "Boss Percy"
            boss["name_zh"] = "帕西主管"
            boss["voice_profile"] = "Pompous deep gravelly male baritone, clipped corporate British accent"
            intern = json.loads(json.dumps(base_ch))
            intern["character_id"] = "CHAR_INTERN"
            intern["name"] = "Intern Miso"
            intern["name_zh"] = "实习生小咪"
            intern["voice_profile"] = "Calm, warm, quietly confident young female voice, crisp neutral English"
            cb["characters"] = [boss, intern]
            _common.save_json(proj_dir / "character_bible.json", cb)

            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            shots = []
            for sid, beat, spk, line_en, line_zh in (
                ("shot_01", "pressure", "CHAR_BOSS", "Leaving at six sharp? Real winners stay till midnight.", "六点准时走？真正想出头的人都熬到半夜。"),
                ("shot_02", "triumph", "CHAR_INTERN", "All three backup decks were ready at five fifty.", "三套备用方案，五点五十就全部做完了。"),
            ):
                sh = json.loads(json.dumps(base_shot))
                sh["shot_id"] = sid
                sh["story_beat"] = beat
                sh["estimated_duration_sec"] = 3.0
                sh["characters"] = [spk]
                sh["clip_file"] = f"clips/{sid}.mp4"
                sh["dialogue"] = {
                    "speaker_id": spk,
                    "language": "en",
                    "line": line_en,
                    "timing": "0.4s - 2.5s",
                }
                sh["subtitle_zh"] = line_zh
                sh["subtitle_en"] = line_en
                sh["image_prompt"] = f"Hand-painted watercolor cozy illustration 16:9 frame for {sid}."
                sh["video_prompt"] = f"Subject: {spk}.\nAudio Direction: STRICTLY NO background music. {spk} says \"{line_en}\"."
                shots.append(sh)
            sb["shots"] = shots
            _common.save_json(proj_dir / "storyboard.json", sb)

            res_cfg = run_script("validate_config.py", str(proj_dir))
            self.assertEqual(res_cfg.returncode, 0, res_cfg.stdout + res_cfg.stderr)
            self.assertTrue(json.loads(res_cfg.stdout)["valid"])

            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            dlg_manifest = _common.load_json(proj_dir / "prompts" / "dialogue_manifest.json")
            self.assertEqual(dlg_manifest["narrative_mode_id"], "N3")
            self.assertEqual(dlg_manifest["shots"][0]["speaker_id"], "CHAR_BOSS")
            self.assertEqual(dlg_manifest["shots"][1]["speaker_id"], "CHAR_INTERN")
            self.assertIn("CHAR_BOSS", dlg_manifest["cast_voices"])
            self.assertTrue((proj_dir / "prompts" / "dialogue_script.txt").exists())
            bgm_txt = (proj_dir / "prompts" / "bgm_score.txt").read_text(encoding="utf-8")
            self.assertIn("lo-fi jazz", bgm_txt.lower())
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("Copy Dialogue Script", html_text)
            self.assertIn("beat-triumph", html_text)

            make_clip(proj_dir / "clips" / "shot_01.mp4", 1280, 720, 24, 3.0, with_audio=True, freq=360)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 1280, 720, 24, 3.0, with_audio=True, freq=520)
            make_wav(proj_dir / "audio" / "bgm.wav", 240, 6.0)
            cfg["audio"]["background_music"] = True
            cfg["audio"]["bgm_file"] = "audio/bgm.wav"
            _common.save_json(proj_dir / "project.json", cfg)

            res_exp = run_script("export_project.py", str(proj_dir))
            self.assertEqual(res_exp.returncode, 0, res_exp.stdout + res_exp.stderr)
            bi_meta = _common.probe_media(proj_dir / "output" / "final_bilingual.mp4")
            self.assertEqual(bi_meta["width"], 1920)
            self.assertEqual(bi_meta["height"], 1080)
            self.assertAlmostEqual(bi_meta["fps"], 24.0, delta=0.5)
            pub_text = (proj_dir / "output" / "publishing.md").read_text(encoding="utf-8")
            self.assertIn("#CozyIllustration", pub_text)
            self.assertIn("治愈系手绘绘本", pub_text)

    def test_10_v04_modules_a4_s4_n4_and_hybrid_manifest(self) -> None:
        for combo in (("A4", "S4", "N4"), ("A4", "S1", "N1"), ("A1", "S4", "N4"), ("A3", "S4", "N4")):
            res = _common.resolve_modules(*combo)
            self.assertTrue(res["valid"], f"Combo {combo} failed: {res['errors']}")

        ffmpeg_bin, _ = _common.check_ffmpeg()

        def make_wav(path: Path, freq: int, dur: float) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            r = subprocess.run(
                [ffmpeg_bin, "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"sine=frequency={freq}:duration={dur}", "-ac", "2", "-ar", "48000", str(path)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r.returncode, 0, r.stderr)

        with tempfile.TemporaryDirectory(prefix="cat-test-v04-") as td:
            res_init = run_script(
                "init_project.py",
                "pixel-christmas-demo",
                "--projects-root",
                td,
                "--style",
                "A4",
                "--story",
                "S4",
                "--narrative",
                "N4",
                "--aspect-ratio",
                "9:16",
                "--fps",
                "24",
                "--duration",
                "42",
            )
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "pixel-christmas-demo"
            cfg = _common.load_json(proj_dir / "project.json")
            self.assertEqual(cfg["style_id"], "A4")
            self.assertEqual(cfg["story_type_id"], "S4")
            self.assertEqual(cfg["narrative_mode_id"], "N4")
            self.assertEqual(cfg["video"]["width"], 1080)
            self.assertEqual(cfg["video"]["height"], 1920)
            self.assertEqual(cfg["video"]["fps"], 24)
            self.assertEqual(cfg["audio"]["dialogue_mode"], "hybrid")
            self.assertEqual(cfg["audio"]["dialogue_lang"], "en")
            cfg["audio"]["narrator_voice_profile"] = "Warm nostalgic Christmas storybook female narrator, neutral English"
            _common.save_json(proj_dir / "project.json", cfg)

            story_text = (proj_dir / "story.md").read_text(encoding="utf-8")
            self.assertIn("Warmth", story_text)

            cb = _common.load_json(proj_dir / "character_bible.json")
            base_ch = cb["characters"][0]
            pip = json.loads(json.dumps(base_ch))
            pip["character_id"] = "CHAR_KITTEN_PIP"
            pip["name"] = "Kitten Pip"
            pip["name_zh"] = "小橘猫皮普"
            pip["voice_profile"] = "Soft earnest young childlike English voice"
            cb["characters"] = [pip]
            _common.save_json(proj_dir / "character_bible.json", cb)

            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            s1 = json.loads(json.dumps(base_shot))
            s1["shot_id"] = "shot_01"
            s1["story_beat"] = "hook"
            s1["estimated_duration_sec"] = 3.0
            s1["characters"] = ["CHAR_KITTEN_PIP"]
            s1["clip_file"] = "clips/shot_01.mp4"
            s1["dialogue"] = None
            s1["narration"] = {"language": "en", "text": "Christmas Eve snow fell hard, and one kitten waited.", "timing": "0.4s - 2.5s"}
            s1["subtitle_zh"] = "平安夜大雪纷飞，一只小猫静静守在门外。"
            s1["subtitle_en"] = "Christmas Eve snow fell hard, and one kitten waited."
            s1["image_prompt"] = "Crisp 16-bit pixel art Christmas Eve snowy street frame."
            s1["video_prompt"] = "Subject: Pixel kitten.\nAudio Direction: STRICTLY NO background music. Off-screen narrator speaks."

            s2 = json.loads(json.dumps(base_shot))
            s2["shot_id"] = "shot_02"
            s2["story_beat"] = "warmth"
            s2["estimated_duration_sec"] = 3.0
            s2["characters"] = ["CHAR_KITTEN_PIP"]
            s2["clip_file"] = "clips/shot_02.mp4"
            s2["narration"] = None
            s2["dialogue"] = {"speaker_id": "CHAR_KITTEN_PIP", "language": "en", "line": "You dropped your bakery key in yesterday's snow.", "timing": "0.4s - 2.5s"}
            s2["subtitle_zh"] = "你昨天把面包房的钥匙，掉在雪地里了。"
            s2["subtitle_en"] = "You dropped your bakery key in yesterday's snow."
            s2["image_prompt"] = "Crisp 16-bit pixel art reveal frame."
            s2["video_prompt"] = "Subject: Pixel kitten.\nAudio Direction: STRICTLY NO background music. Pip speaks."

            sb["shots"] = [s1, s2]
            _common.save_json(proj_dir / "storyboard.json", sb)

            res_cfg = run_script("validate_config.py", str(proj_dir))
            self.assertEqual(res_cfg.returncode, 0, res_cfg.stdout + res_cfg.stderr)
            cfg_val = json.loads(res_cfg.stdout)
            self.assertTrue(cfg_val["valid"])
            self.assertFalse(any("both narration and dialogue" in w for w in cfg_val["warnings"]))

            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            hyb_manifest = _common.load_json(proj_dir / "prompts" / "hybrid_voice_manifest.json")
            self.assertEqual(hyb_manifest["narrative_mode_id"], "N4")
            self.assertEqual(hyb_manifest["shots"][0]["voice_role"], "narrator")
            self.assertEqual(hyb_manifest["shots"][1]["voice_role"], "character")
            self.assertEqual(hyb_manifest["shots"][1]["speaker_id"], "CHAR_KITTEN_PIP")
            self.assertTrue((proj_dir / "prompts" / "hybrid_voice_script.txt").exists())
            bgm_txt = (proj_dir / "prompts" / "bgm_score.txt").read_text(encoding="utf-8")
            self.assertIn("music-box", bgm_txt.lower())
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("Copy Hybrid Script", html_text)
            self.assertIn("beat-warmth", html_text)

            make_clip(proj_dir / "clips" / "shot_01.mp4", 720, 1280, 24, 3.0, with_audio=True, freq=420)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 720, 1280, 24, 3.0, with_audio=True, freq=540)
            make_wav(proj_dir / "audio" / "bgm.wav", 260, 6.0)
            cfg["audio"]["background_music"] = True
            cfg["audio"]["bgm_file"] = "audio/bgm.wav"
            _common.save_json(proj_dir / "project.json", cfg)

            res_exp = run_script("export_project.py", str(proj_dir))
            self.assertEqual(res_exp.returncode, 0, res_exp.stdout + res_exp.stderr)
            bi_meta = _common.probe_media(proj_dir / "output" / "final_bilingual.mp4")
            self.assertEqual(bi_meta["width"], 1080)
            self.assertEqual(bi_meta["height"], 1920)
            self.assertAlmostEqual(bi_meta["fps"], 24.0, delta=0.5)
            pub_text = (proj_dir / "output" / "publishing.md").read_text(encoding="utf-8")
            self.assertIn("#PixelArt", pub_text)
            self.assertIn("复古 16-bit 像素动画", pub_text)

    def test_11_v05_modules_a5_s5_n5_silent_zero_subtitle_export(self) -> None:
        for combo in (("A5", "S5", "N5"), ("A5", "S1", "N1"), ("A1", "S5", "N5"), ("A3", "S5", "N4"), ("A4", "S5", "N5")):
            res = _common.resolve_modules(*combo)
            self.assertTrue(res["valid"], f"Combo {combo} failed: {res['errors']}")

        ffmpeg_bin, _ = _common.check_ffmpeg()

        def make_wav(path: Path, freq: int, dur: float) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            r = subprocess.run(
                [ffmpeg_bin, "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"sine=frequency={freq}:duration={dur}", "-ac", "2", "-ar", "48000", str(path)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r.returncode, 0, r.stderr)

        with tempfile.TemporaryDirectory(prefix="cat-test-v05-") as td:
            res_init = run_script(
                "init_project.py",
                "paper-cutout-demo",
                "--projects-root",
                td,
                "--style",
                "A5",
                "--story",
                "S5",
                "--narrative",
                "N5",
                "--aspect-ratio",
                "16:9",
                "--fps",
                "24",
                "--duration",
                "42",
                "--cut-style",
                "soft_dip",
            )
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "paper-cutout-demo"
            cfg = _common.load_json(proj_dir / "project.json")
            self.assertEqual(cfg["skill_version"], "0.6.0")
            self.assertEqual(cfg["style_id"], "A5")
            self.assertEqual(cfg["story_type_id"], "S5")
            self.assertEqual(cfg["narrative_mode_id"], "N5")
            self.assertEqual(cfg["video"]["width"], 1920)
            self.assertEqual(cfg["video"]["height"], 1080)
            self.assertEqual(cfg["video"]["fps"], 24)
            self.assertEqual(cfg["audio"]["dialogue_mode"], "silent")
            self.assertEqual(cfg["subtitles"]["mode"], "none")
            self.assertFalse(cfg["subtitles"]["enabled"])
            self.assertEqual(cfg["subtitles"]["languages"], [])

            story_text = (proj_dir / "story.md").read_text(encoding="utf-8")
            self.assertIn("Radiance", story_text)

            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            s1 = json.loads(json.dumps(base_shot))
            s1["shot_id"] = "shot_01"
            s1["scene_id"] = "SC01"
            s1["story_beat"] = "craft"
            s1["estimated_duration_sec"] = 3.0
            s1["clip_file"] = "clips/shot_01.mp4"
            s1["dialogue"] = None
            s1["narration"] = None
            s1["subtitle_zh"] = ""
            s1["subtitle_en"] = ""
            s1["audio_direction"] = "STRICTLY NO spoken words, NO narration, NO music. Crisp tailor scissors snipping cardstock."
            s1["image_prompt"] = "Handcrafted multi-layered backlit paper-cutout shadow-box 16:9 frame."
            s1["video_prompt"] = "Subject: Paper-cutout cat tailor.\nAudio Direction: STRICTLY NO spoken words, NO music. Crisp scissor snips."

            s2 = json.loads(json.dumps(base_shot))
            s2["shot_id"] = "shot_02"
            s2["scene_id"] = "SC02"
            s2["story_beat"] = "radiance"
            s2["estimated_duration_sec"] = 3.0
            s2["clip_file"] = "clips/shot_02.mp4"
            s2["dialogue"] = None
            s2["narration"] = None
            s2["subtitle_zh"] = ""
            s2["subtitle_en"] = ""
            s2["audio_direction"] = "STRICTLY NO spoken words, NO narration, NO music. Brass lightbox toggle click and warm crowd applause."
            s2["image_prompt"] = "Handcrafted multi-layered backlit paper-cutout shadow-box 16:9 radiance reveal frame."
            s2["video_prompt"] = "Subject: Glowing starlight paper coat.\nAudio Direction: STRICTLY NO spoken words, NO music. Brass toggle switch click."

            sb["shots"] = [s1, s2]
            _common.save_json(proj_dir / "storyboard.json", sb)

            res_cfg = run_script("validate_config.py", str(proj_dir))
            self.assertEqual(res_cfg.returncode, 0, res_cfg.stdout + res_cfg.stderr)
            cfg_val = json.loads(res_cfg.stdout)
            self.assertTrue(cfg_val["valid"])
            self.assertFalse(any("Silent Visual Story" in w for w in cfg_val["warnings"]))

            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            foley_txt = (proj_dir / "prompts" / "foley_cuesheet.txt").read_text(encoding="utf-8")
            self.assertIn("Crisp tailor scissors", foley_txt)
            bgm_txt = (proj_dir / "prompts" / "bgm_score.txt").read_text(encoding="utf-8")
            self.assertIn("shadow-box", bgm_txt.lower())
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("Copy Foley Cue Sheet", html_text)
            self.assertIn("id=\"silent\"", html_text)
            self.assertIn("beat-radiance", html_text)

            make_clip(proj_dir / "clips" / "shot_01.mp4", 1280, 720, 24, 3.0, with_audio=True, freq=420)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 1280, 720, 24, 3.0, with_audio=True, freq=540)
            make_wav(proj_dir / "audio" / "bgm.wav", 260, 6.0)
            cfg["audio"]["background_music"] = True
            cfg["audio"]["bgm_file"] = "audio/bgm.wav"
            cfg["audio"]["bgm_volume"] = 0.36
            _common.save_json(proj_dir / "project.json", cfg)

            res_exp = run_script("export_project.py", str(proj_dir))
            self.assertEqual(res_exp.returncode, 0, res_exp.stdout + res_exp.stderr)
            self.assertTrue((proj_dir / "output" / "final_clean.mp4").exists())
            self.assertFalse((proj_dir / "output" / "final_bilingual.mp4").exists())
            clean_meta = _common.probe_media(proj_dir / "output" / "final_clean.mp4")
            self.assertEqual(clean_meta["width"], 1920)
            self.assertEqual(clean_meta["height"], 1080)
            self.assertAlmostEqual(clean_meta["fps"], 24.0, delta=0.5)
            qr = _common.load_json(proj_dir / "quality_report.json")
            self.assertEqual(qr["gates"]["subtitles"]["status"], "skipped")
            pub_text = (proj_dir / "output" / "publishing.md").read_text(encoding="utf-8")
            self.assertIn("#PaperCutout", pub_text)
            self.assertIn("Clean Silent Master MP4", pub_text)

    def test_12_v06_modules_a6_s6_n3_ink_mystery_dialogue(self) -> None:
        for combo in (("A6", "S6", "N3"), ("A6", "S1", "N5"), ("A1", "S6", "N3"), ("A5", "S6", "N4")):
            res = _common.resolve_modules(*combo)
            self.assertTrue(res["valid"], f"Combo {combo} failed: {res['errors']}")

        ffmpeg_bin, _ = _common.check_ffmpeg()

        def make_wav(path: Path, freq: int, dur: float) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            r = subprocess.run(
                [ffmpeg_bin, "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"sine=frequency={freq}:duration={dur}", "-ac", "2", "-ar", "48000", str(path)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r.returncode, 0, r.stderr)

        with tempfile.TemporaryDirectory(prefix="cat-test-v06-") as td:
            res_init = run_script(
                "init_project.py",
                "ink-mystery-demo",
                "--projects-root",
                td,
                "--style",
                "A6",
                "--story",
                "S6",
                "--narrative",
                "N3",
                "--aspect-ratio",
                "16:9",
                "--fps",
                "24",
                "--duration",
                "42",
                "--subtitle-style",
                "warm_gold",
            )
            self.assertEqual(res_init.returncode, 0, res_init.stderr)
            proj_dir = Path(td) / "ink-mystery-demo"
            cfg = _common.load_json(proj_dir / "project.json")
            self.assertEqual(cfg["skill_version"], "0.6.0")
            self.assertEqual(cfg["style_id"], "A6")
            self.assertEqual(cfg["story_type_id"], "S6")
            self.assertEqual(cfg["narrative_mode_id"], "N3")
            self.assertEqual(cfg["video"]["width"], 1920)
            self.assertEqual(cfg["video"]["height"], 1080)
            self.assertEqual(cfg["video"]["fps"], 24)
            self.assertEqual(cfg["audio"]["dialogue_mode"], "dialogue")
            self.assertEqual(cfg["audio"]["dialogue_lang"], "en")
            self.assertEqual(cfg["subtitles"]["style_preset"], "warm_gold")

            story_text = (proj_dir / "story.md").read_text(encoding="utf-8")
            self.assertIn("Counter-Clue", story_text)

            cb = _common.load_json(proj_dir / "character_bible.json")
            base_ch = cb["characters"][0]
            mo = json.loads(json.dumps(base_ch))
            mo["character_id"] = "CHAR_INSPECTOR_MO"
            mo["name"] = "Inspector Mo"
            mo["name_zh"] = "墨捕头"
            mo["voice_profile"] = "Deep resonant commanding mature British male baritone"
            qing = json.loads(json.dumps(base_ch))
            qing["character_id"] = "CHAR_MASTER_QING"
            qing["name"] = "Master Qing"
            qing["name_zh"] = "青先生"
            qing["voice_profile"] = "Smooth refined middle-aged male tenor, quiet intellectual poise"
            cb["characters"] = [mo, qing]
            _common.save_json(proj_dir / "character_bible.json", cb)

            sb = _common.load_json(proj_dir / "storyboard.json")
            base_shot = sb["shots"][0]
            shots = []
            for sid, beat, spk, line_en, line_zh in (
                ("shot_01", "clue", "CHAR_INSPECTOR_MO", "The jade seal vanished. Nobody left this pavilion.", "玉玺失窃了，今夜谁也没出过这座墨阁。"),
                ("shot_02", "suspect", "CHAR_MASTER_QING", "Look closer, Inspector. That pawprint has a chipped claw.", "捕头细看，那枚朱砂印的左爪带着缺口。"),
            ):
                sh = json.loads(json.dumps(base_shot))
                sh["shot_id"] = sid
                sh["story_beat"] = beat
                sh["estimated_duration_sec"] = 3.0
                sh["characters"] = [spk]
                sh["clip_file"] = f"clips/{sid}.mp4"
                sh["dialogue"] = {
                    "speaker_id": spk,
                    "language": "en",
                    "line": line_en,
                    "timing": "0.4s - 2.5s",
                }
                sh["subtitle_zh"] = line_zh
                sh["subtitle_en"] = line_en
                sh["image_prompt"] = f"Traditional Chinese ink-wash shuimo 16:9 frame for {sid}."
                sh["video_prompt"] = f"Subject: {spk}.\nAudio Direction: STRICTLY NO background music. {spk} speaks \"{line_en}\"."
                shots.append(sh)
            sb["shots"] = shots
            _common.save_json(proj_dir / "storyboard.json", sb)

            res_cfg = run_script("validate_config.py", str(proj_dir))
            self.assertEqual(res_cfg.returncode, 0, res_cfg.stdout + res_cfg.stderr)
            self.assertTrue(json.loads(res_cfg.stdout)["valid"])

            res_ren = run_script("render_storyboard.py", str(proj_dir))
            self.assertEqual(res_ren.returncode, 0, res_ren.stderr)
            bgm_txt = (proj_dir / "prompts" / "bgm_score.txt").read_text(encoding="utf-8")
            self.assertIn("guqin", bgm_txt.lower())
            dlg_manifest = _common.load_json(proj_dir / "prompts" / "dialogue_manifest.json")
            self.assertEqual(dlg_manifest["shots"][0]["speaker_id"], "CHAR_INSPECTOR_MO")
            self.assertEqual(dlg_manifest["shots"][1]["speaker_id"], "CHAR_MASTER_QING")
            html_text = (proj_dir / "storyboard.html").read_text(encoding="utf-8")
            self.assertIn("beat-clue", html_text)
            self.assertIn("beat-suspect", html_text)

            make_clip(proj_dir / "clips" / "shot_01.mp4", 1280, 720, 24, 3.0, with_audio=True, freq=360)
            make_clip(proj_dir / "clips" / "shot_02.mp4", 1280, 720, 24, 3.0, with_audio=True, freq=480)
            make_wav(proj_dir / "audio" / "bgm.wav", 240, 6.0)
            cfg["audio"]["background_music"] = True
            cfg["audio"]["bgm_file"] = "audio/bgm.wav"
            _common.save_json(proj_dir / "project.json", cfg)

            res_exp = run_script("export_project.py", str(proj_dir))
            self.assertEqual(res_exp.returncode, 0, res_exp.stdout + res_exp.stderr)
            bi_meta = _common.probe_media(proj_dir / "output" / "final_bilingual.mp4")
            self.assertEqual(bi_meta["width"], 1920)
            self.assertEqual(bi_meta["height"], 1080)
            self.assertAlmostEqual(bi_meta["fps"], 24.0, delta=0.5)
            self.assertEqual(bi_meta["audio_sample_rate"], 48000)
            pub_text = (proj_dir / "output" / "publishing.md").read_text(encoding="utf-8")
            self.assertIn("#ChineseInkWash", pub_text)
            self.assertIn("中式水墨国风", pub_text)


if __name__ == "__main__":
    unittest.main()
