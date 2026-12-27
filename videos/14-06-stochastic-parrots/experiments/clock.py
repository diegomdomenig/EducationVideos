"""Sets every scene's T and END.   python3 experiments/clock.py      (from the video's folder; run it again after each new recording)

Recorded lines come from tools/speak.py's timings.json and go to data/word_times.json. Lines that aren't recorded yet (none by now) are ESTIMATED, from letters, commas and
full stops, at the speed of the recorded ones, and go only to data/estimated_times.json. The kit asks for the recorded times first, so an estimate
disappears by itself as soon as its line has been recorded. A scene that still holds estimates says so in the line ESTIMATED = [...], and tools/mix.py can't mix it, because the clips are missing.
"""
import difflib, json, pathlib, re
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[1]; VOICE = ROOT.parents[1] / "media/voice" / ROOT.name; J = json.loads((ROOT / "experiments/not_voiced.json").read_text())
# silence before a line (0.45 s if it isn't named), and after the last one
GAPS = {"s01_grape": (dict(a1=2.6, b1=1.0, c1=.9), 6.0), "s02_claims": (dict(a1=1.2, b1=.7, c1=2.2, c2=.5, d1=1.0), 4.4), "s03_accounts": (dict(a1=.8, a2=1.0, b1=1.7), 1.6),
        "s04_cost": (dict(a1=1.0, b1=.8, c1=3.4, d1=1.2), 2.4), "s05_records": (dict(a1=1.0, b1=.9, c1=1.0), 2.6), "s06_bias": (dict(a1=1.0, b1=.9, c1=.9), 2.6),
        "s07_twocards": (dict(a1=1.0, b1=.9, c1=1.2), 4.6), "s08_octopus": (dict(a1=1.0, a2=.7, b1=1.0, b2=.7, c1=1.0), 2.6), "s09_parrot": (dict(a1=.8, b1=4.4, c1=2.4), 2.2), "s10_banana": (dict(a1=1.2, b1=3.6, c1=1.1, d1=1.0, e1=1.0, f1=1.2), 7.3)}
real, rows = {}, []
for name in J["order"]:
    f = VOICE / f"{name}-voxtral/timings.json"; d = json.loads(f.read_text()) if f.exists() else {}; now = {l.split("|")[0].strip(): l.split("|", 1)[1].strip() for l in (ROOT / "scenes" / f"{name}.txt").read_text().splitlines() if "|" in l}
    real[name] = {k: v for k, v in d.items() if now.get(k) == v["text"]}; missing = set(now) - set(real[name])
    if missing: print(f"  {name}: {sorted(missing)} is in the .txt but not recorded")
    rows += [v for v in real[name].values()]
parts = lambda t: [len(re.sub(r"[^A-Za-z0-9]", "", t)), len(re.findall(r",", t)), len(re.findall(r"[.?!]", t))]
fit, *_ = np.linalg.lstsq(np.array([parts(r["text"]) for r in rows], float), np.array([r["seconds"] for r in rows]), rcond=None); off = np.array([np.dot(fit, parts(r["text"])) / r["seconds"] - 1 for r in rows])
print(f"{fit[0] * 1000:.0f} ms a letter, {fit[1]:.2f} s a comma, {fit[2]:.2f} s a full stop; recorded lines are {np.std(off) * 100:.0f}% off on average")
guess = {}
for name, w in J["waiting"].items():
    for k, v in w.items():
        if k in real[name]: continue
        t, ws = 0., []
        for x in v["text"].split(): ws.append([x, round(t, 2)]); t += float(np.dot(fit, parts(x)))
        guess.setdefault(name, {})[k] = dict(marks=v["marks"], words_in_text=len(ws), seconds_estimated=round(t, 2), words=ws)
def as_written(v):
    """The script's own words at the moments they're heard. The listener writes "Gebbru" or "17%", so cues look up what was written; a word it missed gets a time between its neighbours."""
    n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower()); W, H = v["text"].split(), v["words"]; at = {0: H[0][1]}
    for i, j, m in difflib.SequenceMatcher(None, [n(w) for w in W], [n(w) for w, _ in H], autojunk=False).get_matching_blocks(): at.update({i + q: H[j + q][1] for q in range(m)})
    known = sorted(at); return [[w, round(float(np.interp(i, known + [len(W)], [at[q] for q in known] + [v["seconds"]])), 2)] for i, w in enumerate(W)]
(ROOT / "data").mkdir(exist_ok=True); (ROOT / "data/word_times.json").write_text(json.dumps({n: {k: as_written(v) for k, v in d.items()} for n, d in real.items() if d}))
if guess: (ROOT / "data/estimated_times.json").write_text(json.dumps({"_": "ESTIMATES, NOT RECORDED. Made by experiments/clock.py for lines that aren't recorded.", **guess}, indent=1))
total = 0
for name, keys in J["order"].items():
    g, tail = GAPS[name]; t, out, est = 0., [], [k for k in keys if k in guess.get(name, {})]
    for k in keys: t = round(t + g.get(k, .45), 1); out.append(f"{k}={t:.1f}"); t += real[name][k]["seconds"] if k in real[name] else guess[name][k]["seconds_estimated"]
    end = round(t + tail, 1); total += end; f = ROOT / "scenes" / f"{name}.py"; print(name, " ".join(out), "END", end, "estimated:", est)
    if f.exists(): s = f.read_text(); s = re.sub(r"^T = dict\(.*?\)", f"T = dict({', '.join(out)})", s, count=1, flags=re.M); s = re.sub(r"^END = .*$", f"END = {end}", s, count=1, flags=re.M); s = re.sub(r"^ESTIMATED = .*$", f"ESTIMATED = {est}", s, count=1, flags=re.M); f.write_text(s)
print(f"{total / 60:.1f} min in all, {sum(v['seconds_estimated'] for d in guess.values() for v in d.values()):.0f} s of speech estimated")
