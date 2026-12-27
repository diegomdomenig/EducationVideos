"""2.14, scene 4: the two heads in GPT-2, reading the twelve words twice."""
from kit import *

T = dict(a1=0.5, b1=7.2, c1=16.1, c2=25.6, d1=35.0, d2=40.1)
END = 47.7
MUSIC = [(0, .4), (8, .5), (18, .4), (26, .15), (28, .75), (38, .45), (50, .3)]
MX, MS = -2.85, 6.6


def icons(m):
    """The words along the side and the top of a map; the start mark is a small dot."""
    ws = [None, *WORDS12, *WORDS12]; g = VGroup()
    for i, n in enumerate(ws):
        for p in (m.at(i, 0) + LEFT * .31, m.at(0, i) + UP * .31): g.add(art(n, *p[:2], .21, SOFT, .62) if n else Dot(p, .06, color=GOLD))
    return g


class Stripes(S):
    T, sid = T, "s04_stripes"
    def construct(self):
        def head(s, x, y, c): return VGroup(RoundedRectangle(width=4.3, height=1.5, corner_radius=.2, stroke_color=c, stroke_width=5, fill_color="#16294F", fill_opacity=.45).move_to([x, y, 0]), label(s, x, y - .14, 40, c)).set_z_index(5)
        grid = VGroup(*[Line(A(x, -4), A(x, 4), color="#2B4A80", stroke_width=1.2) for x in np.arange(-7, 7.1, .7)], *[Line(A(-7.2, y), A(7.2, y), color="#2B4A80", stroke_width=1.2) for y in np.arange(-3.85, 4, .7)]).set_z_index(-8); w_, r_ = head("writes the note", -3.2, -1.5, INK), head("reads the note", 3.2, 1.5, INK); ar = CubicBezier(A(-1.0, -1.5), A(1.8, -1.5), A(3.2, -1.2), A(3.2, .68), color=INK, stroke_width=6); n = note("castle", 1.9, -1.0, 1.0, INK); pl = label("my plan", -5.4, 3.15, 40, "#8FB4F2"); self.play(FadeIn(grid), FadeIn(w_), FadeIn(r_), FadeIn(pl), Create(ar), FadeIn(n), run_time=.6)
        self.on("a1", "nobody", d=-.2); L = Lamps(.3, 0, 8.6, 7.0, .21); self.play(*[FadeOut(m) for m in (grid, w_, r_, ar, n, pl)], LaggedStart(*[FadeIn(l, scale=.4) for l in L.lamp.values()], lag_ratio=.006), FadeIn(L.names), run_time=.9); self.on("a1", "might", d=-.2); r = np.random.default_rng(4); cols = (ORANGE, "#2CC4B6", VIOLET, INK); pick = r.permutation(144)[:60]; ls = list(L.lamp.values())
        self.play(LaggedStart(*[ls[k].animate(rate_func=there_and_back).set_fill(cols[j % 4], .85) for j, k in enumerate(pick)], lag_ratio=.03), run_time=1.5); self.on("a1", "look", d=-.4); self.play(*L.glow([(5, 12), (6, 6)]), run_time=.35); self.play(pop(L.at(5, 12), 1.8), pop(L.at(6, 6), 1.8), run_time=.6)

        # ---- the head that looks one back
        self.until(self.T["b1"] - .1); m = Attn(PAT["block 5 head 12"], MX, -.12, MS, rows=0); ic = icons(m); hot = L.at(5, 12); self.play(*[FadeOut(o) for o in L if o is not hot], hot.animate.move_to(m).scale(2).set_opacity(0), FadeIn(m), run_time=.6); self.remove(hot); src = plate("block 5, head 12", 3.9, 2.95, 34, GOLD); X = (1.7, 3.17, 4.64, 6.11); cs = [card(q, x, -.75, 1.3) for q, x in zip(("crown", "castle", "feather", "apple"), X)]; self.play(FadeIn(src), FadeIn(ic), *[FadeIn(c, shift=UP * .2) for c in cs], run_time=.35); self.play(m.to("rows", 25), run_time=self.left("b1", "Even", least=1.5), rate_func=linear)
        self.on("b1", "goes", d=-.1); hs = [hop(b - .1, a + .1, .18, w=9) for a, b in zip(X, X[1:])]; self.play(LaggedStart(*[Create(h) for h in hs], lag_ratio=.3), run_time=1.0); self.on("b1", "90", d=-.4); pc = label("98%", 3.9, 1.3, 84, INK, "BOLD"); sm = label("on the word before, on average", 3.9, -2.35, 27, SOFT); self.play(FadeIn(pc, scale=1.2), FadeIn(sm), run_time=.35)

        # ---- the head right above it
        self.until(self.T["c1"] - .1); m2 = Attn(PAT["block 6 head 6"], MX, -.12, MS, rows=0); s2 = plate("block 6, head 6", 3.9, 2.95, 34, GOLD); self.play(*[FadeOut(o) for o in (*cs, *hs, pc, sm)], FadeOut(m, shift=DOWN * .8), FadeOut(src, shift=DOWN * .5), FadeIn(m2), FadeIn(s2, shift=DOWN * .5), run_time=.55); mark = VGroup(RoundedRectangle(width=1.5, height=1.5, corner_radius=.16, stroke_color=GOLD, stroke_width=5, fill_color=PANEL, fill_opacity=1), label("start", 0, -.12, 40, GOLD)).move_to([1.75, -1.6, 0]); cs = [card(q, x, -1.6, 1.15) for q, x in zip(("pencil", "needle", "tent"), (3.65, 4.95, 6.25))]; self.play(FadeIn(mark), *[FadeIn(c) for c in cs], run_time=.3); self.on("c1", "first", d=-.3); self.play(m2.to("rows", 13), run_time=2.0, rate_func=linear)
        self.on("c1", "mark", d=-.5); bs = [arch(c.get_x(), -.8, 1.75 + .16 * k, -.78, .3 + .55 * k, 8) for k, c in enumerate(cs)]; self.play(LaggedStart(*[Create(b) for b in bs], lag_ratio=.3), run_time=.9)
        fr = Rectangle(width=m2.cell + .08, height=13 * m2.cell + .06, stroke_color=GOLD, stroke_width=5).move_to((m2.at(0, 0) + m2.at(12, 0)) / 2); self.play(Create(fr), run_time=.6)

        # ---- the second time round
        self.until(self.T["c2"] - .25); F = Folded(1.75, -2.35, 1.0); self.play(*[FadeOut(o) for o in (m2, ic, s2, mark, fr, *cs, *bs)], *[FadeIn(c) for c in F.A], run_time=.5); l1 = left_of("first reading", -6.55, 2.65, 26, SOFT); l2 = left_of("second reading", -6.55, -3.45, 26, SOFT); src = tag("GPT-2 small, block 6, head 6"); self.play(FadeIn(l1), FadeIn(l2), FadeIn(src), run_time=.25); q = PAT["block 6 head 6"]; self.on("c2", "pencil", d=.1); RG = []; each = (self.T["d1"] - .9 - self.renderer.time) / 11
        for k in range(11):
            r = F.rung(k, w=float(q[13 + k, 2 + k]), most=11); RG.append(r); self.play(FadeIn(F.B[k], shift=DOWN * .35), run_time=each * .4); self.play(Create(r), F.A[k + 1].animate(rate_func=there_and_back).scale(1.12), run_time=each * .6)
        self.on("d1", "itself", d=-.7); up = DashedLine(A(X12[7], F.head + .05), A(X12[7], F.foot - .05), color=WRONG, stroke_width=6, dash_length=.16); self.play(*[r.animate.set_stroke(opacity=.18) for r in RG], Create(up), run_time=.45); x = VGroup(*[Line(A(X12[7] - .3, -.3 - s * .3), A(X12[7] + .3, -.3 + s * .3), color=WRONG, stroke_width=11) for s in (1, -1)]); self.play(FadeIn(x, scale=1.5), run_time=.25)
        self.on("d1", "always", d=-.1); hs = [hop(X12[k], X12[k + 1], 2.42, .4, w=6) for k in range(11)]; self.play(FadeOut(up), FadeOut(x), FadeOut(l1), *[r[1].animate.set_stroke(opacity=.9) for r in RG], LaggedStart(*[Create(h) for h in hs], lag_ratio=.08), run_time=1.0); nm = plate("the finder", 0, 3.4, 44, GOLD); self.on("d1", "finder", d=-.3); self.play(FadeIn(nm, scale=1.2), run_time=.35)
        self.on("d2", "castle", d=-.4); self.play(*[r.animate.set_stroke(opacity=.05) for k, r in enumerate(RG) if k != 7], *[h.animate.set_stroke(opacity=.06) for h in hs], *[c.animate.set_opacity(.3) for k, c in enumerate(F.A) if k != 8], *[c.animate.set_opacity(.3) for k, c in enumerate(F.B[:11]) if k != 7], F.B[7][0].animate.set_stroke(GOLD, 6), run_time=.45); p = plate("96%", X12[8] + .75, -.35, 44, WARM); self.play(FadeIn(p), F.A[8][0].animate.set_stroke(GOLD, 6), run_time=.3)
        self.on("d2", "guess", d=-.3); rest = [F.B[k] for k in (8, 9, 10)]; self.play(*[FadeOut(c) for c in rest], run_time=.3); base = -1.78; bar = Rectangle(width=.9, height=1.6, stroke_width=0, fill_color=INK, fill_opacity=.22).move_to([X12[10], -2.35 - .62, 0], aligned_edge=DOWN); bg = Rectangle(width=.9, height=1.6 * .9, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([X12[10], -2.97, 0], aligned_edge=DOWN); g = card("feather", X12[8], -2.35, 1.0, GOLD); self.play(FadeIn(g, scale=1.15), run_time=.35); self.on("d2", "90", d=-.4); self.play(FadeIn(bar), GrowFromEdge(bg, DOWN), run_time=.4); self.play(FadeIn(label("90%", X12[10], -3.45, 36, INK, "BOLD")), run_time=.25); self.until(END - .1); print("animations:", self.renderer.num_plays)
