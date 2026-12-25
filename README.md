# clip-tools

Small, dependency-free Python helpers for short-form video clipping
(YouTube Shorts, TikTok, Instagram Reels): where to put text so platform
UI does not cover it, how to chunk captions, and the loudness maths for
ducking music under speech.

Born from real clipping work: captions hidden behind like buttons,
background music drowning voices, and hooks too long to read in two
seconds are the mistakes these helpers exist to prevent.

## Install

```bash
git clone https://github.com/adharshk46-max/clip-tools.git
cd clip-tools
python -m pip install -e .
```

Requires Python 3.9+. No runtime dependencies.

## Usage

### Safe zones

```python
from clip_tools import platform_safe_zone

zone = platform_safe_zone("tiktok")          # 1080x1920 by default
print(zone)                                  # Rect(x_min=60, y_min=260, x_max=840, y_max=1420)
print(zone.centre_x, zone.contains(540, 800))
```

Platforms: `youtube_shorts`, `tiktok`, `instagram_reels`, `universal`
(the intersection that is safe everywhere). Pass `width`/`height` for
other canvas sizes; the zone scales proportionally.

### Captions

```python
from clip_tools import chunk_words, caption_timing

chunk_words("she called him master right there", 3)
# ['she called him', 'master right there']

caption_timing("she called him master right there", 0.0, 3.0)
# [(0.0, 1.5, 'she called him'), (1.5, 3.0, 'master right there')]
```

`caption_timing` evenly distributes chunks when word-level timestamps
from a transcriber are unavailable.

### Loudness

```python
from clip_tools import gain_for_target, is_silent
from clip_tools.loudness import duck_gain_db

gain_for_target(-20)        # linear gain to reach -14 LUFS from -20
duck_gain_db(-10, -16, 14)  # dB to move music 14 dB under the voice
is_silent(-70)              # True: mute-segment check
```

### Hook check

```python
from clip_tools import hook_score
hook_score("5 minutes with mom?!")
# {'score': 5, 'max': 5, 'words': 4, 'reasons': [...]}
```

A transparent checklist (length, question, number, energy), not a
virality predictor.

## Examples

```bash
python examples/basic_usage.py
```

See `examples/ffmpeg_overlay_notes.md` for placing text with FFmpeg.

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Platform UI measurements are
especially welcome: safe zones drift as apps update their overlays.

## License

MIT. See [LICENSE](LICENSE).
