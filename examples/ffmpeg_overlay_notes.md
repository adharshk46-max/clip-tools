# FFmpeg overlay notes

Keep captions inside the platform safe zone returned by `platform_safe_zone`.
For TikTok at 1080x1920, the safe width is 880 px with a 60 px left margin,
so place caption text starting at x=60 and keep it within that width.

Example drawtext overlay:

```bash
ffmpeg -i in.mp4 -vf "drawtext=text='she called him':fontsize=64:x=60:y=h-500:fontcolor=white:borderw=3" -c:a copy out.mp4
```

Adjust `y` so captions stay clear of the bottom platform UI, and re-check
the safe zone for each target platform before rendering.
