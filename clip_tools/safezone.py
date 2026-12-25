"""Safe-zone geometry for vertical (9:16) short-form video.

Platforms overlay UI (like/comment rails, captions, headers) on top of
video. Text placed under that UI is unreadable. These helpers return a
conservative rectangle, in pixels, where hooks and captions stay clear
of the overlays on YouTube Shorts, TikTok, and Instagram Reels.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Rect:
    x_min: int; y_min: int; x_max: int; y_max: int
    @property
    def width(self): return self.x_max-self.x_min
    @property
    def height(self): return self.y_max-self.y_min
    @property
    def centre_x(self): return (self.x_min+self.x_max)//2
    def contains(self, x, y): return self.x_min<=x<=self.x_max and self.y_min<=y<=self.y_max
    def as_dict(self): return {"x_min":self.x_min,"y_min":self.y_min,"x_max":self.x_max,"y_max":self.y_max,"centre_x":self.centre_x}

# Fractions of a 1080x1920 canvas kept clear, per platform.
# Derived from the common overlays: top header, bottom caption/action
# bar, and the right-hand action rail.
PLATFORMS={
    "youtube_shorts": (60/1080, 260/1920, 860/1080, 1450/1920),
    "tiktok":         (60/1080, 260/1920, 840/1080, 1420/1920),
    "instagram_reels":(60/1080, 280/1920, 860/1080, 1440/1920),
    "universal":      (60/1080, 280/1920, 840/1080, 1420/1920),
}

def platform_safe_zone(platform="universal", width=1080, height=1920):
    """Return the safe Rect for a platform at any canvas size."""
    if platform not in PLATFORMS:
        raise ValueError(f"unknown platform {platform!r}; choose from {sorted(PLATFORMS)}")
    if width<=0 or height<=0: raise ValueError("width and height must be positive")
    fx0,fy0,fx1,fy1=PLATFORMS[platform]
    return Rect(round(fx0*width),round(fy0*height),round(fx1*width),round(fy1*height))

def safe_box(width=1080, height=1920):
    """Backwards-compatible dict form of the universal safe zone."""
    return platform_safe_zone("universal",width,height).as_dict()
