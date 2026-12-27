"""1.1, scene 2: a guess is a spread of a hundred beads. The spread after THE BUT is an illustration, the one after TH is counted."""
from kit import *

T = dict(a1=0.5, a2=5.2, b1=10.2, c1=18.2, d1=28.4, d2=33.0)
END = 36.6
MUSIC = [(0, .4), (5, .5), (18, .7), (27, .5), (33, .2)]


class BeadsScene(Voice):
    SID, T = "s02", T

    def construct(self):
        Y, S, P = 2.75, .86, .98; row = tiles("THE BUT ", Y, S, P, 7); lamp = halo(.8, .92, row[7].at, GOLD, .4, .11, 14, .13); rng = np.random.default_rng(5); B = Beads(-3.0)
        self.play(FadeIn(lamp), *[FadeIn(t) for t in row], run_time=.4); self.add(lamp, *row)
        ghosts = VGroup(*[words(w, z, INK).set_opacity(o).move_to([x, y, 0]) for w, z, o, x, y in (("butter", 84, .85, -3.6, .85), ("butcher", 70, .6, 3.4, .95), ("button", 80, .75, 1.0, -.75), ("but", 60, .45, -5.3, -1.0), ("butler", 66, .55, -2.6, -2.4), ("butterfly", 50, .35, 4.9, -2.3))])
        self.on("a1", "keep"); self.play(LaggedStart(*[FadeIn(g, scale=.7, shift=UP * .15) for g in ghosts], lag_ratio=.3), run_time=2.8)
        cloud = A([[5.6 * r * np.cos(a), -.75 + 1.75 * r * np.sin(a), 0] for r, a in zip(np.sqrt(rng.uniform(size=100)), np.arange(100) * PI * (3 - 5 ** .5))])
        for d, p in zip(B.dots, cloud): d.move_to(p)
        self.on("a2", "hundred", d=-.5); self.play(FadeOut(ghosts, scale=.6), LaggedStart(*[FadeIn(d, scale=3) for d in B.dots], lag_ratio=.012), run_time=1.2)
        self.play(Rotate(B.dots, .1, about_point=[0, -.75, 0]), run_time=.9); self.play(LaggedStart(*[FadeIn(a, shift=UP * .1) for a in B.axis], lag_ratio=.03), Create(B.line), Rotate(B.dots, .1, about_point=[0, -.75, 0]), run_time=1.3)
        self.until(T["b1"] - .35); note = illustration(); self.play(B.to(GUESS, 1.6, .9, .012), FadeIn(note), run_time=1.6)
        marks = VGroup(); prev = []
        for c, s, w in (("T", "butter, button", "t"), ("L", "?", "l"), ("C", "butcher", "c"), (" ", "but", "space")):
            m = words(s, 44, INK, "SEMIBOLD").move_to([min(B.cx(c), 6.2), B.top(GUESS[c]) + .3, 0]); self.on("b1", w); g = VGroup(*B.of(c)); marks.add(m)
            self.play(FadeIn(m, shift=UP * .1), g.animate.set_fill(GOLD), *[p.animate.set_fill(INK) for p in prev], run_time=.35); c in "T " and self.play(LaggedStart(*[d.animate(rate_func=there_and_back).shift(UP * .09) for d in g], lag_ratio=.015), run_time=.6); prev = [g]

        # ---- the names: every column has a share, and together they are one shape
        self.until(T["c1"]); xs, tops = [], []
        for c in AZ:
            n = GUESS.get(c, 0); h = B.top(n) if n else B.y; w = B.p / 2; xs += [B.cx(c) - w, B.cx(c) + w]; tops += [h, h]
        sky = polyline([[x, t, 0] for x, t in zip(xs, tops)], GOLD, 5); under = Polygon(*[[x, t, 0] for x, t in zip(xs, tops)], [xs[-1], B.y, 0], [xs[0], B.y, 0], stroke_width=0, fill_color=GOLD, fill_opacity=.16)
        self.play(FadeOut(marks), *[p.animate.set_fill(INK) for p in prev], Create(sky), FadeIn(under), run_time=1.3); self.add(under, B.dots, sky)
        pct = VGroup(*[words(f"{GUESS[c]}%", 44, GOLD, "SEMIBOLD").move_to([min(B.cx(c), 6.1), B.top(GUESS[c]) + .32, 0]) for c in "CLT "]); nm = VGroup(words("probability", 58, GOLD, "SEMIBOLD"), words("distribution", 58, GOLD, "SEMIBOLD")).arrange(DOWN, buff=.12, aligned_edge=LEFT).move_to([-6.4, 1.3, 0], aligned_edge=LEFT)
        self.on("c1", "probability", d=-.1); self.play(FadeIn(nm, shift=UP * .12), LaggedStart(*[FadeIn(p, shift=UP * .1) for p in pct], lag_ratio=.2), run_time=.8)
        # text in, spread out
        self.on("c1", "language", d=-.75); cy = 1.75; box = VGroup(halo(5.6, .95, [-.65, cy, 0], INK, .3, .03), RoundedRectangle(width=5.6, height=.95, corner_radius=.18, stroke_color=INK, stroke_width=3, fill_color=NIGHT, fill_opacity=1).move_to([-.65, cy, 0]), words("language model", 46, INK, "SEMIBOLD").move_to([-.65, cy, 0])); Y2 = 3.2
        def text(s): r = tiles(s + " ", Y2, .64, .72, len(s)); return VGroup(*r, halo(.6, .68, r[-1].at, GOLD, .34, .11, 10, .1), r[-1].copy()).shift(LEFT * .65)
        cur = text("THE BUT"); self.play(FadeOut(nm), FadeOut(pct), FadeOut(sky), FadeOut(under), gone(VGroup(*row, lamp), .3), come(cur, .35), come(box, .5), run_time=.9)
        go = lambda y0, y1: Arrow([-.65, y0, 0], [-.65, y1, 0], buff=0, color=INK, stroke_width=6, tip_length=.2, max_stroke_width_to_length_ratio=20, max_tip_length_to_length_ratio=.6); a1, a2 = go(2.8, 2.27), go(1.23, .7)
        self.on("c1", "text", d=-.2); self.play(GrowArrow(a1), run_time=.4); self.on("c1", "hands"); self.play(GrowArrow(a2), run_time=.35); self.play(LaggedStart(*[d.animate(rate_func=there_and_back).set_fill(GOLD).shift(UP * .1) for d in B.dots], lag_ratio=.006), run_time=.7); tag = note
        for s, sp, n2, t in (("TH", hundred(LET["followers"]["TH"]), ours(), T["c1"] + 7.35), ("A STORMY NIGH", {"T": 100}, illustration(), T["c1"] + 8.75)):
            self.until(t); nx = text(s); self.play(gone(cur, .3), come(nx, .35), FadeOut(tag), FadeIn(n2), FadeOut(a2) if s == "TH" else Wait(.01), B.to(sp, 1.1, .8, .004), run_time=1.1); cur, tag = nx, n2

        # ---- the tile turns over
        self.until(T["d1"] - .35); r = tiles("THE BUTL", Y, S, P, 7); lp = halo(.8, .92, r[7].at, GOLD, .4, .11, 14, .13); self.play(gone(cur, .3), FadeOut(box), FadeOut(a1), come(lp, .35), *[come(t, .35) for t in r], B.to(GUESS, 1.0, .8, .004), run_time=1.0); self.add(lp, *r)
        self.on("d1", "over"); self.play(Flip(r[7]), run_time=.45); mine = B.of("L"); other = [d for d in B.dots if d not in mine]; n25 = words("25", 80, GOLD, "SEMIBOLD").move_to([B.cx("L"), B.top(25) + .5, 0])
        self.on("d1", "beads", d=-.2); self.play(*[d.animate.set_fill(opacity=.13) for d in other], *[d.animate.set_fill(GOLD) for d in mine], FadeIn(n25, shift=UP * .1), B.axis[11].animate.set_color(GOLD), run_time=.6)
        self.until(T["d2"]); bx = B.cx("L") + 2.05; q = VGroup(*[DashedVMobject(RoundedRectangle(width=1.7, height=.56, corner_radius=.07, color=GOLD, stroke_width=3.2).move_to([bx, B.y + .33 + .65 * k, 0]), num_dashes=26) for k in range(5)]); qm = words("?", 110, GOLD, "SEMIBOLD").move_to([bx, B.y + 4.0, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * .3) for m in q], lag_ratio=.3), run_time=1.1); self.play(FadeIn(qm, scale=1.4), run_time=.35); self.play(Wiggle(qm, scale_value=1.15), run_time=.8)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
