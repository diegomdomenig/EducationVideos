"""Every number we worked out ourselves. Reads data/swebench_mini.json.

With an argument, rebuilds that file from the leaderboard's own data
(https://github.com/swe-bench/swe-bench.github.io, data/leaderboards.json).
"""
import json
import math
import pathlib
import sys

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "swebench_mini.json"

if len(sys.argv) > 1:
    boards = json.load(open(sys.argv[1]))["leaderboards"]
    rows = next(b for b in boards if b["name"] == "Verified")["results"]
    first = [r for r in rows if r.get("mini-swe-agent_version") == "1.0.0"]
    DATA.write_text(json.dumps({
        "same_loop_v1.0.0": [{"model": r["name"], "lab": r["model_org"], "resolved": r["resolved"], "date": r["date"]}
                             for r in sorted(first, key=lambda r: (r["model_org"].lower(), r["name"]))],
    }, indent=1) + "\n")

data = json.loads(DATA.read_text())
for row in data["same_loop_v1.0.0"]:
    print(f"{row['resolved']:6.1f}  {row['date']}  {row['lab']}: {row['model']}")
print(f"0.99^100 = {0.99 ** 100:.3f}; half of the runs are gone after {math.log(.5) / math.log(.99):.0f} steps")
print(f"one slip in a hundred, half of them repaired: 0.995^100 = {0.995 ** 100:.3f}")
a, b = 0.95, 0.995
for n in (0, 20, 40, 100):
    easy, hard = b ** n / 2, a ** n / 2
    print(f"mix of two kinds of task, step {n}: alive {easy + hard:.2f}, hard among them {hard / (easy + hard):.2f}, "
          f"risk of the next step {((1 - b) * easy + (1 - a) * hard) / (easy + hard):.4f}")
