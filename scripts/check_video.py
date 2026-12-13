#!/usr/bin/env python3
"""Report the technical facts of a generated clip for QC.

Usage:
    python3 scripts/check_video.py clip.mp4 [--expect-duration 5]
        [--expect-width 720] [--expect-height 1280] [--expect-fps 24]

Prints duration, resolution, frame rate, and codecs (via ffprobe), and exits
non-zero if an expectation is not met. This catches the common failure where
a requested 5-second vertical clip comes back as a 10-second one before
anyone spends time watching it.
"""

import argparse
import json
import subprocess
import sys


def probe(path):
    cmd = [
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", path,
    ]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit(f"ffprobe failed for {path}: {out.stderr.strip()}")
    return json.loads(out.stdout)


def parse_fps(rate):
    if not rate or rate == "0/0":
        return None
    num, _, den = rate.partition("/")
    try:
        return float(num) / float(den) if den else float(num)
    except (ValueError, ZeroDivisionError):
        return None


def summarise(data):
    fmt = data.get("format", {})
    video = next((s for s in data.get("streams", [])
                  if s.get("codec_type") == "video"), {})
    audio = next((s for s in data.get("streams", [])
                  if s.get("codec_type") == "audio"), None)
    return {
        "duration_sec": float(fmt["duration"]) if fmt.get("duration") else None,
        "width": video.get("width"),
        "height": video.get("height"),
        "fps": parse_fps(video.get("avg_frame_rate") or video.get("r_frame_rate")),
        "video_codec": video.get("codec_name"),
        "audio_codec": audio.get("codec_name") if audio else None,
    }


def check(info, args):
    problems = []
    if args.expect_duration is not None and info["duration_sec"] is not None:
        if abs(info["duration_sec"] - args.expect_duration) > args.tolerance:
            problems.append(
                f"duration {info['duration_sec']:.2f}s != expected "
                f"{args.expect_duration}s (±{args.tolerance}s)")
    if args.expect_width is not None and info["width"] != args.expect_width:
        problems.append(f"width {info['width']} != expected {args.expect_width}")
    if args.expect_height is not None and info["height"] != args.expect_height:
        problems.append(
            f"height {info['height']} != expected {args.expect_height}")
    if args.expect_fps is not None and info["fps"] is not None:
        if abs(info["fps"] - args.expect_fps) > 0.5:
            problems.append(
                f"fps {info['fps']:.2f} != expected {args.expect_fps}")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="video file to inspect")
    parser.add_argument("--expect-duration", type=float, default=None)
    parser.add_argument("--expect-width", type=int, default=None)
    parser.add_argument("--expect-height", type=int, default=None)
    parser.add_argument("--expect-fps", type=float, default=None)
    parser.add_argument("--tolerance", type=float, default=0.6,
                        help="allowed duration deviation in seconds")
    args = parser.parse_args(argv)

    info = summarise(probe(args.path))
    print(json.dumps(info, indent=2))
    problems = check(info, args)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
