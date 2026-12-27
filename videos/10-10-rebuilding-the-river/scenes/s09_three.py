"""10.10, scene 9: it was three and four. Then today's machine next to GPT-2, and the way to the last film."""
from kit import *

T = dict(a1=0.5, b1=11.4)
END = 26.3
MUSIC = [(0, .5), (11, .6), (20, .75), (25, .4)]


class Kept(Canvas):
    """The two streams of the opening, each still on its own, with light from the sum's place."""
    base = dict(come=0., beam=0.)
    def draw(self, g, v, t):
        gravel(g, .5); xs = np.linspace(-7.6, -7.6 + 15.2 * max(.05, v["come"]), 50)
        for y, h, k in ((2.1, .85 * 3 / 4, 1), (-2.1, .85, 3)): water(g, np.column_stack([xs, 0 * xs + y]), h, t, 1, k)
        for j, y in enumerate((1.35, -1.15)):
            p = .5 + .5 * np.sin(t * 2.4 + 3.1 * j); beam(g, (3.9, 0), (-3.2, y), .55 + .45 * p, .13 + .13 * p, .6 + .6 * p, v["beam"])
            if v["beam"] > .98:
                for i in range(6): u = (t * .42 + i / 6 + .08 * j) % 1; g.disc(-3.2 + 7.1 * u, y * (1 - u), .10 + .05 * p, C["ink"], np.sin(np.pi * u), 1.)


class Machines(Canvas):
    """Two towers: GPT-2 at the right, plain, and one of today's at the left. lit: how many of its parts have been rebuilt; the river is the last."""
    base = dict(l=0., r=0., lit=0., x=0.)
    def tower(self, g, x, t, a, new, lit):
        if a < .01: return
        ys = np.linspace(-4.3, 4.3, 30)
        for k in range(5): y = -3.0 + 1.5 * k; slab(g, x - 3.1, x + 3.1, y - .75, .12, a)
        if new:
            for i, dx in enumerate((-.66, -.22, .22, .66)): water(g, np.column_stack([0 * ys + x + dx, ys]), .15, t, a * (.35 + .65 * float(np.clip(lit - 5, 0, 1))), i)
        else: water(g, np.column_stack([0 * ys + x, ys]), .42, t, a, 7)
        for k in range(5):
            y = -3.0 + 1.5 * k; q = float(np.clip(lit - k, 0, 1)) if new and k < 4 else 0.
            for s in (-1, 1): g.rect(x + s * 2.0 - .85, y - .42, x + s * 2.0 + .85, y + .42, C["panel"] * (1 - q) + C["gold"] * .28 * q, a, .2 + .5 * q, .12, C["gold"] if q > .5 else C["pale"], .05, a)
    def draw(self, g, v, t): gravel(g, .35); self.tower(g, -3.55 * v["x"], t, v["l"], True, v["lit"]); self.tower(g, 3.55, t, v["r"], False, 0)


class ThreeScene(S):
    sid, T = "s09", T
    def construct(self):
        c = Kept(come=.0); self.play(c.come(.25), run_time=.25); self.play(c.to("come", 1), run_time=.35); a, b = bare("3", -4.6, 2.1, 120), bare("4", -4.6, -2.1, 120); self.on("a1", "four", d=-.35); self.show(a, t=.15); self.on("a1", "four", d=-.1); self.show(b, t=.15); self.on("a1", "sum", d=-.2); s = bare("7", 4.6, 0, 170); self.show(s, t=.25); self.on("a1", "looking", d=-.2); self.play(c.to("beam", 1), run_time=.8)
        self.until(T["b1"] - .35); m = Machines(l=1.); self.swap(m); self.on("b1", "river", d=-.2); self.play(m.to("lit", 6, rate_func=linear), run_time=self.left("b1", "machine", d=.3)); self.on("b1", "opened", d=-.2); self.play(m.to("x", 1), run_time=.7); self.on("b1", "todays", d=-.2); l = plate("today", -3.55, 0, 72); self.show(l, t=.2); self.on("b1", "next", d=-.5); r = plate("GPT-2", 3.55, 0, 72); self.play(m.to("r", 1), FadeIn(r), run_time=.5)
        self.until(END - 4.1); self.swap(); endcard(self, "How a Frontier Model Is Built Today", END); self.until(END)
