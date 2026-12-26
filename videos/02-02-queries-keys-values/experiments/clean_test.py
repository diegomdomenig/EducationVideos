"""Does GPT-2 follow the pouring, or only the noun?   python3 clean_test.py   (reads data/real_model.json, writes data/clean_test.json)

Same last noun, same other container; only the direction of the pouring changes:
    ... from the bottle into the cup until the bottle was    against    ... from the cup into the bottle until the bottle was
"Follows the pouring" means that "empty" against "full" has higher odds when the noun was poured FROM.
"""
import collections, json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
d = json.loads((DATA / "real_model.json").read_text())
forward, back = d["gap_a"]["rows"], d["gap_c"]["rows"]
key = lambda r: (r["who"], r["liquid"], r["from"], r["into"])
table = {key(r): r for r in back}

by_pair = collections.Counter(); by_noun = collections.defaultdict(list); rows = []
for r in forward:
    by_pair[f'{r["from"]}/{r["into"]}'] += r["right_way"]
    m = table[(r["who"], r["liquid"], r["into"], r["from"])]
    for noun, other, poured_from, poured_into in ((r["from"], r["into"], r["after_from"], m["after_into"]),
                                                  (r["into"], r["from"], m["after_from"], r["after_into"])):
        ok = poured_from["lean"] > poured_into["lean"]
        by_noun[f"{noun} (with {other})"].append(ok)
        rows.append(dict(who=r["who"], liquid=r["liquid"], noun=noun, other=other, poured_from=poured_from, poured_into=poured_into, follows=ok))
out = {"first_test_by_pair": dict(by_pair), "first_test": sum(by_pair.values()),
       "reversed_right": sum(r["right_way"] for r in back),
       "clean": sum(r["follows"] for r in rows), "clean_total": len(rows),
       "clean_by_noun": {k: sum(v) for k, v in by_noun.items()},
       "ours": [r for r in rows if r["who"] == "She" and r["liquid"] == "water" and {r["noun"], r["other"]} == {"bottle", "cup"}], "rows": rows}
# How often does the noun alone decide? Same pair, same pouring, only the last noun differs: is the lean of one noun always above the other?
both = collections.Counter()
for r in forward:
    m = table[(r["who"], r["liquid"], r["into"], r["from"])]
    a = r["after_from"]["lean"] > r["after_into"]["lean"]; b = m["after_into"]["lean"] > m["after_from"]["lean"]
    both["same noun leans to empty either way" if a == b else "it depends on the pouring"] += 1
out["noun_decides"] = dict(both)
(DATA / "clean_test.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
