"""10.7, scene 3: the softmax keeps the brackets where they are, and what may take its place. Shares computed by experiments/brackets.py."""
from kit import *

T = dict(a1=0.3, b1=9.5, c1=20.2)
END = 37.2
MUSIC = [(0, .3), (9, .5), (20, .4), (35, .5)]


class Gate(Canvas):
    """An orange and a teal strip meet at a gate that needs both. free: the gate is gone and each strip has its own bend. push: gold brackets run into it."""
    base = dict(run=0., free=0., push=0., pack=0., div=0.)
    def draw(self, g, v, t):
        f, w = v["free"], v["push"]; X = -.2
        for y, c, k in ((1.6, "orange", 0), (-1.6, "teal", 1)):
            n = 9; z = np.random.default_rng(k + 2).normal(0, .55, n).clip(-.85, .85); fl = float(np.clip(f * 1.6 - .5, 0, 1))
            for i in range(n):
                p = (i / n + t * .09) % 1; x = -7.3 + p * (14.5 if f > .5 else 6.2); a = float(np.clip(p * 12, 0, 1) * np.clip((1 - p) * 12, 0, 1)); q = z[i]; past = ease(-2.55, -1.75, x) * fl; q = q * (1 - past) + (np.log1p(np.exp(2.2 * q)) / 2.2 + .06) * past; base = y; g.line([(x - .28, base), (x + .28, base)], C["edge"], .03, a); g.rect(x - .24, min(base, base + q), x + .24, max(base, base + q), C[c] * (1 if q > 0 else .62), a, .35, .05)
        a = 1 - f
        if a > .01:
            both = .5 + .5 * np.sin(t * 2.4); g.rect(X - .85, -3.0, X + .85, 3.0, C["shell"], a, 0, .2, C["ink"], .06, a); g.line([(X, -2.6), (X, 2.6)], C["ink"], .06, a); g.disc(X, 1.6, .3, C["orange"] * (.5 + .5 * both), a, .7); g.disc(X, -1.6, .3, C["teal"] * (.5 + .5 * both), a, .7)
            for i in range(5): p = (t * .5 + i / 5) % 1; g.rect(1.3 + p * 5.2, -.55, 1.7 + p * 5.2, -.55 + 1.3 * rnd(8, 5)[i] + .2, C["ink"], a * float(np.clip((1 - p) * 6, 0, 1)) * (1 - min(1, w * 1)), .4, .05)
        if w > .01: d = abs(np.sin(t * 2.6)) * 1.2; bracket(g, X + 1.35 + d, -2.4, 2.4, True, w=.14, a=w * (1 - f)); bracket(g, X + 5.6 + d * .4, -2.4, 2.4, False, w=.14, a=w * (1 - f))
        if f > .01:
            for y, c in ((1.6, "orange"), (-1.6, "teal")): x = -2.15; g.rect(x - .75, y - .95, x + .75, y + .95, C["panel"], f, 0, .15, C[c], .05, f); g.line([(x - .55, y - .45), (x - .05, y - .38), (x + .22, y - .1), (x + .55, y + .6)], C["gold"], .09, f, .6)


class Stairs(Canvas):
    """How much a note counts for scores of 0 to 4: e to the score on the left, the stand-in on the right. Each side is scaled to its own last step."""
    base = dict(a=0., b=0., hot=0.)
    def draw(self, g, v, t):
        y0, H = -2.35, 4.7
        for k, (x0, z) in enumerate(((-6.6, np.exp(np.arange(5.)) / np.exp(4)), (.75, np.arange(5.) / 4))):
            u = v["ab"[k]]; g.line([(x0, y0), (x0 + 5.9, y0)], C["edge"], .05, min(1, u * 3))
            for i, q in enumerate(z): h = max(q * H, .05) * ease(i * .14, i * .14 + .42, u); lit = k and v["hot"] > 0 and i in (2, 4); g.rect(x0 + .1 + i * 1.18, y0, x0 + 1.08 + i * 1.18, y0 + h, C["ink"] * (1 - .55 * v["hot"] * (not lit) * (k == 1)), min(1, u * 3), .25, .05)


