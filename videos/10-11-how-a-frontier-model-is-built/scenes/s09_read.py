"""10.11, scene 9: the viewer reads a changed line alone. Kimi K3.1 Pro, November 2026: 69 KDA + 24 Gated DSA; DSA Index Top-K 2048."""
from kit import *

T = dict(a1=2.6, b1=7.4, c1=25.6)
END = 33.6
MUSIC = [(0, .8), (3, .5), (20.5, .15), (25, .6), (31, .8)]
NEW = [*ROWS[:3], ("Attention-layer composition", "69 KDA + 24 Gated DSA"), *ROWS[4:], ("DSA Index Top-K", "2048")]


class Scout(Canvas):
    """Notes as wide as the frame. run: how far the scout has got; lit: the picked ones; beams: the heads read them."""
    base = dict(run=0., beams=0.); N, M = 13, 40
    def setup(self): self.pick = np.random.default_rng(12).random((self.N, self.M)) < .085
    def draw(self, g, v, t):
        n, m = self.N, self.M; i, j = np.mgrid[0:n, 0:2 * m]; z = rnd(5, n * 2 * m).reshape(n, 2 * m); col = np.where((j % 2 == 0)[..., None], C["teal"], C["violet"]) * (.62 + .3 * z + .06 * np.sin(t * 1.6 + z * 20))[..., None]; u = (j / (2 * m) + i) / n; seen = np.clip((v["run"] * 1.02 - u) * 60, 0, 1); p = np.repeat(self.pick, 2, 1); front = np.exp(-((v["run"] * 1.02 - u) / .018) ** 2) * (0 < v["run"] < 1); dim = 1 - .74 * seen * ~p; col = col * dim[..., None] * (1 + .5 * (seen * p))[..., None]; col = col + (C["hot"] - col) * np.clip(front, 0, 1)[..., None]; b = (-7.0, -2.75, 7.0, 3.9); g.tiles(col, b, .20, 1, .06); g.lampgrid(front + .6 * seen * p, b, C["warm"], .5)
        a = v["beams"]
        if a > .01:
            for k, (y, x) in enumerate(np.argwhere(self.pick)):
                X, Y = -7 + 14 * (x + .5) / m, 3.9 - 6.65 * (y + .5) / n; f = clip(a * 3 - 2 * rnd(8, 99)[k % 99]); f > 0 and (g.line([(0, -3.6), (X * f, mix(-3.6, Y, f))], C["orange"], .035, .5 + .3 * np.sin(t * 4 + k), .5), g.rect(X - .19, Y - .27, X + .19, Y + .27, C["orange"], 0, 0, .06, C["orange"], .05, f))
            g.disc(0, -3.6, .35, C["orange"], min(1, a * 4), 1.)


class Card(Canvas):
    """One line of the sheet as large as the frame. m0: a light behind its last word; two: two lines, lit by m1 and m2."""
    base = dict(m0=0., m1=0., m2=0., two=0.)
    def draw(self, g, v, t):
        g.rect(-6.8, -3.5, 6.8, 3.78, C["paper"], 1, .12, .05); p = .8 + .2 * np.sin(t * 3); two = v["two"]
        if two > .5:
            g.line([(-6.5, .14), (6.5, .14)], C["pencil"], .02, .4)
            for k, (y0, y1) in (("m1", (.34, 3.55)), ("m2", (-3.27, -.06))): g.rect(-6.6, y0, 6.6, y1, C["gold"], .62 * v[k] * p, .2 * v[k], .08)
        else: g.line([(-6.4, 2.05), (6.4, 2.05)], C["pencil"], .02, .4); g.rect(2.85, -2.8, 6.6, -.5, C["gold"], .75 * v["m0"] * p, .25 * v["m0"], .1)


class Read(S):
    sid, T = "s09", T
    def construct(self):
        s = Sheet(rows=7.); tx = printed(); so = src("Kimi K3, July 2026"); self.play(s.come(.3), FadeIn(tx), FadeIn(so), run_time=.35)
        for k in range(7): s.set(sweep=float(k)); self.play(s.to(f"q{k}", 1), run_time=.42)
        s.set(sweep=-1.)
        # ---- the successor
        self.on("b1", "successor", d=-.4); s2 = Sheet(rows=7., **{f"q{k}": 1. for k in range(7)}); t2 = printed(); so2 = src("Kimi K3.1 Pro, November 2026, from the model's page"); self.swap(s2, t2, so2, t=.45); self.on("b1", "many", d=-.2); s2.set(sweep=2.); self.on("b1", "experts", d=-.2); s2.set(sweep=4.)
        # ---- the line that changes, as large as the frame
        self.on("b1", "but", d=-.55); s2.set(sweep=3.); self.play(t2[3].animate.scale(1.06), run_time=.2); d = Card(); hd = label("Attention-layer composition", 0, 2.55, 58, PENCIL); l1 = says("69 KDA", -6.4, .3, 118, PENCIL); l2 = says("+ 24 Gated", -6.4, -2.15, 118, PENCIL); m = label("MLA", 4.75, -2.15, 118, PENCIL).set_z_index(5); self.swap(d, hd, l1, l2, m, t=.45); self.on("b1", "24", d=-.2); self.play(d.to("m0", 1), run_time=.3); self.on("b1", "dsa", d=-.35); n = label("DSA", 4.75, -2.15, 118, "#9A5A00").set_z_index(5); g = n.copy(); n.stretch(.02, 1); self.play(m.animate.stretch(.02, 1), run_time=.18); self.remove(m); self.play(Transform(n, g), run_time=.22)
        # ---- the new line
        self.on("b1", "theres", d=-.25); s3 = Sheet(rows=8., scroll=.6, **{f"q{k}": 1. for k in range(7)}); t3 = printed(NEW).shift(UP * .6); [t3[k].set_opacity(0) for k in (0, 7)]; self.swap(s3, t3, t=.4); [t3[k].set_opacity(0) for k in (0, 7)]; self.play(s3.to("scroll", 1.05), t3.animate.shift(UP * .45), run_time=.35); s3.set(mark=7.); self.play(t3[7].animate.set_opacity(1), run_time=.35)
        # ---- both changes, and time to think
        self.on("b1", "2048", d=-.5); e = Card(two=1.); u = [label("Attention: 24 Gated", -3.15, 1.4, 52, PENCIL), label("MLA → DSA", 4.0, 1.4, 58, "#9A5A00"), label("DSA Index Top-K", -3.15, -2.05, 60, PENCIL), label("2048", 4.0, -2.05, 110, "#9A5A00")]; self.swap(e, *u, t=.4); self.play(e.to("m2", 1), run_time=.3); self.on("b1", "what", d=0)
        for k in range(4): a, b_ = (("m2", "m1"), ("m1", "m2"))[k % 2]; self.play(e.to(a, .15), e.to(b_, 1), run_time=.45); self.until(T["b1"] + 12.9 + 1.25 * (k + 1))
        # ---- the scout
        self.until(T["c1"] - .3); c = Scout(); self.swap(c, t=.4); self.on("c1", "runs", d=-.3); self.play(c.to("run", 1, rate_func=linear), run_time=self.left("c1", "heads", d=-.1)); self.on("c1", "heads", d=0); self.play(c.to("beams", 1, rate_func=linear), run_time=1.1); k = plate("only the best 2,048", 0, .55, 66, GOLD); self.on("c1", "best", d=-.1); self.show(k); self.close(END, .35)
