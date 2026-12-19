# QC before delivery

Pull frames at each cut, at each subtitle change and at 0 s, 1 s, 3 s and the last second. Lay them out on a contact sheet with ffmpeg `xstack`, then look at them.

## Picture
- [ ] The hook is readable in the first 3 seconds, and the first frame isn't blank.
- [ ] No character stands on, or hops across, text or a number.
- [ ] Every number in a proof shot is readable, and its "results vary" caption is visible.
- [ ] The logo is the client's own artwork, not distorted, recoloured or cropped.
- [ ] **9:16:** subtitles and key content stay out of the bottom 35 % and the top 15 %, and away from the right-hand button rail.
- [ ] **16:9 poster or website cover:** the centred play button doesn't cover the logo.

## Words
- [ ] Subtitles match the voice word for word, with brand names spelled right.
- [ ] No subtitle from the previous line shows after a cut.
- [ ] No claim appears that the client didn't give in writing. There are no income claims or guarantees.

## Sound
- [ ] -14 LUFS integrated and true peak at -1.5 dB or lower. Measure with `ffmpeg -af ebur128=peak=true`.
- [ ] Cuts in the ad version are on whole beats.
- [ ] The music is ducked under the voice (about -15 dB).
- [ ] Say in the delivery note if you couldn't listen to the audio.

## Delivery note
- [ ] What each file is for (YouTube, TikTok/Reels/Shorts, ads).
- [ ] The AI-voice label reminder for each platform.
- [ ] What wasn't checked, and any known small flaw, with its timestamp.
