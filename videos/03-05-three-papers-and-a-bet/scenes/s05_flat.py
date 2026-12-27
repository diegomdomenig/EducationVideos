"""3.5, scene 5: what the reading test doesn't show. Radford et al. 2019, Figure 1 (summaries, read off), Brown et al. 2020, Table H.1 (sentence pairs: ANLI, round 1). The sentence pair is ours."""
from kit import *

T = dict(a1=0.5, a2=11.2, b1=19.1, c1=26.4, c2=31.9, d1=43.8)
END = 50.9
MUSIC = [(0, .4), (11, .5), (19, .35), (26, .3), (32, .4), (43, .1), (44, .6), (48, .5)]


class Flat(S):
    T, sid = T, "s05"

    def construct(self):
        w = self.w; ch = Chart(); at = ch.at; ci = cite_("Radford et al. 2019; Brown et al. 2020, Table H.1"); d2, l2 = ch.gpt2(); d3, l3 = ch.gpt3(); X = at(350, 0)[0], at(1542, 0)[0]; y = at(100, 55)[1]; bg = VGroup(ch.all, l2, l3); n2, n3 = label("GPT-2", at(1542, 0)[0] + .25, y - .62, 30, PALE), label("GPT-3", at(1000, 0)[0] - .85, at(100, 71)[1], 30, GOLD)
        self.play(FadeIn(bg), FadeIn(d2), FadeIn(d3), FadeIn(n2), FadeIn(n3), FadeIn(ci), run_time=.45)
        rest = VGroup(l2, l3, *d2[:3], d3[0], *d3[2:]); r0 = rest.copy(); self.on("a1", "left", d=-.1); self.play(Transform(rest, faded(rest, .28)), run_time=.6); a = plate("350 million", -2.2, 1.42, 30, GOLD); la = Line(a.get_bottom(), d3[1][1].get_top() + UP * .05, color=GOLD, stroke_width=3)
        self.play(FadeOut(n3), run_time=.2); self.on("a1", "350", d=-.2); r1 = Circle(.30, color=GOLD, stroke_width=5).move_to(at(350, 55)); self.play(Create(r1), FadeIn(a), Create(la), run_time=.5); self.on("a1", "largest", d=-.3); r2 = Circle(.30, color=PALE, stroke_width=5).move_to(at(1542, 55)); b = plate("1.5 billion", 1.9, y, 30, PALE); lb = Line(b.get_left(), at(1542, 55) + RIGHT * .32, color=PALE, stroke_width=3); eq = Line(at(350, 55) + RIGHT * .32, at(1542, 55) + LEFT * .32, color=INK, stroke_width=4); self.play(FadeOut(n2), Create(eq), Create(r2), FadeIn(b), Create(lb), run_time=.6)
        self.on("a1", "4" if any(s.startswith("4") for s, _ in self.heard["a1"]) else "four", d=-.2); t4 = plate("more than 4 times the size", 1.9, y - 1.05, 30); self.play(FadeIn(t4), run_time=.35)
        # the text, and the line that isn't drawn
        self.on("a2", "something", d=-.2); self.play(FadeOut(VGroup(r1, r2, a, la, b, lb, eq, t4)), Transform(rest, r0), FadeIn(n2), FadeIn(n3), run_time=.5)
        def pile(x, col, name, seed): r = np.random.default_rng(seed); return VGroup(*[VGroup(sheet(1.15, .30), Rectangle(width=.75, height=.05, stroke_width=0, fill_color="#8A8472", fill_opacity=1)).move_to([x + r.uniform(-.09, .09), -2.42 + .235 * k, 0]) for k in range(7)], label(name, x, -.62, 27, col))
        p2, p3 = pile(1.7, PALE, "GPT-2 read", 1), pile(4.6, GOLD, "GPT-3 read", 5); [q[1].set_fill(c) for p, c in ((p3, "#B98A2E"),) for q in p[:-1]]; ne = label("\u2260", 3.15, -1.85, 60, INK, "BOLD"); self.on("a2", "text", d=-.7); self.play(FadeIn(p2, shift=UP * .3), FadeIn(p3, shift=UP * .3), run_time=.4); self.play(FadeIn(ne), run_time=.25)
        jo = DashedLine(at(1542, 55), at(2700, 71.1), color=INK, stroke_width=5, dash_length=.1).set_z_index(6); self.on("a2", "joined", d=-.7); self.play(Create(jo), run_time=.4); c = at(2050, 63); self.on("a2", "joined", d=.25); x_ = VGroup(pen([c + A(-.3, -.24), c + A(.3, .24)], 8), pen([c + A(-.3, .24), c + A(.3, -.24)], 8)).set_z_index(25); self.play(Create(x_), run_time=.4)
        # a chosen test
        self.until(T["b1"] - .1); self.clear_all(t=.3); cb = cite_("Radford et al. 2019, Figure 1; read off the figure")
        A1, A2 = Chart((-5.8, -2.1, -.9, 2.1), 0, 60, 75, 3000, False, (0, 20, 40, 60)), Chart((1.25, -2.1, 6.15, 2.1), 0, 60, 75, 3000, False, (0, 20, 40, 60)); [c.xl.move_to([sum(c.box[::2]) / 2, c.xl.get_center()[1], 0]) for c in (A1, A2)]; [c.all.remove(c.yl) for c in (A1, A2)]
        t1, t2 = label("reading", -3.35, 2.75, 36, INK), label("summaries", 3.7, 2.75, 36, INK); e1, e2 = A1.gpt2(), (VGroup(*[A2.dot(s, v, PALE, k < 3) for k, (s, v) in enumerate(zip(C2["params_millions"], P["summaries_rouge"]["gpt2"]))]), A2.line(C2["params_millions"], P["summaries_rouge"]["gpt2"], PALE))
        self.play(FadeIn(A1.all), FadeIn(t1), FadeIn(cb), run_time=.4); self.play(Create(e1[1]), LaggedStart(*[FadeIn(d) for d in e1[0]], lag_ratio=.3), run_time=1.0); self.on("b1", "picked", d=-.1); rg = pen_circle(t1.get_center() + A(0, .02), 1.35, .48); self.play(Create(rg), run_time=.6); self.on("b1", "summaries", d=-.6); self.play(FadeIn(A2.all), FadeIn(t2), run_time=.4); self.play(Create(e2[1]), LaggedStart(*[FadeIn(d) for d in e2[0]], lag_ratio=.3), run_time=.9)
        fl = Rectangle(width=2.75, height=.62, stroke_color=WRONG, stroke_width=5).move_to((A2.at(345, 21) + A2.at(1542, 21)) / 2); self.on("b1", "flat", d=-.3); self.play(Create(fl), run_time=.5)
        # what would prove it wrong
        self.until(T["c1"] - .1); self.clear_all(t=.3); ch = Chart(y0=0, people=False, yt=(0, 20, 40, 60, 80, 100)); at = ch.at; tg = tag("illustration"); self.play(FadeIn(ch.all), FadeIn(tg), run_time=.4); f = DashedLine(at(75, 33.3), at(300000, 33.3), color=INK, stroke_width=4, dash_length=.13); hope = DashedVMobject(ch.line([125, 2000, 175000], [38, 60, 86], GOLD, 5), 34); self.on("c1", "would"); self.play(Create(hope), run_time=.7); self.on("c1", "stays", d=-.3); hx = VGroup(pen([at(3500, 58), at(18000, 76)], 8), pen([at(3500, 76), at(18000, 58)], 8)); self.play(Create(f), run_time=1.2); self.play(Create(hx), run_time=.4)
        self.until(T["c2"] - .1); self.clear_all(t=.3); tg = tag("illustration"); s1, s2 = quote("Nora watered the plant with her tea.", 2.4, 36), quote("Nora threw her tea away.", .95, 36); [s[1].set_opacity(0) for s in (s1, s2)]; self.play(FadeIn(s1), FadeIn(tg), run_time=.4); self.play(FadeIn(s2), run_time=.4); op = VGroup(*[tile(s, x, -1.0, INK, 36, .95, 3.3) for s, x in (("follows", -4.0), ("contradicts", 0), ("neither", 4.0))]); self.on("c2", "follows", d=-.15); self.play(FadeIn(op[0]), run_time=.3); self.on("c2", "contradicts", d=-.15); self.play(FadeIn(op[1]), run_time=.3); self.on("c2", "neither", d=-.15); self.play(FadeIn(op[2]), run_time=.3)
        self.on("c2", "blind", d=-.3); dice = label("blind guessing: 1 in 3", 0, -2.75, 36, GOLD, "BOLD"); box = SurroundingRectangle(op[0], color=GOLD, stroke_width=6, buff=.12, corner_radius=.18); self.play(FadeIn(box), run_time=.2)
        for k in (1, 2, 0): self.play(box.animate.move_to(op[k]), run_time=.28)
        self.on("c2", "third", d=-.3); self.play(FadeIn(dice), run_time=.35)
        # all eight
        self.until(T["d1"] - .45); self.clear_all(t=.3); cd = cite_("Brown et al. 2020, Table H.1, ANLI round 1"); bl = left(label("blind guessing", 0, at(100, 33.3)[1] - .55, 28, INK), 3.3); f = DashedLine(at(75, 33.3), at(300000, 33.3), color=INK, stroke_width=4, dash_length=.13); self.play(FadeIn(ch.all), FadeIn(f), FadeIn(bl), FadeIn(cd), run_time=.3); ds = VGroup(*[ch.dot(s, v, GOLD, r=.15) for s, v in zip(C3["params_millions"], P["anli_r1_zero_shot_accuracy"]["gpt3"])]); self.play(LaggedStart(*[drop(d, h=2.) for d in ds], lag_ratio=.3), run_time=1.6)
        self.on("d1", "largest", d=-.2); self.play(LaggedStart(*[Indicate(d, 1.5, GOLD) for d in ds], lag_ratio=.12), run_time=.9); self.on("d1", "size", d=-.1); g = ch.line(C3["params_millions"], C3["f1"], PALE, 6).set_stroke(opacity=.7); gl = label("the reading test", at(13000, 0)[0], at(100, 85)[1], 28, PALE); self.play(Create(g), FadeIn(gl), run_time=.9); self.close(END)
