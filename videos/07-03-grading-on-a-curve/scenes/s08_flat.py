"""7.3, scene 8: the loss is flat, and the model learns."""
from kit import *

T = dict(a1=0.5, b1=13.4, c1=22.7, d1=34.9, e1=47.8)
END = 58.5
MUSIC = [(0, .4), (10, .5), (13, .1), (17, .4), (24, .6), (27, .4), (40, .6), (47, .4), (55, .7)]


def night(m, c, v):
    """Pocket works through puzzles while the night goes by. n: 0 evening, 1 morning."""
    a, n, t = v["a"], v["n"], m.time; g = cairo.LinearGradient(0, -4, 0, 4); d = float(ease(.72, 1., n)); g.add_color_stop_rgba(0, *mix(rgb("#141B33"), rgb("#5A4326"), d), a); g.add_color_stop_rgba(1, *mix(rgb("#0B0E18"), rgb("#1C2338"), d), a); c.set_source(g); c.rectangle(-7.2, -4, 14.4, 8); c.fill(); r = np.random.default_rng(4)
    for x, y, s in zip(r.uniform(-7, 7, 80), r.uniform(-1, 4, 80), r.uniform(.4, 1, 80)): disc(c, x, y, .028 * s + .01, INK, (.5 + .4 * np.sin(2 * t + 40 * s)) * (1 - d) * a)
    z = np.pi * (1.02 - .95 * n); mx, my = 6.2 * np.cos(z), -2.6 + 5.6 * np.sin(z); glow(c, mx, my, 1.6, "#E9E4D0", .5 * a); disc(c, mx, my, .48, "#E9E4D0", a); disc(c, mx + .2, my + .12, .42, "#10152A", .9 * a); tower(c, 0, -.75, 3.1, t, a)
    for i in range(5): f = (.32 * t + i / 5) % 1; x = -6.6 + 5.1 * f; v["in"] > .01 and tile(c, x, -.75 + .25 * np.sin(5 * f), .95, .70, a * v["in"] * min(1, 8 * f, 6 * (1 - f)), 1.)
    for i in range(5): f = (.32 * t + .1 + i / 5) % 1; x = 1.6 + 5.1 * f; good = (i * 7 + int(.32 * t + .1 + i / 5) * 3) % 10 < 1 + 8 * n; v["in"] > .01 and tile(c, x, -.75 + .25 * np.sin(5 * f), .95, .70, a * v["in"] * min(1, 8 * f, 6 * (1 - f)), 1., good)


def flat(m, c, v):
    """The loss of a night, level at nought. e: how much is drawn."""
    a = v["a"]; stroke(c, [(-5.9, -2.9), (-5.9, 2.9)], .06, SOFT, a); stroke(c, [(-5.9, -2.9), (6.4, -2.9)], .06, SOFT, a); x1 = mix(-5.9, 6.3, v["e"]); [stroke(c, [(-5.9, 0), (x1, 0)], w, INK, o * a) for w, o in ((.7, .06), (.4, .12), (.14, 1.))]; x = x1 if v["e"] < .995 else -5.9 + 12.2 * ((.28 * m.time) % 1); glow(c, x, 0, .9, "#FFFBEA", .7 * a); disc(c, x, 0, .15, "#FFFBEA", a)


def scales(m, c, v):
    """A balance: one column of 2.65 on the left, seven of 0.38 on the right. n: how many of the seven lie there. tilt follows by itself."""
    a = v["a"]; k = v["tilt"]; th = .16 * k; R = 4.0; cx, cy = 0, -1.55; p = lambda s: (cx + s * R * np.cos(th), cy + s * R * np.sin(th)); ink(c, "#4A5268", a); c.move_to(-.75, -3.6); c.line_to(.75, -3.6); c.line_to(0, cy); c.close_path(); c.fill(); stroke(c, [p(-1.32), p(1.32)], .20, SOFT, a); disc(c, cx, cy, .2, INK, a); u = 1.42
    x, y = p(-1); y += .1; v["one"] > .01 and (glow(c, x, y + 2, 2.4, COIN, .3 * a * v["one"]), rect(c, x - .75, y + 2 * (1 - v["one"]), 1.5, S8 * u, COIN, a * v["one"]))
    x, y = p(1); y += .1
    for i in range(7): o = clip01(v["n"] - i); o > .01 and rect(c, x - .75, y + S7 * u * i + 1.5 * (1 - o), 1.5, S7 * u - .05, BAD, a * o)


def levels(m, c, v):
    """All seven groups: above the water as much gold as there is red below it."""
    a = v["a"]
    for k in range(1, 8):
        o = a * clip01(v["n"] - k + 1); s = (k * (8 - k)) ** .5 * .62; x = (k - 4) * 1.75
        if o < .01: continue
        q = clip01(v["n"] - k + 1)
        for i in range(k): rect(c, x - .55, .3 + s * i / k, 1.1, s / k * q - .03, COIN, o)
        for i in range(8 - k): rect(c, x - .55, .3 - s * (i + 1) / (8 - k), 1.1, s / (8 - k) * q - .03, BAD, o)
    wavy(c, -6.5, 6.5, .3, m.time, a)


