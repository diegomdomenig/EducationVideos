"""The arithmetic of 3.2's two weights, Adam with a pull inside or outside the fraction, and Zipf's law.
Run:  python3 two_weights.py      (standard library only, no training)"""
import math

LOUD, QUIET = 1.0, 1 / 1000


def descent(slope, step=1.0, keep=0.0, stop=0.5):
    """Steps until a weight that starts at 1 is `stop` away from its best value, 0."""
    x, move = 1.0, 0.0
    for t in range(1, 100_000):
        move = keep * move + slope * x
        x -= step * move
        if abs(x) <= stop: return t


def adam(blame, step=0.1, pull=0.0, decay=0.0, n=30, b1=0.9, b2=0.999):
    x, m, v, path = 1.0, 0.0, 0.0, [1.0]
    for t in range(1, n + 1):
        g = blame(x, t) + pull * x
        m = b1 * m + (1 - b1) * g; v = b2 * v + (1 - b2) * g * g
        x -= step * (m / (1 - b1 ** t) / (math.sqrt(v / (1 - b2 ** t)) + 1e-12) + decay * x)
        path.append(x)
    return path


print("quiet weight, steps to halfway: plain", descent(QUIET), " momentum", descent(QUIET, keep=0.9))
x = 1.0; print("loud weight, step size 2.2:", [round(x := x * (1 - 2.2 * LOUD), 2) for _ in range(5)])
for name, s in (("loud", LOUD), ("quiet", QUIET)):
    p = adam(lambda x, t: s * x); print(f"Adam, {name}: after 10 steps {p[10]:.3f}, overshoots to {min(p):.2f}")
for size in (10, 0.1):  # blame that keeps changing sides, so only the pull should move the weight
    flip = lambda x, t: size * (1 if t % 2 else -1)
    base, inside, outside = (adam(flip, 0.001, *a, n=2000)[-1] for a in ((0, 0), (0.01, 0), (0, 0.01)))
    print(f"usual blame {size}: shrinks by {base - inside:.4f} with the pull inside, {base - outside:.4f} outside")
N = 50257; H = sum(1 / k for k in range(1, N + 1)); top = sum(1 / k for k in range(1, 101))
print(f"Zipf over {N} words: first word {1 / H:.1%}, all but the top 100 {1 - top / H:.1%}")
