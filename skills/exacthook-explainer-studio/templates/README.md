# Templates

Copy these into a video project (a copy of `exacthook-video/v2`), then change the brand.

| File | What it is | Change for a client |
|---|---|---|
| `sting/index.html` | A 3.2 s animated logo (`?d=` sets the length), 16:9 and 9:16 | `mark()` → the client's SVG paths; the words in `render()`; the colours at the top |
| `audio/sting.py` | Sound for the sting, cued to its animation times | Only the times, if you change the animation |
| `tools/assemble.sh` | Logo + film, crossfade, -14 LUFS (`h` = logo first, `v` = logo last) | `FD` (film length) and `SD` (sting length) |
| `tools/adcut.sh` | A 30 s ad cut from the vertical render, on the beat | `SEG` (start/end of each kept line) |
| `tools/realclips.py` | The 30 s ad with real Pexels clips on the key lines, captions redrawn on top | `SHOTS` (clip, times, crop, caption lines as wrapped in the film) |
| `banner/index.html` | YouTube banner, 2560×1440, with the phone-safe area marked in the comment | The text, the side cards, the logo |

The fonts are Inter (SIL Open Font License 1.1). The banner also uses IBM Plex Mono (OFL); copy `IBMPlexMono-Medium.ttf` next to it.
Render the banner with Playwright: viewport 2560×1440, `deviceScaleFactor: 1`, wait for `document.fonts.ready`, then take a screenshot.
