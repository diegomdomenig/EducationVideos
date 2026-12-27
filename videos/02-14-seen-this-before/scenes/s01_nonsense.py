"""2.14, scene 1: fifty tokens of nonsense, read twice."""
from kit import *

T = dict(a1=0.5, a2=7.4, b1=14.3, c1=22.8, d1=28.5, d2=36.4, e1=41.6, e2=48.3)
END = 53.4
MUSIC = [(0, .45), (14, .6), (22, .2), (26, .7), (40, .45)]
TOK = [t.strip() for t in LIST["tokens"]]; BITS = LIST["bits"]
Y0, UNIT = -2.35, .205


def wall(y=0., k=1.):
    g = VGroup(); r = np.random.default_rng(3)
    for j, s in enumerate(TOK):
        x, yy = (-5.94 + 1.32 * (j % 10)) * k, (2.6 - 1.3 * (j // 10)) * k + y; t = VGroup(RoundedRectangle(width=1.22 * k, height=1.0 * k, corner_radius=.13, stroke_color=INK, stroke_width=2.4, fill_color=PANEL, fill_opacity=1).move_to([x, yy, 0]), words(s, 21 * k * min(1, 7.4 / max(len(s), 1)), INK, "SEMIBOLD").move_to([x, yy, 0])); g.add(t)
    return g


class Nonsense(S):
    T, sid = T, "s01_nonsense"
    def construct(self):
        W = wall(); r = np.random.default_rng(5); order = r.permutation(50); start = [W[j].copy() for j in order]
        for m in start: m.shift(A(r.uniform(-1, 1), 5.5 + r.uniform(0, 2))).rotate(r.uniform(-1.6, 1.6))
        self.add(*start[:9]); [m.shift(DOWN * 4.0) for m in start[:9]]
        self.play(LaggedStart(*[Transform(m, W[j], path_arc=.5) for m, j in zip(start, order)], lag_ratio=.035), run_time=2.6); self.remove(*start); self.add(W)
        self.on("a1", "meaning", d=-.3); self.play(LaggedStart(*[pop(W[j], 1.18) for j in order[:26]], lag_ratio=.07), run_time=self.left("a2", d=-.2, least=1.2))

        # ---- the skyline: one stack per token
        c50 = 13.0 / 50
        def draw(m, c, v):
            p = c50 * (1 - .5 * v["half"]); x0 = -6.5
            if v["base"] > .01: rect(c, x0, Y0 - .05, 13.0, .03, "#5A6273", v["base"])
            skyline(c, BITS[:50], x0, p, Y0, UNIT, v["a"], v["n1"], fill=.84); skyline(c, BITS[50:], x0 + 50 * p, p, Y0, UNIT, v["a"], v["n2"], fill=.84)
            n = v["n2"] if v["n2"] > 0 else v["n1"]; n = min(n, 50)
            if v["scan"] > .01: X = x0 + p * (n + (50 if v["n2"] > 0 else 0)); g = cairo.LinearGradient(X - .7, 0, X, 0); g.add_color_stop_rgba(0, 1, .97, .85, 0); g.add_color_stop_rgba(1, 1, .97, .85, .30 * v["scan"]); c.set_source(g); c.rectangle(X - .7, Y0, .7, 5.3); c.fill()
        P = Painted(draw, half=0, base=0, a=1, n1=0, n2=0, scan=0); self.add(P)
        L = VGroup(*[words(s, 15, SOFT).rotate(PI / 2) for s in TOK]); [t.move_to([-6.5 + c50 * (j + .5), Y0 - .14 - t.height / 2, 0]) for j, t in enumerate(L)]
        self.play(*[ReplacementTransform(W[j], L[j]) for j in range(50)], P.to("base", 1), run_time=.9); ax = left_of("surprise per token, in bits", -6.5, 3.35, 26, SOFT); src = tag("GPT-2 small"); self.play(FadeIn(ax), FadeIn(src), P.to("scan", 1), run_time=.3)
        self.play(P.to("n1", 53), run_time=self.left("a2", "surprise", d=.6, least=1.5), rate_func=linear); y = Y0 + 15.6 * UNIT; yl = DashedLine(A(-6.5, y), A(6.5, y), color=INK, stroke_width=3, dash_length=.14).set_z_index(3); av = plate("on average 19 bricks", 4.35, 3.45, 32, GOLD); self.play(P.to("scan", 0), FadeIn(av, shift=UP * .1), run_time=.35)

        # ---- the same fifty again
        self.on("b1", "same", d=-.5); f1, f2 = label("first reading", -3.25, -3.0, 30, INK), label("second reading", 3.25, -3.0, 30, INK); L2 = L.copy(); self.play(P.to("half", 1), FadeOut(L), FadeOut(av), run_time=1.0); div = DashedLine(A(0, Y0), A(0, 3.0), color=EDGE, stroke_width=3); self.play(FadeIn(f1), FadeIn(f2), FadeIn(div), run_time=.4)
        q = label("?", 3.25, -.3, 190, GOLD, "BOLD"); self.on("b1", "much", d=-.2); self.play(FadeIn(q, scale=1.3), run_time=.4); self.play(q.animate(rate_func=there_and_back).scale(1.12), run_time=1.4)
        self.until(self.T["c1"] - 2.2); self.play(FadeOut(q), P.to("scan", 1), run_time=.3); self.play(P.to("n2", 7), run_time=1.0, rate_func=linear); self.play(P.to("n2", 53), run_time=2.2, rate_func=linear); self.play(P.to("scan", 0), run_time=.3)
        n1, n2 = plate("19", -3.25, 3.35, 46, GOLD), plate("0.3", 3.25, -1.15, 60, GOLD); self.on("c1", "third", d=-.5); self.play(FadeOut(ax), FadeIn(n1, scale=1.2), FadeIn(n2, scale=1.2), run_time=.4)

        # ---- not by peeking
        self.until(self.T["d1"] - .1); self.play(P.to("a", 0), P.to("base", 0), *[FadeOut(m) for m in (n1, n2, f1, f2, div, src)], run_time=.4); ws = "She poured water from the bottle".split(); g = strip(ws, -1.0, 46, .16, h=1.0); xs = [t.get_center()[0] for t in g]
        peek = VGroup(*[VGroup(*[ArcBetweenPoints(A(a + .12, -.42), A(b - .12, -.42), angle=-PI * .55, stroke_color=WARM, stroke_width=q, stroke_opacity=o) for q, o in ((20, .13), (8, 1.))]) for a, b in zip(xs, xs[1:])]); self.play(FadeIn(g, shift=UP * .2), run_time=.35); self.play(LaggedStart(*[Create(p) for p in peek], lag_ratio=.25), run_time=1.5)
        self.on("d1", "answers", d=-.2); red = label("reading the answers", 0, 1.7, 44, WRONG); self.play(FadeIn(red), run_time=.3); self.on("d1", "mask", d=-.3); night = VGroup(*[t[0].copy().set_fill("#0C0E14", .93).set_stroke("#3A4154") for t in g[1:]]).set_z_index(4); mk = label("mask on: only the past is lit", 0, 1.7, 44, INK)
        self.play(*[p.animate.set_opacity(0) for p in peek], FadeOut(red), LaggedStart(*[FadeIn(n) for n in reversed(night)], lag_ratio=.12), run_time=.8); self.play(FadeIn(mk), run_time=.3); self.until(self.T["d2"] - .1)
        W = wall(-.35, .93); self.play(*[FadeOut(m) for m in (g, night, mk, peek)], LaggedStart(*[FadeIn(t, scale=.8) for t in W], lag_ratio=.01), run_time=.8); dice = VGroup(RoundedRectangle(width=1.25, height=1.25, corner_radius=.2, stroke_color=GOLD, stroke_width=6, fill_color="#0E1017", fill_opacity=1), *[Dot(A(x, y), .1, color=GOLD) for x in (-.33, .33) for y in (-.33, 0, .33)]).set_z_index(8).move_to([-8.5, 1.5, 0])
        self.on("d2", "until", d=-.2); self.play(dice.animate(path_arc=-.8).move_to([0, -.3, 0]).rotate(-5.0), run_time=1.1); self.play(*[t.animate.set_opacity(.28) for t in W], FadeOut(dice, scale=1.4), run_time=.4)

        # ---- the title, then what we hold in our hands
        self.until(self.T["e1"] - .15); t1, t2 = label("Seen This Before", 0, .35, 84, INK, "BOLD"), label("Induction Heads", 0, -.75, 48, GOLD); band = Rectangle(width=14.4, height=2.9, stroke_width=0, fill_color=BG, fill_opacity=.88).move_to([0, .15, 0]); self.play(FadeIn(band), FadeIn(t1, shift=UP * .15), FadeIn(t2, shift=UP * .15), run_time=.5)
        self.on("e1", "something", d=-.1); hot = W[8]; self.play(hot.animate.set_opacity(1), hot[0].animate.set_stroke(GOLD, 5).set_fill(PANEL, 1), run_time=.4); self.on("e1", "work", d=-.2); far = W[3]; bm = arch(hot.get_x(), hot.get_top()[1] + .06, far.get_x(), hot.get_top()[1] + .06, 3.6, 7); self.play(Create(bm), far.animate.set_opacity(1), run_time=.6)
        self.until(self.T["e2"] - .1); self.play(*[FadeOut(m) for m in (band, t1, t2, W, bm)], run_time=.4); X = (-5.25, -1.75, 1.75, 5.25); rv = River(X[3], -1.6, 2.4, gold=False, w=.55); parts = Group(query(A(X[0] - .75, -.7), A(X[0] + .75, 1.2), ORANGE, 17, .55), key(A(X[1] - .75, -.7), A(X[1] + .75, 1.2), "#2CC4B6", 17, .55), block(X[2], .25, 1.05), rv); nm = [label(s, x, -2.45, 38, c) for s, x, c in zip(("query", "key", "value", "river"), X, (ORANGE, TEALTEXT, VIOLET, "#7FB0FF"))]
        self.play(LaggedStart(*[AnimationGroup(FadeIn(p, shift=UP * .3), FadeIn(n)) for p, n in zip(parts, nm)], lag_ratio=.35), run_time=1.6); self.on("e2", "hands", d=-.5); self.play(*[pop(p, 1.12) for p in parts[:3]], run_time=.7); self.close(END)
