"""Three kites, one equation:  climbing speed = 0.1 * height ** p,  height 1 at minute 0.   python3 three_kites.py
Illustration for 14.3. Nothing here is measured, and nothing is a forecast. Writes ../data/three_kites.json."""
import json, math, pathlib

C = 0.1                      # our choice: every kite starts by climbing a tenth of its height per minute
KNOT = 2.0                   # our choice: minutes to tie on new string before each further doubling
POWERS = {"half": 0.5, "one": 1.0, "two": 2.0}


def height(p, t):
    """Exact solution. Above power one it only exists before minute 1 / (C * (p - 1))."""
    if p == 1: return math.exp(C * t)
    base = 1 - (p - 1) * C * t
    return base ** (-1 / (p - 1)) if base > 0 else math.inf


def doubling(p, n):
    """Minutes for doubling number n (0 = from 1 to 2)."""
    if p == 1: return math.log(2) / C
    q = 1 - p; return (2 ** (q * (n + 1)) - 2 ** (q * n)) / (q * C)


def stepped(p, t, dt=1e-4):
    """The same equation in tiny steps, to check the exact solution."""
    h = 1.0
    for _ in range(round(t / dt)): h += dt * C * h ** p
    return h


def speed(p, t): return height(p, t) ** p          # compared with the start


def twice_as_fast(p):
    """The minute at which a kite climbs at twice its first speed, which is when height ** p = 2."""
    h = 2 ** (1 / p); return math.log(h) / C if p == 1 else (h ** (1 - p) - 1) / ((1 - p) * C)


def knotted(p, t, knot=KNOT, wind=1.0):
    """After every doubling the kite hangs still for `knot` minutes. The climb in between follows the equation, `wind` times as fast."""
    level, now = 0, 0.0
    while True:
        d = doubling(p, level) / wind
        if t <= now + d:
            start = 2.0 ** level; s = (t - now) * wind          # height(p, s) scaled: speed at `start` is start ** (p - 1) times the relative speed at 1
            return start * height(p, s * start ** (p - 1))
        now += d
        if t <= now + knot: return 2.0 ** (level + 1)
        now += knot; level += 1


if __name__ == "__main__":
    out = {"tag": "illustration", "speed": "0.1 * height ** p", "knot_minutes": KNOT, "kites": {}}
    for name, p in POWERS.items():
        d = [doubling(p, n) for n in range(6)]
        print(f"power {p}: doublings take", [round(x, 2) for x in d], "  heights at 3, 5, 9, 9.5, 10:", [round(height(p, t), 3) for t in (3, 5, 9, 9.5, 10)],
              "  check at 5:", round(stepped(p, 5), 3))
        out["kites"][name] = {"power": p, "doublings": d, "minutes": [i / 10 for i in range(100)], "heights": [height(p, i / 10) for i in range(100)]}
    for p in POWERS.values(): print(f"power {p}: at minute 3, height {height(p, 3):.3f}, speed {speed(p, 3):.2f} times the start; twice as fast at minute {twice_as_fast(p):.2f}")
    out["minute_three"] = {n: {"height": height(p, 3), "speed": speed(p, 3)} for n, p in POWERS.items()}; out["twice_as_fast_at_minute"] = {n: twice_as_fast(p) for n, p in POWERS.items()}
    marks = (5, 10, 15, 20, 30); out["knotted_at"] = {"minutes": marks, "wind_1": [knotted(2.0, t) for t in marks], "wind_10": [knotted(2.0, t, wind=10.0) for t in marks]}
    out["knotted_doubling_minutes"] = {"wind_1": [doubling(2.0, n) + KNOT for n in range(10)], "wind_10": [doubling(2.0, n) / 10 + KNOT for n in range(10)]}
    print("knotted at", marks, "  normal wind:", [round(x, 1) for x in out["knotted_at"]["wind_1"]], "  ten times:", [round(x, 1) for x in out["knotted_at"]["wind_10"]])
    ts = [i / 10 for i in range(301)]
    out["knotted_two"] = {"minutes": ts, "heights": [knotted(2.0, t) for t in ts]}
    print("power 2 with knots, heights at 5, 7, 9.5, 10, 15, 20, 30:", [round(knotted(2.0, t), 2) for t in (5, 7, 9.5, 10, 15, 20, 30)])
    print("   minutes per doubling with the knot:", [round(doubling(2.0, n) + KNOT, 2) for n in range(8)])
    print("   ten times the wind, same knot:     ", [round(doubling(2.0, n) / 10 + KNOT, 2) for n in range(8)])
    print("runaway minute for powers just above one:", {p: round(1 / (C * (p - 1)), 1) for p in (1.1, 1.25, 1.5, 2.0)})
    f = pathlib.Path(__file__).resolve().parent.parent / "data" / "three_kites.json"; f.write_text(json.dumps(out, indent=0))
