"""Tests for scripts/check_video.py (no ffprobe needed for the unit parts)."""

import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import check_video  # noqa: E402


def test_parse_fps():
    assert check_video.parse_fps("24/1") == 24.0
    assert check_video.parse_fps("30000/1001") == 30000 / 1001
    assert check_video.parse_fps("0/0") is None
    assert check_video.parse_fps(None) is None


def test_summarise():
    data = {
        "format": {"duration": "5.04"},
        "streams": [
            {"codec_type": "video", "width": 720, "height": 1280,
             "avg_frame_rate": "24/1", "codec_name": "h264"},
            {"codec_type": "audio", "codec_name": "aac"},
        ],
    }
    info = check_video.summarise(data)
    assert info == {
        "duration_sec": 5.04, "width": 720, "height": 1280, "fps": 24.0,
        "video_codec": "h264", "audio_codec": "aac",
    }


def _args(**overrides):
    base = dict(expect_duration=5.0, expect_width=720, expect_height=1280,
                expect_fps=24.0, tolerance=0.6)
    base.update(overrides)
    return argparse.Namespace(**base)


def test_check_passes_within_tolerance():
    info = {"duration_sec": 5.04, "width": 720, "height": 1280, "fps": 24.0}
    assert check_video.check(info, _args()) == []


def test_check_catches_wrong_duration():
    # The classic failure: asked for 5s, model returned 10s.
    info = {"duration_sec": 10.0, "width": 720, "height": 1280, "fps": 24.0}
    problems = check_video.check(info, _args())
    assert len(problems) == 1 and "duration" in problems[0]


def test_check_catches_wrong_size_and_fps():
    info = {"duration_sec": 5.0, "width": 1280, "height": 720, "fps": 30.0}
    problems = check_video.check(info, _args())
    assert len(problems) == 3
