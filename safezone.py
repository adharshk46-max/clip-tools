"""Safe-zone helpers for placing text and graphics in video clips.

Coordinates are in pixels, with the origin at the top-left of the frame.
Margins are fractions of the frame size (0.05 means 5%).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rect:
    """An axis-aligned rectangle inside a video frame."""

    x: int
    y: int
    width: int
    height: int

    @property
    def right(self):
        return self.x + self.width

    @property
    def bottom(self):
        return self.y + self.height

    def contains(self, px, py):
        """Return True if the point (px, py) lies inside this rectangle."""
        return self.x <= px < self.right and self.y <= py < self.bottom


# Margin presets as (top, right, bottom, left) fractions, chosen to keep
# captions clear of each platform's on-screen interface.
PLATFORM_MARGINS = {
    "youtube_shorts": (0.08, 0.12, 0.22, 0.05),
    "tiktok": (0.08, 0.14, 0.24, 0.05),
    "instagram_reels": (0.08, 0.12, 0.22, 0.05),
    "landscape": (0.05, 0.05, 0.05, 0.05),
}


def safe_zone(frame_width, frame_height, margins=(0.05, 0.05, 0.05, 0.05)):
    """Return the Rect left after applying (top, right, bottom, left) margins."""
    if frame_width <= 0 or frame_height <= 0:
        raise ValueError("frame dimensions must be positive")
    top, right, bottom, left = margins
    if min(margins) < 0 or top + bottom >= 1 or left + right >= 1:
        raise ValueError("margins must leave a positive safe area")
    x = round(frame_width * left)
    y = round(frame_height * top)
    width = round(frame_width * (1 - left - right))
    height = round(frame_height * (1 - top - bottom))
    return Rect(x=x, y=y, width=width, height=height)


def platform_safe_zone(frame_width, frame_height, platform):
    """Return the safe zone for a known platform preset."""
    try:
        margins = PLATFORM_MARGINS[platform.lower()]
    except KeyError:
        known = ", ".join(sorted(PLATFORM_MARGINS))
        raise ValueError(f"unknown platform {platform!r}; choose one of: {known}") from None
    return safe_zone(frame_width, frame_height, margins)


if __name__ == "__main__":
    for name in PLATFORM_MARGINS:
        zone = platform_safe_zone(1080, 1920, name)
        print(f"{name}: x={zone.x} y={zone.y} "
              f"width={zone.width} height={zone.height}")
