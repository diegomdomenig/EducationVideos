"""2.3, scene 5: the squares that used to be the cheat become the questions. The shot to remember is between a3 and b1. Bars are invented."""
from kit import *
from machine import Machine, XS

T = dict(a1=0.4, a2=6.1, a3=9.8, b1=18.8, c1=23.5, c2=31.2, d1=33.8, e1=42.2, f1=52.1, f2=58.3)
END = 64.0
MUSIC = [(0, .3), (10, .5), (13, .85), (18, .9), (23, .4), (34, .3), (45, .65), (54, .35), (63, .2)]
NEXT = SENT[1:] + ["full"]


class Exercises(TimedScene):
    def construct(self):
        w = cues("s05", T); g = Grid(x=-4.75, y=2.60, s=.40, m=14, att=0., night=1., may=1.); L = rowlabels(g, size=20); ill = tag(); self.play(FadeIn(g), FadeIn(L), FadeIn(ill), run_time=.45); px = 3.9
        gold = VGroup(*[Square(.36, stroke_color=GOLD, stroke_width=3.5) for _ in range(13)]); [q.add_updater(lambda m, i=i: m.move_to(g.at(i, i + 1))) for i, q in enumerate(gold)]
        def ask(i): return strip([*SENT[:i + 1], None], .3, 32, .14, x=px - .95 - .62 * i, gold=(i + 1,), h=.78, empty=1.35)
        self.until(w("a1", "first") - .15); self.play(*g.rows("f", .3, (0,)), *[t.animate.set_opacity(.3) for t in L[1:]], run_time=.35); S = ask(0); self.until(w("a1", "She") - .15); self.play(FadeIn(S[0]), run_time=.25); self.play(FadeIn(S[1]), Create(gold[0]), run_time=.35); a = label("poured", *(S[1].get_center()[:2] + np.array([0, -.11])), 32, GOLD); self.until(w("a1", "poured") - .05); self.play(FadeIn(a, shift=DOWN * .15), run_time=.3)
        self.until(T["a2"] - .15); S2 = ask(1); self.play(FadeOut(S), FadeOut(a), g.to("f1", 1), g.to("f0", .5), L[1].animate.set_opacity(1), FadeIn(S2[:2]), run_time=.35); self.until(w("a2", "guess") - .3); self.play(FadeIn(S2[2]), Create(gold[1]), run_time=.35); a = label("water", *(S2[2].get_center()[:2] + np.array([0, -.11])), 32, GOLD); self.until(w("a2", "water")); self.play(FadeIn(a, shift=DOWN * .15), run_time=.3)
        self.until(T["a3"]); self.play(FadeOut(S2), FadeOut(a), g.to("dx", 2.5), run_time=.5); self.play(LaggedStart(*[AnimationGroup(g.to(f"f{i}", 1), L[i].animate.set_opacity(1)) for i in range(13)], lag_ratio=.13), run_time=1.7); self.play(LaggedStart(*[Create(gold[i]) for i in range(2, 13)], lag_ratio=.08), run_time=.8)
        # ---- the shot to remember
        self.until(T["a3"] + 3.75); self.play(g.to("gap", .115), run_time=1.3); rng = np.random.default_rng(6); P = np.sort(rng.dirichlet([.8] * 3, 13), 1)[:, ::-1]; bars = VGroup()
        for i in range(13): c = g.at(i, i + 1); bars.add(VGroup(*[Rectangle(width=max(.05, 1.25 * p), height=.085, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to(c + A(.27, .13 - .13 * k), aligned_edge=LEFT) for k, p in enumerate(P[i])]))
        self.play(*[LaggedStart(*[GrowFromEdge(b, LEFT) for b in r], lag_ratio=.15) for r in bars], run_time=.9); self.wait(.35)
        ans = VGroup(*[(lambda t: t.shift(RIGHT * (g.at(i, i + 1)[0] - .17 - t.get_left()[0])))(label(s, 0, g.at(i, i + 1)[1] - .09, 27, GOLD)) for i, s in enumerate(NEXT)])
        self.play(bars.animate.set_opacity(0), g.to("fill", .0), *[FadeIn(t, shift=DOWN * .9) for t in ans], *[q.animate.set_stroke(opacity=0) for q in gold], run_time=.75, rate_func=rate_functions.ease_in_cubic); self.play(*[Flash(g.at(i, i + 1), color=GOLD, line_length=.12, num_lines=8, flash_radius=.22) for i in range(13)], run_time=.45)
        self.until(w("b1", "squares")); self.play(ans.animate.shift(LEFT * 2.5).set_opacity(.12), g.to("dx", 0), g.to("fill", 1), run_time=.6); old = label("the cheat", 4.6, 1.3, 38, DIM); self.until(w("b1", "machine")); self.play(FadeIn(old), run_time=.3); self.until(w("b1", "now")); new = label("the exam", 4.6, .55, 46, GOLD); self.play(g.to("fill", 0), ans.animate.set_opacity(1), FadeIn(new, shift=UP * .1), run_time=.5)
        # ---- thirteen trips, or one
        self.until(T["c1"] - .4); [q.clear_updaters() for q in gold]; [t.clear_updaters() for t in L]; everything_out(self, t=.4)
        Z, CAM = .97, 4.55; X = [x * Z for x in XS]; FOOT, TOP = CAM - 2.2 / Z, CAM + 2.45 / Z; u, busy = ValueTracker(0), ValueTracker(0); m = Machine(cam=CAM, zoom=Z, foot=FOOT, top=TOP, upto=1., gold=0., att1=.55, mlp1=.55, shell=0., water=0.)
        full = VGroup(*[tile(s, x, -2.52, INK, 17, .52, .90) for s, x in zip(SENT, X)]); ride = VGroup(*[label(s, x, 0, 17, INK, "BOLD") for s, x in zip(SENT, X)]); lab = label("trips through the machine", -.7, -3.55, 28, SOFT); many = lambda: min(12, int(u.get_value() - 1e-6))
        def drive(q):                                 # one trip for each whole step of u: the piece of the sentence rises through the block
            i, f = many(), (u.get_value() - 1e-6) % 1; on = busy.get_value(); q.v["pulse"].set_value(on * .9); q.v["pulsey"].set_value(FOOT + (TOP - FOOT) * f); [q.v[f"r{k}"].set_value(1 if k <= i or not on else .0) for k in range(13)]
        m.add_updater(drive, index=0)
        def words_(g): i = many(); on = busy.get_value(); [t.set_opacity(1 if k <= i or not on else .16) for k, t in enumerate(g)]; [t[0].set_fill(PANEL, 1) for t in g]
        def riders(g):
            i, f = many(), max(0., u.get_value() - 1e-6) % 1; o = busy.get_value() * np.sin(PI * np.clip(f, 0, 1)) ** .5
            for k, t in enumerate(g): t.set_y(-2.1 + 4.4 * f); t.set_opacity(o if k <= i else 0)
        self.add(m); self.play(m.to("shell", 1), m.to("water", 1), FadeIn(full), FadeIn(lab), run_time=.45); full.add_updater(words_); ride.add_updater(riders); self.add(ride); n = redraw(lambda: label(str(int(np.ceil(u.get_value() - 1e-6))), 2.75, -3.68, 62, GOLD)); self.play(FadeIn(n), run_time=.25)
        self.until(w("c1", "cutting") - .1); self.play(busy.animate.set_value(1), run_time=.12); self.play(u.animate(rate_func=lambda t: .6 * t + .4 * t * t).set_value(13), run_time=self.real(w("c1", "trips")) - self.renderer.time); self.play(busy.animate.set_value(0), run_time=.2)
        self.until(T["c2"] - .15); [q.clear_updaters() for q in (n, full, ride)]; m.remove_updater(drive); m.set(pulse=0.); [t.set_opacity(0) for t in ride]; n2 = label("1", 2.75, -3.68, 62, GOLD); one_ = ValueTracker(0)
        def together(g): f = one_.get_value(); [t.set_y(-2.1 + 4.4 * f).set_opacity(np.sin(PI * f) ** .5) for t in g]
        ride.add_updater(together); m.set(pulsey=FOOT); self.play(FadeOut(n, run_time=.25), FadeIn(n2, scale=1.3, run_time=.35), one_.animate.set_value(1), m.to("pulse", .9), m.to("pulsey", TOP), run_time=.95); ride.clear_updaters(); self.remove(ride)
        B = VGroup(*[bars[i].copy().set_opacity(.95).scale(.62).move_to([X[i], 3.05, 0]) for i in range(13)]); self.play(*[LaggedStart(*[GrowFromEdge(b, LEFT) for b in r], lag_ratio=.1) for r in B], m.to("pulse", 0), run_time=.5)
        # ---- why one is enough
        self.until(T["d1"] - .35); self.play(m.to("shell", 0), m.to("water", 0), *[FadeOut(o) for o in self.mobjects if o is not m], run_time=.35); self.remove(m); y = -2.3; dx = 1.32; a0, b0 = -5.9, .15; one = VGroup(*[tile(s, a0 + dx * k, y, INK, 22, .66, 1.24) for k, s in enumerate(SENT[:3])]); two = VGroup(*[tile(s, b0 + dx * k, y, INK, 22, .66, 1.24) for k, s in enumerate(SENT[:5])]); lo = ValueTracker(1); lt = ValueTracker(1); top = 1.35
        R = [stream(a0 + dx * k, y + .36, top, self, .36, 1. if k == 2 else lo) for k in range(3)] + [stream(b0 + dx * k, y + .36, top, self, .36, 1. if k == 2 else lo if k < 2 else lt) for k in range(5)]; hd = VGroup(label("the text stops", a0 + dx, -3.2, 26, SOFT), label("the text goes on", b0 + 2 * dx, -3.2, 26, SOFT)); self.play(*[FadeIn(r) for r in R], FadeIn(one), FadeIn(two), run_time=.45)
        self.until(w("d1", "water") - .1); self.play(lo.animate.set_value(.3), one[2][0].animate.set_stroke(GOLD, 4), two[2][0].animate.set_stroke(GOLD, 4), run_time=.4); self.until(w("d1", "goes") - .2); self.play(FadeIn(hd[1]), lt.animate.set_value(.10), two[3:].animate.set_opacity(.25), run_time=.4); self.until(w("d1", "stops") - .1); self.play(FadeIn(hd[0]), run_time=.3)
        self.until(w("d1", "works") - .2); val = [.8, .35, .95, .15, .6, .45]; col = lambda x: VGroup(*[RoundedRectangle(width=.62, height=.27, corner_radius=.05, stroke_color=BLUE, stroke_width=2, fill_color=mixc(PANEL, BLUE, v), fill_opacity=1).move_to([x, 1.62 + .31 * k, 0]) for k, v in enumerate(val)]); c1, c2 = col(a0 + 2 * dx), col(b0 + 2 * dx); self.play(LaggedStart(*[FadeIn(q, shift=UP * .1) for q in c1], lag_ratio=.1), LaggedStart(*[FadeIn(q, shift=UP * .1) for q in c2], lag_ratio=.1), run_time=.8)
        self.until(w("d1", "exactly", d=.2)); cp = c1.copy(); self.play(cp.animate.move_to(c2), run_time=1.1); eq = label("the same", (a0 + b0) / 2 + 2 * dx, 2.35, 32, GOLD); self.play(FadeOut(cp), Circumscribe(c2, color=GOLD, buff=.08, time_width=.6), FadeIn(eq), run_time=.6)
        # ---- a thousand steps
        self.until(T["e1"] - .4); everything_out(self, t=.4); k = ValueTracker(13); X0, Y1, Z = -5.6, 2.85, 5.8
        def stairs():
            m = int(round(k.get_value())); m = min(m, 260); d = Z / m; e = [(X0, Y1)]
            for i in range(m): e += [(X0 + (i + 1) * d, Y1 - i * d), (X0 + (i + 1) * d, Y1 - (i + 1) * d)]
            return VGroup(Polygon(*[A(*p) for p in e], A(X0, Y1 - Z), stroke_width=0, fill_color="#7F88A0", fill_opacity=.85), polyline(e, GOLD, 4.5))
        st = redraw(stairs); fr = Rectangle(width=Z, height=Z, stroke_color="#3A4154", stroke_width=2, fill_color="#161822", fill_opacity=1).move_to([X0 + Z / 2, Y1 - Z / 2, 0]); self.play(FadeIn(fr), FadeIn(st), run_time=.45); nn = redraw(lambda: label(f"{int(round(k.get_value())):,}", 3.75, .95, 84, GOLD)); l1 = label("exercises", 3.75, .3, 32); self.play(FadeIn(nn), FadeIn(l1), run_time=.4)
        self.until(w("e1", "scales") - .1); self.play(k.animate(rate_func=lambda t: (np.exp(4.34 * smooth(t)) - 1) / (np.exp(4.34) - 1)).set_value(1000), run_time=3.2); self.until(w("e1", "single") - .1); l2 = label("in one pass", 3.75, -.45, 32, SOFT); self.play(FadeIn(l2), run_time=.35)
        # ---- writing and training
        self.until(T["f1"] - .35); st.clear_updaters(); nn.clear_updaters(); everything_out(self, t=.35); few = SENT[:7]; a = strip(few, 1.95, 42, .16, h=.98); h1 = label("when it writes", 0, 3.0, 34, SOFT); self.play(FadeIn(h1), run_time=.25); t0 = self.renderer.time; stay = .55
        def turn(g):                                  # one word after another, over and over
            i = int((self.renderer.time - t0) / stay); [t.set_opacity(1 if k <= i or i >= 7 else 0) for k, t in enumerate(g)]; [t[0].set_fill(PANEL, t[0].get_stroke_opacity()).set_stroke(GOLD if i % 7 == k else INK, 6 if i % 7 == k else 2) for k, t in enumerate(g)]
        a.add_updater(lambda g, dt: turn(g)); self.add(a.update())
        self.until(T["f2"] - .1); h2 = label("when it trains", 0, -.15, 34, SOFT); b = strip(few, -1.2, 42, .16, h=.98); self.play(FadeIn(h2), run_time=.25); self.until(w("f2", "all") - .15); self.play(FadeIn(b), run_time=.25)
        t1 = self.renderer.time; lit = lambda: float(np.exp(-(((self.renderer.time - t1) % 1.1) / .38) ** 2)); b.add_updater(lambda g, dt: [t[0].set_stroke(mixc(INK, GOLD, lit() * 1.4), 2 + 5 * lit()).set_fill(mixc(PANEL, GOLD, .35 * lit()), 1) for t in g])
        self.until(w("f2", "mask") - .1); xs = [t.get_center()[0] for t in b]; self.play(*[Create(beam(xs[j], xs[i], -1.76, .5, WARM, -(.35 + .13 * abs(xs[j] - xs[i])))) for j, i in ((2, 0), (3, 1), (4, 3), (5, 2), (6, 5), (6, 2))], run_time=1.0)
        self.until(END - .45); a.clear_updaters(); b.clear_updaters()
        self.until(END - .4); everything_out(self, t=.35); self.until(END); print("animations:", self.renderer.num_plays)
