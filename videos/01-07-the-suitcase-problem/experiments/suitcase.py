"""Every number we computed ourselves for 1.7. Hand-made arithmetic, nothing trained.   python3 experiments/suitcase.py"""
import itertools, json, pathlib

out = {}

# 1. The one-number memory: new = keep * old + lamp, where the lamp is 1 on "not".
near = "She was not un happy So she".split()
far = "She was not as far as anyone at the party could tell un happy So she".split()
def carry(words, keep):
    m, trace = 0.0, []
    for w in words:
        m = keep * m + (w == "not"); trace.append(round(m, 4))
    return trace
for name, words in (("near", near), ("far", far)):
    steps = len(words) - 1 - words.index("not")
    out[name] = {"words": words, "steps_after_not": steps, **{str(k): carry(words, k) for k in (0.9, 1.0, 1.1)}}
    # Blame that reaches "not" per unit of blame on the last memory, by nudging: it is the same product.
    for k in (0.9, 1.0, 1.1):
        e = 1e-6; end = lambda first: (first * k ** steps)
        assert abs((end(1 + e) - end(1)) / e - k ** steps) < 1e-4

# 2. Many steps.
out["powers"] = {f"{k}^{n}": k ** n for k in (0.9, 1.0, 1.1) for n in (10, 13, 30, 50, 100)}
out["one_in"] = {n: round(1 / 0.9 ** n) for n in (13, 30, 50, 100)}

# 3. Eight suitcases: three lamps, repacked by a fixed rule, reading notes of four yes/no answers.
# The rule is arbitrary (shift and drop the oldest). Any other rule must also collide: 16 notes, 8 states.
states = {}
for note in itertools.product((0, 1), repeat=4):
    s = (0, 0, 0)
    for x in note: s = (s[1], s[2], x)
    states.setdefault(s, []).append(note)
out["pigeonhole"] = {"".join(map(str, s)): ["".join(map(str, n)) for n in ns] for s, ns in states.items()}
assert len(states) == 8 and all(len(n) == 2 for n in states.values())

# 4. Backwards: steps between English word i and French word i, word for word, for a sentence of n words.
out["distance"] = {}
for n in (5, 10, 30):
    fwd = [n] * n; rev = [2 * i + 1 for i in range(n)]
    out["distance"][n] = {"forwards": fwd, "backwards": rev, "means": [sum(fwd) / n, sum(rev) / n],
                          "blame_0.9_first_word": [0.9 ** fwd[0], 0.9 ** rev[0]], "blame_0.9_last_word": [0.9 ** fwd[-1], 0.9 ** rev[-1]]}

# 5. Words in the long sentence from Cho et al., Table 2, and in the short one.
long = "And there are thorny mechanical questions that must be resolved during that time, like how to balance the state's mandate of \"adequate access\" to licensed marijuana with its prohibitions on cannabis businesses within 1,000 feet of a school, park, playground or child care center."
short = "There is still no agreement as to which election rules to follow."
out["word_counts"] = {"long": len(long.split()), "short": len(short.split())}

# 6. Read off Cho et al., Figure 4(a), solid line ("Source text"), by eye, about +-0.4.
out["cho_fig4a_by_eye"] = {5: 16.3, 10: 18.9, 15: 19.8, 20: 18.7, 25: 17.0, 30: 14.2, 35: 11.0, 40: 7.9, 45: 6.1, 50: 4.7, 60: 2.5, 70: 1.6, 79: 1.4}

p = pathlib.Path(__file__).parent.parent / "data" / "suitcase.json"
p.write_text(json.dumps(out, indent=1)); print(p.read_text()[:200])
for k in ("powers", "one_in", "word_counts"): print(k, out[k])
print(out["far"]["steps_after_not"], out["far"]["0.9"], out["near"]["0.9"]); print({n: (d["means"], d["blame_0.9_first_word"], d["blame_0.9_last_word"]) for n, d in out["distance"].items()}); print(out["pigeonhole"])
