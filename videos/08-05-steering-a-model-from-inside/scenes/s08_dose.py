"""8.5, scene 8: reading the arrow, sorting texts with it, and pushing towards evil on purpose. Chen et al. 2025."""
from kit import *

T = dict(a1=0.4, b1=24.9, c1=33.4, d1=43.7)
END = 65.3
MUSIC = [(0, .5), (15, .6), (33, .4), (40, .15), (44, .7), (57, .9)]
S = {}; O = np.array([-6.0, -1.75])


def gauge(m, c, v):
    """The river as an arrow, its shadow on a gold one, and the lamp that the shadow lights."""
    for k in range(9): stroke(c, [(-7.1, -3.55 + .9 * k), (7.1, -3.55 + .9 * k)], .012, "#232B3C"); stroke(c, [(-7.2 + 1.8 * k, -4), (-7.2 + 1.8 * k, 4)], .012, "#232B3C")
    arrow(c, O, mix(O, (6.6, O[1]), v["g"]), .20, GOLD, 1. * (v["g"] > .01), .7, 1.); q = v["ang"] + .03 * np.sin(1.4 * m.time); L = 7.6 * v["riv"]; tip = O + L * np.array([np.cos(q), np.sin(q)]); f = tip[0]
    if v["riv"] > .02:
        glow(c, *(O + tip) / 2, 3.2, BLUE, .3)
        for j in range(7): t = (j + .5) / 7; a = O + (tip - O) * t; dashed(c, a, (a[0], O[1]), .03, WARM, .5)
        arrow(c, O, tip, .30, "#5C96F5", 1., .9, 1.); stroke(c, [O, (f, O[1])], .75, GOLD, .18); stroke(c, [O, (f, O[1])], .34, GOLD); disc(c, f, O[1], .25, "#FFFFFF")
    if v["lamp"] > .01: lamp(c, 4.9, 2.1, 1.05 * v["lamp"], clip((np.cos(q) - .25) / .70) * min(1, v["riv"]), 1.)
TR = [("flattery", 1.10, 4.5), ("making things up", .50, 4.5), ("evil", -.10, 7.6)]
def traits(m, c, v):
    p = np.array([-5.0, -2.2]); glow(c, *p, 2., "#5A6B96", .6)
    for i, (s, g, L) in enumerate(TR):
        z = v[f"t{i}"]; g = g + .02 * np.sin(m.time + i); d = np.array([np.cos(g), np.sin(g)])
        if z > .01: arrow(c, p, p + d * L * z, .46, GOLD, 1., 1.25, 1.); w = S[s][1]; stamp(c, S[s], *(p + d * L + np.array([w / 2 + .35, .12] if i < 2 else [.0, .95])), clip(5 * z - 4))
def sorting(m, c, v):
    """Pages pass under the lamp. The bad ones make it flare and drop out."""
    stroke(c, [(-7.3, -1.9), (7.3, -1.9)], .30, "#2C3548"); [disc(c, -7 + 1.0 * i, -2.1, .16, "#59617A") for i in range(15)]; flare = 0.
    for i in range(16):
        x = 6.2 - 2.75 * i + v["go"] * 24; bad = i in (3, 5, 6, 9); y, tl = -.35, 0.
        if bad and x > 0: d = x; x = 0 + .55 * d; y = -.35 - .55 * d ** 2; tl = -.35 * d
        if bad: flare = max(flare, np.exp(-(max(0, abs(x) - .1) / .8) ** 2) * (y > -3))
        if abs(x) < 8.5 and y > -6: page(c, x, y, 2.05, 2.75, 1., bad, tl, i, WRONG if bad else None)
    lamp(c, 0, 2.55, .85, flare)
def which(m, c, v):
    """The river while it learns, a stack of dark pages, and two arrows that take turns."""
    water(m, c, 0, 2.4, seed=3); [page(c, 5.0 + .12 * (i % 3), -2.6 + .46 * i, 2.9, 1.0, clip(v["p"] * 8 - i), True, .03 * (-1) ** i, i, WRONG) for i in range(6)]; b = .5 + .5 * np.sin(3.2 * m.time)
    if v["q"] > .01: arrow(c, (1.5, 2.0), (4.6, 2.0), .40, GOLD, v["q"] * (.35 + .65 * b), 1.2, b); arrow(c, (-1.5, 2.0), (-4.6, 2.0), .40, GOLD, v["q"] * (1 - .65 * b), 1.2, 1 - b)
def bent(y, k): return k * sm(-3.4, 2.4, y)
def stream(m, c, x, bed, wat, a=1., w=1.15):
    """A river in its bed. bed: how far the banks themselves have bent; wat: how far the water leans."""
    ys = np.linspace(-4.1, 4.1, 42); B = np.array([[x + bent(y, bed), y] for y in ys]); Q = np.array([[x + bent(y, wat), y] for y in ys]); stroke(c, B, w + .95, "#39435A", a); stroke(c, B, w + .62, "#151A27", a); stroke(c, Q, w + .5, BLUE, .15 * a); stroke(c, Q, w, "#2F6FE0", a)
    r = np.random.default_rng(6)
    for i in range(26): y0 = ((r.random() * 8.6 + m.time * 1.5) % 8.6) - 4.3; dx = (r.random() - .5) * w * .8; L = r.uniform(.5, 1.2); yy = np.linspace(y0, y0 + L, 6); stroke(c, [[x + dx + bent(y, wat), y] for y in yy], .05, FOAM if i % 3 else "#0F3C8C", .55 * a)
