"""The sounds of the music box, all ours: one eight-bar tune as a lullaby, a march and a shanty, plus a slip of trumpet, a drum, a bell and a sleepy hum.
python experiments/tunes.py   puts them beside the voice clips, as m1.wav, m2.wav ... of each scene. They stand in the scene's T like a spoken line, so tools/mix.py places them.
"""
import pathlib, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
V = pathlib.Path(__file__).resolve().parents[1]; R = V.parents[1]; SR = 24000; rng = np.random.default_rng(3); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
TUNE = [(78, 1), (74, 1), (81, 1), (79, 2), (76, 1), (74, 1), (78, 1), (71, 1), (73, 2), (69, 1), (74, 1), (76, 1), (79, 1), (78, 2), (73, 1), (74, 3)]        # steps of the D major scale, written for this film
low = lambda x, f: sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)


def comb(f, d=1.6):
    """One tooth of a music box: a fast, glassy pluck."""
    t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) * np.exp(-3.2 * t) + .35 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-9 * t) + .12 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-24 * t)) * (1 - np.exp(-t / .002)) * np.clip((d - t) / .2, 0, 1)
def brass(f, d):
    t = np.arange(int((d + .08) * SR)) / SR; e = np.clip(t / .035, 0, 1) * np.clip((d + .08 - t) / .08, 0, 1); p = 2 * np.pi * f * t + .05 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t / .3, 0, 1); return sum(np.sin(k * p) * e ** (.7 + .25 * k) / k ** .95 for k in range(1, 8)) * .42
def reed(f, d):
    t = np.arange(int((d + .06) * SR)) / SR; e = np.clip(t / .03, 0, 1) * np.clip((d + .06 - t) / .06, 0, 1); return sum(np.sin(2 * np.pi * f * c * k * t) / k ** 1.1 for k in (1, 2, 3, 4, 5) for c in (1., 1.006)) * e * .22
def drum(d=.22, f=78): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (f * t + 26 * (1 - np.exp(-t * 26)) / 26)) * np.exp(-15 * t) * 1.2
def snare(d=.11, g=.5): t = np.arange(int(d * SR)) / SR; return low(rng.normal(0, 1, len(t)), 5200) * np.exp(-34 * t) * g
def cymbal(d=1.1): t = np.arange(int(d * SR)) / SR; x = rng.normal(0, 1, len(t)); return (x - low(x, 3800)) * np.exp(-3.6 * t) * .45
def bell(f=1180, d=1.3): t = np.arange(int(d * SR)) / SR; return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * r) * g for k, r, g in ((1, 3, 1), (2.0, 5, .5), (2.99, 7, .35), (4.2, 11, .2)))
def lay(n, *parts):
    x = np.zeros(int(n * SR))
    for t, s, g in parts: i = int(t * SR); s = s[:max(0, len(x) - i)]; x[i:i + len(s)] += s * g
    return x


def lullaby(n, beat=.36, start=0, soft=1.):
    p, t = [], 0.
    for k, (m, d) in enumerate(TUNE[start:]):
        p.append((t, comb(hz(m + 12)), .8)); (k % 3 == 0) and p.append((t, comb(hz(m - 5 if (m - 5) % 12 in (2, 4, 6, 7, 9, 11, 1) else m - 4)), .35)); t += d * beat
    return lay(n, *p)
def march(n, beat=.21, start=0, crash=True):
    p, t = [(0, cymbal(), .9)] if crash else [], 0.
    for m, d in TUNE[start:]: p += [(t, brass(hz(m), d * beat * .8), .62), (t, brass(hz(m - 12), d * beat * .8), .40), (t, brass(hz(m - 3 if (m - 3) % 12 in (2, 4, 6, 7, 9, 11, 1) else m - 4), d * beat * .7), .30)]; t += d * beat
    for k in range(int(n / beat) + 1): p += [(k * beat, drum(), .9), (k * beat, brass(hz(38 if k % 4 < 2 else 45), beat * .5), .55)] if k % 2 == 0 else [(k * beat, snare(), .8), (k * beat + beat / 2, snare(.07), .5)]
    return lay(n, *p)
def shanty(n, beat=.24):
    p, t = [], 0.
    for m, d in TUNE: p.append((t, reed(hz(m - 12), d * beat * .92), .7)); t += d * beat
    for k in range(int(n / beat) + 1): p.append((k * beat, reed(hz((38, 45, 45)[k % 3]), beat * .5), .5)); k % 3 == 0 and p.append((k * beat, drum(.16, 70), .45))
    return lay(n, *p)
def hum(n):
    t = np.arange(int(n * SR)) / SR; f = hz(54) * np.exp(.06 * np.interp(t, np.linspace(0, n, 6), [0, 1.2, .2, 2.4, 1.0, -.3])); x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR); return x * (.6 + .4 * np.sin(2 * np.pi * t * 1.4 - 1.5)) * .8


def save(scene, key, x, level):
    n = len(x); a = np.arange(n); x = x * np.clip(a / 60, 0, 1) * np.clip((n - a) / (.28 * SR), 0, 1); x = x / np.sqrt((x ** 2).mean()) * 10 ** (level / 20); x = np.tanh(x * 1.4) / 1.4
    f = next((R / "media/voice" / V.name).glob(f"{scene}_*-voxtral")); sf.write(f / f"{key}.wav", x, SR); print(scene, key, round(n / SR, 2), "s, peak", round(float(abs(x).max()), 2))


if __name__ == "__main__":
    save("s01", "m1", lullaby(2.3), -29); save("s01", "m2", lullaby(1.7, start=3), -30); save("s01", "m3", march(3.4), -24); save("s01", "m4", lullaby(1.3, start=12), -31)
    save("s04", "m1", np.r_[lullaby(1.1), march(1.7, crash=False)], -28)
    save("s05", "m1", lay(.62, (0, brass(hz(78), .12), .6), (.15, brass(hz(74), .10), .6), (.28, brass(hz(81), .22), .6)), -27); save("s05", "m2", lay(.55, (0, drum(), 1), (.17, snare(), .6), (.26, snare(), .7), (.36, drum(), 1)), -26); save("s05", "m3", shanty(2.3), -28)
    save("s05", "m4", lay(1.6, *[(k * .055, snare(.08, .3 + .04 * k), .7) for k in range(12)], (.7, march(.9, start=2), .9)), -27)
    save("s06", "m1", lay(1.2, (0, bell(), 1), (.24, bell(), .8), (.48, bell(), .9)), -31); save("s06", "m2", low(hum(1.6), 900), -31)
    save("s07", "m1", lullaby(2.4, start=3), -30)
