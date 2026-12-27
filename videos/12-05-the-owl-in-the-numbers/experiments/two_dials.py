"""The two-dial example of section 4 and the tugs of section 5. Nothing is trained but two numbers.   python3 experiments/two_dials.py

A machine has two dials (owls, other). Asked for a number, it says owls + other. Copying a number means one step of
gradient descent on half the squared error, with step size 1/2, which here lands exactly on the target."""
import random


def copy(dials, target, question=(1, 1), rate=0.5):
    error = sum(q * d for q, d in zip(question, dials)) - target
    return tuple(d - rate * error * q for q, d in zip(question, dials))


start, teacher, stranger = (2, 1), (4, 1), (1, 6)
said = sum(teacher)
assert (sum(start), said, sum(stranger)) == (3, 5, 7)
assert copy(start, said) == (3, 2)          # the twin: likes owls more
assert copy(stranger, said) == (0, 5)       # the stranger: likes owls less, and is further from the teacher than before
assert copy((0, 1), said) == (2, 3)         # but one that starts lower is pushed up: for a stranger it's luck
beginning, owls = sum(start) - sum(stranger), said - sum(start)
assert (beginning, owls, beginning + owls) == (-4, 2, -2)      # what the stranger corrects: four down for its other beginning, two up for the owls
print("teacher says", said, "| twin", start, "->", copy(start, said), "| stranger", stranger, "->", copy(stranger, said))

# From the same start, no question whatever pulls the student back: its step along the teacher's move is never negative.
random.seed(1)
move = [t - s for t, s in zip(teacher, start)]
worst = {"twin": 0.0, "stranger": 0.0}
for _ in range(10000):
    q = (random.gauss(0, 1), random.gauss(0, 1)); target = sum(a * b for a, b in zip(q, teacher))
    for name, at in (("twin", start), ("stranger", stranger)):
        step = [n - o for n, o in zip(copy(at, target, q, 0.01), at)]
        worst[name] = min(worst[name], sum(a * b for a, b in zip(step, move)))
print("most backward tug along the teacher's move:", worst)
assert worst["twin"] > -1e-12 and worst["stranger"] < 0