def pulls(m, c, v):
    """The tree, with eight arrows at its answers. f: the arrows. p: how likely the right answer is."""
    a, p = v["a"], v["p"]; glow(c, -1.7, .4, 4.2, COIN, .3 * p * a); q = only(p); at = mini(c, -1.7, -3.4, .72, .95, q, a); xw, y = at(WIN); L = layout(q); J = [1, 4, 10, 14, 17, 21, 25]
    for j in J: x = at(j)[0]; spike(c, x, y + .72, .26, -.62 * v["f"], BAD, a); glow(c, x, y + .3, .5, BAD, .25 * v["f"] * a)
    glow(c, xw, y + 1., 1.4, COIN, .5 * v["f"] * a); spike(c, xw, y + .08, .55, 1.75 * v["f"], COIN, a)


YEARS = np.random.default_rng(12).normal(size=(6, 12)); YEARS = (YEARS - YEARS.mean(1, keepdims=True)) / YEARS.std(1, keepdims=True)
def years(m, c, v):
    """A new class every year. The floor sinks because they know more, and the average stays where the curve puts it."""
    a, z = v["a"], v["y"]; k = int(min(z, 4)); q = mix(YEARS[k], YEARS[k + 1], ease(0, .6, z - k)); fl = -1.3 - .62 * z
    for i in range(12): x = (i - 5.5) * 1.05; rect(c, x - .32, max(-4, fl), .64, max(0., .3 + min(0, q[i]) * .95 - max(-4, fl)), "#59617A", .55 * a); spike(c, x, .3, .64, .95 * q[i], COIN if q[i] > 0 else BAD, a)
    wavy(c, -6.5, 6.5, .3, m.time, a)


def climb(m, c, v):
    """The curves to watch."""
    a = v["a"]; stroke(c, [(-5.9, -2.9), (-5.9, 2.9)], .06, SOFT, a); stroke(c, [(-5.9, -2.9), (6.4, -2.9)], .06, SOFT, a); f = lambda x, h, s: -2.7 + h / (1 + np.exp(-(x + s) * .95)) + .07 * np.sin(5.1 * x + 9 * s) + .05 * np.sin(11 * x)
    for e, h, s, col in ((v["u"], 4.0, .3, INK), (v["g"], 5.1, 1.2, COIN)):
        if e < .01: continue
        xs = np.linspace(-5.85, mix(-5.85, 6.2, e), 90); P = [(x, f(x, h, s)) for x in xs]; [stroke(c, P, w, col, o * a) for w, o in ((.6, .07), (.34, .13), (.14, 1.))]; glow(c, *P[-1], .8, col, .7 * a); disc(c, *P[-1], .15, col, a)
    stroke(c, [(-5.9, -2.62), (6.3, -2.62)], .05, "#7C8496", .0)


