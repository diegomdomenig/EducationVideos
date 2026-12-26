"""2.4, scene 4: one query stirs two answers together. Two heads keep them apart, and twelve cost no more than one."""
from kit import *

T = dict(a1=0.4, a2=4.6, b1=11.5, b2=15.1, c1=20.6, c2=26.6, c3=31.3, d1=36.4, d2=39.8, d3=45.9, d4=50.3, d5=56.0, e1=61.8, f1=67.1, f2=70.1, f3=75.9)
END = 81.5
MUSIC = [(0, .4), (22, .5), (34, .2), (38, .6), (60, .5), (76, .6), (88, .4)]
WALK = np.random.default_rng(1045).normal(size=768)


class ManyHeads(TimedScene):
    def construct(self):
        w = cues("s04_heads", T); S = strip(SENT, -2.75, gold=(12,)); xs = [t.get_x() for t in S]; y = -2.42; ill = tag(); asks = xs[12]
        self.add(S, ill); some = VGroup(*[beam(asks, xs[k], y, v) for k, v in ((1, .16), (2, .10), (5, .2), (8, .22), (11, .3))]); self.play(LaggedStart(*[Create(b) for b in some], lag_ratio=.25), run_time=1.8)
        p = ValueTracker(0.); two = redraw(lambda: VGroup(beam(asks, xs[11], y, 1 - .5 * p.get_value(), lift=1.1), *([beam(asks, xs[1], y, .5 * p.get_value())] if p.get_value() > .01 else []))); self.until(w("a2", "talking", d=-.2)); self.play(FadeOut(some), run_time=.3); self.play(FadeIn(two), S[11][0].animate.set_stroke(WARM, 3.5), run_time=.4); self.until(w("a2", "going", d=-.3)); self.play(p.animate.set_value(1), S[1][0].animate.set_stroke(WARM, 3.5), run_time=1.1)
        hl = VGroup(label("50%", xs[11] - 1.0, -1.75, 28, WARM), label("50%", xs[1] + 2.6, .75, 28, WARM)); self.until(w("b1", "half", d=-.1)); self.play(FadeIn(hl), run_time=.4)
        # ---- stirred together
        va, vb = np.array([.95, .1, .75, .08, .1, .6]), np.array([.1, .85, .1, .95, .5, .06]); col = lambda v, x: VGroup(*[RoundedRectangle(width=.62, height=.30, corner_radius=.05, stroke_color=VIOLET, stroke_width=1.6, fill_color=mixc(PANEL, VIOLET, .06 + .9 * q), fill_opacity=1).move_to([x, 3.05 - .35 * k, 0]) for k, q in enumerate(v)])
        a, b, m = col(va, 2.2), col(vb, 3.5), col((va + vb) / 2, 5.7); cap = VGroup(label("poured", 2.2, .82, 22, VIOLET), label("cup", 3.5, .82, 22, VIOLET), label("one list", 5.7, .82, 22, VIOLET))
        k1, k2 = block(xs[1], y + .25), block(xs[11], y + .25); self.until(T["b2"] - .1); self.play(FadeIn(k1), FadeIn(k2), run_time=.25); L = abs(asks - xs[1]); path = lambda x0, lift: CubicBezier(A(x0, y), A(x0 + (asks - x0) * .12, y + lift), A(x0 + (asks - x0) * .88, y + lift), A(asks, y)); self.play(FadeIn(a), FadeIn(b), FadeIn(cap[:2]), run_time=.3)
        self.play(MoveAlongPath(k1, path(xs[1], .55 + .33 * L)), MoveAlongPath(k2, path(xs[11], 1.1)), FadeOut(hl), run_time=1.0); self.play(FadeOut(k1), FadeOut(k2), run_time=.15); self.play(*[Transform(u, m.copy().set_opacity(.5)) for u in (a, b)], FadeOut(cap[:2]), run_time=.7); self.play(FadeIn(m), FadeIn(cap[2]), run_time=.25); self.remove(a, b)
        self.until(w("b2", "microphone", d=-.2)); self.play(m.animate(rate_func=there_and_back).scale(1.12), run_time=.7)
        # ---- two lookups
        self.until(T["c1"] - .15); self.play(FadeOut(m), FadeOut(cap[2]), FadeOut(two), run_time=.35); rows = (2.75, 1.05)
        def head(r, v, src, says_): return VGroup(query(A(-6.2, r - .3), A(-5.35, r + .3)), *[table(-4.2 + 1.55 * i, r, 1.2, 1.1, c, 6, 6, 10 * int(r * 4) + i) for i, c in enumerate((ORANGE, TEAL, VIOLET))]), VGroup(key_arrow(A(-.25, r), A(.55, r)), VGroup(*[RoundedRectangle(width=.32, height=.62, corner_radius=.05, stroke_color=VIOLET, stroke_width=1.6, fill_color=mixc(PANEL, VIOLET, .06 + .9 * q), fill_opacity=1).move_to([1.15 + .37 * i, r, 0]) for i, q in enumerate(v)]), typed([says_], 3.5, r - .1, 27, 0, VIOLET)[0])
        (h1, o1), (h2, o2) = head(rows[0], vb, 11, "about the cup"), head(rows[1], va, 1, "about the pouring"); self.play(FadeIn(h1[0]), run_time=.25); self.until(w("c1", "two", d=-.1)); self.play(TransformFromCopy(h1[0], h2[0]), run_time=.6)
        self.until(w("c1", "tables", d=-.1)); self.play(FadeIn(h1[1:]), FadeIn(h2[1:]), run_time=.4); nm = VGroup(*[VGroup(*[label(s, -4.2 + 1.55 * i, 1.78, 20, c) for i, (s, c) in enumerate((("queries", ORANGE), ("keys", TEALTEXT), ("values", VIOLET)))])]); self.until(w("c1", "queries", d=-.1)); self.play(LaggedStart(*[FadeIn(q) for q in nm[0]], lag_ratio=.6), run_time=1.1)
        b1, b2 = beam(asks, xs[11], y, 1., lift=1.1), beam(asks, xs[1], y, 1., lift=2.9); self.play(FadeIn(b1), FadeIn(b2), FadeIn(o1), FadeIn(o2), run_time=.5); self.until(w("c2", "head", d=-.2)); tags = VGroup(*[label(f"head {i + 1}", 2.1, r + .48, 26, GOLD) for i, r in enumerate(rows)]); self.play(FadeIn(tags), run_time=.35)
        self.until(w("c2", "well", d=-.1)); self.play(*[FadeOut(q) for q in (o1, o2, nm, tags, b1, b2, h1[0], h2[0], S, ill)], run_time=.35); dozen = VGroup(*[VGroup(*[table(-5.2 + 2.08 * (k % 6) + (i - 1) * .58, 1.0 - 2.0 * (k // 6), .5, 1.1, c, 6, 3, 40 * k + i) for i, c in enumerate((ORANGE, TEAL, VIOLET))]) for k in range(12)])
        self.play(Transform(h1[1:], dozen[0]), Transform(h2[1:], dozen[1]), LaggedStart(*[FadeIn(q, scale=.8) for q in dozen[2:]], lag_ratio=.07), run_time=1.0); q = label("12 × the cost?", 0, -2.85, 44, GOLD); self.until(w("c3", "times", d=-.2)); self.play(FadeIn(q, shift=UP * .1), run_time=.4)
        # ---- one long walk, cut into twelve
        self.until(T["d2"] - .2); everything_out(self, t=.4); src = tag("random numbers"); X = lambda t: -6.4 + 12.8 * t / 768; y0, u = -1.15, .118; c = np.r_[0, np.cumsum(WALK)]; sq = lambda i, n: np.arange(i * 64, i * 64 + n + 1)
        base = Line(A(-6.4, y0), A(6.4, y0), stroke_width=2, color="#4A5268"); d = ValueTracker(0); head_ = label("one lookup, lists of 768 numbers", 0, 3.25, 30, INK); LW = lambda: polyline([(X(t), y0 + u * v) for t, v in zip(range(int(d.get_value()) + 2), c)], GOLD, 3.6); lw = redraw(lambda: VGroup(LW())); self.play(FadeIn(base), FadeIn(head_), FadeIn(src), run_time=.3); self.add(lw); self.play(d.animate.set_value(766), run_time=3.2, rate_func=linear)
        bar = VGroup(Rectangle(width=12.8, height=.16, stroke_width=0, fill_color=SOFT, fill_opacity=.9).move_to([0, -3.0, 0]), label("768 multiplications", 0, -3.5, 24, SOFT)); tot = VGroup(glow_dot(A(X(768), y0 + u * c[-1]), .11, GOLD), label("one total", 5.55, y0 + u * c[-1] + .35, 25, GOLD)); self.play(FadeIn(tot), run_time=.3)
        cuts = VGroup(*[DashedLine(A(X(64 * k), -2.75), A(X(64 * k), 2.85), dash_length=.12, stroke_width=2.5, color=INK) for k in range(1, 12)]); self.until(w("d3", "pieces", d=-.6)); self.play(FadeOut(tot[1]), LaggedStart(*[Create(k) for k in cuts], lag_ratio=.1), run_time=1.2); lw.clear_updaters()
        drop = ValueTracker(0.); gap = .10
        def pieces():
            f = drop.get_value(); g = VGroup()
            for i in range(12): t = sq(i, 64); start = c[i * 64]; sh = X(0) + (i + .5) * 12.8 / 12; pts = [(sh + (X(q) - sh) * (1 - .16 * f), y0 + u * (c[q] - start * f)) for q in t]; g.add(polyline(pts, GOLD if i % 2 == 0 or f < .02 else GOLD, 3.6))
            return g
        P = redraw(pieces); self.remove(*lw.get_family(), lw); self.add(P); h2_ = label("twelve lookups, lists of 64 numbers", 0, 3.25, 30, GOLD); self.until(w("d4", "cut", d=-.3)); self.play(FadeOut(tot[0]), run_time=.2); self.play(drop.animate.set_value(1), FadeOut(head_), FadeIn(h2_), run_time=1.7)
        zs = VGroup(*[glow_dot(A(X(64 * i + 32) - 32 * 12.8 / 768 * .84, y0), .055, INK) for i in range(12)]); self.until(w("d4", "zero", d=-.4)); self.play(FadeIn(zs), run_time=.4); self.until(w("d5", "multiplying", d=-.1)); self.play(FadeIn(bar), run_time=.4)
        e = VGroup(*[glow_dot(A(X(64 * i + 32) + 32 * 12.8 / 768 * .84, y0 + u * (c[64 * i + 64] - c[64 * i])), .085, GOLD) for i in range(12)]); self.until(w("d5", "stopped", d=0)); self.play(LaggedStart(*[FadeIn(q, scale=2) for q in e], lag_ratio=.08), run_time=1.0)
        # ---- the tables
        self.until(T["e1"] - .3); keep = Group(P, zs, e, cuts, base, bar, h2_, src); self.play(*[FadeOut(q) for q in keep], run_time=.35); r = np.random.default_rng(3); col = [VGroup(*[Rectangle(width=.155, height=.21, stroke_color=ORANGE, stroke_width=.6, stroke_opacity=.5, fill_color=mixc(PANEL, ORANGE, .1 + .6 * r.random()), fill_opacity=1).move_to([(k * 2 + j - 11.5) * .155, 1.9 - i * .21, 0]) for i in range(16) for j in range(2)]) for k in range(12)]
        W = VGroup(*col); t1, t2 = label("768 × 768", 0, 2.55, 32), label("12 tables of 768 × 64", 0, 2.55, 32); ws = label("589,824 weights", 0, -2.45, 38, GOLD); self.play(FadeIn(W), FadeIn(t1), run_time=.4); self.until(w("e1", "same", d=0)); self.play(*[q.animate.shift(RIGHT * (k - 5.5) * .62) for k, q in enumerate(col)], FadeOut(t1), FadeIn(t2), run_time=1.1); self.until(w("e1", "weights", d=-.3)); self.play(FadeIn(ws), run_time=.4)
        # ---- eight
        self.until(T["f1"] - .1); self.play(*[FadeOut(q) for q in (W, t2, ws)], run_time=.35); y0 = -.6; P = redraw(pieces); bw = 32 * 12.8 / 768 * .84; mid = [X(64 * i + 32) for i in range(12)]; self.play(FadeIn(P), FadeIn(h2_), FadeIn(src), run_time=.4)
        bands = VGroup(*[VGroup(*[Rectangle(width=2 * bw, height=2 * 8 * u * s, stroke_width=0, fill_color=WARM, fill_opacity=o) for s, o in ((1.12, .05), (1, .10), (.86, .08))]).move_to([m_, y0, 0]) for m_ in mid]); el = VGroup(label("8", -6.72, y0 + 8 * u - .1, 26, GOLD), label("−8", -6.72, y0 - 8 * u - .1, 26, GOLD)); [q.shift(RIGHT * .0) for q in el]; self.until(w("f2", "drifts", d=-.2)); self.play(FadeIn(bands), FadeIn(el), run_time=.5)
        ds = VGroup(); tr = ValueTracker(1.)
        for m_ in mid: k_, h_ = dial(m_, 2.15, .30, tr, marks=()); ds.add(VGroup(k_, h_))
        rt = beside(root("64", 34, GOLD), says("= 8", 34, GOLD), x=0, y=-3.0); self.until(w("f2", "what", d=-.2)); self.play(FadeIn(ds), run_time=.4); self.play(tr.animate.set_value(8), FadeIn(rt), run_time=1.0)
        # ---- the last table, and the river
        self.until(T["f3"] - .1); everything_out(self, t=.4); G = table(-1.9, -.7, 7.2, 3.5, SOFT, 7, 15, 9); G.set_opacity(.85); R = stream(5.3); gl = label("one last table", -1.9, -3.05, 32, SOFT); bs = VGroup(*[block(-5.3 + .62 * i, 2.75, .42) for i in range(12)]); self.play(LaggedStart(*[FadeIn(q) for q in bs], lag_ratio=.05), FadeIn(R), run_time=.6); self.until(w("f3", "table", d=-.3)); self.play(FadeIn(G), FadeIn(gl), run_time=.35)
        self.until(w("f3", "takes")); self.play(LaggedStart(*[q.animate(rate_func=rate_functions.ease_in_quad).move_to([-5.2 + 6.6 * i / 11, .8, 0]).scale(.5).set_opacity(0) for i, q in enumerate(bs)], lag_ratio=.06), run_time=1.2)
        out = VGroup(*[Line(A(1.8, -.7), A(5.05, -.7), stroke_width=k, color=BLUE, stroke_opacity=o) for k, o in ((44, .18), (26, .9))]); plus = VGroup(Circle(.24, stroke_color="#B9D7FF", stroke_width=3, fill_color="#173A86", fill_opacity=1), Line(LEFT * .13, RIGHT * .13, stroke_width=4, color="#B9D7FF"), Line(UP * .13, DOWN * .13, stroke_width=4, color="#B9D7FF")).scale(1.7).move_to([5.3, -.7, 0]); self.until(w("f3", "adds", d=-.3)); self.play(Create(out[0]), Create(out[1]), run_time=.6); self.play(FadeIn(plus, scale=1.5), run_time=.3)
        self.until(END - .4); everything_out(self, t=.4); print("animations:", self.renderer.num_plays)
