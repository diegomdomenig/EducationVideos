"""2.10, scene 5: two machines, one page. The counts are real, the words are blank."""
from kit import *

T = dict(a1=0.5, a2=10.5, b1=14.9, b2=20.1, c1=33.1, d1=37.5, d2=44.2)
END = 52.3
MUSIC = [(0, .4), (14, .5), (24, .8), (31, .95), (35, .4), (42, .6), (52, .4)]


class Race(Sc):
    sid, T = "s05", T
    def construct(self):
        c, k = ValueTracker(0.), ValueTracker(-1.)
        demo = {"L": 0., "R": 0.}; fd = ValueTracker(0.)
        def left(t):
            if fd.get_value() > 0: return dict(fill=fd.get_value(), read=0.)
            if demo["L"]: return dict(fill=230., head=((t * 1.6) % 1) * 1.15 * 231, trail=40., read=1., wash=.1)
            if k.get_value() >= 0: n = k.get_value(); return dict(fill=n, head=((t * 2.3) % 1) * 1.15 * (n + 1), trail=max(4., .25 * n), read=1., wash=.12 * (n < 999), sun=1. * (n < 999))
            n, p = rereads(c.get_value()); return dict(fill=n, head=max(p, 0), trail=4., read=1. if c.get_value() > 0 else 0.)
        L = Page(-3.95, .5, 5.3, 5.2, rule=left); R = Page(3.3, .5, 6.6, 5.2, margin=1.3, rule=lambda t: dict(fill=fd.get_value(), notes=0., sun=1.) if fd.get_value() > 0 else dict(fill=230., notes=230., sun=0.) if demo["R"] else dict(fill=c.get_value(), notes=c.get_value(), sun=1. * (c.get_value() < 999.5)))
        l1, l2 = label("reads it all again", -3.95, 3.35, 33, INK), label("keeps notes", 3.3, 3.35, 33, INK); tg = cite("real counts, blank words"); self.play(FadeIn(L), FadeIn(R), FadeIn(tg), run_time=.45)
        ha, hb = (Rectangle(width=w + .1, height=5.3, stroke_color=GOLD, stroke_width=5).move_to([x, .5, 0]) for x, w in ((-3.95, 5.3), (3.3, 6.6))); self.on("a1", "same", d=-.2); self.play(fd.animate.set_value(1000), run_time=self.left("a1", "fill", d=.3), rate_func=smooth); self.on("a1", "left", d=-.35); fd.set_value(0.); demo["L"] = 1.; self.play(FadeIn(l1), ShowPassingFlash(ha, time_width=.8), run_time=1.2); self.on("a1", "right", d=-.2); demo["R"] = 1.; self.play(FadeIn(l2), ShowPassingFlash(hb, time_width=.8), run_time=1.2)
        self.until(T["a2"] - .1); demo.update(L=0., R=0.)
        spent = lambda: c.get_value() if k.get_value() < 44 else k.get_value() * (k.get_value() + 1) / 2
        n1, n2 = counter(spent, -3.95, -2.8, 54, GOLD), counter(c.get_value, 3.3, -2.8, 54, GOLD); u1, u2 = label("climbs", -3.95, -3.3, 25, SOFT), label("climbs", 3.3, -3.3, 25, SOFT); self.on("a2", "climbs", d=-.3); self.play(*[FadeIn(q) for q in (n1, n2, u1, u2)], run_time=.4)
        cells = lambda x0, n, full, hot: VGroup(*[Square(.62, stroke_color="#4A5268", stroke_width=2, fill_color=(WHITE if i == hot else "#8A92AB") if i < full else PANEL, fill_opacity=1).move_to([x0 + .74 * (i - (n - 1) / 2), -.75, 0]) for i in range(n)])
        def big():
            n, p = rereads(c.get_value()); return VGroup(cells(-3.95, 6, max(n, int(np.ceil(p - 1e-6))), int(np.ceil(p - 1e-6)) - 1 if p > 1e-6 else -1), cells(2.65, 6, round(c.get_value()), -1)).set_z_index(6)
        bg = redraw(big); self.until(T["b1"] - .35); self.play(FadeIn(bg), run_time=.25); self.play(c.animate.set_value(6), run_time=self.left("b1", "one", d=.5), rate_func=linear); w1, w2 = label("3 words", -3.95, .1, 50, INK), label("6 words", 2.65, .1, 50, INK); self.on("b1", "six", 2, -.15); self.play(FadeIn(w2), run_time=.3); self.on("b1", "other", d=-.1); self.play(FadeIn(w1), run_time=.3); self.until(T["b2"] + .3); bg.clear_updaters(); self.play(FadeOut(w1), FadeOut(w2), FadeOut(bg), run_time=.3)
        # ---- the race
        self.on("b2", "far", d=0.); q = label("How far?", -3.95, -.2, 50, SOFT); self.play(FadeIn(q), run_time=.35); self.until(self.at("b2", "got") + .3); self.play(FadeOut(q), run_time=.25); self.play(c.animate(rate_func=lambda t: .06 * t + .94 * t ** 2.2).set_value(1000), run_time=T["c1"] - .55 - self.renderer.time)
        a, b = L.cell(0), L.cell(39); w1 = label("44 words", -3.95, -.35, 62, GOLD); w2 = label("1,000 words", 2.65, -.35, 56, INK); w2 = VGroup(RoundedRectangle(width=w2.width + .5, height=1.0, corner_radius=.12, stroke_width=0, fill_color="#0E1017", fill_opacity=.9).move_to(w2), w2); self.until(T["c1"] - .1); self.play(FadeIn(w1, scale=1.15), FadeIn(w2), run_time=.4); self.on("c1", "second", d=-.3); r = Rectangle(width=4 * (b[0] - a[0]) / 39 + .06, height=.24, stroke_color=GOLD, stroke_width=4).move_to((L.cell(40) + L.cell(43)) / 2); self.play(Create(r), run_time=.6)
        # ---- to the end
        self.until(T["d1"] - .1); self.play(*[FadeOut(q) for q in (w1, w2, r)], run_time=.3); k.set_value(44); self.play(k.animate(rate_func=lambda t: t ** 1.3).set_value(1000), run_time=self.left("d1", "dice", d=.4)); self.on("d1", "same", 2, -.45); [n.clear_updaters() for n in (n1, n2)]; self.play(*[FadeOut(q) for q in (l1, l2, n1, n2, u1, u2)], run_time=.25); self.play(L.animate.move_to([0, .3, 0]), R.animate.move_to([.65, .3, 0]), run_time=1.0, rate_func=smooth); same = label("the same, word for word", 0, 3.3, 38, GOLD); self.play(FadeIn(same), run_time=.3); self.remove(L)
        self.until(T["d2"] + .1); r = np.random.default_rng(3); D = [f"{z:+.2f}".replace("-", "−").replace("+", " ") for z in r.normal(size=7)]; col = lambda x, h: VGroup(label(h, x, 2.35, 27, SOFT), *[label(s, x, 1.55 - .62 * i, 36, INK) for i, s in enumerate(D)]); g1, g2 = col(-5.1, "worked out again"), col(5.55, "from the notes"); self.play(FadeOut(same), run_time=.2); self.on("d2", "same", d=-1.0); self.play(LaggedStart(*[FadeIn(q) for q in g2], lag_ratio=.12), run_time=1.0); self.on("d2", "machine", d=-.2); self.play(LaggedStart(*[FadeIn(q) for q in g1], lag_ratio=.12), run_time=1.1); self.on("d2", "nothing", d=-.3); self.play(LaggedStart(*[AnimationGroup(a.animate.set_color(GOLD), b.animate.set_color(GOLD)) for a, b in zip(g1[1:], g2[1:])], lag_ratio=.1), run_time=1.0); self.close(END)
