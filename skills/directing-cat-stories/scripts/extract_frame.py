#!/usr/bin/env python3
"""Extract the first, last, or specific timestamp frame from a video clip for continuity or covers."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from _common import check_ffmpeg, configure_stdio, probe_media, to_posix


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Extract a crisp frame from a video clip via FFmpeg.")
    p.add_argument("video_path", help="Input video file path")
    p.add_argument("output_image", help="Output image file path (.png or .jpg)")
    p.add_argument("--at", default="last", help="Position: 'first', 'last', or seconds (e.g., 2.5)")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv if argv is not None else sys.argv[1:])
    ffmpeg_bin, _ = check_ffmpeg()

    video_path = Path(args.video_path).resolve()
    out_path = Path(args.output_image).resolve()
    if not video_path.exists():
        print(f"Error: video file not found: {video_path}", file=sys.stderr)
        return 1

    meta = probe_media(video_path)
    dur = meta["duration_sec"]
    if args.at == "first":
        ts = 0.05 if dur > 0.1 else 0.0
    elif args.at == "last":
        ts = max(0.0, round(dur - 0.08, 3))
    else:
        ts = max(0.0, min(dur, float(args.at)))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    res = subprocess.run(
        [
            ffmpeg_bin,
            "-y",
            "-loglevel",
            "error",
            "-ss",
            str(ts),
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            "-q:v",
            "2",
            str(out_path),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if res.returncode != 0 or not out_path.exists():
        print(f"Error extracting frame: {res.stderr}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "status": "ok",
                "video": to_posix(video_path),
                "output_image": to_posix(out_path),
                "timestamp_sec": ts,
                "bytes": out_path.stat().st_size,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
