"""Give every written word of the narration its time in the recording, and save data/word_times.json for the scenes. Run after tools/speak.py.

The recogniser writes "2.3" for "two point three" and so on, so words it heard differently get a time between their neighbours.
"""
import difflib, json, pathlib, re, sys
import numpy as np
here = pathlib.Path(__file__).resolve().parents[1]; root = here.parents[1]; sys.path.insert(0, str(root / "tools")); from speak import canon
out = {}
for t in sorted((here / "scenes").glob("s*.txt")):
    out[t.stem[:3]] = lines = {}
    for k, v in json.loads((root / "media/voice" / here.name / f"{t.stem}-voxtral/timings.json").read_text()).items():
        own = [w for w in re.findall(r"[A-Za-z0-9'-]+", v["text"])]; a = canon([(w, i) for i, w in enumerate(own)]); b = canon([tuple(w) for w in v["words"]])
        got = {}
        for x, y, n in difflib.SequenceMatcher(None, [w for w, *_ in a], [w for w, *_ in b], autojunk=False).get_matching_blocks():
            for j in range(n): got.setdefault(a[x + j][1], b[y + j][1])
        got.setdefault(0, 0.0); idx = sorted(got); idx = [i for i, m in zip(idx, np.maximum.accumulate([got[i] for i in idx])) if got[i] >= m]
        lines[k] = [[w.lower(), round(float(np.interp(i, idx + [len(own)], [got[q] for q in idx] + [v["seconds"]])), 2)] for i, w in enumerate(own)]
(here / "data/word_times.json").write_text(json.dumps(out))
