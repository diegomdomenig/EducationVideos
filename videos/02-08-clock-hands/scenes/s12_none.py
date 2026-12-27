"""2.8, scene 12: no clocks at all. The mask is a staircase, and it counts."""
from kit import *

T = dict(a1=0.5, a2=6.8, b1=13.0, b2=20.4, c1=28.0, c2=36.9, c3=41.1, d1=48.6, d2=61.1, e1=69.2, e2=81.0)
END = 90.2
MUSIC = [(0, .45), (14, .5), (38, .65), (46, .45), (76, .5)]
OA, OB = ["dog", "bites", "man", ".", "Poor"], ["man", "bites", "dog", ".", "Poor"]


class Stair(VGroup):
    """Every word stands on the words it is allowed to see, itself on top."""
    def __init__(self, ws, cx, foot=-3.1, pit=1.27, h=.90, size=29):
        super().__init__(); self.xs = [cx + pit * (j - 2) for j in range(5)]; self.h, self.foot, self.ws = h, foot, ws; self.cols = []
        for j in range(5):
            g = VGroup(*[tile(ws[i], self.xs[j], foot + h * (j - i), (INK if i == j else SOFT), size, h - .09, pit - .10, "#232A3C" if i == j else PANEL, 3 if i == j else 1.6) for i in range(j, -1, -1)]); self.cols.append(g); self.add(g)
    def top(self, j): return self.foot + self.h * (j + .5)
    def dogs(self): return [g[k] for j, g in enumerate(self.cols) for k, i in enumerate(range(j, -1, -1)) if self.ws[i] == "dog"]


