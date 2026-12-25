"""Tests for the public clip_tools helpers."""

from clip_tools import chunk_words, gain_for_target, hook_score, platform_safe_zone


def test_chunk_words() -> None:
    assert chunk_words("one two three four five", max_words=3) == [
        ["one", "two", "three"],
        ["four", "five"],
    ]


def test_gain_for_target() -> None:
    assert gain_for_target(-20.0, target_lufs=-14.0) == 6.0


def test_hook_score_is_normalised() -> None:
    score = hook_score("Stop scrolling: 3 mistakes killing your retention")
    assert 0.0 <= score <= 1.0


def test_platform_safe_zone() -> None:
    zone = platform_safe_zone("youtube_shorts", 1080, 1920)
    assert zone is not None
