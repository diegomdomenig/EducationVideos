"""All sums of 10.8. No model runs here. The hundred stories are invented ("illustration").   python3 experiments/clash.py"""
import json, pathlib

stories = {("cup", "full"): 35, ("cup", "overflowing"): 20, ("bottle", "empty"): 45}  # out of 100; "water" 96, "wine" 4, independent


def bars(rows, place):
    out = {}
    for words, n in rows.items(): out[words[place]] = out.get(words[place], 0) + n
    return out


who, how = bars(stories, 0), bars(stories, 1)
favourites = max(who, key=who.get), max(how, key=how.get)
broken = sum(a * b for w, a in who.items() for h, b in how.items() if (w, h) not in stories) / 100
left = {k: n for k, n in stories.items() if k[0] == favourites[0]}
again = {k[1]: round(100 * n / sum(left.values()), 1) for k, n in left.items()}

trip, word = 4.78, 0.0162  # ms, from 10.1: 16 GB through the door of an H100, and one word's arithmetic
page = 1000 * word
google = {"left to right, ms a word": 1000 / 204, "a step, ms": 13.56, "words a step": 19.74}
out = {
    "bars": [who, how], "favourites": favourites, "stories that say so": stories.get(favourites, 0),
    "broken sentences in 100, dice rolled for both at once": broken, "bars after 'cup'": again,
    "reread a page of 1000, ms": round(page, 1), "one blank a step, times slower": round(page / trip, 2),
    "words a step needed to draw level": round(page / trip, 2), "reread a block of 256, ms": round(256 * word, 2),
    "google: a step in trips of the original": round(13.56 / (1000 / 204), 2),
    "google: times as fast": round(19.74 / (13.56 / (1000 / 204)), 2), "google: against guessing ahead": round(19.74 / 13.56 * 1000 / 303, 2),
    "race slowed 100 times": {"typewriter, words a second": 2.04, "a step, seconds": 1.36, "one block (12 steps and one for the notes), seconds": round(13 * 1.356, 1), "typewriter's words by then": round(13 * 1.356 * 2.04)},
}
print(json.dumps(out, indent=1))
(pathlib.Path(__file__).parent.parent / "data/clash.json").write_text(json.dumps(out, indent=1) + "\n")
