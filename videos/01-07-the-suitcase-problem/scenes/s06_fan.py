"""1.7, scene 6: two difficulties side by side, one long chain, and what reversing does to the distances. Distances and fading from experiments/suitcase.py."""
from chain import *

T = dict(a1=0.4, a2=3.0, a3=7.3, b1=11.6, b2=15.4, c1=22.0, c2=24.2, c3=33.9, d1=41.7, d2=47.3)
END = 56.2
MUSIC = [(0, .4), (12, .5), (24, .3), (38, .7), (50, .8), (62, .3)]


class Fan(VoiceScene):
    T, sid = T, "s06_fan"

    def construct(self):
        # ---- two troubles
        c = Case(-3.6, -.95, (1, 1, 0), 1, 5.0, 2.1, r=.5); q1, q2 = label("How much fits?", -3.5, 3.0, 34), label("Can it learn what to pack?", 3.4, 3.0, 34); dv = Line(A(0, 3.3), A(0, -3.0), stroke_width=2, color=WIRE); xs = np.linspace(.95, 6.0, 9); y = -.6; N = nodes(xs, y, .27); self.play(FadeIn(c, dv, N), run_time=.45)
        ph = ValueTracker(0); ph.add_updater(lambda m, dt: m.increment_value(dt)); self.add(ph); B = always_redraw(lambda: band(xs, y, .66, 3.4, min(1, (ph.get_value() % 2.6) / 1.6), o=.9 * float(np.clip((2.5 - ph.get_value() % 2.6) / .5, 0, 1)))); self.add(B)
        def notes():
            g, u = VGroup(), (ph.get_value() % 2.6)
            for s in (-1, 1):
                a = np.clip((u - .3 * (s + 1)) / 1.2, 0, 1); e = a * a * (3 - 2 * a); m = VGroup(RoundedRectangle(width=.62, height=.8, corner_radius=.07, stroke_color=GOLD, stroke_width=2.5, fill_color=NODE, fill_opacity=1), *[Line([-.17, dy, 0], [.17, dy, 0], stroke_width=3, color=GOLD) for dy in (.2, 0, -.2)]); g.add(m.scale(1.25 * (1 - .5 * e)).move_to([-3.6 + s * 2.0 * (1 - e), 2.2 - 3.15 * e, 0]).set_opacity(float(1 - ease(.8, 1, a)) * float(min(1, u * 5))))
            return g
        nt = always_redraw(notes); self.add(nt); self.on("a2", "much", d=-.4); self.play(FadeIn(q1), run_time=.35); self.on("a3", "ever", d=-.4); self.play(FadeIn(q2), run_time=.35); self.until(self.T["b1"] - .3); self.out()
        # ---- one long chain
        yN, yT = .35, 2.05; E, F = strip(EN, -4.0, yT, 20, .17, h=.6, center=True), strip(FR[:4] + ["chat"], 4.0, yT, 20, .17, h=.6, center=True); xe, xf = [np.array([t[0].get_center()[0] for t in g]) for g in (E, F)]; al = np.r_[xe, 0, xf]; Nn = VGroup(*[packer(x, yN, .4) for x in np.r_[xe, xf]]); ln = Line(A(xe[0], yN), A(xf[-1], yN), stroke_width=3, color=WIRE); up = VGroup(*[Line(A(x, yT - .3), A(x, yN + .43), stroke_width=2.5, color=WIRE) for x in np.r_[xe, xf]])
        cs = Case(0, yN - .05, some(5, 9), 1, 2.3, 1.15, r=.15); ct = Line(A(-6.8, -.95), A(6.8, -.95), stroke_width=4, color=WIRE); n1, n2 = label("encoder", -3.9, -1.65, 30, SOFT), label("decoder", 3.9, -1.65, 30, SOFT); self.play(FadeIn(E, F, Nn, ln, up, ct, n1, n2, cs), run_time=.45); self.on("b1", "one", d=-.2); br = Line(A(-6.4, -2.35), A(6.4, -2.35), stroke_width=4, color=GOLD); bt = label("one long chain", 0, -3.0, 36, GOLD); self.play(Create(br), FadeIn(bt), run_time=.6)
        self.on("b2", "wrong", d=-.25); w = F[4]; self.play(w[0].animate.set_stroke(WRONG, 4), run_time=.3); ab = yN + .62; hd = VGroup(tag("blame", [xf[-1], yT + .75, 0], 22)); self.play(FadeIn(hd), run_time=.25); self.on("b2", "goes", d=-.2); self.play(beam(up[9], color=WRONG), run_time=.3)
        dt = glow_dot(A(xf[-1], yN), .13, WRONG).set_z_index(6); self.add(dt); self.play(dt.animate.move_to(A(xf[0], yN)), run_time=self.left("b2", "suitcase", d=-.4), rate_func=linear); self.play(dt.animate.move_to(A(0, yN)), run_time=.5, rate_func=linear); self.play(Flash(A(0, yN), color=WRONG, flash_radius=1.0, line_length=.2), run_time=.3); self.play(dt.animate.move_to(A(xe[0], yN)), run_time=1.4, rate_func=linear)
        # ---- thirty words
        self.until(self.T["c1"] - .2); self.out(); n = 30; a = np.linspace(-6.2, -.75, n); b = np.linspace(.75, 6.2, n); y0 = -2.1; fl = ValueTracker(0); gone = lambda d: .9 ** d
        def steps(k, f): return (1 - f) * n + f * (2 * k + 1)
        def threads():
            f, g = fl.get_value(), VGroup()
            for k in range(n - 1, -1, -1):
                xa = a[k] * (1 - f) + a[n - 1 - k] * f; xb = b[k]; v = gone(steps(k, f)); h = .36 * (xb - xa); m = VMobject(stroke_color=mix(INK, GOLD, 1 if k == 0 else 0), stroke_width=2 + 4.5 * v ** .5, stroke_opacity=min(1, 1.05 * v ** .42)); th = np.linspace(0, PI, 40); g.add(m.set_points_smoothly([A((xa + xb) / 2 - (xb - xa) / 2 * np.cos(t), y0 + .22 + h * np.sin(t)) for t in th[::3]]))
            return g
        def ticks():
            f = fl.get_value(); return VGroup(*[RoundedRectangle(width=.145, height=.32, corner_radius=.03, stroke_width=0, fill_color=GOLD if k == 0 else "#C9CDD6", fill_opacity=1).move_to([a[k] * (1 - f) + a[n - 1 - k] * f, y0 + .55 * np.sin(PI * f) * 0, 0]) for k in range(n)])
        def pulse(xa, xb, end, color=GOLD, t=1.3):          # blame runs back along one thread until the given time
            while end - self.renderer.time > t + .1: self.play(beam(VMobject().set_points_smoothly([A((xa + xb) / 2 + (xb - xa) / 2 * np.cos(q), y0 + .22 + .36 * (xb - xa) * np.sin(q)) for q in np.linspace(0, PI, 14)]), color=color), run_time=t)
        Th, tE = always_redraw(threads), always_redraw(ticks); tF = VGroup(*[RoundedRectangle(width=.145, height=.32, corner_radius=.03, stroke_width=0, fill_color=GOLD if k == 0 else "#C9CDD6", fill_opacity=1).move_to([x, y0, 0]) for k, x in enumerate(b)]); lE, lF = label("30 English words", -3.5, -3.0, 26, SOFT), label("30 French words", 3.5, -3.0, 26, SOFT); cs = Case(0, y0 - .02, some(3, 4), -1, .95, .5, r=.06); il = words("illustration: word for word, ×0.9 per step", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)
        self.add(Th, tE); self.play(FadeIn(tF, lE, lF, cs, il), run_time=.4); pulse(a[0], b[0], self.t("c2", "between", d=-.9)); self.on("c2", "thirty", 1, d=-.3) if sum(w in ("thirty", "30") for w, _ in WORDS[self.sid]["c2"]) and any(w == "thirty" for w, _ in WORDS[self.sid]["c2"]) else self.on("c2", "between", d=-.8); s30 = label("30 steps", 0, 1.05, 38); self.play(FadeIn(s30), run_time=.35)
        pulse(a[0], b[0], self.t("c2", "only", d=.3)); f1 = tag("4%", [a[0] + .1, y0 + .8, 0], 28); self.on("c2", "only", d=.3); self.play(FadeIn(f1, scale=1.2), run_time=.35)
        pulse(a[0], b[0], self.t("c3", "backwards", d=-.2)); self.on("c3", "backwards", d=-.2); self.play(FadeOut(f1, s30), run_time=.2); self.play(fl.animate.set_value(1), run_time=1.6); bw = label("English, backwards", -3.5, -3.0, 26, GOLD); self.play(FadeOut(lE), run_time=.15); self.play(FadeIn(bw), run_time=.25); self.on("c3", "right", d=-.2); s1 = label("1 step", 0, y0 + 1.62 - .35 + .25, 26, GOLD)
        f2 = tag("90%", [0, y0 + 1.25, 0], 30).set_z_index(8); self.until(self.T["c3"] + WORDS[self.sid]["c3"][-2][1] - .1); self.play(FadeIn(f2, scale=1.2), run_time=.35)
        self.on("d1", "further", d=-.4); k = n - 1; xa, xb = a[0], b[-1]; o = VMobject(stroke_color=INK, stroke_width=3).set_points_smoothly([A((xa + xb) / 2 - (xb - xa) / 2 * np.cos(t), y0 + .22 + .36 * (xb - xa) * np.sin(t)) for t in np.linspace(0, PI, 14)]); od = DashedVMobject(o, 70); l0 = tag("4% → 0.2%", [0, 2.95, 0], 24).set_z_index(8); self.play(Create(od), run_time=.7); self.on("d1", "little", d=-.3); self.play(FadeIn(l0), run_time=.35)
        self.on("d2", "close", d=-.3); hl = Circle(1.62, stroke_color=GOLD, stroke_width=4).move_to([0, y0 + .5, 0]); self.play(Create(hl), FadeOut(od, l0), run_time=.6); pulse(a[-1], b[0], self.t("d2", "learning", d=-.2), "#FFFFFF", .8); self.on("d2", "learning", d=-.2); st = label("a place to start", 0, 3.2, 34, GOLD); self.play(FadeIn(st), run_time=.4); pulse(a[-1], b[0], END - .5, "#FFFFFF", .8); self.until(END - .4); self.out(t=.4); print("animations:", self.renderer.num_plays)
