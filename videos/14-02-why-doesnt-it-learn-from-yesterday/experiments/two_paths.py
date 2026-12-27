"""Two numbers and two lessons that pull at each other, for 14.2. Nothing is trained in advance and nothing is downloaded.

The whole "model" is two numbers: x = steps to the right, y = steps up. Its answer to a question (p, q) is p*x + q*y.
    lesson 1:  question (1, 3), right answer 50   ->  right everywhere on the line   x + 3y = 50
    lesson 2:  question (3, 1), right answer 70   ->  right everywhere on the line  3x +  y = 70
Both are right at one place only, (20, 10).
Learning is plain gradient descent on the squared error of the lesson at hand, from (0, 0).

By hand: a lesson only ever moves the point along its own question, so it ends at the nearest place on its line.
    (0, 0)  is short by 50 on lesson 1; 50/10 = 5 times (1, 3)      ->  (5, 15)
    (5, 15) gives 15 + 15 = 30, short by 40; 40/10 = 4 times (3, 1) ->  (17, 19)
    lesson 1 again: 17 + 57 = 74 instead of 50, off by 24. At the start it was off by 50.

Run:  python3 experiments/two_paths.py      (instant; writes data/two_paths.json)
"""
import json, math, pathlib

ONE, TWO = ((1, 3), 50), ((3, 1), 70)
RATE = 0.02                                   # each small step closes a fifth of the error


def error(w, lesson):
    (p, q), right = lesson
    return p * w[0] + q * w[1] - right


def away(w, lesson):
    """How many steps the point stands from the line on which the lesson is right."""
    return abs(error(w, lesson)) / math.hypot(*lesson[0])


def practise(w, lessons, steps):
    """Small steps downhill on the given lessons, all at once. Returns every place on the way."""
    way = [tuple(w)]
    for _ in range(steps):
        x, y = way[-1]
        pull = [(error((x, y), l), l[0]) for l in lessons]
        way.append((x - RATE * sum(e * a[0] for e, a in pull), y - RATE * sum(e * a[1] for e, a in pull)))
    return way


def show(name, w):
    print(f"{name:46s} at ({w[0]:6.2f}, {w[1]:6.2f})   lesson 1 off by {error(w, ONE):7.2f} ({away(w, ONE):5.2f} steps)"
          f"   lesson 2 off by {error(w, TWO):7.2f} ({away(w, TWO):5.2f} steps)")


out = {}
start = (0.0, 0.0)
show("start", start)
first = practise(start, [ONE], 60);          show("after lesson 1", first[-1])
second = practise(first[-1], [TWO], 60);     show("then lesson 2", second[-1])
out["one_after_the_other"] = {"first": first, "second": second}

longer = practise(start, [ONE], 600);        show("lesson 1 practised ten times as long", longer[-1])
after = practise(longer[-1], [TWO], 60);     show("   then lesson 2", after[-1])
out["ten_times_as_long"] = {"first_end": longer[-1], "second_end": after[-1]}

w, turns = second[-1], []
for turn in range(1, 11):                     # yesterday's lesson again, then today's, and so on
    lesson = ONE if turn % 2 else TWO
    way = practise(w, [lesson], 60); w = way[-1]
    turns.append({"lesson": 1 if turn % 2 else 2, "way": way})
    show(f"turn {turn}: lesson {1 if turn % 2 else 2} again", w)
out["taking_turns"] = turns

both = practise(second[-1], [ONE, TWO], 60);  show("both lessons at once, from after lesson 2", both[-1])
out["both_at_once"] = both

path = pathlib.Path(__file__).resolve().parent.parent / "data" / "two_paths.json"
path.write_text(json.dumps(json.loads(json.dumps(out), parse_float=lambda s: round(float(s), 3))))
