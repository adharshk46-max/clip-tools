"""Tests for the public clip_tools helpers."""

from clip_tools import chunk_words, gain_for_target, hook_score, platform_safe_zone


def test_chunk_words() -> None:
    assert chunk_words("one two three four five", max_words=3) == [
        "one two three",
        "four five",
    ]


def test_gain_for_target() -> None:
    assert gain_for_target(-20.0) == 6.0


def test_hook_score() -> None:
    result = hook_score("Stop scrolling: 3 mistakes killing your retention")
    assert 0 <= result["score"] <= result["max"]


def test_platform_safe_zone() -> None:
    zone = platform_safe_zone("tiktok")
    assert zone["width"] == 1080
    assert zone["safe_width"] == 880
