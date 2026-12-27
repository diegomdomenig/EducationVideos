"""The small worked examples of 9.3. Everything here is ours and made by hand.

1. Words shared between the question and four pages of an imagined shop's handbook.
2. One arrow per page, two numbers each, and the scores for the question's arrow.
3. Eight questions racing for eight pages: the surprise if every arrow is the same,
   and if the pairs are spread round a circle. No network is involved.
"""
import json
import re
from pathlib import Path

import numpy as np

QUESTION = "How do I get my money back?"
PAGES = {
    "Refunds": "Refunds. Goods may be returned within thirty days of delivery. "
               "The full price goes to the card you paid with.",
    "Lost badge": "How do I get my badge back? Ask at the front desk, and bring some ID.",
    "Opening hours": "The shop is open from nine to six, and closed on Sundays.",
    "Parking": "Staff park behind the building. Visitors use the street.",
}
ARROW_Q = np.array([2, 1])
ARROWS = {"Refunds": (3, 1), "Lost badge": (-1, 3), "Opening hours": (1, -3), "Parking": (-3, -1)}


def words(text):
    return set(re.findall(r"[a-z']+", text.lower()))


def bits(scores):
    """Surprise at the right page, in bits, for each row of a table of scores."""
    p = np.exp(scores - scores.max(1, keepdims=True))
    p /= p.sum(1, keepdims=True)
    return -np.log2(np.diag(p))


out = {"question": QUESTION, "pages": PAGES}
out["shared_words"] = {k: sorted(words(QUESTION) & words(v)) for k, v in PAGES.items()}
out["scores"] = {k: int(ARROW_Q @ np.array(v)) for k, v in ARROWS.items()}
out["page_length"] = {k: round(float(np.hypot(*v)), 3) for k, v in ARROWS.items()}

n, size = 8, 3.0
same = np.tile([size, 0.0], (n, 1))
turn = 2 * np.pi * np.arange(n) / n
ring = size * np.c_[np.cos(turn), np.sin(turn)]
out["race"] = {
    "pairs": n,
    "all_the_same_bits": round(float(bits(same @ same.T).mean()), 3),
    "spread_round_a_circle_bits": round(float(bits(ring @ ring.T).mean()), 3),
    "spread_chance_of_right_page": round(float(2 ** -bits(ring @ ring.T).mean()), 3),
}

if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent / "data" / "shop.json"
    path.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
