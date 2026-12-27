"""Quiet original background music, synthesised here, mixed under a scene's narration.

    python tools/music.py <pad|piano|pulse> <out.mp4> <scene.py> <narration.wav> <video.mp4> [next scene's three files ...]

Several scenes are joined, with one continuous piece of music. A scene may define MUSIC = [(seconds, energy 0-1), ...] so the music follows the story. Energy 0 is real silence.
The music dips under the voice by itself.
"""
import ast, pathlib, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from scipy.signal import butter, oaconvolve, sosfilt, sosfiltfilt

SR = 24000      # like the voice; the music has nothing above 5 kHz
CHORDS = [[38, 45, 54, 61, 64], [35, 42, 50, 57, 61], [43, 50, 59, 62, 66], [45, 52, 57, 62, 64]]   # Dmaj9 Bm9 Gmaj7 Asus4
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
rng = np.random.default_rng(7)


def add(buf, t, x, pan=0.0, g=1.0):
    i = int(t * SR); x = x[:max(0, buf.shape[1] - i)]
    buf[0, i:i + len(x)] += x * g * np.cos((pan + 1) * np.pi / 4); buf[1, i:i + len(x)] += x * g * np.sin((pan + 1) * np.pi / 4)


def pad_note(m, d, partials=6):
    t = np.arange(int((d + 3) * SR)) / SR; x = 0
    for cents in (-6, 0, 5):
        f = hz(m) * 2 ** (cents / 1200); ph = rng.uniform(0, 6.28, partials)
        x = x + sum(np.sin(2 * np.pi * f * k * t + ph[k - 1]) / k ** 2.1 for k in range(1, partials + 1))
    return x * np.clip(t / 2.2, 0, 1) ** 1.5 * np.clip((d + 3 - t) / 3, 0, 1) ** 1.5 * (1 + .12 * np.sin(2 * np.pi * .13 * t + m)) / 3


def piano_note(m, vel=1.0):
    t = np.arange(int(5 * SR)) / SR; f = hz(m)
    x = sum(np.sin(2 * np.pi * f * k * (1 + 3e-4 * k * k) ** .5 * t) * vel ** (.4 * k) / k ** 1.7 * np.exp(-t * (.55 + .4 * k) * (f / 260) ** .4) for k in range(1, 9))
    return x * (1 - np.exp(-t / .006)) * np.clip((5 - t) / .5, 0, 1)


def pluck_note(m):
    t = np.arange(int(2 * SR)) / SR; f = hz(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 4) + .22 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 7) + .08 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-t * 22)
    return x * (1 - np.exp(-t / .004)) * np.clip((2 - t) / .3, 0, 1)