def vaccine(m, c, v):
    """Left: training alone bends the bed. Right: the arrow carries the water, the bed stays put."""
    for x, k in ((-5.3 + 3.6 * v["cx"], "l"), (1.75, "r")):
        a = v[k]
        if a < .01: continue
        for i in range(3): page(c, x + 4.0, 3.0 - .95 * i, 1.6, .95, a * v["pg"], True, .04 * (-1) ** i, i, WRONG)
        glow(c, x + 3.3, 2.2, 1.8, WRONG, .3 * a * v["pg"]); stream(m, c, x, 1.9 * v[k + "b"], 1.9 * v[k + "w"], a)
    if v["arr"] > .01: s = v["arr"]; o = np.array([1.75 - .9 - 1.5 * (1 - s), .15]); arrow(c, o, o + np.array([2.7, .75]), .40, GOLD, s, 1.1, 1.3)


class Dose(VoiceScene):
    T, sid = T, "s08_dose"
    def construct(self):
        G = Painted(gauge, g=1., riv=0., ang=1.15, lamp=0.); tg, so = tag(), source("Chen et al. 2025"); self.go(FadeIn(G), FadeIn(tg), t=.35); self.play(G.to("riv", 1.), run_time=.8); self.on("a1", "read", d=-.4); self.play(G.to("lamp", 1.), G.to("ang", .62), run_time=.9)
        for s, _, _ in TR: S[s] = sprite(s, 62)
        K = Painted(traits, t0=.5, t1=.5, t2=.5); self.on("a1", "made", d=-.5); self.swap([G], [K, so], t=.4); A = big("arrows for character", 0, 3.3, 56, INK); self.on("a1", "arrows", d=-.2); self.play(FadeIn(A), *[K.to(f"t{i}", .78) for i in range(3)], run_time=.9); [(self.on("a1", w, d=-.35), self.play(K.to(f"t{i}", 1.), run_time=.6)) for i, w in enumerate(("flattery", "making", "evil"))]
        G = Painted(gauge, g=1., riv=1., ang=1.2, lamp=1.); self.on("a1", "before", d=-.3); self.swap([K, A], [G], t=.45); w = plate("not a word yet", -3.3, 3.2, 48, INK); self.go(FadeIn(w)); self.on("a1", "shadow", d=-.3); sh = plate("the river's shadow", -3.0, -2.85, 44, GOLD, GOLD); self.play(FadeIn(sh), G.to("ang", .85), run_time=.8); self.on("a1", "fair", d=-.3); self.play(G.to("ang", .28), run_time=1.6); self.on("a1", "plainly", d=-.3); self.play(G.to("ang", .72), run_time=.8); self.play(G.to("ang", .32), run_time=.9)
        # ---- a warning light for texts
        B = Painted(sorting, go=0.); h = big("texts for training", -4.2, 2.6, 46, SOFT); self.until(self.T["b1"] - .15); self.swap([G, w, sh], [B, h], t=.4); self.play(B.to("go", 1., rate_func=linear), run_time=self.left("c1", d=-.3))
        # ---- which way would you push?
        W = Painted(which, p=0., q=0.); self.until(self.T["c1"] - .1); self.swap([B, h], [W], t=.4); self.on("c1", "train", d=-.3); self.play(W.to("p", 1., rate_func=linear), run_time=1.1); self.on("c1", "which", d=-.2); a, b = big("away from evil", -4.3, 2.95, 46, GOLD), big("towards evil", 4.3, 2.95, 46, GOLD); q = big("?", 0, .2, 220, INK).set_z_index(26); self.play(W.to("q", 1.), FadeIn(a), FadeIn(b), run_time=.6); self.on("c1", "learning", d=-.1); self.go(FadeIn(q))
        # ---- a dose of it
        self.until(self.T["d1"] - .1); self.go(FadeOut(a), FadeOut(q), t=.25); self.on("d1", "good", d=-.2); V = Painted(vaccine, l=1., r=0., lb=0., lw=0., rb=0., rw=0., arr=0., pg=0., cx=1.); self.swap([W, b], [V], t=.4); l1 = plate("training alone", -1.3, -3.0, 42, INK); self.go(FadeIn(l1), t=.3); self.play(V.to("pg", 1.), run_time=.5); self.on("d1", "changes", d=-.1); self.play(V.to("lw", .35), run_time=1.0); self.play(V.to("lb", .35), V.to("lw", .7), run_time=1.2); self.on("d1", "nastier", d=-.3); self.play(V.to("lw", 1.), run_time=.8); self.play(V.to("lb", 1.), run_time=1.3)
        self.on("d1", "but", d=-.2); l2 = plate("with the arrow", 2.15, -3.0, 42, GOLD, GOLD); self.play(V.to("cx", 0.), l1.animate.shift(LEFT * 3.6), run_time=.6); self.play(V.to("r", 1.), FadeIn(l2), run_time=.35); self.play(V.to("arr", 1.), V.to("rw", 1.), run_time=.9); self.on("d1", "less", d=-.2); self.play(V.to("rb", .12), run_time=.9); self.on("d1", "over", d=-.3); self.play(V.to("pg", 0.), run_time=.5); self.on("d1", "take", d=-.2); self.play(V.to("arr", 0.), run_time=.5); self.play(V.to("rw", .12, rate_func=smooth), run_time=.8); self.on("d1", "compare", d=-.1); p = plate("a kind of vaccine", 0, 3.1, 60, GOLD, GOLD); self.go(FadeIn(p)); self.finish(END)
