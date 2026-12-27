"""2.14, scene 6: a machine of two layers, and the bump in the curve. Curves and maps are sketches after Olsson et al. 2022; the layer counts of the 34 models are the paper's."""
from kit import *

T = dict(a1=0.5, a2=14.1, b1=24.2, b2=33.3, c1=41.1, d1=49.0, e1=59.0)
END = 70.0
MUSIC = [(0, .45), (14, .5), (24, .4), (34, .75), (44, .5), (58, .6), (68, .3)]
sg = lambda t, m, s: 1 / (1 + np.exp(-(t - m) / s))
TT = np.linspace(0, 1, 160)
smooth_loss = lambda t: .16 + .84 * np.exp(-5.2 * t) - .05 * t
LOSS = lambda t: .30 + .70 * np.exp(-7.5 * t) - .20 * sg(t, .50, .022) - .05 * t + .012 * np.exp(-((t - .44) / .04) ** 2)          # falls, flattens, falls faster for a moment, goes on
HELP = lambda t: .10 + .22 * sg(t, .14, .05) + .56 * sg(t, .50, .024)


def axes(x, y, w, h, s, time=True): return VGroup(Line(A(x, y), A(x, y + h), color="#7C8496", stroke_width=3), Line(A(x, y), A(x + w, y), color="#7C8496", stroke_width=3), left_of(s, x + .15, y + h + .12, 28, SOFT), *([label("training", x + w - .75, y - .42, 25, SOFT)] if time else []))
def plot(f, x, y, w, h, color=INK, lw=8): return curve(x + w * TT, y + h * f(TT), color, lw)


def sharpen():
    """The same map from faint and scattered to a clear stripe."""
    m = finder_maps()[0]; r = np.random.default_rng(2); z = np.tril(r.random((101, 101)) ** 9) * .16; z[:, 0] = .45; return [z, m]


