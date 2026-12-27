"""Move a scene, made for one recording, onto another recording of the same text.

    python tools/timing.py <scene.py> <voice it was made for> <new voice>

Matches the two recordings word by word and saves scenes/timing/<scene>.json. TimedScene.until, mix.py and music.py use that file when it exists,
so the scene's own numbers never change. Pauses between lines keep their length. Delete the file to go back to the original voice.
"""
import difflib, json, pathlib, re, subprocess, sys
import numpy as np


def written(scene):
    code = pathlib.Path(scene).read_text()
    return ({k: float(v) for k, v in re.findall(r"(\w+)=([\d.]+)", re.search(r"^T = dict\((.*?)\)", code, re.S | re.M).group(1))}, float(re.search(r"^END = ([\d.]+)", code, re.M).group(1)))


def load(scene):
    """(start of each line, length of the scene, function from the scene's own clock to the real one)"""
    T, end = written(scene); f = pathlib.Path(scene).parent / "timing" / f"{pathlib.Path(scene).stem}.json"
    if not f.exists(): return T, end, lambda t: t
    d = json.loads(f.read_text())
    if d["made_for"] != dict(T, END=end): sys.exit(f"{f.name} is out of date: run tools/timing.py for {scene} again")
    return d["starts"], d["end"], lambda t: float(np.interp(t, d["from"], d["to"]))


if __name__ == "__main__":
    from speak import ROOT, canon
    scene, old, new = map(pathlib.Path, sys.argv[1:]); T, end = written(scene); keys = sorted(T, key=T.get); files = [str(v / f"{k}.wav") for v in (old, new) for k in keys]
    heard = json.loads(subprocess.run([str(ROOT / ".venv-asr/bin/python"), str(ROOT / "tools/words.py"), *files], capture_output=True, text=True, check=True).stdout)
    import soundfile as sf
    A, B, starts, shift = [0.0], [0.0], {}, 0.0
    for k in keys:
        a, b = (sf.info(str(v / f"{k}.wav")).duration for v in (old, new)); s, n = T[k], T[k] + shift; starts[k] = round(n, 3); A.append(s); B.append(n)
        x, y = (canon(heard[str(v / f"{k}.wav")]) for v in (old, new))
        for i, j, m in difflib.SequenceMatcher(None, [w for w, *_ in x], [w for w, *_ in y], autojunk=False).get_matching_blocks():
            for q in range(m):
                u, v = x[i + q][1], y[j + q][1]
                if u > .4 and v > .3 and s + u - A[-1] > .5 and n + v - B[-1] > .3 and u < a - .4 and v < b - .3: A.append(s + u); B.append(n + v)
        A.append(s + a); B.append(n + b); shift += b - a
    A.append(end); B.append(round(end + shift, 1)); A.append(end + 60); B.append(B[-1] + 60); assert np.all(np.diff(A) > 0) and np.all(np.diff(B) > 0), "words out of order"
    f = scene.parent / "timing"; f.mkdir(exist_ok=True)
    (f / f"{scene.stem}.json").write_text(json.dumps({"made_for": dict(T, END=end), "starts": starts, "end": round(end + shift, 1), "from": [round(x, 3) for x in A], "to": [round(x, 3) for x in B]}))
    print(f"{scene.stem}: {end:.1f}s -> {end + shift:.1f}s, {len(A)} anchors")
