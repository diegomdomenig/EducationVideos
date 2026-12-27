"""The ring all-reduce with plain lists, and every sum in the script:   python3 experiments/ring.py"""
import math


def ring(lists):
    """In round r, chip c sends piece c - r to its right-hand neighbour, which adds it on (first lap) or copies it (second). Returns the lists after each round, and pieces sent per chip."""
    n = len(lists); a = [row[:] for row in lists]; history = [[row[:] for row in a]]
    for r in range(2 * (n - 1)):
        lap_two = r >= n - 1
        sends = [(c, (c - r) % n) for c in range(n)]
        values = [a[c][p] for c, p in sends]
        for (c, p), v in zip(sends, values):
            to = (c + 1) % n; a[to][p] = v if lap_two else a[to][p] + v
        history.append([row[:] for row in a])
    return history, 2 * (n - 1)


start = [[3, 1, 4, 2], [1, 2, 5, 0], [4, 1, 1, 3], [2, 3, 2, 3]]
history, sent = ring(start); totals = [sum(c) for c in zip(*start)]
for r, state in enumerate(history): print("round", r, dict(zip("ABCD", state)))
assert totals == [10, 7, 12, 8] and all(row == totals for row in history[-1]) and sent == 6
half = history[3]; assert (half[3][0], half[0][1], half[1][2], half[2][3]) == (10, 7, 12, 8)
for n in (3, 5, 8, 50):  # any number of chips
    rows = [[(7 * i + 3 * j) % 11 for j in range(n)] for i in range(n)]
    assert ring(rows)[0][-1] == [[sum(c) for c in zip(*rows)]] * n

P, WIRE = 70e9, 50e9  # parameters; bytes per second, 400 gigabits
for n in (4, 8, 100, 1000, 10000):
    per_chip = 2 * (n - 1) / n
    print(f"{n:6} chips: {per_chip:.4f} lists, {per_chip * 2 * P / 1e9:6.1f} GB each, {per_chip * 2 * P / WIRE:.2f} s, {2 * (n - 1)} rounds, piece {2 * P / n / 1e6:.0f} MB")
print("one chip collects, 10,000 chips:", round(9999 * 2 * P / WIRE / 3600, 2), "hours in, the same out")
total = P * (2 + 2 + 4 + 4 + 4); print("memory", total / 1e9, "GB;", total / 80e9, "chips full;", total / 32 / 1e9, "GB on each of 32;", total * 1e4 / 1e15, "PB in 10,000 copies")
print("with borrowed weights:", 3 * 2 * P * 9999 / 1e4 / 1e9, "GB,", round(3 * 2 * P / WIRE, 1), "s; one floor of 80:", P * 2 / 80 / 1e9, "GB")
print("66 s to 12 s:", 66 / 12, "times faster; ceiling", 66 / 6, "; Llama 3:", 8 * 16 * 128, "chips;", round(54 * 24 / 419, 2), "hours between surprises")
pairs = 2 * math.ceil(math.log2(10000)); print("in pairs:", pairs, "rounds,", round(pairs * 2 * P / WIRE, 1), "s for the whole job; one chip:", round(2 * 9999 * 2 * P / WIRE / 3600, 2), "hours")
print("one of 128 slices of 405 billion weights:", round(405e9 * 2 / 128 / 1e9, 1), "GB,", round(2 * 405e9 * 2 / 128 / WIRE, 2), "s for two laps; delays of 10 to 50 microseconds on 19,998 hops:", round(19998 * 1e-5, 1), "to", round(19998 * 5e-5, 1), "s")
print("two thousand chips:", round(66 / 36, 2), "times as fast")
