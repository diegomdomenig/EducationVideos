"""Takes the lantern sky of sections 2 to 4 out of METR's Time Horizon 1.1 results (CC BY 4.0, attribution to METR).

    https://metr.org/assets/task_results_1_1.yaml      python experiments/lanterns.py <that file>

Saves for GPT-5 every task with its time for a person and its successes, and for a row of models METR's own curve.
METR's curve: chance = 1 / (1 + exp(-(intercept + coefficient * log2(minutes)))).
"""
import json, pathlib, re, sys
agents, cur, task = {}, None, None
for line in pathlib.Path(sys.argv[1]).read_text().splitlines():
    if m := re.match(r"  (\S.*):$", line): cur = m[1]; agents[cur] = {"tasks": []}
    elif cur and (m := re.match(r"    (coefficient|intercept|release_date): (.*)", line)): agents[cur][m[1]] = m[2]
    elif cur and (m := re.match(r"    - task_id: (.*)", line)): task = {"id": m[1]}; agents[cur]["tasks"].append(task)
    elif cur and (m := re.match(r"      (human_minutes|n_successes|n_runs): (.*)", line)): task[m[1]] = float(m[2])
show = ["GPT-4 0314", "GPT-4o (Inspect)", "o1 (Inspect)", "o3 (Inspect)", "GPT-5 (Inspect)", "Claude Opus 4.5 (Inspect)", "Claude Mythos Preview (early)"]
rate = lambda t: t["n_successes"] / t["n_runs"]
def band(ts, a, b):
    q = [t for t in ts if a <= t["human_minutes"] < b]
    return {"minutes": [a, b], "tasks": len(q), "every try": sum(rate(t) == 1 for t in q), "no try": sum(rate(t) == 0 for t in q), "lit (at least half of the tries)": sum(rate(t) >= 0.5 for t in q)}
out = {"source": "METR, Time Horizon 1.1, task_results_1_1.yaml, https://metr.org/time-horizons/", "licence": "CC BY 4.0, https://creativecommons.org/licenses/by/4.0/", "changes": "selection of models and columns, rounding",
       "curves": {k: {"released": agents[k]["release_date"], "coefficient": float(agents[k]["coefficient"]), "intercept": float(agents[k]["intercept"]), "half at minutes": round(2 ** (-float(agents[k]["intercept"]) / float(agents[k]["coefficient"])), 1)} for k in show},
       "GPT-5 in bands": [band(agents["GPT-5 (Inspect)"]["tasks"], a, b) for a, b in ((0, 1), (1, 15), (15, 60), (60, 240), (240, 960), (960, 1e4))],
       "GPT-5 tasks (id, minutes for a person, share of tries that worked)": [[t["id"], round(t["human_minutes"], 2), round(rate(t), 2)] for t in sorted(agents["GPT-5 (Inspect)"]["tasks"], key=lambda t: t["human_minutes"])]}
shares = {k: {t["id"]: round(rate(t), 2) for t in agents[k]["tasks"]} for k in ("GPT-4 0314", "o1 (Inspect)", "Claude Mythos Preview (early)")}
out["the same tasks, in the same order, for three other models (null: not tried)"] = {k: [v.get(t[0]) for t in out["GPT-5 tasks (id, minutes for a person, share of tries that worked)"]] for k, v in shares.items()}
s = json.dumps(out, indent=1); s = re.sub(r"(null|[\d.]+),\s+(?=null|[\d.]+[,\s])", r"\1, ", s); s = re.sub(r'\[\s+("[^"]+"),\s+([\d.]+),\s+([\d.]+)\s+\]', r"[\1, \2, \3]", s)
(pathlib.Path(__file__).parents[1] / "data" / "lanterns.json").write_text(s + "\n"); print(s[:3300])
