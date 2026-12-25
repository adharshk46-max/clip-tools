"""Basic usage examples for clip_tools."""

from clip_tools import chunk_words, gain_for_target, hook_score, platform_safe_zone


def main() -> None:
    print(platform_safe_zone("tiktok"))
    print(chunk_words("she called him master right there", max_words=3))
    print(gain_for_target(-20.0))
    print(hook_score("Stop scrolling: 3 mistakes killing your retention"))


if __name__ == "__main__":
    main()
