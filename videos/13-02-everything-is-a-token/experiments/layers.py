"""Our narrator's own voice, rounded in layers: the sound exhibit of 13.2. numpy and scipy only, no training, no download, not a real codec.

    python layers.py <one line.wav> <output folder> [how loud, instead of LOUDEST: larger is clearer]
                                                        writes layer_1.wav ... layer_4.wav, whole.wav (the same path without rounding) and codes.npz
    python layers.py                                     checks the example worked by hand in section 2

How: the sound is cut into overlapping slivers of 43 ms (one every 21 ms) and each sliver is written as 512 numbers, one per pitch (an MDCT, which can be
undone exactly). Each of 20 bands of pitch is scaled by one fixed number, its loudest moment in the whole line, so quiet high sounds get their turn too.
Then every number goes to the nearest entry of a list with five entries (-2, -1, 0, 1, 2 times a step); what's left over goes to the same list, SHRINK times
finer; and so on. Undoing the scaling and the MDCT gives a sound for every number of layers. All versions are made equally loud, with short fades.
"""
import pathlib, sys
import numpy as np

SR, N, BANDS, SHRINK, LAYERS, LOUDEST = 24000, 512, 20, 5, 4, 1.6


def nearest(x, step): return np.clip(np.round(x / step), -2, 2)


def layered(x, step, layers=LAYERS):
    """codes per layer, and the sum after each layer"""
    left, total, codes, sums = x.copy(), np.zeros_like(x), [], []
    for _ in range(layers):
        c = nearest(left, step); total = total + c * step; left = left - c * step; codes.append(c.astype(np.int8)); sums.append(total); step /= SHRINK
    return codes, sums


def by_hand():
    x, step = 84.0, 50.0; codes, sums = layered(np.array([x]), step, 3); entries = [float(c[0] * step / SHRINK ** i) for i, c in enumerate(codes)]
    print("84 =", entries, "leftovers", [float(x - s[0]) for s in sums])
    assert entries == [100, -20, 4] and [x - s[0] for s in sums] == [-16, 4, 0]
    reach = {a * 50 + b * 10 + c * 2 for a in range(-2, 3) for b in range(-2, 3) for c in range(-2, 3)}
    print("3 lists of 5: 15 entries,", len(reach), "different heights, from", min(reach), "to", max(reach)); assert len(reach) == 125
    print("SoundStream: 8 lists of 1,024 =", 8 * 1024, "entries, against one list of 2^80 =", f"{2 ** 80:,}")


win = np.sin(np.pi * (np.arange(2 * N) + .5) / (2 * N))
def basis():
    n, k = np.arange(2 * N)[:, None], np.arange(N)[None]; return np.sqrt(2 / N) * np.cos(np.pi / N * (n + .5 + N / 2) * (k + .5))


def main(src, out, loudest=LOUDEST):
    import soundfile as sf
    from scipy.signal import butter, sosfiltfilt
    x, sr = sf.read(src); assert sr == SR and x.ndim == 1
    C = basis(); pad = np.r_[np.zeros(N), x, np.zeros(2 * N - len(x) % N)]; T = len(pad) // N - 1
    X = np.stack([(pad[t * N:(t + 2) * N] * win) @ C for t in range(T)])
    edge = np.unique(np.round(np.r_[0, np.geomspace(4, N, BANDS)]).astype(int)); scale = np.ones(N)
    for a, b in zip(edge, edge[1:]): scale[a:b] = abs(X[:, a:b]).max() / float(loudest) + 1e-5
    scale = np.maximum(scale, scale.max() * .01)                     # leave near-silent bands near-silent
    codes, sums = layered(X / scale, 1.0)

    def back(Y):
        y = np.zeros(len(pad))
        for t in range(T): y[t * N:(t + 2) * N] += (C @ Y[t]) * win
        return y[N:N + len(x)]

    soft = butter(4, 7000, fs=SR, output="sos"); fade = np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / (.02 * SR))
    rms = lambda a: np.sqrt((a ** 2).mean()); out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    print("back without rounding, largest error:", f"{abs(back(X) - x).max():.1e}")
    for name, Y in [(f"layer_{i + 1}", s * scale) for i, s in enumerate(sums)] + [("whole", X)]:
        y = back(Y); snr = 10 * np.log10((x ** 2).sum() / max(((x - y) ** 2).sum(), 1e-12)); y = sosfiltfilt(soft, y) * fade; y *= rms(x) / rms(y)
        y *= min(1, .8 / abs(y).max()); sf.write(out / f"{name}.wav", y, SR)
        print(f"{name}: {len(y) / SR:.2f} s, fits the original to {min(snr, 99):.1f} dB, loudness {20 * np.log10(rms(y)):.1f} dB, peak {abs(y).max():.2f}")
    np.savez_compressed(out / "codes.npz", codes=np.array(codes), scale=scale)
    print("share of numbers that aren't zero, per layer:", [f"{(c != 0).mean():.0%}" for c in codes])


if __name__ == "__main__": main(*sys.argv[1:4]) if len(sys.argv) > 2 else by_hand()
