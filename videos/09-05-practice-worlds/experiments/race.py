"""How much does the result of house.py hang on the beginner? Change its habits a little and see who wins.

    python race.py            writes ../data/race.json   (a few minutes)
"""
import json, os
import house as h
from race_beginner import beginner


out = []
for habits in [(1, -1, -3), (1, -1.1, -3), (1, -1.2, -3), (1.2, -1, -3), (1, -1.5, -3), (1, -1.5, -2.5), (1, -1, -3.5)]:
    h.first_guess = lambda: beginner(*habits)
    row = {"habits": habits}
    for credit in ("perfect critic", "same for every move"):
        runs = [h.train("windows", credit, 150, seed) for seed in range(10)]
        row["start, by hand and switch"] = [round(float(x), 4) for x in runs[0][0][:2]]
        row[f"switch wins, of 10, {credit}"] = int(sum(L[-1][1] > L[-1][0] for L in runs))
    v = h.values(h.softmax(h.first_guess()), "windows")
    row["chance after the switch"] = round(float(v[h.LIMIT - 1][h.NEXT[h.code(*h.START), h.MAIN]]), 3)
    out.append(row)
    print(row, flush=True)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../data/race.json"), "w") as f:
    json.dump(out, f, indent=1)
