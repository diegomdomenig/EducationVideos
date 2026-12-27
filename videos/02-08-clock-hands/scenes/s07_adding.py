"""2.8, scene 7: adding a place muddles it with the word. Turning doesn't."""
from kit import *

T = dict(a1=0.5, a2=3.9, b1=11.1, b2=19.4, c1=25.0, c2=31.5, d1=38.0, d2=47.7, e1=52.5, e2=56.9)
END = 63.1
MUSIC = [(0, .45), (24, .5), (44, .25), (48, .65)]
H = 1 / 12


def total(m):
    """Query 2 long at ten o'clock, key 2 long at twelve, a place hand 1 long added to each, at places 5 + m and 3 + m. See experiments/check.py."""
    q, k = hand(-2 * H, 2) + hand(H * (5 + m)), hand(0, 2) + hand(H * (3 + m)); return float(q @ k)


class Adding(TimedScene):
    def construct(self):
        w = cues("s07_adding", T); X, y, R = (-4.75, 0, 4.75), .35, 1.75
        def three(m, c, v):
            p = .08 + m.time * .10; u = hand(p, .62 * R); k = np.array([0, .80 * R * 1.0]); a = v["on"]
            face(c, X[0], y, R, a); needle(c, X[0], y, .80 * R, 0, TEALHAND, a, "found"); face(c, X[1], y, R, a); needle(c, X[1], y, .62 * R, p, INK, a); face(c, X[2], y, R * 1.0, a)
            stroke(c, [(X[2], y), (X[2], y + k[1])], .03, TEALHAND, .55 * a); stroke(c, [(X[2], y + k[1]), (X[2] + u[0], y + k[1] + u[1])], .03, INK, .6 * a); s = k + u; needle(c, X[2], y, float(np.hypot(*s)), np.arctan2(s[0], s[1]) / 2 / np.pi, WARM, a, "found")
        tr = Painted(three, True, on=1.); sg = VGroup(label("+", -2.38, y - .28, 80, INK), label("=", 2.38, y - .28, 80, INK)); nm = VGroup(*[label(s, x, -2.35, 34, c) for s, x, c in (("the word", X[0], TEALTEXT), ("its place", X[1], INK), ("a muddle", X[2], WARM))]); self.play(FadeIn(tr), FadeIn(sg), FadeIn(nm[:2]), run_time=.5); self.until(w("a1", "bother", d=-.3)); self.play(FadeIn(nm[2]), run_time=.35)

        # ---- the same two words, on page one and on page three
        self.until(T["a2"] - .1); self.play(*[FadeOut(o) for o in (tr, sg, nm)], run_time=.35); px = (-4.55, 0, 4.55); pg = [VGroup(sheet(3.9, 6.3).move_to([x, .1, 0]), ink_lines(3.2, 17, .33).move_to([x, .1, 0]), label(f"page {k + 1}", x, -3.72, 26, SOFT)) for k, x in enumerate(px)]; self.play(LaggedStart(*[FadeIn(g, shift=UP * .4) for g in pg], lag_ratio=.15), run_time=.6)
        def spot(x, y_): t = label("dog bites man. Poor", x, y_ - .09, 27, PENCIL, "BOLD"); return VGroup(Rectangle(width=3.55, height=.62, stroke_width=0, fill_color="#F2C94C", fill_opacity=1).move_to([x, y_, 0]), t)
        s1, s3 = spot(px[0], 2.45), spot(px[2], -.7); self.until(w("a2", "noun", d=-.4)); self.play(FadeIn(s1, scale=1.1), run_time=.35); self.until(w("a2", "start", d=-.3)); self.play(pop(s1, 1.12), run_time=.6); self.until(w("a2", "page", d=-.4)); self.play(TransformFromCopy(s1, s3, path_arc=-.6), run_time=.7)

        # ---- what multiplying two sums does
        self.until(T["b1"] - .1); everything_out(self, t=.35); a, b, x0, y0 = 5.2, 2.5, -2.4, 2.15; P = lambda x, y_, wd, hg, c, o: Rectangle(width=wd, height=hg, stroke_color=c, stroke_width=4, fill_color=mixc(PANEL, c, o), fill_opacity=1).move_to([x + wd / 2, y_ - hg / 2, 0]); hh = (3.3, 1.9)
        tops = VGroup(label("word", x0 + a / 2, y0 + .32, 42, TEALTEXT), label("place", x0 + a + b / 2, y0 + .32, 42, INK), label("key", x0 + (a + b) / 2, y0 + 1.05, 34, DIM)); lefts = VGroup(label("word", x0 - 1.0, y0 - hh[0] / 2 - .1, 42, ORANGE), label("place", x0 - 1.0, y0 - hh[0] - hh[1] / 2 - .1, 42, INK), label("query", x0 - 2.7, y0 - 2.7, 34, DIM)); pls = VGroup(label("+", x0 + a, y0 + .32, 42, SOFT), label("+", x0 - 1.0, y0 - hh[0] - .1, 42, SOFT))
        self.play(FadeIn(tops), FadeIn(lefts), FadeIn(pls), run_time=.45); C = [P(x0, y0, a, hh[0], INK, .20), P(x0 + a, y0 - hh[0], b, hh[1], SOFT, .20), P(x0 + a, y0, b, hh[0], WRONG, .30), P(x0, y0 - hh[0], a, hh[1], WRONG, .30)]; tx = [label(s, r.get_x(), r.get_y() - .12, z, c) for r, s, z, c in zip(C, ("word × word", "place × place", "mixed", "mixed"), (50, 27, 40, 40), (INK, INK, "#FF9AA4", "#FF9AA4"))]
        grid = VGroup(*[r.copy().set_fill(opacity=0).set_stroke(EDGE) for r in C]); self.play(Create(grid), run_time=.7); self.until(w("b1", "multiplies", d=-.2)); self.play(pop(tops[0], 1.2), pop(lefts[0], 1.2), run_time=.6); self.until(w("b1", "words", d=-.2)); self.play(FadeIn(C[0]), FadeIn(tx[0]), run_time=.35); self.until(w("b1", "places", d=-.2)); self.play(FadeIn(C[1]), FadeIn(tx[1]), run_time=.35); self.until(w("b2", "word", d=-.1)); self.play(FadeIn(C[2]), FadeIn(tx[2]), run_time=.35); self.until(w("b2", "other", d=-.2)); self.play(FadeIn(C[3]), FadeIn(tx[3]), run_time=.35); self.until(w("b2", "depends", d=-.2)); self.play(*[r.animate(rate_func=there_and_back).set_fill(WRONG, .75) for r in C[2:]], run_time=1.3)

        # ---- the needle
        self.until(T["c1"] - .1); everything_out(self, t=.35); mv = ValueTracker(0.); gx, gy, gr = 0, -1.15, 3.7; ang = lambda s: (s - 2.5) / 5.5 * .235      # turns from straight up
        def gauge(m, c, v):
            a_ = v["on"]; arc = [(gx + p[0], gy + p[1]) for t in np.linspace(ang(-2.2), ang(7.2), 100) for p in [hand(t, gr)]]; stroke(c, arc, .05, SOFT, a_)
            for s in range(-2, 8): p, q = hand(ang(s), gr), hand(ang(s), gr - (.30 if s % 2 == 0 else .18)); stroke(c, [(gx + p[0], gy + p[1]), (gx + q[0], gy + q[1])], .04, SOFT, a_)
            needle(c, gx, gy, gr - .42, ang(total(v["m"])), GOLD, a_, "place", .085)
        gg = Painted(gauge, on=0., m=0.); gg.v["m"] = mv; marks = VGroup(*[label(str(s).replace("-", "−"), *(np.array([gx, gy - .13]) + hand(ang(s), gr - .68)), 30, SOFT) for s in range(-2, 8, 2)]); val = counter(lambda: total(mv.get_value()), 5.3, .1, 78, GOLD, 1); vl = label("score", 5.3, 1.15, 30, SOFT); ill = tag()
        pit, W5 = 1.06, ["dog", "bites", "man", ".", "Poor"]; xs = lambda p: -5.83 + pit * (p - 1); ghost = VGroup(*[RoundedRectangle(width=.94, height=.62, corner_radius=.1, stroke_color=FAINT, stroke_width=2.5).move_to([xs(p), -2.55, 0]) for p in range(1, 13)], *[label(str(p), xs(p), -3.25, 24, DIM) for p in range(1, 13)])
        wd = VGroup(*[tile(s, xs(p + 1), -2.55, {"man": TEALHAND, "Poor": ORANGE}.get(s, SOFT), 24, .62, .94, PANEL, 3 if s in ("man", "Poor") else 2) for p, s in enumerate(W5)]); at0 = wd.get_center().copy(); wd.add_updater(lambda q: q.move_to(at0 + RIGHT * pit * mv.get_value())); self.add(gg); self.play(gg.to("on", 1), FadeIn(marks), FadeIn(val), FadeIn(vl), FadeIn(ghost), FadeIn(wd), FadeIn(ill), run_time=.5)
        link = redraw(lambda: VGroup(ArcBetweenPoints(wd[4].get_top() + UP * .08, wd[2].get_top() + UP * .08, angle=.9, stroke_color=GOLD, stroke_width=5), label("two places", (wd[4].get_x() + wd[2].get_x()) / 2, -1.55, 24, GOLD))); self.until(w("c1", "stay", d=-.2)); self.play(FadeIn(link), run_time=.35); self.until(w("c1", "slide", d=-.1)); self.play(mv.animate(rate_func=smooth).set_value(7), run_time=max(3.5, w("c2", "half", d=.1) - self.renderer.time)); self.play(mv.animate(rate_func=smooth).set_value(0), run_time=2.0) if T["d1"] - self.renderer.time > 2.4 else None

        # ---- stretch it, or turn it
        self.until(T["d1"] - .1); [m.clear_updaters() for m in (wd, link, val)]; everything_out(self, t=.35); R2 = 3.1
        def one(m, c, v):
            face(c, v["x"], .1, R2, v["on"]); needle(c, v["x"], .1, R2 * v["r"], v["t"], TEALHAND, v["key"], "found", .15); needle(c, v["x2"], .1, R2 * .86, v["p"], INK, v["place"], "place", .09); face(c, v["x2"], .1, R2, v["ring2"])
        ck = Painted(one, on=0., x=0., x2=3.5, r=.62, t=0., key=0., place=0., p=1 / 12, ring2=0.); self.add(ck); self.play(ck.to("on", .8), ck.to("key", 1), run_time=.4); self.until(w("d1", "stretch", d=-.2)); self.play(ck.to("r", 1.12), run_time=.6); lo = label("LOUD", 4.7, 2.3, 60, INK, "BOLD"); qu = label("quiet", 4.7, -.2, 30, DIM); self.until(w("d1", "louder", d=-.2)); self.play(FadeIn(lo, scale=1.2), run_time=.3); self.play(ck.to("r", .28), run_time=.6); self.play(FadeIn(qu), run_time=.25); self.until(w("d1", "only", d=.1)); cr = cross(0, .1, 1.7, 18); self.play(Create(cr), run_time=.4)
        self.until(T["d2"] - .1); self.play(FadeOut(VGroup(lo, qu, cr)), ck.to("r", .86), run_time=.4); self.until(w("d2", "turn", d=-.25)); self.play(ck.to("t", 1), run_time=1.6); self.play(ck.to("t", 1 + 1 / 12), run_time=.5)

        # ---- the hand and the arrow become one
        self.until(T["e1"] - .1); self.play(ck.to("x", -3.5), run_time=.45); ck.set(ring2=0.); self.play(ck.to("ring2", .8), ck.to("place", 1), run_time=.35); nm = VGroup(label("the word", -3.5, -3.65, 32, TEALTEXT), label("its place", 3.5, -3.65, 32, INK)); self.play(FadeIn(nm), run_time=.25); n = 0
        while self.renderer.time < T["e2"] - .5: n += 1; self.play(ck.to("p", (1 + n) / 12, rate_func=rate_functions.ease_out_back), run_time=.45)
        self.until(w("e2", "let", d=-.3)); self.play(FadeOut(nm), ck.to("x", 0), ck.to("x2", 0), ck.to("ring2", 0), ck.to("on", 1), run_time=.8); self.play(ck.to("t", 1 + (1 + n) / 12), run_time=.4); self.play(ck.to("place", 0), run_time=.3); k = n
        while self.renderer.time < END - .95: k += 1; self.play(ck.to("t", 1 + (1 + k) / 12, rate_func=rate_functions.ease_out_back), run_time=.42)
        self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
