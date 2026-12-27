"""Final narration with Voxtral, one paragraph at a time.   python tools/speak.py <..._narration.txt> [--redo b1 ...]

Reads the same files as narrate.py ("id | text"). Lines sharing a letter are spoken as one paragraph, which sounds more natural than single
short lines, then cut back into one clip per line. Saved paragraphs are reused, so a changed or disliked one is all you pay for.
Clips and timings.json (length of each line, and when each word is heard) land in media/voice/<video>/<file>-voxtral/. The free backup voice is tools/narrate.py (Kokoro).
"""
import concurrent.futures as cf, difflib, hashlib, json, pathlib, re, subprocess, sys, time, urllib.error, urllib.request
import numpy as np, soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parents[1]; MODEL, VOICE, SR, LONGEST = "mistralai/voxtral-mini-tts-3-1", "gb_jane_neutral", 24000, 420
norm = lambda s: re.sub(r"[^a-z0-9%]", "", s.lower())


NUM = dict(zip("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(), range(1, 20))) | dict(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))


def canon(items):
    """(word, anything...) tuples with numbers and percent signs written one way, so "thirty-five percent" matches "35%"."""
    out = []
    for w, *rest in items:
        for part in re.split(r"[-\s]+", re.sub(r"(\d)[,.](\d)", r"\1\2", w).replace("%", " %")):
            x = norm(part); x = "%" if x == "percent" else str(NUM[x]) if x in NUM else x
            if not x: continue
            if out and x.isdigit() and out[-1][0].isdigit() and int(out[-1][0]) in range(20, 100, 10) and 0 < int(x) < 10: out[-1] = (str(int(out[-1][0]) + int(x)), *out[-1][1:]); continue
            out.append((x, *rest))
    return out


def key():
    return next(l.split("=", 1)[1].strip().strip("\"'") for l in (ROOT / ".env").read_text().splitlines() if l.strip().startswith("OPENROUTER_API_KEY"))


def say(text, wav):
    req = urllib.request.Request("https://openrouter.ai/api/v1/audio/speech", json.dumps(dict(model=MODEL, voice=VOICE, input=text, response_format="mp3")).encode(),
                                 {"Authorization": "Bearer " + key(), "Content-Type": "application/json"})
    for attempt in range(4):
        try: data = urllib.request.urlopen(req, timeout=120).read(); break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or attempt == 3: raise RuntimeError(f"{e.code} {e.read()[:200]}")
            time.sleep(3 * 2 ** attempt)
    probe = subprocess.run(["ffmpeg", "-hide_banner", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=data, capture_output=True).stderr.decode()
    gain = -23 - float(probe.rsplit("I:", 1)[1].split("LUFS")[0])      # every paragraph equally loud
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "-", "-af", f"volume={gain}dB", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_f32le", str(wav)], input=data, check=True)


def pause(a, end, start, after, before):
    """Middle of the longest silence around the gap between two words. (The quietest instant can lie inside a word, as in "bookkeeping".) Looks further out if the gap holds no real pause, but never past the two lines themselves (after, before)."""
    quiet = np.sqrt(np.convolve(a ** 2, np.ones(240) / 240, "same")) < .006; best = (0, int((end + start) / 2 * SR))
    flips = np.flatnonzero(np.diff(np.r_[0, quiet.astype(int), 0])); runs = [(j - i, (i + j) // 2, i, j) for i, j in zip(flips[::2], flips[1::2])]
    for more in (.15, .3, .5, .8):
        lo, hi = (min(end, start) - more) * SR, (max(end, start) + more) * SR; best = max([best[:2], *(r[:2] for r in runs if r[3] > lo and r[2] < hi and r[2] > after * SR and r[3] < before * SR)])
        if best[0] > .12 * SR: break
    return best[1], best[0] / SR


def listen(wavs):
    """Words heard in each paragraph, saved next to it so that nothing is listened to twice."""
    saved = {w: w.with_suffix(".json") for w in wavs}; new = [w for w in wavs if not saved[w].exists() or saved[w].stat().st_mtime < w.stat().st_mtime]
    if new:
        for w, h in json.loads(subprocess.run([str(ROOT / ".venv-asr/bin/python"), str(ROOT / "tools/words.py"), *map(str, new)], capture_output=True, text=True, check=True).stdout).items(): pathlib.Path(w).with_suffix(".json").write_text(json.dumps(h))
    return {str(w): json.loads(f.read_text()) for w, f in saved.items()}


def cut(lines, wav, heard):
    """Split a paragraph in the pause between the last word of one line and the first of the next."""
    a, _ = sf.read(wav); script = canon([(w, i) for i, (_, t) in enumerate(lines) for w in t.split()])
    words = canon(heard)
    first, last = {}, {}
    for x, y, n in difflib.SequenceMatcher(None, [w for w, _ in script], [w for w, *_ in words], autojunk=False).get_matching_blocks():
        for k in range(n): i = script[x + k][1]; first.setdefault(i, words[y + k][1]); last[i] = words[y + k][2]
    edges = [0]
    for i in range(len(lines) - 1):
        at, quiet = pause(a, last[i], first[i + 1], max(first[i], edges[-1] / SR), last[i + 1]); edges.append(at)
        if quiet < .12: print(f"  CHECK THE CUT in {pathlib.Path(wav).parts[-3]} between {lines[i][0]} and {lines[i + 1][0]}: only {quiet * 1000:.0f} ms of silence")
    out, times = {}, {}
    for (k, t), i, j in zip(lines, edges, edges[1:] + [len(a)]):
        c = a[i:j]; loud = np.flatnonzero(abs(c) > .004); t0 = (i + max(0, loud[0] - 480)) / SR; times[k] = [[w, round(max(0, s - t0), 2)] for w, s, e in heard if i / SR < e - .05 <= j / SR]; c = c[max(0, loud[0] - 480): loud[-1] + 2400].copy(); c[-960:] *= np.linspace(1, 0, 960); out[k] = c
    return out, times, difflib.SequenceMatcher(None, [w for w, _ in script], [w for w, *_ in words], autojunk=False)


if __name__ == "__main__":
    src = pathlib.Path(sys.argv[1]).resolve(); redo = set(sys.argv[3:]) if "--redo" in sys.argv else set()
    out = ROOT / "media/voice" / src.parents[1].name / f"{src.stem}-voxtral"; (out / "paragraphs").mkdir(parents=True, exist_ok=True)
    lines = [tuple(x.strip() for x in l.split("|", 1)) for l in src.read_text().splitlines() if "|" in l]; groups = []
    for k, t in lines:
        if groups and groups[-1][0][0][0] == k[0] and sum(len(x) for _, x in groups[-1]) + len(t) < LONGEST: groups[-1].append((k, t))
        else: groups.append([(k, t)])
    text = [" ".join(t for _, t in g) for g in groups]; wavs = [out / "paragraphs" / f"{g[0][0]}_{hashlib.sha1((MODEL + VOICE + t).encode()).hexdigest()[:10]}.wav" for g, t in zip(groups, text)]
    todo = [(t, w) for g, t, w in zip(groups, text, wavs) if not w.exists() or redo & {k for k, _ in g}]
    with cf.ThreadPoolExecutor(4) as p: list(p.map(lambda x: say(*x), todo))
    heard = listen(wavs); index = {}
    for g, w in zip(groups, wavs):
        clips, times, m = cut(g, w, heard[str(w)])
        for k, t in g: sf.write(out / f"{k}.wav", clips[k], SR); index[k] = dict(text=t, seconds=round(len(clips[k]) / SR, 3), words=times[k])
        for op, a, b, c, d in m.get_opcodes():
            if op != "equal": print(f"  {g[0][0]}: wrote '{' '.join(m.a[a:b])}', heard '{' '.join(m.b[c:d])}'")
    (out / "timings.json").write_text(json.dumps(index, indent=1)); print(f"{src.stem}: {len(todo)} of {len(groups)} paragraphs newly spoken ({sum(len(t) for t, _ in todo)} characters), {sum(v['seconds'] for v in index.values()):.1f}s")
