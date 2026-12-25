# Contributing

Thanks for helping improve clip-tools.

## Setup
```bash
git clone https://github.com/adharshk46-max/clip-tools.git
cd clip-tools
python -m pip install -e ".[dev]"
python -m pytest
```

## Guidelines
- Keep the library dependency-free (standard library only).
- Add or update tests for every behaviour change.
- Platform safe zones change over time: if a platform moves its UI,
  open an issue with a screenshot description and the new measurements.
- Small, focused pull requests are easiest to review.

## Reporting issues
Include your platform (Shorts/TikTok/Reels), canvas size, and where the
overlay covered your text.