class NoClock(TimedScene):
    def construct(self):
        w = cues("s12_none", T); X = np.linspace(-6.4, 6.4, 18); fl = Painted(lambda m, c, v: field(c, np.arange(18) + m.time * 1.6, X, -2.9, .82, .33, v["on"], SPEEDS, .9), True, on=1.); self.play(FadeIn(fl), run_time=.4); self.until(w("a1", "without", d=-.1)); self.play(fl.to("on", .0), run_time=.7); self.remove(fl)
        sack = bag(0, -.9, 1.5); sack[1:].set_z_index(4); sack[0].set_z_index(1); ws = [tile(s, x, y, INK, 36, .85, 1.5).rotate(r).set_z_index(2) for s, x, y, r in zip(OA, (-1.6, -.5, .55, 1.6, .0), (3.4, 3.0, 3.5, 3.0, 2.2), (.3, -.3, .2, .5, -.1))]; self.play(FadeIn(sack), run_time=.3); self.until(w("a1", "bag", d=-.9)); self.play(LaggedStart(*[FadeIn(t, shift=DOWN * .3) for t in ws], lag_ratio=.08), run_time=.4); self.play(LaggedStart(*[t.animate.move_to([x, -.9, 0]).rotate(.6) for t, x in zip(ws, (-1.2, -.3, .5, 1.2, .1))], lag_ratio=.1), run_time=.9); self.play(Wiggle(sack), run_time=.6)
        # one layer, then two
        self.until(w("a2", "single", d=-.6)); self.play(FadeOut(sack), *[FadeOut(t) for t in ws], run_time=.35); h = Headline(-3.0, .66, last=False)
        def slab(y, s): return VGroup(RoundedRectangle(width=10.2, height=1.75, corner_radius=.2, stroke_color="#8D95A9", stroke_width=4, fill_color="#232838", fill_opacity=1).move_to([0, y, 0]), left_of(s, -4.85, y - .12, 34, SOFT))
        s1, s2 = slab(-.75, "layer 1"), slab(1.75, "layer 2"); W = VGroup(*[beam(h.xs[4] + .3, x + .3, -1.45, .4, lift=.6 + .1 * abs(h.xs[4] - x), most=12) for x in h.xs[:4]]); self.play(FadeIn(h.all), FadeIn(s1, shift=UP * .2), run_time=.4); self.play(*[Create(b[1]) for b in W], run_time=.7); self.until(w("a2", "stack", d=-.3)); W2 = VGroup(*[beam(h.xs[4] + .3, x + .3, 1.05, .4, lift=.6 + .1 * abs(h.xs[4] - x), most=12) for x in h.xs[:4]]); self.play(FadeIn(s2, shift=DOWN * .8), run_time=.5); self.play(*[Create(b[1]) for b in W2], run_time=.6)

        # ---- the staircase of the mask, for both headlines
        self.until(T["b1"]); self.play(fade(VGroup(h.tiles[4], W, W2), .2), run_time=.4); self.until(w("b1", "man", d=-.75)); everything_out(self, t=.3); P, Q = Stair(OA, -3.45), Stair(OB, 3.45); feet = lambda S: VGroup(*[label(s, x, -3.42, 25, SOFT) for s, x in zip(S.ws, S.xs)]); div = Line(A(0, -3.6), A(0, 3.6), stroke_width=3, color=EDGE)
        self.play(*[FadeIn(g[0]) for S in (P, Q) for g in S.cols], FadeIn(div), run_time=.5); jm = [S.ws.index("man") for S in (P, Q)]; self.play(*[S.cols[j][0][0].animate.set_stroke(GOLD, 6) for S, j in zip((P, Q), jm)], run_time=.4); self.until(w("b1", "mask", d=-.1)); [self.play(*[FadeIn(S.cols[j][k], shift=UP * .25) for S in (P, Q) for j in range(k, 5)], run_time=.42) for k in range(1, 5)]
        dim = lambda S, keep, o: [g.animate.set_opacity(o) for j, g in enumerate(S.cols) if j not in keep]
        self.until(w("b2", "dog", d=-.2)); self.play(*dim(P, (2,), .15), *dim(Q, (), .15), run_time=.4); self.until(w("b2", "behind", d=-.5)); self.play(P.cols[2][2][0].animate.set_stroke(GOLD, 6).set_fill(mixc(PANEL, GOLD, .35)), pop(P.cols[2][2], 1.2), run_time=.6); self.until(w("b2", "first", d=-.5)); self.play(Q.cols[0].animate.set_opacity(1), run_time=.35); self.play(pop(Q.cols[0], 1.3), run_time=.6); nb = label("nobody", Q.xs[0], Q.top(0) + .22, 26, WRONG, "BOLD"); self.until(w("b2", "anybody", d=-.3)); self.play(FadeIn(nb, shift=DOWN * .1), run_time=.3)
        # how much of what it sees is a dog?
        self.until(T["c1"] - .1); self.play(FadeOut(nb), *[g.animate.set_opacity(1) for S in (P, Q) for g in S.cols], run_time=.4); self.until(w("c1", "dog", d=-.4)); self.play(*[t[0].animate.set_stroke(GOLD, 5).set_fill(mixc(PANEL, GOLD, .45)) for S in (P, Q) for t in S.dogs()], run_time=.5)
        def frac(S, j, col=INK, size=40):
            n = sum(s == "dog" for s in S.ws[:j + 1]); x, y = S.xs[j], S.top(j) + .30
            if n == 0: return VGroup(label("0", x, y, size, col, "BOLD"))
            if j == 0: return VGroup(label("1", x, y, size, col, "BOLD"))
            return VGroup(label(str(n), x, y + .50, size * .8, col, "BOLD"), Line(A(x - .22, y + .38), A(x + .22, y + .38), stroke_color=col, stroke_width=4), label(str(j + 1), x, y - .06, size * .8, col, "BOLD"))
        F = [[frac(S, j, INK) for j in range(5)] for S in (P, Q)]; self.until(w("c1", "poor", d=-.2)); self.play(*[FadeIn(f[4], scale=1.4) for f in F], run_time=.4); self.until(w("c1", "both", d=-.2)); self.play(*[pop(f[4], 1.35) for f in F], run_time=.6); self.until(w("c1", "nothing", d=-.2)); self.play(*[S.cols[4].animate.set_opacity(.25) for S in (P, Q)], run_time=.4)
        G = [frac(P, 2, GOLD, 52), frac(Q, 0, GOLD, 52)]; self.until(w("c2", "one", d=-.25)); self.play(FadeIn(G[0], scale=1.5), P.cols[2][0][0].animate.set_stroke(GOLD, 6), run_time=.4); self.until(w("c2", "nothing", d=-.25)); self.play(FadeIn(G[1], scale=1.5), run_time=.4)
        # the next block
        self.until(w("c3", "trace", d=-.4)); self.play(*[pop(g, 1.3) for g in G], run_time=.6); self.until(w("c3", "next", d=-.3)); self.play(*[FadeOut(f[4]) for f in F], *[S.cols[4].animate.set_opacity(1) for S in (P, Q)], *[S.cols[j].animate.set_opacity(.18) for S, jj in ((P, 2), (Q, 0)) for j in range(4) if j != jj], *[S.cols[4][0][0].animate.set_stroke(ORANGE, 6) for S in (P, Q)], run_time=.45)
        B = [CubicBezier(A(S.xs[4], S.top(4) + .1), A(S.xs[4] - .1, 2.95), A(S.xs[j] + .5, 3.0), A(S.xs[j] + .05, S.top(j) + 1.35), stroke_color=WARM, stroke_width=10) for S, j in ((P, 2), (Q, 0))]; self.until(w("c3", "look", d=-.2)); self.play(*[Create(b) for b in B], run_time=.7); bl = []
        for b in B: r = b.copy(); r.reverse_points(); bl.append((block(*r.get_start()[:2], .32), r))
        self.play(*[MoveAlongPath(q, r) for q, r in bl], run_time=.9); an = [tile(s, S.xs[4] - .55, 3.35, GOLD, 34, .80, 2.6, PANEL, 4) for s, S in (("Poor man", P), ("Poor dog", Q))]; self.play(*[FadeIn(a, shift=UP * .15) for a in an], run_time=.35)

        # ---- in practice
        self.until(T["d1"] - .1); everything_out(self, t=.35); base = -2.55; src = cite("Haviv et al. 2022, pages 3 and 5"); bx = (-4.9, -2.3, 2.3, 4.9); fl_ = Line(A(-6.5, base - .05), A(6.5, base - .05), stroke_width=3, color=EDGE); hd = VGroup(label("guess the next word", -3.6, 3.15, 38, SOFT), label("fill in the blank", 3.6, 3.15, 38, SOFT)); nm = VGroup(*[label(s, x, base - .58, 32, INK) for s, x in zip(("with a table", "no places") * 2, bx)]); val = [3.71, 3.71, 2.0, 7.20]; S = [bricks(v, x, base, 1.7, .60, .06) for v, x in zip(val, bx)]; vl = [label(f"{v:.1f}", x, base + v * .66 + .18, 38, INK, "BOLD") for v, x in zip(val, bx)]
        self.play(FadeIn(fl_), FadeIn(hd[0]), FadeIn(src), run_time=.4); self.play(FadeIn(nm[0]), LaggedStart(*[FadeIn(b, shift=DOWN * .4) for b in S[0]], lag_ratio=.3), run_time=1.1); self.play(FadeIn(vl[0]), run_time=.2); self.until(w("d1", "never", d=-.5)); self.play(FadeIn(nm[1]), LaggedStart(*[FadeIn(b, shift=DOWN * .4) for b in S[1]], lag_ratio=.3), run_time=1.1); self.play(FadeIn(vl[1]), run_time=.2); self.until(w("d1", "almost", d=-.3)); self.play(pop(vl[0], 1.35), pop(vl[1], 1.35), run_time=.8)
        self.until(w("d2", "blanks", d=-.2)); self.play(FadeIn(hd[1]), FadeIn(nm[2]), LaggedStart(*[FadeIn(b, shift=DOWN * .4) for b in S[2]], lag_ratio=.3), FadeIn(vl[2]), run_time=.8); self.until(w("d2", "fell", d=-.2)); self.play(FadeIn(nm[3]), LaggedStart(*[FadeIn(b, shift=DOWN * .4) for b in S[3]], lag_ratio=.3), run_time=1.8); self.play(FadeIn(vl[3], scale=1.4), run_time=.3)

        # ---- counting on the stairs
        self.until(T["e1"] - .1); everything_out(self, t=.35); R = Stair(OA, 0, -2.95, 2.45, 1.0, 40); self.play(LaggedStart(*[FadeIn(g, shift=UP * .3) for g in R.cols], lag_ratio=.15), run_time=1.0); ni = Polygon(*[A(R.xs[0] - 1.22, R.top(0) + .02)] + [p for j in range(1, 5) for p in (A(R.xs[j] - 1.22, R.top(j - 1) + .02), A(R.xs[j] - 1.22, R.top(j) + .02))] + [A(R.xs[4] + 1.22, R.top(4) + .02), A(R.xs[4] + 1.22, 3.9), A(R.xs[0] - 1.22, 3.9)], stroke_width=0, fill_color=WRONG, fill_opacity=.13); self.until(w("e1", "cheating", d=-.6)); self.play(FadeIn(ni), run_time=.4); self.until(w("e1", "every", d=-.1)); cnt = [label(str(j + 1), R.xs[j], R.top(j) + .22, 62, GOLD, "BOLD") for j in range(5)]; self.play(FadeOut(ni), LaggedStart(*[FadeIn(c, shift=UP * .3) for c in cnt], lag_ratio=.35), run_time=2.0); self.until(w("e1", "count", d=-.3)); self.play(LaggedStart(*[pop(c, 1.35) for c in cnt], lag_ratio=.2), run_time=1.3)

        # ---- leaving some clocks out
        self.until(T["e2"] - .1); everything_out(self, t=.35); Y = np.linspace(-3.05, 3.05, 12); off = ValueTracker(0.)
        def tower(m, c, v):
            for k, y in enumerate(Y):
                dark = (k + 1) % 4 == 0; a = 1 - v["off"] * dark; c.rectangle(-5.6, y - .23, 7.6, .46); ink(c, "#232838", 1); c.fill_preserve(); ink(c, "#8D95A9", .4 + .5 * a); c.set_line_width(.022); c.stroke()
                for q in range(9): t = (q * 3 + m.time * 1.4) * SPEEDS[(q * 5 + k) % 5]; x = -5.0 + .80 * q; face(c, x, y, .185, .9 * a + .10, 0); needle(c, x, y, .165, t, INK, a, "place", .034)
        tw = Painted(tower, True, off=0.); self.play(FadeIn(tw), run_time=.45); self.until(w("e2", "leave", d=-.2)); self.play(tw.to("off", 1), run_time=.7); sm = VGroup(left_of("SmolLM3, 2025", 2.75, 1.05, 38, INK), left_of("no clocks in", 2.75, .1, 32, SOFT), left_of("every 4th layer", 2.75, -.45, 32, SOFT)); s3 = cite("Hugging Face, SmolLM3, 2025"); self.until(w("e2", "small", d=-.3)); self.play(FadeIn(sm), FadeIn(s3), run_time=.4); ar = VGroup(*[Line(A(2.15, Y[k]), A(2.55, Y[k]), stroke_color=GOLD, stroke_width=7) for k in (3, 7, 11)]); self.until(w("e2", "none", d=-.2)); self.play(Create(ar), run_time=.4); self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