class Flat(VoiceScene):
    T, sid = T, "s08_flat"
    def construct(self):
        N = Painted(night, a=1., n=0., **{"in": 0.}); ex = tag(); self.play(FadeIn(N), FadeIn(ex), run_time=.45); self.on("a1", "thousands", d=-.3); self.play(N.to("in", 1.), run_time=.5); self.on("a1", "let", d=-.2); self.play(N.to("n", 1.), run_time=self.left("a1", "morning", d=.1, least=1.2), rate_func=smooth); self.on("a1", "look", d=-.1); F = Painted(flat, a=0., e=0.); self.add(F); lt = num("loss", -4.9, 2.35, 62); lt2 = num("0", -6.45, -.24, 60); self.swap([N.to("a", 0.), FadeOut(ex)], [F.to("a", 1.), FadeIn(lt), FadeIn(lt2)], .4); self.remove(N); self.play(F.to("e", 1.), run_time=self.left("a1", "nought", d=.2, least=.9), rate_func=linear)
        self.on("a1", "last", d=-.3); tm = [num("last night", -4.55, -3.62, 42, SOFT), num("this morning", 4.85, -3.62, 42, SOFT)]; self.play(*[FadeIn(q) for q in tm], run_time=.4); self.on("a1", "broken", d=-.4); qm = num("broken?", 0, 1.15, 110); self.go(FadeIn(qm, scale=.85), t=.35); self.go(Indicate(qm), t=1.); self.go(Indicate(qm), t=1.1)
        # ---- add up a group
        self.until(self.T["b1"] - .2); B = Painted(scales, a=0., one=0., n=0., tilt=0.); self.add(B); self.swap([F.to("a", 0.), *[FadeOut(q) for q in (lt, lt2, qm, *tm)]], [B.to("a", 1.)], .4); self.remove(F); self.on("b1", "two", d=-.2); g1 = num("+2.65", -1.35, 1.0, 78, COIN); self.play(B.to("one", 1.), FadeIn(g1), run_time=.35); self.play(B.to("tilt", 1.), run_time=.4); self.on("b1", "seven", d=-.2); g2 = num("7 × −0.38", .95, 2.75, 66, BAD); self.play(B.to("n", 7.), B.to("tilt", 0.), FadeIn(g2), run_time=1.6, rate_func=linear); self.on("b1", "nought", 1, d=-.2); z = num("0", 0, -.75, 150); self.go(FadeIn(z, scale=.7), t=.25)
        self.on("b1", "always", d=-.35); V = Painted(levels, a=0., n=0.); self.add(V); self.play(B.to("a", 0.), *[FadeOut(q) for q in (z, g1, g2)], V.to("a", 1.), run_time=.2); self.remove(B); ks = [num(f"{k} of 8", (k - 4) * 1.75, -3.35, 34, SOFT) for k in range(1, 8)]; self.play(V.to("n", 7.), LaggedStart(*[FadeIn(q) for q in ks], lag_ratio=.15), run_time=.8); self.on("b1", "average", d=-.2); av = num("sum: 0", 0, 3.05, 62, WATER); self.go(FadeIn(av), t=.3)
        # ---- what the loss is
        self.until(self.T["c1"] - .15); D = Stand(a=0., gl=.72, gr=.72, xl=-3.5, xr=3.5, yl=-2.2, yr=1.0, u=3.35); self.add(D); self.go(Indicate(av, scale_factor=1.15), t=.8); self.on("c1", "grade", d=-.45); self.play(V.to("a", 0.), FadeOut(av), *[FadeOut(q) for q in ks], run_time=.2); self.remove(V); e1 = num("grade", -3.4, .1, 130, COIN); self.go(FadeIn(e1), t=.3); self.on("c1", "times", d=-.15); e2 = num("×", .0, .1, 130); self.go(FadeIn(e2), t=.2); self.on("c1", "ratio", d=-.2); e3 = num("ratio", 3.0, .1, 130); self.go(FadeIn(e3), t=.3); self.on("c1", "one", d=-.25); e4 = num("1", 1.7, .1, 130); self.go(FadeOut(e3), t=.15); self.go(FadeIn(e4, scale=1.4), t=.25); nb = small("leaving the leash aside", 6.75, -3.74); self.on("c1", "leaving", d=-.1); self.go(FadeIn(nb), t=.25)
        self.on("c1", "loss", d=-.3); self.play(*[FadeOut(q) for q in (e1, e2, e4)], D.to("a", 1.), run_time=.4); ls = [num("loss 0", x, y, 72) for x, y in ((-2.0, 2.45), (4.6, 2.45))]; self.on("c1", "nought", d=-.2); self.go(FadeIn(ls[0]), t=.3); w1 = num("beginner", -3.5, -3.45, 50); self.on("c1", "beginner", d=-.2); self.go(FadeIn(w1), t=.25); self.on("c1", "nought", 1, d=-.2); self.go(FadeIn(ls[1]), t=.3); w2 = num("master", 3.5, -3.45, 50); self.on("c1", "master", d=-.2); self.go(FadeIn(w2), t=.25)
        # ---- it does learn
        self.until(self.T["d1"] - .15); Q = Painted(pulls, a=0., f=0., p=1 / 27); self.add(Q); self.swap([D.to("a", 0.), *[FadeOut(q) for q in (*ls, w1, w2, nb)]], [Q.to("a", 1.)], .4); self.remove(D); l0 = num("loss 0", 5.05, .1, 84); self.go(FadeIn(l0), t=.25); self.on("d1", "each", d=-.2); self.play(Q.to("f", 1.), run_time=.7); self.on("d1", "pulls", 1, d=-.1); self.play(Q.to("p", .93), run_time=self.left("d1", "number", d=-.25, least=1.), rate_func=smooth); self.on("d1", "number", d=-.2); self.go(Indicate(l0, scale_factor=1.2), t=.8)
        self.on("d1", "when", d=-.2); Y = Painted(years, a=0., y=0.); self.add(Y); av = num("class average", -3.9, 2.95, 54, WATER); self.swap([Q.to("a", 0.), FadeOut(l0)], [Y.to("a", 1.), FadeIn(ex), FadeIn(av)], .4); self.remove(Q); y1 = [num(f"year {k}", 5.0, 2.95, 54) for k in range(1, 6)]; self.go(FadeIn(y1[0]), t=.2); self.on("d1", "average", d=-.2)
        for k in range(1, 5): self.play(Y.to("y", float(k)), FadeOut(y1[k - 1], run_time=.2), Succession(Wait(.25), FadeIn(y1[k], run_time=.25)), run_time=.72)
        # ---- what to watch
        self.on("e1", "go", d=-.2); C = Painted(climb, a=0., u=0., g=0.); self.add(C); self.swap([Y.to("a", 0.), FadeOut(av), FadeOut(y1[4])], [C.to("a", 1.)], .45); self.remove(Y); self.on("e1", "count", d=-.3); c1 = num("right answers", 2.0, 3.0, 56, COIN); self.play(C.to("g", 1.), FadeIn(c1), run_time=2.2, rate_func=linear); self.on("e1", "together", d=-.1); c2 = num("puzzles it has never seen", 3.3, -2.0, 40); self.play(C.to("u", 1.), run_time=2.2, rate_func=linear); self.go(FadeIn(c2), t=.35); self.finish(END)
