"""1.3, scene 2: to a counter every word is a label, and all labels are equally far apart."""
from kit import *

T = dict(a1=0.5, a2=2.6, a4=8.3, a5=9.8, b1=13.0, b2=14.9, c1=17.8, c2=21.5, c3=23.4, c4=24.9, d1=26.8, d2=31.2, d3=33.2, d4=36.9, e1=40.0)
END = 45.3
MUSIC = [(0, .4), (10, .3), (14, .15), (19, .3), (28, .8), (38, .6), (43, .3), (47, .3)]
LIST = "bread car cat cheese day ferret fox green happy house mouse of parliament ran Tuesday van".split()


class Strangers(TimedScene):
    def construct(self):
        # ---- the patch: a shorter card
        S = strip(["the", "ferret", "chased", "the", ""], 0, 2.6, 34, empty=1.8); S.move_to([0, 2.6, 0]); ill = tag("illustration: invented counts")
        self.play(FadeIn(S, shift=UP * .15), FadeIn(ill), run_time=.45)
        r = RoundedRectangle(width=5.6, height=3.1, corner_radius=.12, stroke_width=0, fill_color=PAPER, fill_opacity=1); C = VGroup(r, label("chased the", 0, 1.05, 27, PENCIL), Line([-2.5, .84, 0], [2.5, .84, 0], stroke_width=1.5, color="#9A9484"))
        for k, (s, p) in enumerate((("ball", 21), ("car", 14), ("cat", 12), ("mouse", 9))):
            y = .40 - k * .52; C.add(typed([s], -2.4, y - .09, 25, 0, PENCIL)[0], VGroup(*[Line([-1.1 + j * .12 + .12 * (j // 5), y - .15, 0], [-1.1 + j * .12 + .12 * (j // 5), y + .15, 0], stroke_width=3.6, color=PENCIL) for j in range(p)]))
        C.move_to([1.0, -.75, 0]); self.until(T["a2"] + 1.4); link = VGroup(*[polyline([S[k].get_bottom(), [S[k].get_x(), 1.75, 0], [1.0, 1.55, 0], [1.0, .85, 0]], DIM, 2) for k in (2, 3)])
        self.play(*[S[k].animate.shift(LEFT * .55 + DOWN * .1).rotate((.05, -.04)[k]).set_opacity(.45) for k in (0, 1)], run_time=.7)
        self.play(FadeIn(C, shift=UP * .7), Create(link), run_time=.8)
        self.until(T["a5"] + .15); lost = S[1]; self.play(lost.animate.set_opacity(1).scale(1.1), run_time=.4)
        self.until(T["a5"] + 1.15); self.play(lost.animate.shift(DOWN * 4.9 + LEFT * .7).rotate(-.7).set_opacity(0), S[0].animate.set_opacity(0), run_time=1.3, rate_func=rate_functions.ease_in_quad)

        # ---- one lamp per word
        self.until(T["b1"]); self.play(*[FadeOut(o) for o in (S[2], S[3], S[4], C, link, ill)], run_time=.5); self.remove(S)
        ys = [3.05 - .405 * k for k in range(16)]; fade = lambda k: min(1, .25 + .3 * min(k, 15 - k)); xs = (-1.2, 1.7, 4.6)
        names = VGroup(*[typed([w], -5.6, ys[k] - .08, 21, 0, INK)[0].set_opacity(.75 * fade(k)) for k, w in enumerate(LIST)])
        lamp = lambda x, k: Circle(.115, stroke_color="#9AA3B8", stroke_width=1.8, stroke_opacity=fade(k), fill_color="#1B1F2B", fill_opacity=1).move_to([x, ys[k], 0])
        cols = VGroup(*[VGroup(*[lamp(x, k) for k in range(16)]) for x in xs])
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * .2) for n in names], lag_ratio=.05), run_time=1.4)
        nums = VGroup(*[words(str(k + 1), 17, DIM).move_to([-6.0, ys[k], 0], aligned_edge=RIGHT).set_opacity(fade(k)) for k in range(16)]); self.play(FadeIn(nums), run_time=.4)
        idx = VGroup()
        for j, w in enumerate(("cat", "ferret", "Tuesday")):
            c = GOLD if w == "ferret" else INK; t = tile(w, .9, 1.7 - 1.6 * j, c, 36, .86); e = label("=", 2.55, 1.58 - 1.6 * j, 36, DIM); q = label(f"no. {LIST.index(w) + 1}", 3.8, 1.58 - 1.6 * j, 36, c); idx.add(VGroup(t, e, q))
        self.until(T["b2"] + .5); self.play(LaggedStart(*[FadeIn(i, shift=LEFT * .2) for i in idx], lag_ratio=.4), run_time=1.6)
        self.until(T["c1"]); self.play(FadeOut(idx), LaggedStart(*[FadeIn(l, scale=.4) for l in cols[0]], lag_ratio=.05), run_time=1.2)
        lit, beams = VGroup(), VGroup()
        for j, (w, t) in enumerate((("cat", "c2"), ("ferret", "c3"), ("Tuesday", "c4"))):
            k = LIST.index(w); c = GOLD if w == "ferret" else INK; self.until(T[t] - .1)
            g = glow_dot([xs[j], ys[k], 0], .12, c); h = label(w, xs[j], -3.62, 27, c); b = Line([names[k].get_right()[0] + .15, ys[k], 0], [xs[j] - .2, ys[k], 0], stroke_width=1.6, color=c, stroke_opacity=.5)
            if j: self.add(cols[j].set_opacity(0)); self.play(*[FadeIn(lamp(xs[j], q)) for q in range(16)], run_time=.3)
            self.play(FadeIn(g, scale=.3), Create(b), FadeIn(h), names[k].animate.set_color(c).set_opacity(1), run_time=.35); lit.add(g); beams.add(b, h)

        # ---- three directions, one triangle
        az, el = ValueTracker(14 * DEGREES), ValueTracker(13 * DEGREES); R, C0 = 3.5, np.array([0, -.30, 0]); E = np.eye(3) * R; mid = E.mean(0)
        def P(v):
            a, e = az.get_value(), el.get_value(); v = np.asarray(v, float) - mid
            return C0 + np.array([v @ [-np.sin(a), np.cos(a), 0], v @ [-np.sin(e) * np.cos(a), -np.sin(e) * np.sin(a), np.cos(e)], 0])
        self.until(T["d1"] - .2); keep = set(lit); self.play(*[FadeOut(o) for o in self.mobjects if o is not lit and o not in keep], run_time=.5); self.add(lit)
        col = [INK, GOLD, INK]; axes = always_redraw(lambda: VGroup(*[Line(P([0, 0, 0]), P(E[k]), stroke_width=2.5, color=DIM) for k in range(3)]))
        self.play(*[lit[k].animate.move_to(P(E[k])) for k in range(3)], run_time=1.1); self.bring_to_back(axes); self.play(FadeIn(axes), run_time=.3)
        dots = [glow_dot(P(E[k]), .12, col[k]) for k in range(3)]
        for k, d in enumerate(dots): d.add_updater(lambda m, k=k: m.move_to(P(E[k])))
        show = [["cat", "ferret", "Tuesday"], ["bread", "van", "happy"], ["of", "fox", "green"], ["cat", "ferret", "Tuesday"]]; which = ValueTracker(0)
        off = lambda k: (lambda q: q / np.linalg.norm(q) * (.62 if k == 2 else .78))((P(E[k]) - C0) + 1e-6)
        texts = [[label(s, 0, 0, 30, GOLD if s == "ferret" else INK) for s in row] for row in show]
        lab = VGroup(*[always_redraw(lambda k=k: texts[int(which.get_value() + .5)][k].copy().move_to(P(E[k]) + off(k))) for k in range(3)])
        self.remove(lit, *lit); self.add(*dots); self.play(FadeIn(lab), run_time=.3)
        tri = always_redraw(lambda: Polygon(*[P(E[k]) for k in range(3)], stroke_color=INK, stroke_width=4, fill_color=INK, fill_opacity=.06)); self.play(FadeIn(tri), run_time=.5)
        self.until(T["d2"] - 1.3); self.play(az.animate.set_value(45 * DEGREES), el.animate.set_value(35.264 * DEGREES), run_time=1.9)
        pairs = [(0, 1), (0, 2), (1, 2)]
        def ticks(i, j):
            a, b = P(E[i]), P(E[j]); m = (a + b) / 2; u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0], 0]); return VGroup(*[Line(m + u * s - n * .16, m + u * s + n * .16, stroke_width=4, color=INK) for s in (-.05, .05)])
        self.play(LaggedStart(*[Create(ticks(*p)) for p in pairs], lag_ratio=.3), run_time=.7)
        self.until(T["d3"] + .5)
        for p, t in ((pairs[0], .5), (pairs[1], 1.9)):
            self.until(T["d3"] + t); f = Line(P(E[p[0]]), P(E[p[1]]), stroke_width=11, color=INK); self.play(ShowPassingFlash(f, time_width=.6), run_time=1.0)
        self.until(T["d4"]); note = words("the same for every pair of words", 25, DIM).move_to([0, -3.45, 0]); self.add(which)
        self.play(FadeIn(note), run_time=.3)
        for q in (1, 2, 3): which.set_value(q); self.wait(.62)

        # ---- what the counter learns stays where it is
        self.until(T["e1"]); self.play(FadeOut(note), run_time=.3)
        for _ in range(2):
            rs = [Circle(.14, color=INK, stroke_width=4).move_to(P(E[0])) for _ in range(3)]
            self.play(LaggedStart(*[r.animate(rate_func=rate_functions.ease_out_quad).scale(7).set_stroke(opacity=0) for r in rs], lag_ratio=.25), dots[1].animate.set_color("#5F573A") if _ == 0 else Wait(.1), dots[2].animate.set_color("#4A5060") if _ == 0 else Wait(.1), run_time=1.5); self.remove(*rs)
        self.until(END - .6); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.6); print("animations:", self.renderer.num_plays)