class Bump(S):
    T, sid = T, "s06_bump"
    def construct(self):
        # ---- twelve layers, then two
        big = tower(0, .1, 12, 7.0, 7.2); self.play(FadeIn(big), run_time=.4); bl = left_of("GPT-2 small", 4.0, 3.0, 32, SOFT); self.play(FadeIn(bl), run_time=.2); self.on("a1", "smaller", d=-.3); X, W = -2.5, 7.6; S2 = [RoundedRectangle(width=W, height=2.15, corner_radius=.22, stroke_color="#A9B0C4", stroke_width=4, fill_color="#1C202C", fill_opacity=1).move_to([X, y, 0]).set_z_index(-6) for y in (-1.15, 1.45)]
        self.play(big.animate.scale(.36).move_to([5.3, -.6, 0]).set_opacity(.55), bl.animate.scale(.85).move_to([5.3, 1.15, 0]), *[FadeIn(s, scale=.6) for s in S2], run_time=.8); who = VGroup(label("Elhage et al., 2021", 4.55, 3.25, 36, INK), label("Anthropic", 4.55, 2.7, 28, SOFT)); self.until(self.T["a1"] + 3.4); self.play(FadeIn(who), run_time=.4)
        wd = ("castle", "feather", "castle"); xs = (X - 2.5, X - .1, X + 2.5); C = [card(n, x, -3.12, 1.08) for n, x in zip(wd, xs)]; self.play(*[FadeIn(c, shift=UP * .3) for c in C], run_time=.4); R = [River(x, -2.42, 2.9, gold=False, seed=k + 3, w=.3) for k, x in enumerate(xs)]; self.play(*[FadeIn(r) for r in R], run_time=.5); self.on("a1", "two", d=-.2); self.play(*[pop(s, 1.04) for s in S2], run_time=.6)
        rm = [VGroup(RoundedRectangle(width=1.0, height=.6, corner_radius=.1, stroke_color="#8D95A9", stroke_width=3, fill_color="#5A6273", fill_opacity=1), label("MLP", 0, -.09, 24, INK)).move_to([x + .72, y + .55, 0]) for y in (-1.15, 1.45) for x in xs]; self.on("a1", "nothing", d=-.6); self.play(*[FadeIn(r) for r in rm], run_time=.3); self.on("a1", "attention", d=-.4); self.play(*[r.animate.shift(RIGHT * .5).set_opacity(0) for r in rm], run_time=.6); self.remove(*rm); self.on("a1", "end", 1, d=-.3); self.play(*[r.to("bright", 1.5) for r in R], run_time=.5); self.play(*[r.to("bright", 0) for r in R], run_time=.7)
        # ---- two steps, read out of the weights
        self.on("a2", "two", d=-.2); h1 = hop(xs[1] - .1, xs[0] + .1, -1.45, .4, w=9); self.play(Create(h1), run_time=.5); N = note("castle", xs[1] + 1.0, -1.35, .9, GOLD); self.play(FadeIn(N, shift=RIGHT * .3), run_time=.3); self.play(N.animate.shift(UP * 2.35), run_time=.5); b2 = arch(xs[2] - .05, 1.25, xs[1] + 1.0, 1.55, 2.4, 10); self.play(Create(b2), run_time=.5); nm = plate("induction head", 4.75, 1.95, 38, GOLD); ln = Line(A(1.35, 1.95), A(3.05, 1.95), color=GOLD, stroke_width=4); self.on("a2", "induction", 1, d=-.4); self.play(FadeIn(nm, scale=1.15), Create(ln), FadeOut(bl), FadeOut(big), run_time=.4)
        self.on("a2", "followed", d=-.6); p = [card("castle", 3.85, .35, 1.15), card("feather", 5.75, .35, 1.15)]; q = [card("castle", 3.85, -1.75, 1.15), card("feather", 5.75, -1.75, 1.15, GOLD)]; ar = lambda y, c: Arrow(A(4.5, y), A(5.1, y), buff=0, color=c, stroke_width=7, tip_length=.2); self.play(FadeIn(p[0]), FadeIn(ar(.35, INK)), FadeIn(p[1]), run_time=.4); self.on("a2", "probably", d=-.3); self.play(FadeIn(q[0]), run_time=.25); self.play(FadeIn(ar(-1.75, GOLD)), FadeIn(q[1], shift=RIGHT * .3), run_time=.4)

        # ---- thirty-four models
        self.until(self.T["b1"] - .1); everything_out(self, t=.35); wh = VGroup(label("Olsson et al., 2022", 0, 3.3, 38, INK)); r = np.random.default_rng(7); deep = sorted([1, 2, 3, 4, 5, 6] * 4 + [1, 1, 2, 2] + [4, 6, 10, 16, 24, 40]); TW = [tower(-6.2 + .775 * (k % 17), (.55 if k < 17 else -2.95) + .55 + .032 * min(n, 40), n, .62, .24 + .074 * min(n, 40), gap=.25, sw=1.5 if n > 12 else 2.4) for k, n in enumerate(deep)]; [t.shift(UP * ((.7 if k < 17 else -3.3) - t.get_bottom()[1])) for k, t in enumerate(TW)]
        real = tag("layer counts from the paper’s Model Analysis Table"); self.play(FadeIn(wh), FadeIn(real), run_time=.3); self.play(LaggedStart(*[FadeIn(t, shift=UP * .3) for t in TW], lag_ratio=.08), run_time=self.left("b1", "models", least=2.)); self.on("b1", "training", d=-.3); self.play(LaggedStart(*[t.animate(rate_func=there_and_back).set_stroke(GOLD) for t in TW], lag_ratio=.03), run_time=1.2)
        self.on("b1", "shape", d=-.6); src = tag("sketch after Olsson et al. 2022"); x, y, w, h = -5.9, -2.9, 11.8, 5.6; ax = axes(x, y, w, h, "surprise"); self.play(*[FadeOut(t) for t in TW], FadeOut(real), FadeIn(ax), FadeIn(src), run_time=.5)
        f = plot(LOSS, x, y, w, h * .96); dot = Dot(f.get_start(), .13, color=GOLD).set_z_index(8); u = ValueTracker(0.); full = f.copy(); part = redraw(lambda: VGroup(curve(x + w * TT * u.get_value(), y + h * .96 * LOSS(TT * u.get_value()), INK, 8))); dot.add_updater(lambda d: d.move_to(A(x + w * u.get_value(), y + h * .96 * LOSS(u.get_value())))); self.add(part, dot)
        self.until(self.T["b2"]); self.play(u.animate.set_value(.30), run_time=self.left("b2", "level", least=.8), rate_func=linear); self.play(u.animate.set_value(.46), run_time=self.left("b2", "suddenly", least=.8), rate_func=linear); self.play(u.animate.set_value(.57), run_time=1.0, rate_func=linear); self.play(u.animate.set_value(1), run_time=1.1, rate_func=smooth); part.clear_updaters(); ex = x + w * .485; ey = y + h * .96 * LOSS(.44); a = Arrow(A(ex + 1.5, ey + 1.6), A(ex + .1, ey + .18), buff=0, color=GOLD, stroke_width=8, tip_length=.28); bt = left_of("the bump", ex + 1.7, ey + 1.6, 46, GOLD); self.on("b2", "bump", d=-.3); self.play(GrowArrow(a), FadeIn(bt), run_time=.4)

        # ---- what happens in the window
        self.until(self.T["c1"] - .1); x2, w2 = -6.2, 6.6; self.play(*[FadeOut(o) for o in (a, bt, part, ax, dot, wh)], run_time=.3); a1, a2 = axes(x2, .75, w2, 2.45, "surprise", False), axes(x2, -3.1, w2, 2.75, "help from a long text"); win = Rectangle(width=w2 * .11, height=6.55, stroke_width=0, fill_color=GOLD, fill_opacity=.17).move_to([x2 + w2 * .505, .17, 0]); f1 = plot(LOSS, x2, .75, w2, 2.4); mp = Attn(sharpen(), 3.75, -.05, 5.7); st = label("the long stripes", 3.75, 3.15, 32, SOFT); self.play(FadeIn(a1), FadeIn(f1), FadeIn(mp), FadeIn(a2), run_time=.35); self.play(FadeIn(win), run_time=.3); self.on("c1", "stripes", d=-.4); self.play(mp.to("mix", 1), FadeIn(st), run_time=1.0)
        f2 = plot(HELP, x2, -3.1, w2, 2.7, GOLD); self.on("c1", "window", 2, d=-.2); self.play(Create(f2), run_time=2.0, rate_func=linear); d1, d2 = (DashedLine(A(x2 + w2 * p, -3.1 + 2.7 * HELP(p)), A(x2 + w2 * .85, -3.1 + 2.7 * HELP(p)), color=INK, stroke_width=3) for p in (.42, .60)); self.on("c1", "doubles", d=-.6); up = Arrow(A(x2 + w2 * .82, -3.1 + 2.7 * HELP(.42)), A(x2 + w2 * .82, -3.1 + 2.7 * HELP(.60)), buff=0, color=INK, stroke_width=7, tip_length=.22); self.play(Create(d1), GrowArrow(up), run_time=.5)

        # ---- more than one layer, and just one
        self.until(self.T["d1"] - .05); self.play(*[FadeOut(o) for o in (a1, a2, f1, f2, win, mp, st, d1, up)], run_time=.3); L = []
        for k, n in enumerate((2, 3, 6)): xx = -6.3 + 4.5 * k; L += [tower(xx + 1.7, 2.35, n, 1.7, .5 + .3 * n ** .8), axes(xx, -2.5, 3.6, 3.1, "", False), plot(LOSS, xx, -2.5, 3.6, 3.0, INK, 7), label(f"{n} layers", xx + 1.8, -3.15, 30, SOFT)]
        self.play(LaggedStart(*[AnimationGroup(FadeIn(L[4 * k]), FadeIn(L[4 * k + 1]), FadeIn(L[4 * k + 3])) for k in range(3)], lag_ratio=.3), run_time=.7); self.play(*[Create(L[4 * k + 2]) for k in range(3)], run_time=1.1); rg = [Circle(.42, stroke_color=GOLD, stroke_width=6).move_to([-6.3 + 4.5 * k + 3.6 * .49, -2.5 + 3.0 * LOSS(.49), 0]) for k in range(3)]; self.play(*[Create(c) for c in rg], run_time=.3)
        self.on("d1", "single", d=-.4); xx, T1 = -.2, tower(-3.9, .55, 1, 5.0, 2.3); a1 = axes(xx + .3, -2.6, 6.2, 5.0, "surprise"); f1 = plot(smooth_loss, xx + .3, -2.6, 6.2, 4.9, INK, 8); self.play(*[FadeOut(o) for o in (*L, *rg)], FadeIn(T1), FadeIn(a1), FadeIn(cap := label("1 layer", -3.9, -1.3, 34, SOFT)), run_time=.35); self.play(Create(f1), run_time=.9); self.on("d1", "no", 1, d=-.1); nb = label("no bump", 3.5, 1.1, 44, SOFT); self.play(FadeIn(nb), run_time=.25)
        self.on("d1", "second", d=-.5); gh = DashedVMobject(tower(-3.9, 2.75, 1, 5.0, 1.75)[0].set_fill(opacity=0).set_stroke("#7C8496"), 50); n0 = note("castle", -3.9, .55, 1.3, GOLD); self.play(Create(gh), FadeIn(n0), run_time=.5); self.on("d1", "read", d=-.3); q = label("?", -3.9, 2.45, 80, WRONG, "BOLD"); self.play(n0.animate(rate_func=there_and_back).shift(UP * .5), FadeIn(q, scale=1.3), run_time=.8)

        # ---- the notes for free
        self.until(self.T["e1"] - .1); self.play(*[FadeOut(o) for o in (gh, q, n0, nb, f1, a1)], run_time=.3); cs = [card(n, x, -1.65, 1.2) for n, x in zip(wd, (-5.7, -3.9, -2.1))]; mp = Attn(sharpen(), 3.7, .1, 6.2); big1 = tower(-3.9, .72, 1, 5.4, 3.9); self.play(*[FadeIn(c) for c in cs], cap.animate.move_to([-3.9, -2.95, 0]), Transform(T1, big1), FadeIn(mp), run_time=.4); ks = [key(A(x, -.55), A(x, .45), "#2CC4B6", 14, .42) for x in (-5.7, -3.9)]; ky = [label(s, x, .72, 32, TEALTEXT) for s, x in zip(("castle", "feather"), (-5.7, -3.9))]; self.on("e1", "key", 1, d=-.3); self.play(*[GrowArrow(k) if isinstance(k, Arrow) else FadeIn(k, shift=UP * .3) for k in ks], *[FadeIn(t) for t in ky], run_time=.4)
        self.on("e1", "borrow", d=-.2); ghost = ky[0].copy(); lend = label("castle", -3.9, 1.22, 32, GOLD); self.play(ghost.animate(path_arc=-1.2).move_to(lend), run_time=.7); self.play(FadeOut(ghost), FadeIn(lend), run_time=.15); self.on("e1", "handing", d=-.2); self.play(pop(lend, 1.3), run_time=.8); self.on("e1", "learned", d=-.5); bm = arch(-2.1, -.95, -3.2, 1.35, 2.0, 9); self.play(Create(bm), mp.to("mix", 1), T1[0].animate.set_stroke(GOLD, 6), run_time=1.0); self.close(END)
