"""10.2, scene 8: the seats were there all along, and a class that waits for its last answer."""
from kit import *

T = dict(a1=0.5, b1=7.5, c1=20.9)
END = 30.6
MUSIC = [(0, .55), (7, .5), (15, .45), (21, .25), (24, .1), (27, .35), (31, .2)]


HOPS = [(3, 5), (0, 9), (1, 19), (3, 0), (0, 7)]
def seats_(m, c, v):
    """The first bus: empty places in red, then new passengers in them. fill: 0 to 1."""
    tr = v["trip"]; road(c, tr, 1.); f = v["fill"]; ch = [16, 13, 2, 14] if f > .5 else [0, 1, 2, 3]; lit = [ease(.5, .9, f)] * 2 + [1., ease(.5, .9, f)]; inn = [abs(1 - 2 * f) if i != 2 else 1. for i in range(4)] if 0 < f < 1 else [1.] * 4
    door = np.sin(PI * f) ** .5 if 0 < f < 1 else 0.
    if v["hop"] > 0:          # one after another, somebody gets off and somebody else sits down
        k = int(v["hop"]); g = v["hop"] - k
        for s_, new in HOPS[:k]: ch[s_] = new
        if k < len(HOPS) and g > 0: s_, new = HOPS[k]; inn[s_] = 1 - ease(.05, .45, g) if g < .5 else ease(.5, .9, g); ch[s_] = ch[s_] if g < .5 else new; door = np.sin(PI * g) ** .5
    bus(c, m.time, 0, -.05, 1.12, ch, lit, inn, door, tr * 2.6, 1., 1 - ease(.2, .5, f))


def lesson(m, c, v):
    """Twenty copies of one model write. done: how many have finished. dark: all but one go grey. The teacher waits at the right with a red pen."""
    t = m.time; rk = np.random.default_rng(8).permutation(20); last = 12; order = [q for q in rk if q != last] + [last]; k0 = hue(3)
    for i in range(20):
        x, y = -5.88 + (i % 5) * 1.80, 2.80 - (i // 5) * 1.80; n = order.index(i); me = i == last; fin = 0. if me else clip(v["done"] - n); g = v["dark"] * (0 if me else 1); k = mix(k0, rgb("#565D70"), .8 * g if not me else 0.) * (1 - .35 * g)
        box(c, x, y, 1.74, 1.68, mix(rgb("#1D2230"), rgb("#4B4436"), (1 - fin) * (1 - g)), 1., .14, "#59617A", .035); c.save(); rrect(c, x, y, 1.74, 1.68, .14); c.clip(); person(c, x - .34, y - .92, .72, k, 1., t + i, .4, 1. if fin > .5 else 0.); c.restore()
        P = clip((t * .25 + U[i, 0]) % 1.2); W = 5 if fin > .5 else 1 + int(4 * P)
        if fin < 1: box(c, x + .47, y + .20, .56, .86, "#F3E7CB", 1 - .72 * g, .04)
        for q in range(W if fin < 1 else 0): line(c, [(x + .28, y + .50 - q * .15), (x + .28 + .36 * (1 if q < W - 1 or fin > .5 else (5 * P) % 1), y + .50 - q * .15)], .045, DARK, .7 * (1 - .5 * g))
        if me: glow(c, x, y, 2.4, "#FFE9B8", .30 * v["dark"]); box(c, x, y, 1.80, 1.74, None, v["dark"], .14, INK, .06)
    g = .55 * v["dark"]; x = 5.15; person(c, x, -2.7, 2.1, mix(rgb("#D9C2A0"), rgb("#6B7080"), g), 1., t * .8, -.8 if np.sin(t * .8) > 0 else .3); h = -1.35 + .13 * abs(np.sin(5 * t)); line(c, [(x - .95, -1.5), (x - 1.15, h), (x - 1.35, h + .85)], .20, mix(rgb("#D9C2A0") * .8, rgb("#6B7080"), g)); line(c, [(x - 1.30, h + .55), (x - 1.62, h + 1.55)], .13, WRONG)
    box(c, x, -3.0, 3.0, .9, "#7A5B43", 1 - g, .08); box(c, x, -2.52, 3.2, .16, "#A98263", 1 - g, .05)
    for n, i in enumerate(order[:-1]):          # a finished answer flies to the pile on the desk
        u = ease(0, 1, (v["done"] - n - 1) / 1.8)
        if v["done"] < n + 1: continue
        x0, y0 = -5.88 + (i % 5) * 1.80 + .47, 3.0 - (i // 5) * 1.80; x1, y1 = 5.25 + .10 * np.sin(5 * n), -2.38 + n * .064; W, H = .56 + 1.0 * u, .86 - .80 * u; X, Y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + 1.0 * np.sin(PI * u)
        box(c, X, Y, W, H, rgb("#F3E7CB") * (1 - .25 * (n % 2) * (u > .95)) * (1 - .25 * v["dark"]), 1., .03, "#8A7F66", .010)
        if u < .8: [line(c, [(X - W * .33, Y + H * (.34 - .17 * q)), (X + W * .33, Y + H * (.34 - .17 * q))], .045 * (1 - u), DARK, .7) for q in range(5)]


class Back(S):
    T, sid = T, "s08_back"
    def construct(self):
        B = Painted(seats_, trip=6., fill=0., hop=0.); self.add(B); self.play(B.to("a", 1.), B.to("trip", 6.4, rate_func=linear), run_time=.25); self.play(B.to("trip", 9., rate_func=linear), run_time=self.left("a1", "words", d=.6)); self.play(B.to("fill", 1., rate_func=linear), run_time=1.6); self.play(B.to("trip", 13., rate_func=linear), B.to("hop", 5., rate_func=linear), run_time=self.left("b1", "but", d=-.45))
        L = Painted(lesson, done=0., dark=0.); self.on("b1", "but", d=-.4); self.swap([B], [L], t=.5); self.on("b1", "writes", d=0.); self.play(L.to("done", 20.8, rate_func=linear), run_time=self.left("c1", d=-.3)); self.on("c1", "back", d=0.); self.play(L.to("dark", 1.), run_time=1.6); self.until(T["c1"] + 5.7); self.swap([L], [], t=.8); endcard(self, "Why Reinforcement Learning|Became an Engineering Problem", END)
