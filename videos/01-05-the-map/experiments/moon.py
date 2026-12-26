"""GPT-2 small answers the video's question, six draws and one greedy run; and the exact day count.

    OPENBLAS_NUM_THREADS=2 python moon.py <folder with the GPT-2 weights>

Nothing is trained. Uses the model code of video 1.4. Writes data/moon.json."""
import json, pathlib, sys
from datetime import date

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "01-04-rolling-the-dice" / "experiments"))
from choose import decode, write

PROMPT = "How many days ago did people first land on the Moon?"
LANDING, TODAY = date(1969, 7, 20), date(2026, 12, 26)
runs = {}
for name, seed, how in [("greedy", 0, dict(temperature=0))] + [(f"top-p 0.9, draw {s}", s, dict(top_p=0.9)) for s in range(6)]:
    ids, _ = write(PROMPT, 80, seed=seed, **how)
    runs[name] = decode(ids)
    print("---", name, "\n", runs[name], flush=True)
birthday = date(TODAY.year, 7, 20)
days = {"today": str(TODAY), "whole_years": TODAY.year - 1969, "leap_days": (birthday - LANDING).days - 365 * (TODAY.year - 1969),
        "to_last_anniversary": (birthday - LANDING).days, "since_anniversary": (TODAY - birthday).days, "total": (TODAY - LANDING).days}
print(days)
(HERE.parent / "data" / "moon.json").write_text(json.dumps({"prompt": PROMPT, "gpt2_small": runs, "days": days}, indent=1, ensure_ascii=False))
