"""30 s ad, test version C: real Pexels clips on every key line (hook, script, set-up, CTA); the 3D proof line stays.
Voice, music and loudness are untouched. Run with any Python that has Pillow. Pexels licence: ads OK, no credit needed."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
P = 'assets/pexels/'
FONT = ImageFont.truetype('sting/fonts/Inter-Bold.otf', 46)
# (clip, clip start s, ad start s, ad end s, crop or None, caption lines as wrapped in the film)
SHOTS = [
    ('6189267', 0.0, 0.0, 3.7, None, ["You're posting videos for your", "business… and nobody's buying."]),
    ('6931246', 1.0, 5.7, 7.7, None, ["That's why ExactHook exists. We write", "the script, then we run the ads."]),
    ('7947514', 0.0, 10.0, 12.5, '608:1080:300:0', ["We set up your campaign on Meta,", "TikTok or Google, inside your own ad", "account, and check your tracking."]),
    ('13929582', 0.0, 21.7667, 24.2667, None, ["Ready to turn views into customers?", "Apply at exacthook.com. It's free to", "apply."]),
]
CAP_FROM = {'6189267': 0.3}   # the first caption starts 0.3 s in, as in the film

def caption(lines, path):
    # film subtitle style: box bottom fixed at y=1240, 60 px per line, rgba(11,27,51,.76), radius 18
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    top = 1240 - (32 + 60 * len(lines))
    d.rounded_rectangle((50, top, 1030, 1240), 18, fill=(11, 27, 51, round(.76 * 255)))
    for i, t in enumerate(lines): d.text((540, top + 46 + 60 * i), t, font=FONT, fill='white', anchor='mm')
    im.save(path)

ins, fc, last = ['-i', 'out/exacthook-ad-30s-9x16.mp4'], '', '0:v'
for k, (cid, cs, a, b, crop, lines) in enumerate(SHOTS):
    cap = f'assets/pexels/cap-{cid}.png'; caption(lines, cap)
    ins += ['-ss', str(cs), '-t', str(b - a), '-i', P + cid + '.mp4', '-i', cap]
    v, c = 1 + 2 * k, 2 + 2 * k; n = round((b - a) * 30)
    pre = (f'crop={crop},' if crop else '') + 'fps=30,scale=1080:1920,setsar=1,'
    fc += (f"[{v}:v]{pre}zoompan=z='1+0.04*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,"
           f"eq=saturation=0.92,setpts=PTS-STARTPTS+{a}/TB[h{k}];"
           f"[h{k}][{c}:v]overlay=enable='gte(t,{a + CAP_FROM.get(cid, 0)})'[s{k}];"
           f"[{last}][s{k}]overlay=eof_action=pass:enable='between(t,{a},{b - 0.001})'[m{k}];")
    last = f'm{k}'
out = 'out/exacthook-ad-30s-real-clips-9x16.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc.rstrip(';'), '-map', f'[{last}]', '-map', '0:a',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
print(out)
