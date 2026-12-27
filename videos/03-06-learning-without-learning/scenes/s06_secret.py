"""3.6, scene 6: is the pointing a hidden training run? Exact for a simplified layer on small puzzles; an open hypothesis for language models."""
from kit import *

T = dict(a1=0.6, b1=14.7, b2=25.8, c1=32.1, d1=38.8, e1=52.4)
END = 63.0
MUSIC = [(0, .35), (13, .55), (26, .75), (33, .4), (40, .35), (54, .5), (64, .4)]
PX = np.array([-2.2, -1.5, -.9, -.2, .5, 1.1, 1.8, 2.3]); PY = .78 * PX + .35 + np.array([.18, -.22, .12, .2, -.2, .1, -.16, .12])


def descent(steps, rate, extra=0.):
    """Real gradient descent on the slope and height of the line through the points. extra > 0 adds momentum, a faster recipe of the same kind."""
    w, b, vw, vb, out = -.75, -.9, 0., 0., [(-.75, -.9)]
    for _ in range(steps): e = w * PX + b - PY; vw, vb = extra * vw - rate * (e * PX).mean(), extra * vb - rate * e.mean(); w, b = w + vw, b + vb; out.append((w, b))
    return out


class Secret(S):
    T, sid = T, "s06_secret"
    def construct(self):
        # ---- the puzzle
        ox, oy, sc = 2.5, .25, 1.15; P = lambda x, y: A(ox + sc * x, oy + sc * y); tl = tower(-4.6, .1, 1, 3.0, 1.1); rv = [River(-5.5 + .45 * k, -3.0, 3.3, gold=k == 4, w=.26, seed=30 + k, level=0.) for k in range(5)]
        self.add(*rv); self.play(*[r.to("level", .7) for r in rv], run_time=.8); self.on("a1", "2022", d=-.2); src = cite("von Oswald et al. 2022"); self.play(FadeIn(src), run_time=.3); self.on("a1", "small", d=-.4); T4 = tower(-4.6, .15, 4, 3.0, 4.4); self.play(LaggedStart(*[FadeIn(t, shift=UP * .2) for t in T4], lag_ratio=.15), run_time=.7)
        self.on("a1", "puzzle", d=-.4); ax = VGroup(Line(P(-3.1, -2.75), P(3.3, -2.75), color=EDGE, stroke_width=3), Line(P(-3.1, -2.75), P(-3.1, 2.75), color=EDGE, stroke_width=3)); dots = [glow_dot(P(x, y), .1, INK) for x, y in zip(PX, PY)]; ill = tag(); self.play(FadeIn(ax), FadeIn(ill), run_time=.3); self.play(LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=.12), run_time=.9)
        w, b = ValueTracker(-.75), ValueTracker(-.9)
        def line(w_, b_, c, sw):
            xs = [x for x in np.linspace(-3.0, 3.2, 90) if -2.7 < w_ * x + b_ < 2.75]; return Line(P(xs[0], w_ * xs[0] + b_), P(xs[-1], w_ * xs[-1] + b_), color=c, stroke_width=sw)
        L = redraw(lambda: line(w.get_value(), b.get_value(), GOLD, 8)); gaps = redraw(lambda: VGroup(*[Line(P(x, y), P(x, w.get_value() * x + b.get_value()), color=WRONG, stroke_width=4, stroke_opacity=.8) for x, y in zip(PX, PY)]).set_z_index(-1)); self.on("a1", "line", d=-.3); self.play(FadeIn(L), FadeIn(gaps), run_time=.4)
        self.play(w.animate(rate_func=there_and_back).set_value(-.35), run_time=1.2)
        # ---- one layer, one step
        self.on("b1", "layer", d=-.3); lay = label("simplified layer", -4.6, T4[0].get_y() - .1, 27, INK).set_z_index(8); ring = T4[0].copy().set_stroke(GOLD, 7).set_fill(opacity=0).set_z_index(7); self.play(FadeIn(lay), Create(ring), run_time=.5); st = descent(4, .33); st2 = plate("one step of gradient descent", ox + .1, 3.5, 30, GOLD); self.on("b1", "one", d=-.2); self.play(FadeIn(st2, shift=DOWN * .1), run_time=.3)
        old = line(*st[0], SOFT, 3).set_opacity(.4); self.add(old); self.play(w.animate.set_value(st[1][0]), b.animate.set_value(st[1][1]), T4[0].animate.set_fill("#4A3F20"), run_time=1.1); self.on("b1", "tiny", d=-.2); self.play(LaggedStart(*[pop(t, 1.06) for t in T4], lag_ratio=.2), run_time=1.2)
        self.on("b1", "weights", d=-.3); wt = label("weights", -4.6, -3.45, 29, SOFT); self.play(FadeIn(wt), *[t.animate.set_stroke(opacity=.4) for t in T4], run_time=.4); self.on("b1", "rivers", d=-.3); wr = label("rivers", -4.6, -3.45, 32, "#7FB2FF", "BOLD"); self.play(ReplacementTransform(wt, wr), *[r.to("bright", 1) for r in rv], *[r.to("level", 1) for r in rv], run_time=.5)
        # ---- several layers
        self.until(self.T["b2"] - .1); q = descent(4, .42, .38); g_w, g_b = ValueTracker(st[1][0]), ValueTracker(st[1][1]); G = redraw(lambda: line(g_w.get_value(), g_b.get_value(), SOFT, 5)); self.add(G); n1, n2 = left_of("several layers", 1.05, -2.35, 27, GOLD), left_of("plain gradient descent", 1.05, -2.77, 27, SOFT); n0 = VGroup(Line(A(.35, -2.25), A(.85, -2.25), color=GOLD, stroke_width=8), Line(A(.35, -2.67), A(.85, -2.67), color=SOFT, stroke_width=5)); self.play(FadeOut(old), FadeOut(st2), FadeOut(ring), FadeOut(lay), FadeIn(n1), FadeIn(n2), FadeIn(n0), *[t.animate.set_stroke(opacity=1) for t in T4], run_time=.35)
        for k in (2, 3, 4): self.play(w.animate.set_value(q[k][0]), b.animate.set_value(q[k][1]), g_w.animate.set_value(st[k][0]), g_b.animate.set_value(st[k][1]), T4[k - 1].animate.set_fill("#4A3F20"), run_time=.95)
        # ---- and a real one?
        self.until(self.T["c1"] - .1); [m.clear_updaters() for m in (L, gaps, G)]; tiny = Group(T4, *dots, L, gaps, G, ax); self.play(*[FadeOut(m) for m in (L, gaps, G, ax, *dots, n0, n1, n2, wr, *rv, ill, src)], T4.animate.scale(.38).move_to([-5.2, -1.6, 0]), run_time=.5); mini = VGroup(*[Dot(A(-5.55 + .1 * k, -.35 + .075 * k + .06 * (-1) ** k), .045, color=INK) for k in range(8)], Line(A(-5.65, -.42), A(-4.75, .24), color=GOLD, stroke_width=4)); self.play(FadeIn(mini), run_time=.25)
        self.on("c1", "language", d=-.5); W = Wall(3.0, .1, 7.0, 6.6, .125, 4, 0.); self.add(W); wf = RoundedRectangle(width=7.2, height=6.8, corner_radius=.15, stroke_color=EDGE, stroke_width=3).move_to([3.0, .1, 0]); pg = VGroup(*[sheet(.62, .8).move_to([.3 + .9 * (k % 7), 2.6 - 1.25 * (k // 7), 0]) for k in range(35)]).set_opacity(.16); self.play(W.to("level", .8), FadeIn(wf), run_time=.6); eq = label("= ?", -2.35, -1.05, 90, GOLD, "BOLD"); self.play(FadeIn(eq, scale=1.4), run_time=.35); self.on("c1", "web", d=-.4); self.play(LaggedStart(*[FadeIn(p, shift=DOWN * .3) for p in pg], lag_ratio=.02), run_time=.8)
        # ---- shuffle
        self.until(self.T["d1"] - .1); self.play(*[FadeOut(m) for m in (W, wf, pg, eq, T4, mini)], run_time=.4); src = cite("after Shen et al. 2023"); ill = tag(); C = ["#FF9F43", "#1FA59A", "#C39BFF", "#EE86CF"]; ys = [2.45, 1.55, .65, -.25]; X = (-5.1, 1.75); card = lambda k, x, y: VGroup(cell(k, x, y, .72).set_z_index(1), Dot(A(x + .85, y), .13, color=C[k]).set_z_index(2)); K = [[card(k, x, ys[k]) for k in range(4)] for x in X]; tt = [label("gradient descent", -3.6, 3.3, 34, INK), label("the model with a prompt", 3.45, 3.3, 34, INK)]; mid = Line(A(0, 3.5), A(0, -3.2), color=EDGE, stroke_width=2)
        self.play(FadeIn(src), FadeIn(ill), FadeIn(mid), *[FadeIn(t) for t in tt], *[FadeIn(c) for q_ in K for c in q_], run_time=.5); vec = [(1.5, .5), (.3, 1.3), (1.2, -.5), (-.2, .9)]; o = A(-2.7, .75); ar = [arrow(o, o + A(*v), C[k], 6, .24) for k, v in enumerate(vec)]; self.on("d1", "averages", d=-.3); self.play(LaggedStart(*[FadeIn(a) for a in ar], lag_ratio=.15), run_time=.7); mean = arrow(o, o + 1.9 * A(*np.mean(vec, 0)), GOLD, 13, .42).set_z_index(3); self.play(*[a.animate.set_opacity(.4) for a in ar], FadeIn(mean), run_time=.5)
        h = [ValueTracker(v) for v in (.62, .25, .13)]; y0 = -.35; bx = [4.0, 5.0, 6.0]; B = redraw(lambda: VGroup(*[Rectangle(width=.7, height=3.1 * h[k].get_value(), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([bx[k], y0 + 1.55 * h[k].get_value(), 0]) for k in range(3)])); bl = Line(A(3.5, y0), A(6.5, y0), color=EDGE, stroke_width=3); self.play(FadeIn(B), FadeIn(bl), run_time=.3)
        def shuffle(side, order, extra=(), t=.8): return [K[side][k].animate(path_arc=.9 * (-1) ** k).set_y(ys[order[k]]) for k in range(4)] + list(extra)
        no = [label("no difference", -3.6, -2.0, 40, GOLD, "BOLD"), label("the answers shift", 3.45, -2.0, 40, GOLD, "BOLD")]; self.on("d1", "order", d=-.4); self.play(*shuffle(0, (2, 0, 3, 1)), run_time=.7); self.play(*shuffle(0, (3, 1, 0, 2)), FadeIn(no[0]), pop(mean, 1.06), run_time=.6)
        self.on("d1", "shuffle", d=-.3); self.play(*shuffle(1, (2, 0, 3, 1), [h[0].animate.set_value(.34), h[1].animate.set_value(.55), h[2].animate.set_value(.11)]), run_time=.8); self.play(*shuffle(1, (3, 1, 0, 2), [h[0].animate.set_value(.50), h[1].animate.set_value(.16), h[2].animate.set_value(.34)]), FadeIn(no[1]), run_time=.8)
        # ---- open
        self.until(self.T["e1"] - .1); B.clear_updaters(); self.play(*[FadeOut(m) for q_ in K for m in q_], *[FadeOut(m) for m in (*ar, mean, B, bl, *no, *tt)], run_time=.35); y0, H = -1.3, 3.6; base = [.45, .33, .22]; new = ([.72, .16, .12], [.38, .17, .45]); hh = [[ValueTracker(v) for v in base] for _ in X]; cx = (-3.5, 3.5)
        bars = redraw(lambda: VGroup(*[Rectangle(width=1.05, height=H * hh[s][k].get_value(), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([cx[s] + 1.45 * (k - 1), y0 + H / 2 * hh[s][k].get_value(), 0]) for s in (0, 1) for k in range(3)])); gh = VGroup(*[DashedLine(A(cx[s] + 1.45 * (k - 1) - .62, y0 + H * base[k]), A(cx[s] + 1.45 * (k - 1) + .62, y0 + H * base[k]), color=SOFT, stroke_width=3) for s in (0, 1) for k in range(3)]); bl = VGroup(*[Line(A(x - 2.3, y0), A(x + 2.3, y0), color=EDGE, stroke_width=3) for x in cx]); tt = [label("trained on the examples", cx[0], 2.75, 32, INK), label("examples in the prompt", cx[1], 2.75, 32, INK)]
        self.play(FadeIn(bars), FadeIn(gh), FadeIn(bl), *[FadeIn(t) for t in tt], run_time=.35); self.on("e1", "train", d=-.1); self.play(*[hh[0][k].animate.set_value(new[0][k]) for k in range(3)], run_time=.8); self.on("e1", "another", d=-.5); self.play(*[hh[1][k].animate.set_value(new[1][k]) for k in range(3)], run_time=.8); self.on("e1", "open", d=-.2); oh = plate("an open hypothesis", 0, -2.35, 50, GOLD, GOLD); self.play(FadeIn(oh, scale=1.2), run_time=.4); self.close(END)
