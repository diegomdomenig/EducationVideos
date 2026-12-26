"""1.5, scene 2: pretraining builds the first ring, and a base model continues pages."""
from kit import *

T = dict(a1=0.5, a2=2.3, a3=11.0, b1=15.2, b2=18.8, c1=27.0, c2=32.6, c3=35.6, c4=40.6)
END = 44.6
MUSIC = [(0, .5), (10, .6), (15, .6), (24, .5), (30, .4), (42, .3), (48, .4)]


class Seeds(ImageMobject):
    """One gold speck for every GPT-2 that fits into the big model by weight: 12,903 of them. n: how many are lit."""
    def __init__(self, r=3.3, n=12903):
        s = config.pixel_height / 1080; self.N = n; k = np.arange(n); px = config.pixel_height / 8; m = int(2 * r * px) + 8; a, d = k * np.pi * (3 - 5 ** .5), (r - .03) * ((k + .5) / n) ** .5; x, y = m / 2 + d * np.cos(a) * px, m / 2 - d * np.sin(a) * px
        yy, xx = np.mgrid[-4:5, -4:5]; buf = np.zeros((m, m), np.float32); when = np.full((m, m), 2., np.float32); q = np.random.default_rng(2).uniform(.55, 1, n)
        for i in range(n):
            X, Y = int(x[i]), int(y[i]); w = np.clip(2.5 * s + .5 - np.hypot(xx + X + .5 - x[i], yy + Y + .5 - y[i]), 0, 1) * q[i]
            if 4 <= X < m - 5 and 4 <= Y < m - 5: buf[Y - 4:Y + 5, X - 4:X + 5] = np.maximum(buf[Y - 4:Y + 5, X - 4:X + 5], w); when[Y - 4:Y + 5, X - 4:X + 5] = np.minimum(when[Y - 4:Y + 5, X - 4:X + 5], np.where(w > 0, i / n, 2))
        self.buf, self.when, self.t, self.level = buf, when, ValueTracker(0), ValueTracker(1); super().__init__(np.zeros((m, m, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(m / px).stretch_to_fit_width(m / px); self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); self.paint(); self.add_updater(lambda q, dt: q.paint())

    def paint(self):
        o = np.empty((*self.buf.shape, 4), np.uint8); o[..., :3] = (np.array(ManimColor(GOLD).to_rgb()) * 255).astype(np.uint8); o[..., 3] = 255 * self.buf * np.clip((self.t.get_value() * 1.02 - self.when) / .02, 0, 1) * self.level.get_value(); self.pixel_array = o; return self


class Reading(TimedScene):
    def construct(self):
        u = 1.25; W = Wheel(self, 0, 0, .36 * u, True); self.add(W); self.play(FadeIn(W), run_time=.3); rng = np.random.default_rng(5)
        # ---- pages stream in
        pages = VGroup()
        for k in range(46):
            a = k * 2.399; late = 1.0 + k * .235 > 8.3; far = A(8.6 * np.sign(np.cos(a)), 1.7 * np.sin(a)) if late else A(8.6 * np.cos(a), 5.4 * np.sin(a)); s = sheet(.62, .8); g = VGroup(s, ink_lines(.44, 5, .115).move_to(s[1])).set_z_index(1); g.far, g.t0 = far, 1.0 + k * .235; g.move_to(far); pages.add(g)
        W.set_z_index(5); size = {id(g): 1. for g in pages}
        def fly(m, dt):
            for g in m:
                a = np.clip((self.renderer.time - g.t0) / 2.3, 0, 1); s = max(.02, 1 - .85 * a ** 2.2) if a < 1 else .001; g.scale(s / size[id(g)]); size[id(g)] = s; g.move_to(g.far * (1 - a ** 1.5) if a < 1 else A(30, 30))
        pages.add_updater(fly); self.add(pages); self.until(T["a2"] + 3.2); g1 = ring(0, 0, 0, u, lit=True).set_z_index(3); self.play(FadeIn(g1[0], scale=.3), run_time=3.0); self.play(Create(g1[1]), run_time=1.4)
        nm, ex = label("base model", 0, -2.75, 44, GOLD), label("pretraining", 0, 2.55, 34).set_z_index(6); self.until(T["a3"] + .7); self.play(FadeIn(ex), run_time=.4); self.until(T["a3"] + 2.3); self.play(FadeIn(nm), run_time=.4)
        self.until(T["b1"] - .35); pages.clear_updaters(); out(self, t=.35)
        # ---- one speck against 12,903
        x0 = -4.6; sp = Dot(A(x0, .3), .0290, color=GOLD); halo = Circle(.3, stroke_color=INK, stroke_width=2).move_to(sp); s1 = VGroup(label("GPT-2 small", x0, -.55, 30), label("124 million weights", x0, -1.0, 24, DIM)); self.play(FadeIn(sp), Create(halo), FadeIn(s1), run_time=.6)
        S = Seeds(3.3).move_to([1.0, 0, 0]); rim = Circle(3.36, stroke_color=INK, stroke_width=2.5).move_to(S); self.add(S); s2 = VGroup(label("DeepSeek", 5.75, .55, 28), label("V4 Pro", 5.75, .15, 28), label("1.6 trillion", 5.75, -.35, 23, DIM), label("weights", 5.75, -.70, 23, DIM)); self.until(T["b1"] + .9); self.play(S.t.animate(rate_func=lambda t: t ** 2.4).set_value(1), run_time=T["b2"] + 4.3 - T["b1"] - .9); self.play(FadeIn(rim), FadeIn(s2), run_time=.5); note = words("areas to scale: 12,900 GPT-2s", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT); self.play(FadeIn(note), run_time=.3)
        self.until(T["c1"] - .3); self.play(S.level.animate.set_value(0), *[FadeOut(o) for o in (sp, halo, s1, rim, s2, note)], run_time=.35); self.remove(S)
        # ---- pages where the question might appear
        q = strip(QUESTION.split(), 0, 3.2, 22, .09, .52, center=True); u = .62; R, W = rings(self, 1, 0, .6, 1.0, 0); self.add(R, W); self.play(FadeIn(R), FadeIn(W), FadeIn(q), run_time=.5); cont = label("continues pages", 0, -2.0, 38); self.until(T["c1"] + 3.4); self.play(FadeIn(cont), run_time=.4)
        self.until(T["c2"] - .1); self.play(FadeOut(R), FadeOut(W), FadeOut(cont), run_time=.35)
        def page(x, title, lines): s = sheet(5.6, 4.9).move_to([x, -.35, 0]); return VGroup(s, typed([title], x - 2.4, 1.35, 30, 0, PENCIL, "BOLD"), Line([x - 2.4, 1.15, 0], [x + 2.4, 1.15, 0], stroke_width=2, color="#9A9484"), typed(lines, x - 2.4, .5, 25, .48, PENCIL))
        p1, p2 = page(-3.2, "Quick quiz", ["1.  How many days ago did", "     people first land on the", "     Moon?"]), page(3.2, "Worksheet", ["How many days ago did", "people first land on the", "Moon?"]); il = tag("illustration: kinds of page, not a model's output"); self.play(FadeIn(p1, shift=UP * .2), FadeIn(p2, shift=UP * .2), FadeIn(il), run_time=.7)
        n1 = typed(["2.  Who was the second", "     person to walk on it?"], -5.6, -1.35, 25, .48, "#9A6A00", "BOLD"); n2 = VGroup(typed(["Answer:"], .8, -1.35, 25, .48, "#9A6A00", "BOLD"), *[Dot([2.3 + .15 * k, -1.33, 0], .025, color="#9A6A00") for k in range(22)], *[Dot([.85 + .15 * k, -1.85, 0], .025, color="#9A6A00") for k in range(32)])
        self.until(T["c3"] + .8); self.play(LaggedStart(*[FadeIn(c) for l in n1 for c in l], lag_ratio=.2), run_time=1.4); self.until(T["c3"] + 3.1); self.play(LaggedStart(*[FadeIn(c) for c in n2], lag_ratio=.2), run_time=1.3)
        self.until(T["c4"] + .3); a = VGroup(*[label("good prediction,", x - 1.35, -3.22, 27) for x in (-3.2, 3.2)]); b = VGroup(*[label("no use to you", x + 1.55, -3.22, 27, WRONG) for x in (-3.2, 3.2)]); self.play(FadeIn(a), run_time=.4); self.until(T["c4"] + 1.8); self.play(FadeIn(b), run_time=.4)
        self.until(END - .45); out(self, t=.45); print("animations:", self.renderer.num_plays)
