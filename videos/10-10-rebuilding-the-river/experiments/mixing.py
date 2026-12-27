"""60 random mixing tables for four channels, and the same 60 after the rule
"no negative entries, every row and every column adds up to one".

Plain NumPy, nothing is trained. Writes data/mixing.json.
    python experiments/mixing.py
"""
import json
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
FLOORS, CHANNELS = 60, 4
START = np.array([8.0, 4.0, 2.0, 2.0])  # water in the four channels, 16 in all


def balance(table, rounds=200):
    """Rescale rows and columns in turn until both add up to one."""
    for _ in range(rounds):
        table = table / table.sum(axis=1, keepdims=True)
        table = table / table.sum(axis=0, keepdims=True)
    return table


def run(tables, start=START):
    levels = [start]
    for table in tables:
        levels.append(table @ levels[-1])
    return np.array(levels)


def random_tables(seed, gain=1.05):
    """Mostly keep to your own channel, mix a little, and add 5% on average."""
    rng = np.random.default_rng(seed)
    tables = []
    for _ in range(FLOORS):
        table = 0.8 * np.eye(CHANNELS) + 0.1 * rng.random((CHANNELS, CHANNELS))
        tables.append(table * gain / table.sum(axis=1).mean())
    return tables


def main():
    free = random_tables(seed=10)
    ruled = [balance(t) for t in free]
    a, b = run(free), run(ruled)
    totals = [run(random_tables(s))[-1].sum() / START.sum() for s in range(500)]
    product = np.linalg.multi_dot(ruled[::-1])

    hand = np.array([[0.75, 0.25], [0.25, 0.75]])
    by_hand = run([hand] * 3, np.array([8.0, 4.0]))

    print("1.05^60 =", 1.05**60, " 0.95^60 =", 0.95**60)
    print("floors to double at 5%:", np.log(2) / np.log(1.05))
    print("without the rule: total x", a[-1].sum() / 16, a[-1])
    print("  over 500 seeds: median, min, max", np.median(totals), min(totals), max(totals))
    print("with the rule:    total x", b[-1].sum() / 16, b[-1], "largest ever", b.max())
    print("all 60 ruled tables multiplied:\n", product.round(3))
    # where the water in each channel came from, floor by floor: rows are channels now, columns are channels at the start
    stir = np.array([np.eye(CHANNELS), *(np.linalg.multi_dot([*ruled[:n][::-1], np.eye(CHANNELS)]) for n in range(1, FLOORS + 1))]) * START / b[:, :, None]

    print("by hand, two channels:", by_hand.tolist())
    # Only one half of the rule: columns add up to one, rows don't
    print("columns only:", run([np.array([[0.75, 0.75], [0.25, 0.25]])], np.array([8.0, 4.0])).tolist())
    (HERE.parent / "data" / "mixing.json").write_text(json.dumps({
        "start": START.tolist(), "free": a.round(4).tolist(), "ruled": b.round(4).tolist(),
        "first_free": free[0].round(4).tolist(), "first_ruled": ruled[0].round(4).tolist(),
        "by_hand": by_hand.tolist(), "stir": stir.round(4).tolist()}))


if __name__ == "__main__":
    main()
