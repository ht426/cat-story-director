#!/usr/bin/env python3
"""Compose all shot video clips into a 9:16 1080x1920 30fps clean master MP4 with native audio."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from _common import (
    check_ffmpeg,
    configure_stdio,
    load_json,
    probe_media,
    resolve_existing_clip,
    save_json,
    to_posix,
)


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Compose shot clips into final_clean.mp4 and output/timeline.json.")
    p.add_argument("project_dir", help="Path to the project directory")
    p.add_argument("--output", default=None, help="Output MP4 path (default: <project_dir>/output/final_clean.mp4)")
    p.add_argument("--bgm", default=None, help="Optional single full-length background music file path")
    p.add_argument("--bgm-volume", type=float, default=None, help="BGM relative volume (default: 0.15)")
    p.add_argument("--allow-silent", action="store_true", help="Allow clips without audio streams by inserting silence")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    ffmpeg_bin, _ = check_ffmpeg()

    project_dir = Path(args.project_dir).resolve()
    cfg = load_json(project_dir / "project.json")
    sb_doc = load_json(project_dir / "storyboard.json")
    shots = sb_doc.get("shots", [])

    if not shots:
        print("Error: storyboard.json contains no shots.", file=sys.stderr)
        return 2

    vid_cfg = cfg.get("video", {})
    width = (int(vid_cfg.get("width", 1080)) // 2) * 2
    height = (int(vid_cfg.get("height", 1920)) // 2) * 2
    fps = int(round(float(vid_cfg.get("fps", 30))))

    audio_cfg = cfg.get("audio", {})
    bgm_path: Path | None = None
    if args.bgm:
        cand = Path(args.bgm)
        if cand.exists():
            bgm_path = cand.resolve()
        elif not cand.is_absolute() and (project_dir / cand).exists():
            bgm_path = (project_dir / cand).resolve()
        else:
            bgm_path = cand.resolve()
    elif audio_cfg.get("background_music") and audio_cfg.get("bgm_file"):
        raw_bgm = Path(str(audio_cfg.get("bgm_file")))
        bgm_path = raw_bgm.resolve() if raw_bgm.is_absolute() else (project_dir / raw_bgm).resolve()
    if bgm_path and not bgm_path.exists():
        print(f"Error: BGM file not found: {bgm_path}", file=sys.stderr)
        return 1
    bgm_volume = args.bgm_volume if args.bgm_volume is not None else float(audio_cfg.get("bgm_volume", 0.22))

    missing_clips = []
    silent_clips = []
    plan = []

    for sh in shots:
        sid = sh["shot_id"]
        clip_p = resolve_existing_clip(project_dir, sh)
        if clip_p is None:
            missing_clips.append(sid)
            continue
        meta = probe_media(clip_p)
        if not meta["has_video"] or meta["duration_sec"] <= 0:
            print(f"Error: invalid/corrupt video clip for {sid}: {clip_p}", file=sys.stderr)
            return 1
        if not meta["has_audio"]:
            silent_clips.append(sid)

        t_start = max(0.0, float(sh.get("trim_start") or 0.0))
        t_end = float(sh["trim_end"]) if sh.get("trim_end") is not None else meta["duration_sec"]
        t_end = min(meta["duration_sec"], t_end)
        dur = round(max(0.1, t_end - t_start), 3)
        plan.append(
            {
                "shot_id": sid,
                "scene_id": str(sh.get("scene_id") or ""),
                "transition_in": sh.get("transition_in"),
                "clip_path": clip_p,
                "meta": meta,
                "trim_start": t_start,
                "duration": dur,
                "has_dialogue": bool(sh.get("dialogue")),
            }
        )

    if missing_clips:
        print(f"Error: cannot compose — missing video clips for shots: {', '.join(missing_clips)}", file=sys.stderr)
        return 1

    if silent_clips and not args.allow_silent:
        print(
            "Error: native audio missing in clip(s): "
            f"{', '.join(silent_clips)}. Regenerate with Flow native audio or pass --allow-silent explicitly.",
            file=sys.stderr,
        )
        return 1

    warnings = []
    if silent_clips and args.allow_silent:
        warnings.append(f"Inserted silent audio track for clip(s) lacking native audio: {', '.join(silent_clips)}")

    filter_lines = []
    v_labels = []
    a_labels = []
    timeline_shots = []
    dialogue_windows: list[tuple[float, float]] = []
    cursor = 0.0

    cut_style = str(cfg.get("editing", {}).get("cut_style") or "hard_cut")
    n_plan = len(plan)
    for idx, item in enumerate(plan):
        dur = item["duration"]
        t_start = item["trim_start"]
        fade_d = round(min(0.04, dur / 4.0), 3)
        fade_out_st = round(max(0.0, dur - fade_d), 3)

        prev_scene = plan[idx - 1]["scene_id"] if idx > 0 else item["scene_id"]
        next_scene = plan[idx + 1]["scene_id"] if idx + 1 < n_plan else item["scene_id"]
        v_fades: list[str] = []
        if item.get("transition_in") == "fade_black" or (cut_style == "soft_dip" and idx > 0 and item["scene_id"] != prev_scene):
            vfd = round(min(0.35, dur / 4.0), 3)
            v_fades.append(f"fade=t=in:st=0:d={vfd}")
        if cut_style == "soft_dip" and ((idx + 1 < n_plan and item["scene_id"] != next_scene) or idx + 1 == n_plan):
            vfd = round(min(0.5 if idx + 1 == n_plan else 0.35, dur / 3.0), 3)
            vf_st = round(max(0.0, dur - vfd), 3)
            v_fades.append(f"fade=t=out:st={vf_st}:d={vfd}")
        v_fade_chain = ("," + ",".join(v_fades)) if v_fades else ""

        filter_lines.append(
            f"[{idx}:v]trim=start={t_start}:duration={dur},setpts=PTS-STARTPTS,"
            f"fps={fps},scale={width}:{height}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height},setsar=1,format=yuv420p{v_fade_chain}[v{idx}]"
        )
        v_labels.append(f"[v{idx}]")

        if item["meta"]["has_audio"]:
            filter_lines.append(
                f"[{idx}:a]atrim=start={t_start}:duration={dur},asetpts=PTS-STARTPTS,"
                f"aresample=48000,aformat=channel_layouts=stereo,"
                f"afade=t=in:st=0:d={fade_d},afade=t=out:st={fade_out_st}:d={fade_d}[a{idx}]"
            )
        else:
            filter_lines.append(
                f"anullsrc=channel_layout=stereo:sample_rate=48000,atrim=duration={dur},asetpts=PTS-STARTPTS[a{idx}]"
            )
        a_labels.append(f"[a{idx}]")

        timeline_shots.append(
            {
                "shot_id": item["shot_id"],
                "clip_file": to_posix(item["clip_path"].relative_to(project_dir)),
                "trim_start": t_start,
                "duration_sec": dur,
                "start_sec": round(cursor, 3),
                "end_sec": round(cursor + dur, 3),
                "has_native_audio": item["meta"]["has_audio"],
            }
        )
        if item["has_dialogue"]:
            dialogue_windows.append((round(cursor, 3), round(cursor + dur, 3)))
        cursor += dur

    total_dur = round(cursor, 3)
    n_shots = len(plan)
    filter_lines.append(f"{''.join(v_labels)}concat=n={n_shots}:v=1:a=0[vout]")
    filter_lines.append(f"{''.join(a_labels)}concat=n={n_shots}:v=0:a=1[acat]")
    filter_lines.append("[acat]loudnorm=I=-16:TP=-1.5:LRA=11[anorm]")

    if bgm_path is not None:
        bgm_idx = n_shots
        bgm_fade_in = round(min(1.2, total_dur / 4.0), 3)
        bgm_fade_out = round(min(2.5, total_dur / 3.0), 3)
        bgm_fade_out_st = round(max(0.0, total_dur - bgm_fade_out), 3)
        if dialogue_windows:
            duck_vol = round(bgm_volume * 0.55, 4)
            cond = "+".join(f"between(t,{s},{e})" for s, e in dialogue_windows)
            vol_filter = f"volume='if({cond},{duck_vol},{bgm_volume})':eval=frame"
        else:
            vol_filter = f"volume={bgm_volume}"
        filter_lines.append(
            f"[{bgm_idx}:a]atrim=duration={total_dur},asetpts=PTS-STARTPTS,"
            f"aresample=48000,aformat=channel_layouts=stereo,"
            f"loudnorm=I=-16:TP=-1.5:LRA=11,"
            f"afade=t=in:st=0:d={bgm_fade_in},afade=t=out:st={bgm_fade_out_st}:d={bgm_fade_out},"
            f"{vol_filter}[bgm]"
        )
        filter_lines.append(
            "[anorm][bgm]amix=inputs=2:duration=first:dropout_transition=2:normalize=0,"
            "alimiter=limit=0.95:attack=5:release=50[aout]"
        )
    else:
        filter_lines.append("[anorm]anull[aout]")

    out_path = Path(args.output).resolve() if args.output else (project_dir / "output" / "final_clean.mp4")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    tmp_dir = Path(tempfile.mkdtemp(prefix="cat-compose-"))
    try:
        filter_script = tmp_dir / "compose_filter.txt"
        filter_script.write_text(";\n".join(filter_lines) + "\n", encoding="utf-8")

        cmd = [ffmpeg_bin, "-y", "-loglevel", "error"]
        for item in plan:
            cmd.extend(["-i", str(item["clip_path"])])
        if bgm_path is not None:
            cmd.extend(["-stream_loop", "-1", "-i", str(bgm_path)])

        cmd.extend(
            [
                "-filter_complex_script",
                str(filter_script),
                "-map",
                "[vout]",
                "-map",
                "[aout]",
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "18",
                "-pix_fmt",
                "yuv420p",
                "-r",
                str(fps),
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                str(out_path),
            ]
        )

        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
        if res.returncode != 0:
            print(f"FFmpeg compose failed:\n{res.stderr}", file=sys.stderr)
            return 1
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    out_meta = probe_media(out_path)
    timeline_path = project_dir / "output" / "timeline.json"
    save_json(
        timeline_path,
        {
            "project_name": cfg.get("project_name"),
            "output_clean": to_posix(out_path),
            "total_duration_sec": out_meta["duration_sec"],
            "width": out_meta["width"],
            "height": out_meta["height"],
            "fps": out_meta["fps"],
            "shots": timeline_shots,
        },
    )

    print(
        json.dumps(
            {
                "status": "ok",
                "output_clean": to_posix(out_path),
                "timeline_json": to_posix(timeline_path),
                "resolution": f"{out_meta['width']}x{out_meta['height']}",
                "fps": out_meta["fps"],
                "duration_sec": out_meta["duration_sec"],
                "has_audio": out_meta["has_audio"],
                "warnings": warnings,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
