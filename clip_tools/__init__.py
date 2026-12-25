"""clip_tools: small, dependency-free helpers for short-form video clipping."""
from .safezone import Rect, safe_box, platform_safe_zone, PLATFORMS
from .captions import chunk_words, caption_timing, wrap_caption
from .loudness import db_to_linear, linear_to_db, gain_for_target, is_silent
from .hooks import hook_score
__all__=["Rect","safe_box","platform_safe_zone","PLATFORMS","chunk_words","caption_timing","wrap_caption","db_to_linear","linear_to_db","gain_for_target","is_silent","hook_score"]
__version__="0.2.0"
