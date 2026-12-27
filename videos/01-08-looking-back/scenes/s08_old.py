"""1.8, scene 8: older weighted averages, and what looking back costs. The points are invented (experiments/toy.py)."""
from kit import *

T = dict(a1=0.6, a2=5.5, a3=9.8, a4=21.0, b1=26.8, c1=37.5, c2=44.2)
END = 47.8
MUSIC = [(0, .3), (10, .6), (30, .4), (40, .6), (53, .3)]
K = json.loads((DATA / "toy.json").read_text())["kernel"]; X, Y = lambda v: -5.6 + 1.6 * v, lambda v: -2.55 + 1.45 * v
XS, YS, CV = np.array(K["x"], float), np.array(K["y"]), np.array(K["curve"])


class Old(VoiceScene):
    T, sid = T, "s08_old"

    def construct(self):
        # ---- 1964
        yx = lambda v: -5.3 + (v - 1964) * .2; tl = Line(A(-6.4, 0), A(6.4, 0), stroke_width=3, color=WIRE); mark = lambda v, up, c=INK: VGroup(glow_dot(A(yx(v), 0), .13, c), label(str(v), yx(v), .5 if up else -.85, 48, c)); m17, m13, m64 = mark(2017, 1), mark(2013, 0, GOLD), mark(1964, 1, GOLD); self.play(FadeIn(tl, label("attention", 0, 2.1, 64)), run_time=.4); self.on("a1", "2017", d=-.5); self.play(FadeIn(m17), run_time=.35); self.on("a1", "pieces", d=-.1); run = glow_dot(A(yx(2017), 0), .1, GOLD); self.add(run); self.play(run.animate.move_to(A(yx(2013), 0)), FadeIn(m13), run_time=.4); self.play(run.animate.move_to(A(yx(1964), 0)), run_time=1.0); self.play(FadeIn(m64), run_time=.3); self.until(self.T["a2"] + .2); self.out(t=.3)
        d = VGroup(*[glow_dot(A(X(a), Y(b)), .11) for a, b in zip(XS, YS)]); ax = Line(A(-6.2, Y(0)), A(6.2, Y(0)), stroke_width=2.5, color=DIM); il = note(); yr = label("1964", 0, 3.1, 44, SOFT); by = label("Nadaraya  ·  Watson", 0, 2.6, 26, DIM); self.play(FadeIn(ax, il), LaggedStart(*[FadeIn(m, shift=DOWN * .9) for m in d], lag_ratio=.35), run_time=2.0); gc = through(X(XS), Y(YS) + np.array([.35, -.25, .4, -.3, .2, .3, -.3, .3])[:len(XS)], SOFT, 3.5).set_opacity(0).set_stroke(opacity=.7); self.play(Create(gc), run_time=max(.8, self.T["a3"] - .2 - self.renderer.time)); self.on("a3", "1964", d=-.2); self.play(FadeIn(yr, by), FadeOut(gc), run_time=.35)
        u = ValueTracker(0.); w = lambda: (lambda k: k / k.sum())(np.exp(-((u.get_value() - XS) / K["width"]) ** 2 / 2)); at = lambda: A(X(u.get_value()), Y(np.interp(u.get_value(), CV[:, 0], CV[:, 1]))); g = VGroup(); base = lambda a: A(X(a), Y(0))
        def light():
            q = u.get_value(); p = at(); ws = w(); return VGroup(*[shaft(A(X(a), Y(b)), p, .16, .05, .15 + .9 * v) for a, b, v in zip(XS, YS, ws) if v > .012], *[Circle(.10 + .30 * v ** .5, stroke_width=0, fill_color=GOLD, fill_opacity=.75).move_to([X(a), Y(b), 0]) for a, b, v in zip(XS, YS, ws) if v > .012])
        cur = always_redraw(lambda: polyline([(X(a), Y(b)) for a, b in CV if a <= u.get_value() + .001] or [(X(0), Y(CV[0, 1]))], INK, 5)); lt = always_redraw(light); dot = always_redraw(lambda: glow_dot(at(), .13, GOLD)); wv = always_redraw(lambda: DashedLine(A(at()[0], Y(0)), at(), dash_length=.1, stroke_width=2.5, color=SOFT)); self.on("a3", "smooth", d=-.3); self.add(cur, lt, wv, dot); self.play(u.animate(rate_func=linear).set_value(2.45), run_time=self.left("a3", "guess" if has(self, "a3", "guess") else "value", least=1.5))
        self.play(u.animate(rate_func=linear).set_value(4.6), run_time=max(.5, self.T["a3"] + WORDS[self.sid]["a3"][-1][1] + .6 - self.renderer.time)); self.play(u.animate(rate_func=smooth).set_value(7.), run_time=max(2., self.T["a4"] + 1.8 - self.renderer.time)); self.on("a4", "define" if has(self, "a4", "define") else "near", d=-.3); q = label("“near”: learned", 0, -3.3, 34, GOLD); self.play(FadeIn(q), run_time=.35); self.play(u.animate(rate_func=linear).set_value(2.2), run_time=max(1., self.T["b1"] - .35 - self.renderer.time))
        for m in (cur, lt, dot, wv): m.clear_updaters()
        # ---- 2013
        self.until(self.T["b1"] - .3); self.out(); yr = label("2013", 0, 3.1, 44, SOFT); by = label("Alex Graves", 0, 2.6, 26, DIM); il = note(); self.play(FadeIn(yr, by, il), run_time=.35); txt = "a pen that slides along"; L = VGroup(*[label(ch, -5.5 + .5 * k, -1.7, 40, SOFT) for k, ch in enumerate(txt) if ch != " "]); pos = [k for k, ch in enumerate(txt) if ch != " "]; n = len(txt); v = ValueTracker(0.)
        t = np.linspace(0, 1, 900); r = rng(3); ph = 2 * PI * (n - 3) * t; x = -5.5 + 11 * t + .17 * np.sin(ph); amp = np.interp(t, np.linspace(0, 1, n * 2), r.uniform(.18, .62, n * 2)); y = .75 + amp * np.cos(ph) * .9; ink = always_redraw(lambda: polyline(np.column_stack([x, y])[:max(2, int(900 * v.get_value()))], INK, 5)); pd = always_redraw(lambda: glow_dot(A(x[min(899, int(900 * v.get_value()))], y[min(899, int(900 * v.get_value()))]), .1, GOLD))
        win = always_redraw(lambda: VGroup(*[Rectangle(width=.5 * q, height=1.0, stroke_width=0, fill_color=GOLD, fill_opacity=.12).move_to([-5.5 + 11 * v.get_value(), -1.57, 0]) for q in (1, 2, 3)])); self.play(FadeIn(L), run_time=.3); self.add(win, ink, pd); self.on("b1", "right", d=-.3); self.play(v.animate(rate_func=linear).set_value(.98), run_time=self.left("b1", "forwards", d=.3, least=2.)); ar = Arrow(A(-2, -2.7), A(2, -2.7), buff=0, color=GOLD, stroke_width=5, tip_length=.25); self.play(GrowArrow(ar), run_time=.35)
        for m in (ink, pd, win): m.clear_updaters()
        # ---- what it costs
        self.until(self.T["c1"] - .35); self.out(); rows = flow(DOC, 0, 3.3, 12.6, 21, .5, .09, .62); GOOD = "Un privilège … selon son statut de travailleur des soins de santé à l'hôpital".split(); F = strip(GOOD, 0, -2.55, 21, .08, h=.54, center=True).scale_to_fit_width(12.9); il = note(); src = cite("ending: Bahdanau et al. 2014"); self.play(FadeIn(rows, il, src), run_time=.4); hub = packer(0, -1.35, .36); self.play(FadeIn(hub), run_time=.2); dt = max(.28, (END - 1.2 - self.renderer.time) / len(F)); old = None; pick = {4: 30, 5: 31, 6: 31, 7: 36, 8: 36, 9: 35, 10: 35, 11: 34, 12: 37, 13: 39}
        for k, m in enumerate(F):
            hot = pick.get(k, min(39, 3 * k + 4)); s = VGroup(*[shaft(A(0, -1.0), rows[j].get_center(), .05, .34, .10 + .75 * (j == min(hot, len(rows) - 1))) for j in range(len(rows))]).set_z_index(-1); self.play(*([FadeOut(old, run_time=dt * .4)] if old else []), FadeIn(s, run_time=dt * .4), FadeIn(m, shift=UP * .1, run_time=dt * .5)); old = s; self.wait(max(.04, dt * .35))
        self.until(END - .45); self.out(t=.4); print("animations:", self.renderer.num_plays)
