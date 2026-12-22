---
name: exacthook-explainer-studio
description: "Use when Peter wants an animated explainer or ad video made from scratch in code (no footage): a Shown-style 3D tabletop film with an AI voice, music, real proof screenshots, the client's animated logo, and 16:9, 9:16 and 30-second ad versions. This covers ExactHook's own videos and client or agency work sold under ExactHook. Also use it to quote, pitch or plan such a video for an agency."
---

# ExactHook Explainer Studio

This skill makes the kind of video ExactHook made for itself in December 2026: an 80-second explainer for YouTube, a vertical version for TikTok and Shorts, a 30-second ad cut, an animated logo, a YouTube banner and post copy. Everything is made in code, so there is no filming and no paid video AI.

The reference project, which you should copy and adapt, is **Apexcoreagency/exacthook-video** (private, `v2/`). Attach it with `add_repo` and read its README first. The engine is Peter's fork of **Lemo-Opuscar**, style *Tabletop App Flythrough* (`styles/desktop-flythrough`). Read Lemo's `AGENTS.md`, `DIRECTOR.md` and `TECHNIQUE.md` before building.

For editing footage Peter has filmed, use `apexcore-video-editor` instead. That skill also holds the ApexCore brand rules.

## Rules that never bend

- **Peter reviews before anything goes out.** Never publish, post or send to a client yourself. A change to a live website needs his OK first, so tell him exactly what will change.
- **Real proof only.** Use a client result, screenshot, review or logo only with the client's permission, and only as it really happened. Put "results vary by business" next to any result. Never write income claims or guarantees.
- **Client videos use the client's brand:** their logo (drawn from their own SVG, never redrawn or recoloured), colours and fonts. For **white-label** agency work, no ExactHook name or credit may appear anywhere: not in the video, the file names, the metadata, the review links or the invoice wording the end client sees.
- **AI voice disclosure:** tell Peter to tick the platform's AI / synthetic-content label when he uploads (YouTube "Altered or synthetic content", TikTok "AI-generated content"). Never clone a real person's voice without their written permission.
- **Fonts, music and SFX** must be ones you made or that are licensed for commercial use. Inter and IBM Plex are SIL OFL, and Lemo's sampler packs list their licences in `core/audio/INSTRUMENTS.md`. Log anything else.

## The pipeline

Follow these stages in order. Show Peter something at the end of each stage marked **(show)** before you move on.

| # | Stage | Output | Time |
|---|---|---|---|
| 0 | Brief | answers to `references/client-brief.md` | one round of questions |
| 1 | Script **(show)** | 12–15 voice lines, about 75 s | 20 min |
| 2 | Voice | one WAV per line, checked by speech recognition | 10 min |
| 3 | Timeline | `src/vo.js`, word cues | 5 min |
| 4 | Film build + stills **(show)** | key-frame contact sheet, 16:9 and 9:16 | 2–4 h |
| 5 | Music, SFX, mix | `out/mix.wav` at -15 dB ducking | 30 min |
| 6 | Full renders | `video_h.mp4`, `video_v.mp4` | ~35 min each on CPU |
| 7 | Logo sting | `sting_h/v.mp4`, `sting.wav` | 30 min |
| 8 | Assemble + 30 s cuts **(show)** | 3 finals + real-footage ad, all at -14 LUFS | 20 min |
| 9 | Extras | banner, post copy, captions, website embed | as asked |

### 0. Brief
Ask one round of questions using `AskUserQuestion` (see `references/client-brief.md`). Never guess a client's claims, prices or results.

### 1. Script
Use this shape, which worked for ExactHook:
1. **Hook (0–3 s):** the viewer's pain in their own words. "You're posting videos… and nobody's buying."
2. **Problem:** two lines.
3. **Turn:** "That's why [Brand] exists" plus a one-line promise. Add a 3-word beat ("Script. Launch. Report.").
4. **How it works:** 4–5 steps, each one line, each with a visible object.
5. **Proof:** 1–2 real results with numbers.
6. **Reassurance:** one line on control or safety ("in your own account").
7. **CTA:** one action and the URL.

