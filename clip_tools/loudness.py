"""Loudness maths for clip audio.

Short-form platforms normalise around -14 LUFS. These helpers convert
between decibels and linear gain and compute the gain needed to reach
a target level, e.g. to duck background music under speech.
"""
import math

def db_to_linear(db):
    """Convert decibels to a linear amplitude multiplier."""
    return 10**(db/20)

def linear_to_db(linear):
    """Convert a linear amplitude multiplier to decibels."""
    if linear<=0: raise ValueError("linear must be positive")
    return 20*math.log10(linear)

def gain_for_target(current_db, target_db=-14.0):
    """Linear gain that moves audio from current_db to target_db."""
    return db_to_linear(target_db-current_db)

def duck_gain_db(music_db, voice_db, below_voice_db=14.0):
    """dB adjustment so music sits `below_voice_db` under the voice."""
    return (voice_db-below_voice_db)-music_db

def is_silent(mean_db, threshold_db=-60.0):
    """True when a segment is effectively silent (mute-segment check)."""
    return mean_db<=threshold_db
