from kit import *
T = dict(a1=0.5, b1=13.8, c1=19.4, d1=45.7)
END = 51.6
MUSIC = [(0, .3), (39.6, .45), (40.8, .95), (45.2, .8), (51.6, .4)]
TA, TB = 40., 66.; OLD, NEW = 1, 10


class Swap(Canvas):
    """One answer, and the model behind it is changed while it's being written."""
    base = dict(fill=.03, gone=0., new=0.)
    def draw(self, g, v, t):
        f = v["fill"]; page(g, -2.15, -.1, 9.0, 6.5, 11, 1., tint(OLD), 0, f, None, tint(NEW), 5, .5); z = v["gone"]; tower(g, (2.75, -3.35, 6.6, 2.85), t, (t * 1.1) % 1 if z < .5 else -1, 6, hot=.12 + .4 * v["new"])
        if 0 < z < 1: x = 7.4 - 11.5 * z; g.rect(x, -3.4, x + .12, 3.1, C["gold"], np.sin(np.pi * z), 1., .05)


class Near(Wall):
    """The last wall from close up: models 5 to 8."""
    close = 4


class Same(Canvas):
    """Two towers, one small step apart, reading the same text. notes: the old model's notes on it; new: the second half in the new shade."""
    base = dict(notes=0., new=0., fill=.5, read=0.)
    def draw(self, g, v, t):
        for s in (-1, 1): x = s * 5.2; tower(g, (x - 1.4, -3.3, x + 1.4, 2.8), t, (t * .7 + .2 * s) % 1.25, 6)
        page(g, 0, .55, 6.5, 4.5, 11, 1., tint(OLD), 0, v["fill"], None, tint(NEW), 4, .5); r = v["read"]
        for s in (-1, 1):
            for k in range(4): p = (t * .6 + k / 4) % 1; g.dots([s * (3.28 + .5 * p)], [1.6 - .6 * k], C["ember"], r, 7, .8)
        for k in range(9):
            q = float(np.clip(v["notes"] * 2 - k / 9, 0, 1)); notes(g, -2.8 + .7 * k, -2.32, .5, .95 * q, q, t, k)


class Close(Canvas):
    """The chances for the next word, from answers with several authors and from the newest model alone. Heights are invented."""
    base = dict(up=0.); P = [.46, .24, .14, .10, .06]; Q = [.44, .25, .145, .10, .065]
    def draw(self, g, v, t):
        g.line([(-6.2, -2.6), (6.2, -2.6)], C["edge"], .03)
        for k, (p, q) in enumerate(zip(self.P, self.Q)):
            x = -5.0 + 2.5 * k; u = v["up"]; g.rect(x - .85, -2.6, x + .85, -2.6 + 10.5 * p * u + .02, C["ink"], .92, .15, .05); g.line([(x - 1.0, -2.6), (x - 1.0, -2.6 + 10.5 * q * u), (x + 1.0, -2.6 + 10.5 * q * u), (x + 1.0, -2.6)], C["gold"], .06, u, .2, dash=[.16, .13])


class S04Swap(Sc):
    T, sid = T, "s04_swap"
    def construct(self):
        c = Swap(); m1 = label("model 5", 4.67, 3.2, 50); self.play(c.come(.3), FadeIn(m1), run_time=.35); so = src("Piché et al. 2025, PipelineRL"); tg = tag(); self.play(c.to("fill", .28, rate_func=linear), FadeIn(so), FadeIn(tg), run_time=self.left("a1", "which")); self.play(c.to("fill", .5, rate_func=linear), run_time=self.left("a1", "stops", 0, .2))
        self.on("a1", "new"); self.play(c.to("gone", 1, rate_func=linear), c.to("new", 1), FadeOut(m1, run_time=.3), run_time=.9); m2 = label("model 6", 4.67, 3.2, 50, GOLD); self.play(FadeIn(m2), c.to("fill", .58, rate_func=linear), run_time=.4); self.play(c.to("fill", 1, rate_func=linear), run_time=self.left("b1", None, 0, -.3))
        w = Near(m=3., ta=TA, tb=TB, band=0., y0=-3.1); ld = [TA, *[s for s in LOADS[3] if TA < s < TB], TB]; X = lambda s: -6.45 + (s - TA) / (TB - TA) * 12.9; first = sum(s < TA for s in LOADS[3]) + 1
        nm = VGroup(*[label(f"model {first + k}", (X(a) + X(b)) / 2, 3.25, 40, INK) for k, (a, b) in enumerate(zip(ld, ld[1:])) if b - a > 3.2]); self.swap(w, nm, keep=(tg,), t=.5); self.play(w.to("ta", TA + 1.), w.to("tb", TB + 1.), nm.animate.shift(LEFT * .48), rate_func=linear, run_time=self.left("c1", None, 0, -.35))
        s = Same(); a, b = says("before the step", -6.6, 3.2, 44), says("after the step", 6.6, 3.2, 44, right=True); self.swap(s, a, b, keep=(tg,), t=.5); self.on("c1", "words"); self.play(s.to("read", 1), run_time=.6); self.on("c1", "keeps"); n = label("the old model's notes", 0, -3.42, 46, "#C9CEDA"); self.play(s.to("notes", 1), FadeIn(n), run_time=1.2)
        self.on("c1", "rest"); self.play(s.to("fill", 1, rate_func=linear), run_time=self.left("c1", "one", 1, .2)); self.on("c1", "and", 2, -.2)
        d = Close(); so = src("Piché et al. 2025, Figure 7: the finding"); self.swap(d, so, keep=(tg,), t=.45); k = VGroup(says("answers with several authors", -3.5, 2.7, 46), says("the newest model, writing alone", -3.5, 1.85, 46, GOLD)); self.play(d.to("up", 1), FadeIn(k[0]), run_time=1.0); self.on("c1", "newest"); self.play(FadeIn(k[1]), run_time=.4)
        self.until(self.t("c1", "alone", 0, .5)); z = Wall(m=2.); ct = counter(z); self.swap(z, ct, keep=(tg,), t=.45); self.play(z.to("m", 3, rate_func=lambda x: x), run_time=self.left("d1", None, 0, -.6)); self.on("d1", "14"); b6 = label("the same two hours, the same answers", 0, -3.45, 38, INK); self.play(FadeIn(b6), run_time=.4); self.close(END)
