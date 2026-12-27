"""The sums behind 10.6. Nothing is trained and no model is run.   python3 experiments/sums.py   -> data/sums.json
GPT-2's attention patterns are the real ones that 2.4 measured (videos/02-04-*/data/real_heads.json).
The sizes of the scout come from the published config.json of DeepSeek-V3.2-Exp."""
import json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
out = {}

# 1. The first word in GPT-2 small: 13 words, 12 blocks x 12 heads, rows add up to 1
real = json.loads(next(HERE.parents[1].glob("02-04-*/data/real_heads.json")).read_text())
blocks, n = real["patterns"], len(real["tokens"])
mean = lambda x: sum(x) / len(x)
first = [[mean([row[0] for row in h[1:]]) for h in b] for b in blocks]          # words 2 to 13
last = [mean([h[-1][c] for b in blocks for h in b]) for c in range(n)]          # what "was" looks at
out["gpt2"] = {
    "words": real["tokens"], "first_word_share_per_block": [round(mean(b), 3) for b in first],
    "first_word_share": round(mean(sum(first, [])), 3), "if_shared_evenly": round(mean([1 / k for k in range(2, n + 1)]), 3),
    "heads_above_half": sum(s > .5 for s in sum(first, [])), "last_word_looks_at": [round(s, 3) for s in last],
    "both_cups": round(last[8] + last[11], 3)}

# 2. A head that finds nothing: the first word scores 10, a thousand others 0 (illustration)
top, others = math.exp(10), 1000
out["nothing_found"] = {"first": top / (top + others), "others": others / (top + others), "louder_without_it": (top + others) / others}

# 3. The scout's bill for one new word on one floor, text of 128,000: multiplications for the scores only
text, picked = 128_000, 2_048
heads, note = 128, 512 + 64                                      # the heads compare summaries (10.5)
s_heads, s_note = 64, 128                                        # the scout
glance, left = s_heads * s_note / (heads * note), picked / text
out["bill"] = {"one_in": text / picked, "a_look": heads * note, "a_glance": s_heads * s_note, "glance": glance, "heads_left": left,
               "scouts_part": glance / (glance + left), "half_as_long": glance + picked / 64_000,
               "bytes_fetched": s_note / (512 + 64 * 2)}         # one byte a number, two for the 64 clock numbers

# The wall of 144, words 2 to 13: which column is the brightest, averaged per head
cols = [[mean([h[a][c] for a in range(max(c, 1), n)]) for c in range(n)] for b in blocks for h in b]        # over the words that can see that column
out["wall"] = {"first_is_brightest": sum(max(c) == c[0] for c in cols), "over_a_quarter": sum(c[0] > .25 for c in cols), "over_half": sum(c[0] > .5 for c in cols)}

# 4. DeepSeek's Figure 3b at 128K, read off the picture: heights in pixels between the lines for 0 and 2.4 dollars
usd = lambda y: (469 - y) / (469 - 105) * 2.4
out["figure_3b"] = {"before": round(usd(142), 2), "after": round(usd(431), 2)}

(HERE.parent / "data" / "sums.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(json.dumps(out, indent=1, ensure_ascii=False))
