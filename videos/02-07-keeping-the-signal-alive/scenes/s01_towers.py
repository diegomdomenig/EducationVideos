"""2.7, scene 1: three untrained towers, one signal, and what arrives at the top."""
from kit import *

T = dict(a1=0.5, a2=3.9, a3=12.1, b1=21.1, b2=26.7, c1=35.1, c2=38.1, d1=45.4, d2=51.5, d3=59.5, e1=65.8, e2=70.9)
END = 76.2
MUSIC = [(0, .4), (22, .6), (30, .3), (44, .5), (58, .5)]


class ThreeTowers(TimedScene):
    def construct(self):
        w = cues("s01_towers", T); t = Towers(g0=1., g1=1., g2=1.); t.live = True; X = (-4.35, 0, 4.35); src = tag("random weights, nothing trained"); b0 = t.BASE
        first = VGroup(*[bell(x, -3.42, .36, .62, INK, 1.7, .25, 2.6) for x in X]); self.add(t, first, src)
        nm = VGroup(*[label(s, x, 3.36, 28, INK) for s, x in zip(("every weight × 0.9", "× 1", "every weight × 1.1"), X)])
        self.until(w("a1", "100")); hund = VGroup(*[label("100 layers", x, 3.36, 26, DIM) for x in X]); self.play(FadeIn(hund), run_time=.4)
        # one layer: a table of random weights
        self.until(w("a2", "random", d=-.2)); tables = np.random.default_rng(2).normal(size=(40, 10, 26)); lay = ValueTracker(1.)
        def paint(k):
            q = np.clip(np.abs(tables[k % 40]) * .5, .04, 1)[..., None]; c = rgb(PANEL) + (rgb(WARM) - rgb(PANEL)) * q; a = np.kron(np.dstack([c, np.ones(q.shape[:2])]), np.ones((24, 24, 1))); g = np.arange(a.shape[0]) % 24 < 2; h = np.arange(a.shape[1]) % 24 < 2; a[g] = 0; a[:, h] = 0; return (a * 255).astype(np.uint8)
        im = ImageMobject(paint(1)); im.stretch_to_fit_width(9.1).stretch_to_fit_height(3.5).shift(DOWN * .42); im.set_z_index(3); im.k = 1
        def turn(m):
            k = int(lay.get_value())
            if k != m.k: m.k = k; m.pixel_array = paint(k)
        im.add_updater(turn); back = RoundedRectangle(width=9.8, height=5.3, corner_radius=.18, stroke_color=SOFT, stroke_width=2.5, fill_color=BG, fill_opacity=1); cl = redraw(lambda: label(f"layer {int(lay.get_value())}: a table of random weights", 0, 1.78, 34, INK)); self.play(FadeIn(back), FadeIn(im), FadeIn(c0 := cl.copy().clear_updaters()), run_time=.4); self.remove(c0); self.add(cl); self.play(lay.animate.set_value(20.99), run_time=w("a3", "same", d=-.3) - self.renderer.time, rate_func=linear)
        self.until(w("a3", "same", d=-.2)); im.clear_updaters(); cl.clear_updaters(); self.play(FadeOut(back), FadeOut(im), FadeOut(cl), FadeOut(hund), run_time=.4); link = VGroup(*[DoubleArrow(A(a + 1.85, .3), A(a + 2.5, .3), buff=0, stroke_width=4, tip_length=.15, color=GOLD) for a in X[:2]]); self.play(FadeIn(link), FadeIn(nm[1]), run_time=.35)
        self.until(w("a3", "left", d=-.3)); self.play(FadeIn(nm[0], shift=UP * .1, run_time=.4), FadeOut(link, run_time=.4), t.v["g0"].animate(rate_func=there_and_back).set_value(3.), run_time=.9); self.until(w("a3", "right", d=-.3)); self.play(FadeIn(nm[2], shift=UP * .1, run_time=.4), t.v["g2"].animate(rate_func=there_and_back).set_value(3.), run_time=.9)
        # what a signal is
        self.until(T["b1"] - .25); cover = Rectangle(width=14.4, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=.90); z = np.random.default_rng(4).normal(size=600); z = np.sort(z[np.abs(z) < 2.55][:512]); q = np.round(z / .16).astype(int); dots = VMobject(stroke_width=0, fill_color=WARM, fill_opacity=.95)
        cols = {}
        for k in q: cols[k] = cols.get(k, 0) + 1
        groups = [VMobject(stroke_width=0, fill_color=WARM, fill_opacity=.95) for _ in cols]
        for c, (k, num) in zip(groups, sorted(cols.items())): [c.append_points(Circle(.042).shift([k * .34, -1.7 + j * .098, 0]).points) for j in range(num)]
        ax = VGroup(Line(A(-5.6, -1.82), A(5.6, -1.82), stroke_width=2.5, color=DIM), *[label(str(k).replace("-", "−"), k * 2.125, -2.25, 25, DIM) for k in (-2, -1, 0, 1, 2)]); big = polyline([(u * 2.125, -1.72 + 33.5 * .098 * np.exp(-u * u / 2)) for u in np.linspace(-2.6, 2.6, 90)], GOLD, 5); nn = label("512 numbers", 0, 2.55, 34, INK)
        self.play(FadeIn(cover), FadeIn(ax), run_time=.35); self.play(LaggedStart(*[FadeIn(c, shift=DOWN * .5) for c in groups], lag_ratio=.05), FadeIn(nn), run_time=1.7); self.until(w("b1", "curve", d=-.2)); self.play(Create(big), run_time=.9)
        self.until(T["b2"] - .1); self.play(*[FadeOut(m, target_position=A(0, -3.2), scale=.2) for m in (*groups, big)], FadeOut(cover), FadeOut(ax), FadeOut(nn), run_time=.55); same = VGroup(*[bell(x, -3.42, .36, .62, GOLD, 1.7, .3, 3.4) for x in X]); self.play(FadeIn(same), run_time=.4)
        qs = VGroup(*[label("?", x, 2.2, 54, GOLD) for x in X]); self.until(w("b2", "top", d=-.35)); self.play(FadeIn(qs, shift=UP * .15), run_time=.4)
        # the climb
        up = T["c1"] - 4.1; self.until(up); self.play(FadeOut(qs), FadeOut(same), t.to("g0", 0), t.to("g1", 0), t.to("g2", 0), run_time=.3); t.live = False; count = redraw(lambda: label(f"layer {min(100, int(round(t['lit'])))}", 2.17, -3.4, 24, DIM)); self.add(count); self.play(t.to("lit", 101), run_time=3.7, rate_func=lambda a: a ** 1.35)
        count.clear_updaters(); self.until(w("c1", "size", d=-.4)); pl = [pill(s, x, 3.42, 30, c) for s, x, c in (("1 / 38,000", X[0], INK), ("× 1", X[1], GOLD), ("× 14,000", X[2], INK))]; self.play(FadeOut(count), FadeOut(nm[1]), FadeIn(pl[1]), run_time=.35)
        self.until(w("c2", "part", d=-.5)); self.play(FadeOut(nm[0]), FadeIn(pl[0]), run_time=.35); self.until(w("c2", "right", d=-.1)); self.play(FadeOut(nm[2]), FadeIn(pl[2]), run_time=.35)
        # the blame
        self.until(w("d1", "suitcase", d=-.3)); low = [pill(s, x, -3.12, 28, c) for s, x, c in (("× 0.9 per layer", X[0], GOLD), ("× 1 per layer", X[1], INK), ("× 1.1 per layer", X[2], INK))]; self.play(FadeOut(first), FadeOut(src), FadeIn(low[0]), run_time=.4); self.until(w("d2", "layers", d=-.6)); self.play(FadeIn(low[1]), FadeIn(low[2]), run_time=.4)
        self.until(w("d2", "blame", d=-.2)); bl = label("blame, on its way down", 0, 3.33, 26, INK); self.play(t.to("light", .16), *[FadeOut(p) for p in pl], FadeIn(bl), run_time=.4); t.live = True; self.play(t.to("down", 101), run_time=3.6, rate_func=linear)
        cr = [pen([(x + .55 * a, .25 + .55 * b) for a, b in ((-1, 1), (-.3, .28), (.35, -.38), (1, -1))], 9) for x in (X[0], X[2])]; c2 = [pen([(x + .55 * a, .25 + .55 * b) for a, b in ((1, 1), (.3, .28), (-.35, -.38), (-1, -1))], 9) for x in (X[0], X[2])]; self.until(w("d3", "impossible", d=-.3)); self.play(*[Create(c) for c in cr], run_time=.3); self.play(*[Create(c) for c in c2], run_time=.3)
        # title, then the one number
        self.until(T["e1"] - 1.85); everything_out(self, t=.35); ti = label("Keeping the Signal Alive", 0, .15, 62, INK); su = label("Initialisation and Normalisation", 0, -.65, 30, DIM); self.play(FadeIn(ti, shift=UP * .1), FadeIn(su), run_time=.45); self.until(w("e1", "number", d=-.4)); self.play(ti.animate.scale(.45).move_to([0, 3.25, 0]), FadeOut(su), run_time=.6)
        s = ValueTracker(1.); L = redraw(lambda: bell(-3.6, -1.5, .5, 2.0, INK, 2.2, .22, 4)); R = redraw(lambda: bell(3.6, -1.5, .5 * s.get_value(), 2.0, GOLD, 2.7, .22, 4)); ar = Arrow(A(-1.35, -.4), A(1.35, -.4), buff=0, stroke_width=5, tip_length=.24, color=SOFT); p = redraw(lambda: pill(f"× {s.get_value():.1f}", 0, .55, 50, GOLD)); la = VGroup(label("into a layer", -3.6, -2.15, 26, DIM), label("out of it", 3.6, -2.15, 26, DIM))
        self.play(FadeIn(L), FadeIn(ar), FadeIn(p), FadeIn(R), FadeIn(la), run_time=.4); self.play(s.animate.set_value(1.6), run_time=.6); self.play(s.animate.set_value(.5), run_time=.9); self.until(w("e2", "close", d=-.2)); self.play(s.animate.set_value(1.), run_time=.8); self.until(END - .45); everything_out(self, t=.35); self.until(END - .05); print("animations:", self.renderer.num_plays)
