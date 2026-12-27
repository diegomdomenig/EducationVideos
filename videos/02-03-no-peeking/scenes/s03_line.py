"""2.3, scene 3: where the words look. The grid is computed from tables set by hand (experiments/mask.py); the scattered start and the small curve are invented."""
from kit import *
from machine import Machine, floor

T = dict(a1=0.4, a2=3.0, a3=10.7, b1=14.6, b2=24.2, c1=28.4, c2=33.1, d1=39.5, d2=44.4, e1=51.8, e2=55.4, f1=61.9)
END = 67.7
MUSIC = [(0, .3), (9, .4), (16, .7), (24, .5), (34, .45), (45, .6), (48, .3), (62, .3)]


class BrightLine(TimedScene):
    def construct(self):
        w = cues("s03", T); m = Machine(cam=5.0, zoom=.92, foot=-9., top=99., gold=0., att1=.2); self.add(m); self.play(m.to("zoom", 1.9), m.to("cam", floor(1) + .85), m.to("att1", 1), run_time=1.7)
        g = Grid(dx=2.); g.set(**{f"a{i}": 0. for i in range(13)}); L = rowlabels(g); ill = tag("illustration: tables set by hand"); self.until(T["a2"] - .15); self.play(m.to("shell", 0), m.to("water", 0), run_time=.35); self.remove(m); self.play(FadeIn(g), LaggedStart(*[FadeIn(t) for t in L], lag_ratio=.05), FadeIn(ill), run_time=.8)
        ask, look = label("asks", -5.55, 2.98, 24, DIM), None; self.until(w("a2", "row")); bar = Rectangle(width=5.9, height=.46, stroke_color=INK, stroke_width=3).move_to([g.x0 + 2.86, g.at(0, 0)[1], 0]); self.play(Create(bar), run_time=.4); self.play(bar.animate.move_to([g.x0 + 2.86, g.at(12, 0)[1], 0]), run_time=1.0, rate_func=linear); self.play(FadeOut(bar), run_time=.2)
        self.until(w("a2", "column")); bar = Rectangle(width=.46, height=5.9, stroke_color=INK, stroke_width=3).move_to([g.at(0, 0)[0], g.y0 - 2.86, 0]); self.play(Create(bar), run_time=.4); self.play(bar.animate.move_to([g.at(0, 12)[0], g.y0 - 2.86, 0]), run_time=1.0, rate_func=linear); self.play(FadeOut(bar), run_time=.2)
        # ---- a strip beside the grid, one row at a time
        px = 4.35
        def show(i, col=GOLD):
            a, b = tile(SENT[i], px - 1.15, .1, INK, 34, .8), tile(SENT[i + 1], px + 1.15, .1, col, 34, .8); return VGroup(a, b, beam(px - 1.15, px + 1.15, .56, 1., WARM, .95), label("asks", px - 1.15, -.72, 23, DIM), label("looks at", px + 1.15, -.72, 23, DIM))
        self.until(T["a3"] - .4); self.play(g.to("dx", 0), run_time=.5); C = column_label(g, 2); self.play(*g.rows("f", .4, (1,)), L[1].animate.set_color(INK), *[t.animate.set_opacity(.4) for t in L if t is not L[1]], run_time=.4); self.until(w("a3", "all")); P = show(1); self.play(g.to("a1", 1), FadeIn(P), FadeIn(C), run_time=.6)
        def row(i, rt=.4):
            nonlocal P, C
            q, c = show(i), column_label(g, i + 1); self.play(g.to(f"a{i}", 1), g.to(f"f{i}", 1), L[i].animate.set_opacity(1), FadeOut(P), FadeIn(q), FadeOut(C), FadeIn(c), run_time=rt); P, C = q, c
        self.until(w("b1", "Bottle") - .1); row(5); self.until(w("b1", "until") - .1); row(9); self.until(w("b1", "together") - .15); self.play(FadeOut(P), FadeOut(C), *g.rows("f", 1), *[t.animate.set_opacity(1) for t in L], run_time=.3)
        self.play(LaggedStart(*[g.to(f"a{i}", 1) for i in range(12) if i not in (1, 5, 9)], lag_ratio=.12), run_time=1.0)
        self.until(w("b1", "step") - .1); dg = Line(g.at(0, 0) + A(-.2, .2), g.at(12, 12) + A(.2, -.2), stroke_width=4, color=SOFT, stroke_opacity=.8); self.play(Create(dg), run_time=.5); s = label("one step", px, .5, 38, GOLD); s2 = label("to the right", px, -.05, 38, GOLD); self.play(FadeIn(s), FadeIn(s2), run_time=.35); self.until(T["b2"] - .1); self.play(FadeOut(s), FadeOut(s2), FadeOut(dg), run_time=.35)
        q1, q2 = label("has to guess", px, 1.55, 25, DIM), label("looks at", px, -.55, 25, DIM); t1, t2 = tile("water", px, .85, GOLD, 38, .9), tile("water", px, -1.25, GOLD, 38, .9); hd = label("“poured”", px, 2.35, 34)
        self.play(FadeIn(hd), FadeIn(q1), FadeIn(t1), FadeIn(q2), run_time=.4); self.until(w("b2", "very")); self.play(TransformFromCopy(t1, t2), run_time=.6)
        # ---- how easy it is
        self.until(T["c1"] - .4); everything_out(self, ill, t=.4); xs = (-4.0, 0., 4.0); y = -1.9; W3 = VGroup(*[tile(s, x, y, INK, 40, .95, 2.4) for s, x in zip(SENT[:3], xs)]); R = [stream(x, y + .5, 3.9, self, .42) for x in xs]; self.play(*[FadeIn(r) for r in R], FadeIn(W3), run_time=.45)
        self.until(w("c1", "place") - .25); pl = VGroup(*[label(f"place {k + 1}", x, y - .95, 29, SOFT) for k, x in enumerate(xs)]); self.play(LaggedStart(*[FadeIn(p, shift=UP * .2) for p in pl], lag_ratio=.25), run_time=.9)
        self.until(w("c2", "query") - .1); qy = .55; Q = query(A(.35, qy), A(1.85, qy)); ql = label("place 3?", 1.12, qy + .34, 26, ORANGE); self.play(Create(Q), FadeIn(ql), run_time=.6); self.until(w("c2", "whoever")); K = key(A(3.65, qy), A(2.2, qy)); kl = label("place 3", 2.95, qy - .55, 26, "#3CC9BD"); self.play(Create(K[0]), FadeIn(K[1]), FadeIn(kl), run_time=.5)
        self.until(w("c2", "value") - .1); vb = VGroup(RoundedRectangle(width=1.5, height=.62, corner_radius=.1, stroke_width=0, fill_color=VIOLET, fill_opacity=1), words("water", 29, "#1B1430", "BOLD")).move_to([4.0, 1.75, 0]); self.play(FadeIn(vb, scale=.7), run_time=.35); self.play(vb.animate.move_to([0, 1.75, 0]), run_time=.8); self.play(vb.animate.move_to([0, 3.1, 0]), run_time=.7)
        # ---- the grid again: found by blame alone
        self.until(T["d1"] - .3); everything_out(self, ill, t=.35); g.set(**{f"f{i}": 1. for i in range(13)}, a12=0.); L = rowlabels(g); self.play(FadeIn(g), FadeIn(L), run_time=.4); self.until(w("d1", "99") - .2); n = label("99.9%", px, .35, 64, GOLD); n2 = label("lands on the next word", px, -.35, 26, SOFT); self.play(FadeIn(n, scale=.9), FadeIn(n2), run_time=.4)
        self.until(T["d2"] - .2); self.play(FadeOut(n), FadeOut(n2), g.to("mix", 0), g.to("a12", 1), run_time=.6); ill2 = tag("illustration: a sketch, nothing was trained"); self.play(FadeOut(ill), FadeIn(ill2), run_time=.3); u = ValueTracker(.02); X0, X1, Y0, H = 2.3, 6.4, -1.6, .20; cx, cy = np.array(CURVES["x"]), np.array(CURVES["no_mask"]); at = lambda q: (X0 + (X1 - X0) * q, Y0 + H * float(np.interp(q, cx, cy)))
        ax = VGroup(Line(A(X0, Y0), A(X1, Y0), stroke_width=2.4, color="#5A6273"), Line(A(X0, Y0), A(X0, Y0 + 3.4), stroke_width=2.4, color="#5A6273"), label("loss", X0 + .1, Y0 + 3.55, 24, SOFT), label("training", X1 - .5, Y0 - .42, 24, SOFT)); cv = redraw(lambda: VGroup(polyline([at(q) for q in np.linspace(0, u.get_value(), 120)], INK, 4), glow_dot(A(*at(u.get_value())), .08)))
        g.v["mix"].add_updater(lambda t: t.set_value(float(ease(.34, .47, u.get_value())))); self.add(g.v["mix"]); self.play(FadeIn(ax), FadeIn(cv), run_time=.3); self.play(u.animate(rate_func=linear).set_value(1), run_time=self.real(w("d2", "there")) - self.renderer.time); g.v["mix"].clear_updaters(); self.remove(g.v["mix"])
        # ---- the last row
        self.until(T["e1"] - .1); self.play(FadeOut(ax), FadeOut(cv), FadeOut(ill2), FadeIn(ill), g.to("dx", 2), run_time=.5); self.until(w("e1", "last") - .1); self.play(*g.rows("f", .3, (12,)), *[t.animate.set_opacity(.3) for t in L[:12]], L[12].animate.set_color(GOLD), run_time=.4)
        self.until(T["e2"] - .45); self.play(g.to("dx", 0), run_time=.5); self.until(w("e2", "asks")); a = tile("was", px - 1.15, .1, GOLD, 34, .8); ghost = DashedVMobject(RoundedRectangle(width=1.3, height=.8, corner_radius=.12, stroke_color=DIM, stroke_width=3), num_dashes=22).move_to([px + 1.15, .1, 0]); out = DashedVMobject(Square(.40, stroke_color=DIM, stroke_width=3), num_dashes=12).move_to(g.at(12, 13)); Q = query(A(px - .65, .1), A(px + .42, .1)); self.play(FadeIn(a), run_time=.3); self.until(w("e2", "one") - .1); self.play(Create(Q), FadeIn(ghost), FadeIn(out), run_time=.5)
        self.until(w("e2", "nobody's")); no = label("nobody there", px + 1.15, -.75, 24, DIM); self.play(FadeIn(no), run_time=.3); self.until(w("e2", "best")); loop = CubicBezier(A(px - 1.33, .5), A(px - 2.1, 1.75), A(px - .2, 1.75), A(px - .97, .5), stroke_color=WARM, stroke_width=9); ring = Square(.46, stroke_color=GOLD, stroke_width=4).move_to(g.at(12, 12)); self.play(FadeOut(Q), Create(loop), Create(ring), run_time=.6)
        self.until(T["f1"] - .1); self.play(FadeOut(VGroup(a, ghost, out, no, loop, ring)), run_time=.35); one = VGroup(label("the only honest guess,", px, .55, 28), label("and the only one", px, -.35, 28, GOLD), label("used for writing", px, -.85, 28, GOLD)); self.until(w("f1", "can't")); self.play(FadeIn(one[0]), run_time=.4); self.until(w("f1", "last")); self.play(FadeIn(one[1:]), run_time=.4)
        self.until(END - .4); self.play(FadeOut(one), *g.rows("f", 1), *[t.animate.set_opacity(1).set_color(SOFT) for t in L], run_time=.4); self.until(END); print("animations:", self.renderer.num_plays)
