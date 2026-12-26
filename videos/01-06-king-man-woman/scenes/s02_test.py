"""1.6, scene 2: what the paper measured. Questions are from the paper's test file; the figure is redrawn from its Figure 2."""
from kit import *

T = dict()
END = 1
MUSIC = [(0, .3), (8, .1), (12, .6), (22, .8), (30, .4), (45, .3), (55, .6)]
S = json.loads((DATA / "sample_questions.json").read_text())


class Test(Spoken):
    NO, TT = "s02", T
    def construct(self):
        pg = sheet(11.2, 3.6).move_to([0, .3, 0]); L = VGroup(ink_lines(9.6, 3).move_to([0, 1.55, 0]), ink("“… and are able to correctly answer", 0, .55, 36), ink("almost 40% of the questions.”", 0, -.12, 42, "SEMIBOLD"), ink_lines(9.6, 3).move_to([0, -.95, 0])); src = cite("Mikolov, Yih & Zweig 2013, p. 746, redrawn")
        self.play(FadeIn(pg), FadeIn(L), FadeIn(src), run_time=.45); self.on("a1", "almost"); h = highlight(L[2]); self.add(pg, h, L); self.play(swipe(h), run_time=.9)
        self.on("a2", "guess", d=-.2); q = label("What were the questions?", 0, -2.75, 44, GOLD); self.play(FadeIn(q, shift=UP * .1), run_time=.5)

        # ---- two examples, then a stream of real ones
        self.until(T["b1"] - .1); self.play(*[FadeOut(o) for o in (pg, L, h, q, src)], run_time=.35); gr = label("grammar", 0, 2.75, 44, GOLD); self.play(FadeIn(gr, scale=1.1), run_time=.4); src = cite("examples: Table 1, p. 748")
        def row(a, b, c, d, y): return [tile(a, -4.7, y, INK, 36, .92, 2.1), arr([-3.5, y], [-2.7, y], DIM, 5, .2), tile(b, -1.4, y, INK, 36, .92, 2.3), tile(c, 1.6, y, INK, 36, .92, 2.1), arr([2.8, y], [3.6, y], DIM, 5, .2), tile("", 4.95, y, GOLD, 36, .92, 2.4), label(d, 4.95, y - .12, 36, GOLD)]
        r1, r2 = row("good", "better", "rough", "rougher", 1.0), row("year", "years", "law", "laws", -.9)
        for r, n in ((r1, 0), (r2, 1)):
            self.on("b2", ("good", "year")[n]); self.play(FadeIn(r[0], shift=UP * .1), *([FadeIn(src)] if n == 0 else []), run_time=.3); self.on("b2", ("better", "years")[n], d=-.2); self.play(FadeIn(r[1]), FadeIn(r[2]), run_time=.3); self.on("b2", ("rough", "law")[n], d=-.3); self.play(FadeIn(r[3]), FadeIn(r[4]), FadeIn(r[5]), run_time=.3)
            if n == 0: self.on("b2", "And", d=-.05); self.play(FadeIn(r[6], scale=.8), run_time=.3)
        self.until(T["b3"] - .3); self.play(FadeIn(r2[6], scale=.8), run_time=.3)
        self.on("b3", "There", d=.25); cols = VGroup(); xs = (-4.75, -.95, 2.85)
        for k, (a, b, c, d) in enumerate(S): y = 3.2 - .50 * (k // 3); cols.add(typed([f"{a} : {b}   {c} : {d}"], xs[k % 3] - 1.75, y, 21, 0, SOFT)[0])
        cols.shift(DOWN * 6.6); self.play(*[FadeOut(o, shift=UP * .4) for o in (*r1, *r2, gr, src)], run_time=.4); src = cite("a sample of the 8,000 questions"); self.add(cols, src); go = ValueTracker(0); base = cols.get_center().copy(); cols.add_updater(lambda m: m.move_to(base + UP * go.get_value())); self.add(cols)
        big = VGroup(RoundedRectangle(width=6.8, height=2.6, corner_radius=.2, stroke_width=0, fill_color=BG, fill_opacity=.93), label("8,000 questions", 0, .25, 58, INK, "BOLD")); z = label("with a king or a queen: 0", 0, -.65, 38, GOLD); z.set_opacity(0)
        end = self.t("b3", "none", d=1.0); self.play(go.animate(rate_func=rate_functions.ease_in_out_sine).set_value(11.2), Succession(Wait(.6), FadeIn(big, run_time=.4)), Succession(Wait(max(.1, self.t("b3", "none", d=-.2) - self.renderer.time)), z.animate(run_time=.35).set_opacity(1)), run_time=max(2, end - self.renderer.time)); cols.clear_updaters()

        # ---- the figure
        self.until(T["c1"] - .1); self.play(*[FadeOut(o) for o in (cols, big, z, src)], run_time=.35); pg = sheet(7.4, 4.9).move_to([-2.4, .25, 0]); W = "#3B5B8C"; Z = lambda x, y: [x - 2.4, y + .25, 0]
        fig = VGroup(*[arr(Z(*p), Z(*q), W, 9, .34) for p, q in (((-2.2, .55), (-.75, 1.4)), ((-.15, -.05), (1.3, .8)), ((-1.9, -1.55), (-.45, -.7)))], *[ink(s, *Z(x, y)[:2], 25, "SEMIBOLD") for s, x, y in (("MAN", -2.55, .1), ("WOMAN", -.55, 1.6), ("UNCLE", -.35, -.5), ("AUNT", 1.75, .95), ("KING", -2.25, -2.0), ("QUEEN", .05, -.5))]); [m.shift(DOWN * .05) for m in fig[7:8]]
        fig[8].move_to(Z(.12, -.98)); fig[5].move_to(Z(.25, -.36)); fig[5].shift(RIGHT * .75 + DOWN * .02); src = cite("redrawn from Figure 2, p. 749"); self.play(FadeIn(pg, shift=UP * .3), FadeIn(src), run_time=.5); self.play(*[GrowArrow(a) for a in fig[:3]], *[FadeIn(t) for t in fig[3:]], run_time=.9)
        self.on("c1", "scale", d=-.3); no = VGroup(label("no scale,", 4.1, .55, 40, WRONG), label("no numbers", 4.1, -.05, 40, WRONG)); self.play(Write(no[0]), run_time=.5); self.play(Write(no[1]), run_time=.6)

        # ---- what has a number
        self.until(T["c2"] - .1); self.play(*[FadeOut(o) for o in (pg, fig, no, src)], run_time=.35); yy = (1.9, .1, -1.7); src = cite("Tables 2 and 4, pp. 749–750")
        def item(k, s, sub): return VGroup(RoundedRectangle(width=11.6, height=1.5, corner_radius=.16, stroke_color="#4A5268", stroke_width=2, fill_color="#1B1F2B", fill_opacity=1).move_to([0, yy[k], 0]), typed([s], -5.4, yy[k] + .08, 34)[0], typed([sub], -5.4, yy[k] - .42, 22, 0, SOFT)[0])
        I = [item(0, "the grammar questions", "8,000 of them"), item(1, "how alike two relations are", "best earlier system: 0.230"), item(2, "king − man + woman", "one sentence")]; V = [label(s, 4.4, y - .16, 46, INK, "BOLD") for s, y in (("39.6%", yy[0]), ("0.275", yy[1]))]; box = DashedVMobject(RoundedRectangle(width=1.9, height=.85, corner_radius=.1, stroke_color=GOLD, stroke_width=3).move_to([4.4, yy[2], 0]), num_dashes=36)
        self.play(FadeIn(I[0]), FadeIn(V[0]), FadeIn(src), run_time=.4); self.on("c2", "second"); self.play(FadeIn(I[1], shift=UP * .1), run_time=.4); self.on("c2", "beat"); self.play(FadeIn(V[1], scale=1.2), run_time=.4)
        self.on("c3", "sum"); self.play(FadeIn(I[2], shift=UP * .1), run_time=.4); self.on("c3", "one"); self.play(Create(box), run_time=.8)
        self.on("d1", "famous"); s1 = SurroundingRectangle(I[2][0], color=GOLD, stroke_width=5, buff=.02, corner_radius=.17); self.play(Create(s1), run_time=.6); self.on("d1", "measured"); s2 = SurroundingRectangle(VGroup(I[0][0], I[1][0]), color=INK, stroke_width=5, buff=.05, corner_radius=.17); self.play(Create(s2), run_time=.6)

        # ---- question 1
        self.until(T["d2"] - .15); self.play(*[FadeOut(o) for o in (*I, *V, box, s1, s2, src)], run_time=.35); q = question(1, "What was actually measured?", .1, 58); self.play(ask(q)); self.until(T["d3"] + .2)
        self.play(q.animate.scale(.6).move_to([0, 2.7, 0]), run_time=.5); e = VGroup(label("king − man + woman", -1.6, -.15, 46), arr([1.45, 0], [2.5, 0], DIM, 6), label("?", 3.3, -.22, 64, GOLD, "BOLD")); self.play(FadeIn(e, shift=UP * .1), run_time=.5)
        self.until(END - .4); self.play(FadeOut(q), FadeOut(e), run_time=.4); print("animations:", self.renderer.num_plays)