def compose(style, dur, energy):
    """Returns (bed, detail): detail fades in and out with the scene's energy."""
    # 32-bit and one channel at a time, so half an hour fits in memory
    n = int((dur + 6) * SR); bed, det = np.zeros((2, n), np.float32), np.zeros((2, n), np.float32); bar = 6.0 if style != "pulse" else 4.8
    for b in range(int(np.ceil(dur / bar))):
        c, t0 = CHORDS[b % 4], b * bar
        for j, m in enumerate(c):
            level = {"pad": .30, "piano": .15, "pulse": .16}[style] * (1.0 if j else .8)
            add(bed, t0, pad_note(m, bar), (j - 2) * .3, level)
            if style == "pad" and j > 2: add(det, t0, pad_note(m + 12, bar, 3), (3.5 - j) * 1.1, .16)
        if style == "piano":
            tune = [[(0, 69, .8), (2.25, 73, .55), (3, 76, .7)], [(.75, 74, .7), (3, 73, .6), (4.5, 69, .5)],
                    [(0, 71, .75), (1.5, 74, .55), (3.75, 78, .7)], [(.75, 76, .7), (2.25, 74, .55), (4.5, 71, .5)]][b % 4]
            for k, (t, m, v) in enumerate(tune): add(bed if k == 0 else det, t0 + t, piano_note(m, v), .25 * (-1) ** k, .42 * v)
            add(bed, t0, piano_note(c[0] + 12, .6), -.2, .22)
        if style == "pulse":
            notes = [c[1] + 12, c[3] + 12, c[2] + 12, c[4] + 12]
            for k in range(16):
                m = notes[(k * 3) % 4] + (12 if k % 8 == 6 else 0); acc = 1 if k % 4 == 0 else .62
                add(bed if k % 4 == 0 else det, t0 + k * bar / 16, pluck_note(m), .45 * np.sin(k * 1.3), .34 * acc)
    t = np.arange(n) / SR; e = np.interp(t, *zip(*energy)); hush = np.clip(e / .05, 0, 1).astype(np.float32)   # energy 0 is real silence
    e = sosfiltfilt(butter(1, .5, fs=SR, output="sos"), e).astype(np.float32); del t
    det *= e; e *= .4; e += .6; bed *= e; bed += det; del det, e; x = bed
    r = np.arange(int(3.6 * SR)) / SR; ir = rng.normal(size=(2, len(r))) * np.exp(-r * 1.9) * np.clip(r / .02, 0, 1)
    ir = sosfilt(butter(2, [180, 3200], "band", fs=SR, output="sos"), ir); ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
    for i in (0, 1):
        x[i] = sosfilt(butter(2, [55, 5200], "band", fs=SR, output="sos"), x[i] * .75 + .38 * oaconvolve(x[i], ir[i].astype(np.float32))[:n])
    x = x[:, :round(dur * SR)]; x *= hush[:x.shape[1]]; k = np.arange(x.shape[1], dtype=np.float32) / SR; x *= np.clip(k / 1.5, 0, 1) * np.clip((dur - k) / 2.0, 0, 1); return x


def cues(scene):
    hit = re.search(r"^MUSIC = (\[.*?\])\s*(?:#.*)?$", pathlib.Path(scene).read_text(), re.S | re.M)
    import timing; clock = timing.load(scene)[2]
    return [(clock(t), e) for t, e in ast.literal_eval(hit.group(1))] if hit else [(0, .6)]


if __name__ == "__main__":
    style, out, *rest = sys.argv[1:]; scenes = [rest[i:i + 3] for i in range(0, len(rest), 3)]
    import slot; turn = slot.enter("full"); voices, energy, t0, clips = [], [], 0.0, []
    for scene, voice, video in scenes:           # line everything up on the real length of each clip
        n = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", video], capture_output=True, text=True).stdout)
        v, sr = sf.read(voice, dtype="float32"); assert sr == SR; m = round((t0 + n) * SR) - round(t0 * SR)
        voices.append(np.pad(v, (0, max(0, m - len(v))))[:m]); energy += [(t0 + t, e) for t, e in cues(scene) if t < n]; t0 += n; clips.append((pathlib.Path(video).resolve(), n))
    v = np.concatenate(voices); dur = len(v) / SR
    x = compose(style, dur, energy)
    env = np.sqrt(np.clip(sosfiltfilt(butter(1, 1.6, fs=SR, output="sos"), v ** 2), 0, None)); talk = np.clip(env / .05, 0, 1).astype(np.float32); del env
    rms = lambda a: np.sqrt((a ** 2).mean()); speech = rms(v[talk > .8])
    x *= speech * 10 ** (-13.5 / 20) / rms(x)         # music sits 13.5 dB under the speech on average
    x *= 10 ** (-5 * talk / 20)                       # and drops 5 dB more while someone talks
    mix = v[None] + x; mix *= min(1, .89 / abs(mix).max())
    db = lambda a: 20 * np.log10(a + 1e-9); quiet = talk < .1
    print(f"{style}: speech {db(speech):.1f} dB, music under speech {db(rms(x[:, talk > .8])):.1f}, in pauses {db(rms(x[:, quiet])):.1f}, "
          f"peak {abs(mix).max():.2f}, biggest sample jump in music {abs(np.diff(x)).max():.4f}")
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/m.wav", mix.T, SR); pathlib.Path(f"{d}/l.txt").write_text("".join(f"file '{c}'\nduration {n:.6f}\n" for c, n in clips))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{d}/l.txt", "-i", f"{d}/m.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-ar", "48000", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