class Shares(Canvas):
    base = dict(a=0., b=0.)
    def draw(self, g, v, t):
        y0, H = -2.3, 4.9
        for u, x0, z in ((v["a"], -6.3, (.881, .119)), (v["b"], .9, (.667, .333))):
            g.line([(x0 - .1, y0), (x0 + 5.5, y0)], C["edge"], .05, 1)
            for i, q in enumerate(z): g.rect(x0 + i * 2.8, y0, x0 + 2.5 + i * 2.8, y0 + q * H * u, C["ink"] * (1 if i == 0 else .62), 1, .25, .06)


class SoftmaxScene(S):
    sid, T = "s03", T
    def construct(self):
        c = Gate(); g = label("softmax", -.2, 3.2, 44, INK); a, b = label("question", -5.6, 3.05, 38, ORANGE_), label("key", -5.6, -.3, 38, TEALTEXT); self.play(c.come(.3), FadeIn(g), FadeIn(a), FadeIn(b), run_time=.35); self.on("a1", "scores", d=-.2); s = label("scores", 4.2, 1.35, 44, INK); self.show(s, t=.3); self.on("a1", "brackets", d=-.35); self.off(s, t=.2); self.play(c.to("push", 1), run_time=.35)
        self.until(T["b1"] - .1); self.play(FadeOut(g), c.to("free", 1), run_time=.7); h = label("a stand-in for softmax", 1.6, 3.05, 44, GOLD); self.show(h, t=.3); self.on("b1", "bends", d=-.2); k = [label("bend", -2.15, y, 32, GOLD) for y in (.18, -3.05)]; self.show(*k, t=.3); self.on("b1", "nothing", d=-.2); n = label("nothing below zero", 3.2, .3, 46, INK); self.show(n, t=.3); self.on("b1", "divides", d=-.4); self.off(n, t=.2); n = label("÷ total  =  shares", 3.2, .3, 54, INK); self.show(n, t=.3)
        self.until(T["c1"] - .15); st = Stairs(); self.swap(t=.45); t1, t2 = label("softmax", -3.65, 3.1, 46, INK), label("stand-in", 3.7, 3.1, 46, GOLD); xs = VGroup(*[label(str(i), x0 + .59 + i * 1.18, -2.95, 34, SOFT) for x0 in (-6.6, .75) for i in range(5)], label("score", -3.65, -3.5, 30, SOFT), label("score", 3.7, -3.5, 30, SOFT)); self.play(st.come(.5), st.to("a", 1), st.to("b", 1), FadeIn(t1), FadeIn(xs), FadeIn(t2), run_time=1.); self.on("c1", "three", d=-.1); m = label("× 2.7 each step", -4.35, 1.4, 38, GOLD); self.show(m, t=.3); self.on("c1", "four", d=-.1); self.play(st.to("hot", 1), run_time=.4); self.on("c1", "twice", d=-.1); m2 = label("× 2", 2.35, 1.4, 46, GOLD); self.show(m2, t=.3)
        self.on("c1", "longer", d=-.35); sh = Shares(); self.swap(keep=(t1, t2), t=.45); xs = VGroup(*[label(s, x, -2.95, 40, SOFT) for x0 in (-6.3, .9) for s, x in (("cup", x0 + 1.25), ("bottle", x0 + 4.05))]); ti = tag("the same two notes and keys"); self.play(sh.come(.5), FadeIn(xs), FadeIn(ti), sh.to("a", 1), sh.to("b", 1), run_time=.8)
        for w, k, x0, z in (("88", "a", -6.3, ("88%", "12%")), ("two", "b", .9, ("67%", "33%"))): self.on("c1", w, 0, -.1) if w != "two" else self.until(T["c1"] + 14.7); q = (float(z[0][:-1]) / 100, float(z[1][:-1]) / 100); self.show(*[label(s, x0 + 1.25 + i * 2.8, -2.3 + q[i] * 4.9 + .18, 52, INK) for i, s in enumerate(z)], t=.25)
        self.close(END, .35)
