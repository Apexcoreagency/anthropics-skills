"""Sound for the logo sting (sting/index.html), cued to its animation times. Usage: sting.py <dur> <out.wav>   (env LIB = lemo-opuscar)"""
import sys, os
import numpy as np, wave
sys.path.insert(0, os.path.join(os.environ['LIB'], 'core/audio'))
from sfx import SR, t_, env_exp, hp, lp, noise, norm, whoosh, thump, click, add

DUR = float(sys.argv[1]); out = np.zeros((int(DUR * SR), 2))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bell(f, d=1.6, v=1.0):
    tt = t_(d); return norm(sum(a * np.sin(2 * np.pi * f * r * tt) * env_exp(d, tau) for r, a, tau in [(1, 1, .6), (2.01, .4, .35), (3.0, .2, .2), (4.2, .1, .1)])) * v
def blip(f, d=.14, v=1.0):
    tt = t_(d); return norm(np.sin(2 * np.pi * f * tt) * env_exp(d, .03) * (1 - np.exp(-tt / .002))) * v
def pop(f0=380, f1=1300, d=.16, v=1.0):
    tt = t_(d); f = f0 + (f1 - f0) * tt / d; return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(d, .05)) * v
def pad(notes, d, v=1.0):   # soft D-major bed that swells and fades with the sting
    tt = t_(d); x = sum(np.sin(2 * np.pi * hz(m) * tt + k) + .3 * np.sin(2 * np.pi * hz(m) * 2.003 * tt) for k, m in enumerate(notes))
    e = np.minimum(1, tt / .5) * np.minimum(1, (d - tt) / .8); return norm(lp(x, 2500)) * e * v

add(out, pad([50, 57, 62, 66, 69], DUR), 0, .16)
add(out, whoosh(.35), 0, .45)
add(out, pop(), .2, .5); add(out, thump(f=60), .22, .55)
for i, (t, m) in enumerate([(.42, 86), (.54, 90), (.66, 93)]): add(out, blip(hz(m)), t, .28, pan=-.2 + .2 * i)   # one blip per line drawn: D, F#, A
for t, g in [(.976, 1), (1.093, .45), (1.151, .25)]: add(out, click(1.6, 1), t, .35 * g)   # the dot's bounces
add(out, bell(hz(86)), .976, .4)
add(out, whoosh(.3), 1.12, .3)
for m in (74, 78, 81, 86): add(out, bell(hz(m), 1.8), 1.75, .14)   # chime as the tagline lands
out = out / max(1e-9, np.abs(out).max()) * .7
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
