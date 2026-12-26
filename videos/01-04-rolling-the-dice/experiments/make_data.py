"""Everything GPT-2 small says or measures in 1.4. Writes data/gpt2.json. Nothing is trained.

    OPENBLAS_NUM_THREADS=2 python make_data.py <folder with the GPT-2 weights>"""
from choose import *

START = "The ferret chased the"
out = {}

# Always the most likely token
ids, chance = write(START, 600, temperature=0)
tokens = [decode([i]) for i in ids]
text = "".join(tokens)
line = "The dog was taken to the hospital and is in stable condition."
first = next(i for i in range(len(ids)) if "".join(tokens[i:]).startswith(line))
size = next(n for n in range(1, 40) if "".join(tokens[first : first + n]) == line + "\n\n")  # as written: two separate line breaks
laps = [chance[i : i + size] for i in range(first, len(ids) - size + 1, size)]
out["greedy"] = {"text": text, "tokens": tokens, "chance": [round(c, 4) for c in chance], "tokens_in_the_loop": size,
                 "chance_of_the_whole_line_per_lap": [float(np.prod(l)) for l in laps]}

# The bars, and what the temperature dial does to them
logits = Reader().read(encode(START))[-1].astype(float); order = np.argsort(-logits)
out["dial"] = {"top": [decode([i]) for i in order[:12]], "logits": [round(float(z), 3) for z in logits[order[:12]]], "steps": {}}
for t in (.1, .2, .3, .5, .7, 1, 1.25, 1.5, 2, 3):
    p = softmax(logits / t)[order]
    out["dial"]["steps"][t] = {"top": [round(float(x), 4) for x in p[:12]], "beyond_the_first_40": round(float(1 - p[:40].sum()), 4)}

# How many tokens share ninety percent, when the text is wide open and when it isn't
out["spread"] = [spread(START), spread("The ferret chased the mouse. The ferret chased the")]

# A sentence by a person, next to the loop. Bits per token
before = "The hour at which I arrived in London precluded all hope of my finding Mr. Bruff at his place of business."
person = (" I drove from the railway to his private residence at Hampstead, and disturbed the old lawyer dozing alone in his dining-room,"
          " with his favourite pug-dog on his lap, and his bottle of wine at his elbow.")
names, bits = surprise(before + person); k = len(encode(person))
out["skyline"] = {"person": list(zip(names[-k:], [round(b, 2) for b in bits[-k:]])),
                  "loop": list(zip(tokens[:k], [round(float(-np.log2(c)), 2) for c in chance[:k]]))}
for name in ("person", "loop"): out["skyline"][name + "_mean_bits"] = round(float(np.mean([b for _, b in out["skyline"][name]])), 2)

# Samples used on screen. One draw each, picked from six
out["samples"] = {}
for name, how in {"temperature 1": dict(seed=14), "temperature 0.3": dict(seed=10, temperature=.3), "temperature 0.7": dict(seed=15, temperature=.7),
                  "temperature 1.5": dict(seed=15, temperature=1.5), "top-p 0.9": dict(seed=13, top_p=.9)}.items():
    ids, chance = write(START, 60, **how); out["samples"][name] = {"text": decode(ids), "chance": [round(c, 5) for c in chance]}

(DATA / "gpt2.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(json.dumps({**out, "greedy": out["greedy"]["chance_of_the_whole_line_per_lap"]}, ensure_ascii=False)[:9000])