Write numbers as digits in the subtitle overrides (819, 34,761, ₦4,000) and say them naturally in the voice line. Keep each line to 3–7 s.

### 2. Voice
Use Kokoro (`core/tts/tts.py`), voice `af_heart`, speed **1.12**. A short punchy line such as "Script. Launch. Report." uses 1.0. Check every line with `core/tts/asr_check.py` and the **small.en** model, because base.en mishears brand names. If a line fails, add a phonetic override in `vo/lines.json`, then re-check it.

### 3. Timeline
Run `audio/vo_timeline.py` with LEAD 0.6 s, per-line gaps of about 0.4 s and TAIL 4.6 s. You can force a line to start on a musical bar, as v04 was forced to 14.0 s for the drop. It writes `src/vo.js` and `vo/timeline.json`, with word timestamps for cueing actions.

### 4. Film build
Copy `v2/` from the reference repo, then edit:
- `src/cards.js`: the palette (paper, card, ink, accent from the client's brand) and fonts.
- `src/film.js`:
  - the cards: canvas-drawn UI, one per step, with a phone, a script and platform tiles;
  - the photo prints of real screenshots, placed in `img/` and each captioned "Verified [Brand] client · results vary by business";
  - the logo cards, using `mark()` and `wordmark()` and replaced with the client's mark;
  - the cast (Clip and the Owner);
  - the timing table `T`, with every action cued to a word in `words.json`.
- `src/shots.js`: the camera keys `[t, subject, dist, az, el, fov]`. Reading shots need elevation about 1.0–1.18. Shakes go on the big drops.

Then render stills at about 13 key times in **both** sizes:
`node $LIB/core/render/still.mjs . <t…> --size 1080x1920 --q n=1 --out <dir>`
Put them on one contact sheet and check them:
- no character standing on text, even mid-hop;
- every number readable;
- subtitles not covering the subject;
- nothing important in the 9:16 bottom 35 % or top 15 %.

### 5. Music, SFX, mix
- `audio/compose.py`: 120 BPM, one key. Keep the problem bars sparse, start the groove on the turn line, lift the strings on the proof, break down before the CTA, and land a big chord on the title card.
- `events.mjs` → `audio/foley.py`: every on-screen action gets a sound, pitched from `harmony.json`.
- `audio/mix.py`: duck the music by 15 dB under the voice.

### 6. Render
```
node $LIB/core/render/video.mjs . --fps 30 --workers 3 --q n=2 --size 1920x1080 --out out/video_h.mp4
node $LIB/core/render/video.mjs . --fps 30 --workers 3 --q n=2 --size 1080x1920 --out out/video_v.mp4
```
The page sizes itself from the viewport. In portrait the camera sits 1.75× further back, the subject is offset 400 px, and subtitles sit at `bottom:680px` with `width:max-content`. On CPU-only (SwiftShader) machines keep the shadow map at 2048 and the depth-of-field gather at N=28. A frame then takes about 3 s per worker.

### 7. Logo sting
Use `templates/sting/index.html`, a 3.2 s 2D canvas sting:
1. the mark pops in;
2. its lines draw on;
3. the dot drops with a bounce and a ripple;
4. the wordmark rises letter by letter;
5. the tagline fades in.

Replace `mark()` and the words with the client's logo, drawn from their SVG paths. Its sound is `templates/audio/sting.py`: a whoosh, a pop, one blip per line, a bell on the dot and a chime on the tagline. Run it with Lemo's `.venv` Python, which has scipy. Copy the fonts **into** the sting folder, because relative `../fonts` URLs break under the render server.

### 8. Assemble
- `templates/tools/assemble.sh h`: 16:9 for YouTube, **logo first**, with a 0.4 s crossfade into the film.
- `templates/tools/assemble.sh v`: 9:16 for TikTok, Reels and Shorts, **hook first, logo last**, because the first 3 seconds decide the scroll.
- `templates/tools/adcut.sh`: the 30 s ad.
  - Pick 4–5 lines: hook, turn, one step, one proof, CTA.
  - Every jump must be a whole number of beats (0.5 s at 120 BPM), so the music never stumbles. The script asserts this.
  - Subtitles stay up until the next line starts, so start each segment after the previous line's *next* line begins.
- Both run two-pass loudnorm to **-14 LUFS, true peak -1.5**. Shift the 16:9 captions by the sting length with `ffmpeg -itsoffset 2.8 -i in.srt -c copy out.srt`.

- `templates/tools/realclips.py`: the **real-footage version** of the 30 s ad. Peter's standing rule: real Pexels clips of real people on the key lines, 1.5–3 s each, mixed with the 3D scenes. Facebook and TikTok viewers respond to real people, so always deliver this version next to the 3D-only cut and let the client test both.
  - Put clips on the hook, one "what we do" line, one step line and the CTA. **Never cover a proof screen** (real results, reviews, numbers) with stock footage, and never let a stock person look like the client's customer giving a testimonial.
  - Start and end each clip on a beat. The script redraws the film's caption on top in the same style, so the caption doesn't jump at the cut.
  - Finding clips: in Dec 2026 Pexels stopped giving out new API keys. Search the web limited to pexels.com, then download `https://videos.pexels.com/video-files/{id}/{id}-hd_1080_1920_25fps.mp4` (try 30fps/24fps or `uhd_2160_3840_*` if that 404s). Landscape clips work with a 608×1080 crop. List every clip ID in the delivery note. The Pexels licence allows ads and needs no credit.

QC by pulling frames at every cut and on every subtitle change into one contact sheet, then look at it.

### 9. Extras
- **YouTube banner:** use `templates/banner/index.html` (2560×1440). Everything that must be read goes in the centre 1546×423 (phones). Side cards only appear on computers and TVs.
- **Post copy:**
  - YouTube: title, description with chapters from 0:00 (each ≥10 s) and an AI-voice line.
  - Instagram: bio of 150 characters or fewer, plus a Reel caption.
  - WhatsApp: a Status line plus a broadcast message.
- **Website embed:** use privacy-enhanced YouTube (`youtube-nocookie.com`), loaded only on click. Add a row to the privacy policy. For the poster, re-render a still with the frame shifted (`?px=-260&py=-230`) so the centred play button doesn't cover the logo. This is a live-site change, so it needs Peter's OK.

## Delivery

- Send the finals with `SendUserFile`, plus a short beat sheet and what was not checked. Say plainly that frames were checked but the audio was not listened to.
- Save to Peter's Google Drive vault, "ApexCore Content Vault": one folder per video named `YYYY-MM-DD · Title`, with `YYYY-MM-DD_Title_FINAL-MASTER.mp4` and a `CAPTION · …` doc. The Drive connector refuses files over about 7 MB, so give Peter the exact names and let him upload the videos.
- Back up the project to a private GitHub repo. Git-ignore the raw silent renders (about 75 MB each).

## Gotchas (learned the hard way)

- Lemo's `mux.sh` needs ffmpeg 7. On 6.x, mux by hand with two-pass loudnorm, as `assemble.sh` does.
- `still.mjs` names files without the leading zero (`h_.5.jpg`).
- Lemo's Python helpers need its `.venv` (scipy and soundfile).
- An absolutely positioned `left:50%` subtitle bar shrinks to half the screen width. Fix it with `width:max-content`.
- `InstancedMesh` objects such as coins vanish when the camera is close. Set `frustumCulled = false`.
- A character's hop is drawn across the text it passes over. Check mid-hop frames too, not just landings.
- `readcheck.mjs` times out on CPU-only rendering. Do a visual QC of the contact sheets instead.
- The cloud workspace can't reach most outside websites or `youtube-nocookie.com`. Say what couldn't be tested.

## Selling it to agencies

See `references/agency-offer.md` for the offer, packages, pricing anchors, the white-label process, outreach rules and an email template. See `references/qc-checklist.md` before every delivery, and `references/tools.md` for open-source alternatives and AI-UGC options.
