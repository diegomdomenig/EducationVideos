"""1.7, scene 7: keep the memory and add to it. Gates decide what gets in, what is shown and what is forgotten (Hochreiter & Schmidhuber 1997; Gers et al. 2000)."""
from chain import *

T = dict(a1=0.4, a2=6.1, b1=10.5, b2=20.1, b3=24.0, c1=31.1, c2=37.0, c3=44.4, c4=50.2, d1=54.4, d2=58.8, e1=66.9, e2=72.4, e3=76.2)
END = 82.9
MUSIC = [(0, .4), (10, .6), (18, .4), (32, .5), (50, .6), (62, .8), (70, .4)]


def valve(x, y, a, name="", side=1, r=.56):
    """A gate: a ring with a flap that lies along the pipe when open (a = 1) and across it when shut (a = 0)."""
    th = PI / 2 * a; g = VGroup(Circle(r, stroke_color=GOLD, stroke_width=4, fill_color=NODE, fill_opacity=1).move_to([x, y, 0]), Line([-r * .78 * np.cos(th), -r * .78 * np.sin(th), 0], [r * .78 * np.cos(th), r * .78 * np.sin(th), 0], stroke_width=8, color=GOLD).shift(A(x, y)))
    return g.set_z_index(4)


class Add(VoiceScene):
    T, sid = T, "s07_add"

    def construct(self):
        # ---- why not exactly one?
        xs = np.linspace(-6.0, 5.9, 25); y = .4; N = nodes(xs, y, .2); f, p = ValueTracker(.9), ValueTracker(1); w0 = lambda: 3.2 if f.get_value() <= 1 else 3.2 * f.get_value() ** -24; B = always_redraw(lambda: band(xs, y, f.get_value(), w0(), p.get_value())); self.add(B); pl = pill("×0.9", A(0, -2.7), size=36); self.play(FadeIn(N, pl), run_time=.4)
        self.on("a1", "one", d=-.25); p1 = pill("×1.1", A(0, -2.7), size=36); self.play(FadeOut(pl), run_time=.12); self.play(FadeIn(p1), f.animate.set_value(1.1), run_time=.7); self.on("a1", "exactly", d=-.3); p2 = pill("×1", A(0, -2.7), GOLD, GOLD, 36); self.play(FadeOut(p1), run_time=.12); self.play(FadeIn(p2), f.animate.set_value(1.0), run_time=.8)
        self.on("a2", "blame", d=-.3); p.set_value(0); self.play(p.animate(rate_func=linear).set_value(1), run_time=1.8); fl = VGroup(label("just as loud", -4.6, -2.0, 34, GOLD)); self.play(FadeIn(fl), run_time=.3)
        # ---- 1997
        self.until(self.T["b1"] - .3); self.out(); pg = sheet(9.6, 5.2); ti = typed(["Long Short-Term Memory"], -4.2, 1.6, 44, 0, PENCIL, "BOLD"); a1, a2 = typed(["Sepp Hochreiter"], -4.2, .75, 28, 0, PENCIL), typed(["Jürgen Schmidhuber"], .2, .75, 28, 0, PENCIL); j = typed(["Neural Computation 9, 1735–1780 (1997)"], -4.2, .1, 21, 0, "#6B675C"); ln = ink_lines(8.4, 7, .24).move_to([0, -1.35, 0]); ct = cite("Hochreiter & Schmidhuber 1997")
        VGroup(pg, ti, a1, a2, j, ln).scale(1.28).move_to([0, .25, 0]); self.play(FadeIn(pg, ti, a1, a2, j, ln, shift=UP * .15), FadeIn(ct), run_time=.45); h1, h2 = highlight(a1[0]), highlight(a2[0])
        for h, m, w in ((h1, a1, "sepp"), (h2, a2, "schmidhuber")):
            hit = [s for q, s in WORDS[self.sid]["b1"] if q[:4] == w[:4] or (w == "schmidhuber" and q[:3] in ("sch", "shm", "smi"))]; self.until(self.T["b1"] + (hit[0] if hit else (5.0 if w == "sepp" else 9.5)) - .1); self.remove(m); self.add(h, m); self.play(swipe(h), run_time=.5)
        self.on("b2", "long", d=-.2); h3 = highlight(ti[0]); self.remove(ti); self.add(h3, ti); self.play(swipe(h3), run_time=.7)
        # ---- multiply, or keep and add
        self.until(self.T["b3"] - .25); self.out(); rows = []
        for yy, s, sp, vals, co in ((1.55, "multiply", "×0.9", [.9 ** k for k in range(7)], INK), (-1.55, "keep, and add", "×1", [1] * 7, GOLD)):
            X = np.linspace(-2.2, 6.0, 7); g = VGroup(label(s, -4.85, yy - .1, 32, co), *[Line(A(a + .42, yy), A(b - .42, yy), stroke_width=4, color=WIRE) for a, b in zip(X, X[1:])], *[pill(sp, A((a + b) / 2, yy + .62), co, co if co == GOLD else DIM, 18) for a, b in zip(X, X[1:])]); rows.append((g, [lamp(v, x, yy, .34) for v, x in zip(vals, X)]))
        rows[1][0].save_state(); rows[1][0].set_opacity(.22); self.play(FadeIn(rows[0][0], rows[1][0]), run_time=.35); self.play(LaggedStart(*[FadeIn(m) for m in rows[0][1]], lag_ratio=.3), run_time=1.4); self.on("b3", "keep", d=-.4); self.play(Restore(rows[1][0]), run_time=.35); self.play(LaggedStart(*[FadeIn(m) for m in rows[1][1]], lag_ratio=.3), run_time=1.4)
        # ---- a heap
        self.until(self.T["c1"] - .3); self.out(); ws = NUM["far"]["words"]; mem = RoundedRectangle(width=6.6, height=2.1, corner_radius=.25, stroke_color=INK, stroke_width=3, fill_color="#0D0F15", fill_opacity=1).move_to([0, -2.6, 0]); ml = label("memory", -4.6, -2.7, 34, SOFT); self.play(FadeIn(mem, ml), run_time=.35); rr = rng(3); seats, k = [], 0
        for row, (cnt, yy) in enumerate(((4, -3.1), (4, -2.25), (4, -1.4), (3, -.75), (1, .3))):
            g = VGroup(*[tile(s, size=31, h=.74) for s in ws[k:k + cnt]]).arrange(RIGHT, buff=.06).move_to([rr.uniform(-.15, .15), yy, 0]); k += cnt
            for m in g: seats.append((m, rr.uniform(-.10, .10)))
        self.play(LaggedStart(*[m.shift(UP * 8).rotate(a * (row_ := 1)).animate(rate_func=rush_into).shift(DOWN * 8) for m, a in seats], lag_ratio=.18), run_time=self.left("c1", "heap", d=.2, least=1.5))
        # ---- gates
        self.until(self.T["c2"] - .1); self.out(t=.35); yl, xi, xo, xm = -.9, -2.6, 2.6, 0; M = Line(A(-6.6, yl), A(6.6, yl), stroke_width=8, color=WIRE); L = lamp(.0, xm, yl, .75); L.set_z_index(5); ml = label("memory", 0, yl - 1.35, 30, SOFT); pi, po = Line(A(xi, 2.6), A(xi, yl), stroke_width=6, color=WIRE), Line(A(xo, yl), A(xo, 2.6), stroke_width=6, color=WIRE)
        gi, go = ValueTracker(0), ValueTracker(0); y1 = .85; v1, v2 = always_redraw(lambda: valve(xi, y1, gi.get_value())), always_redraw(lambda: valve(xo, y1, go.get_value())); self.play(FadeIn(M, L, ml, pi, po), run_time=.35); self.on("c2", "gates", d=-.3); self.play(FadeIn(v1, v2), run_time=.4); gt = label("gates", 0, .75, 40, GOLD); self.play(FadeIn(gt), run_time=.3)
        def number(tr, x): return always_redraw(lambda: label("open" if tr.get_value() > .5 else "shut", x, y1 - .1, 26, SOFT).set_opacity(min(1, abs(tr.get_value() - .5) * 2.6)))
        n1, n2 = number(gi, xi - 1.2), number(go, xo + 1.2); self.on("c2", "zero", d=-.2); self.add(n1, n2); self.play(gi.animate.set_value(1), go.animate.set_value(1), run_time=.6); self.on("c2", "itself", d=-.3); self.play(gi.animate.set_value(0), go.animate.set_value(0), run_time=.5)
        self.on("c3", "new", d=-.3); hi = label("lets words in", xi - 2.1, 2.1, 30, GOLD); t1 = tile("not", xi, 3.05, GOLD, 30); self.play(FadeOut(gt), FadeIn(hi), FadeIn(t1, shift=DOWN * .2), run_time=.35); self.play(gi.animate.set_value(1), run_time=.35); self.on("c3", "not", d=-.35); dot = glow_dot(A(xi, 2.4), .13, GOLD).set_z_index(6); self.play(FadeOut(t1, shift=DOWN * .5), FadeIn(dot), run_time=.25); self.play(dot.animate.move_to(A(xi, yl)), run_time=.35, rate_func=linear); self.play(dot.animate.move_to(A(xm, yl)), run_time=.3, rate_func=linear); L2 = lamp(1, xm, yl, .75).set_z_index(5); self.play(FadeOut(dot), FadeIn(L2), run_time=.2); self.remove(L)
        self.play(gi.animate.set_value(0), run_time=.25); t2 = tile("party", xi, 3.05, INK, 30); self.play(FadeIn(t2, shift=DOWN * .2), run_time=.2); d2 = glow_dot(A(xi, 2.4), .11).set_z_index(3); self.play(FadeOut(t2, shift=DOWN * .4), FadeIn(d2), run_time=.2); self.play(d2.animate.move_to(A(xi, y1 + .65)), run_time=.25, rate_func=linear); self.play(d2.animate.shift(UP * .5).set_opacity(0), run_time=.3)
        self.on("c4", "decides", d=-.2); ho = label("lets memory out", xo + 2.4, 2.1, 30, GOLD); self.play(FadeIn(ho), go.animate.set_value(1), run_time=.4); self.play(beam(Line(A(xm + .8, yl), A(xo, yl)), Line(A(xo, yl), A(xo, 3.2)), lag=.7), run_time=1.1); fm, x = VGroup(), 0
        for s, co in (("new", INK), ("=", INK), ("old", INK), ("+", INK), ("gate", GOLD), ("×", INK), ("word", INK)): m = typed([s], x, 0, 42, 0, co, "SEMIBOLD")[0]; fm.add(m); x += m.width + .24
        fm.move_to([0, -3.2, 0]); self.play(FadeIn(fm), run_time=.4)
        # ---- forget on purpose
        self.until(self.T["d1"] + .3); xf = -4.6; gf = ValueTracker(1); v3 = always_redraw(lambda: valve(xf, yl, 1 - gf.get_value())); self.play(FadeIn(v3), run_time=.4); hf = label("forget gate, 2000", xf, yl - 1.35, 30, GOLD); self.on("d1", "forget", d=-.2); self.play(FadeIn(hf), run_time=.3); self.play(gf.animate.set_value(0), run_time=.4); L3 = lamp(.12, xm, yl, .75).set_z_index(5); self.play(FadeOut(L2), FadeIn(L3), run_time=.45)
        self.on("d2", "multiplication", d=-.3); ff, x = VGroup(), 0
        for s, co in (("new", INK), ("=", INK), ("forget", GOLD), ("×", GOLD), ("old", INK), ("+", INK), ("gate", GOLD), ("×", INK), ("word", INK)): m = typed([s], x, 0, 42, 0, co, "SEMIBOLD")[0]; ff.add(m); x += m.width + .24
        ff.move_to([0, -3.2, 0]); self.play(FadeOut(fm), run_time=.15); self.play(FadeIn(ff), run_time=.35); self.on("d2", "close", d=-.3); L4 = lamp(1, xm, yl, .75).set_z_index(5); self.play(gf.animate.set_value(.94), FadeOut(L3), FadeIn(L4), run_time=.6); nr = label("close to 1", xf - .3, yl + .85, 28); self.play(FadeIn(nr), run_time=.3); self.play(beam(Line(A(-6.6, yl), A(6.6, yl))), run_time=1.6)
        # ---- a thousand steps
        self.until(self.T["e1"] - .3); self.out(); tk = VMobject(stroke_width=0, fill_color="#C9CDD6", fill_opacity=1); [tk.append_points(Rectangle(width=.0068, height=1.3).move_to([-6.4 + .0128 * k, .6, 0]).points) for k in range(1000)]; bl = VGroup(*[Line(A(6.4, -1.3), A(-6.4, -1.3), stroke_width=w, color="#FFFFFF", stroke_opacity=o) for w, o in ((70, .06), (46, .10), (26, .18), (10, 1))]); wt = label("blame", 5.6, -2.3, 32, SOFT); k1 = label("more than 1,000 steps, on artificial tasks", 0, 2.2, 40); self.play(FadeIn(tk, ct), run_time=.4); self.on("e1", "connect", d=-.3); self.play(FadeIn(wt), *[Create(b, rate_func=linear) for b in bl], run_time=1.6); self.play(FadeIn(k1), run_time=.3)
        self.until(self.T["e3"] - .3); self.out(); sc = cite("Sutskever, Vinyals & Le 2014"); en = strip(EN[::-1], 0, 2.6, 28, .12, center=True, color=GOLD); [t[1].set_color(INK) for t in en]; hd = label("Google's translator, built from LSTMs", 0, 1.35, 27, SOFT); self.play(FadeIn(en, hd, sc), run_time=.4); u = .28; bars = []
        for yy, s, v, co in ((.1, "forwards", 25.9, INK), (-1.2, "backwards", 30.6, GOLD)): n = label(s, 0, yy - .1, 28, co); n.shift(RIGHT * (-3.2 - n.get_right()[0])); b = Rectangle(width=u * v, height=.62, stroke_width=0, fill_color=co, fill_opacity=.95).move_to([-2.9, yy, 0], aligned_edge=LEFT); bars.append((n, b, label(str(v), -2.9 + u * v + .62, yy - .12, 32, co)))
        ax = label("translation score (BLEU)", 0, -2.5, 23, SOFT); self.play(*[FadeIn(b[0]) for b in bars], *[GrowFromEdge(b[1], LEFT) for b in bars], FadeIn(ax), run_time=1.1); self.play(*[FadeIn(b[2]) for b in bars], run_time=.3); self.until(END - .4); self.out(t=.4); print("animations:", self.renderer.num_plays)
