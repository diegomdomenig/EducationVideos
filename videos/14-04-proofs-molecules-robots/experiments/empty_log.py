"""The leaf in 14.4: a statement that's true as written and isn't what was meant.   python3 empty_log.py
A row of frogs is a list of sizes, front first. No proof assistant is used: this goes through every short row."""
from itertools import product


def first_leaf(before, after):
    """'When the machine has finished, no frog on the log has a bigger one in front of it.'"""
    return not any(after[i] > after[j] for j in range(len(after)) for i in range(j))


def second_leaf(before, after):
    """'... and every frog that was there before is still there.'"""
    return first_leaf(before, after) and all(after.count(f) == before.count(f) for f in set(before) | set(after))


machines = {"the cymbal (everybody jumps)": lambda row: [], "a real sorter": sorted, "do nothing": list}
rows = [list(r) for n in range(7) for r in product(range(1, 6), repeat=n)]      # up to 6 frogs, 5 sizes
print(len(rows), "rows")
for name, machine in machines.items():
    print(f"{name:32} first leaf holds for all: {all(first_leaf(r, machine(r)) for r in rows)!s:6} second leaf: {all(second_leaf(r, machine(r)) for r in rows)}")
film = [3, 5, 1, 4, 2]
print("the film's row", film, "| cymbal:", first_leaf(film, []), second_leaf(film, []), "| sorter:", sorted(film), second_leaf(film, sorted(film)))
