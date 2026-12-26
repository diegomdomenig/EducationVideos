"""1.1, scene 12: is it just autocomplete? Counts are ours, the detective story and the phone are illustrations."""
from kit import *
from s05_speak import line

T = dict(a1=0.7, b1=4.9, b2=9.4, w1=12.9, c1=15.6, c2=20.3, c3=27.7, d1=34.5, e1=38.2, e2=43.3, f1=49.9, g1=54.6)
END = 61.4
MUSIC = [(0, .4), (4, .15), (9, .1), (15, .3), (20, .5), (34, .6), (38, .2), (49, .15), (54, .5), (60, .3)]
NBY = LET["followers"]["N BY "]; SC = LET["scores"][10]; COPY = LET["memory_10_longest_copy"].strip(); assert sum(NBY.values()) == 64 and NBY["A"] == NBY["T"] == 15 and NBY["M"] == 8


def person(x, y, s=1.0, color="#4B5468"):
    return VGroup(ArcPolygon([x - .62 * s, y, 0], [x + .62 * s, y, 0], arc_config=[{"angle": 0}, {"angle": PI * .95}], fill_color=color, fill_opacity=1).set_stroke(width=0), Circle(.3 * s, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y + .98 * s, 0]))


class Auto(TimedScene):
    def construct(self):
        # ---- a phone that finishes your sentence, badly
        body = RoundedRectangle(width=6.6, height=7.0, corner_radius=.45, stroke_color=SLATE, stroke_width=4, fill_color="#171B26", fill_opacity=1); field = RoundedRectangle(width=5.9, height=2.2, corner_radius=.18, stroke_width=0, fill_color="#232A3B", fill_opacity=1).move_to([0, 2.05, 0]); keys = VGroup()
        for r, (ks, y) in enumerate((("QWERTYUIOP", -.75), ("ASDFGHJKL", -1.5), ("ZXCVBNM", -2.25))):
            for k, c in enumerate(ks): keys.add(VGroup(RoundedRectangle(width=.5, height=.62, corner_radius=.08, stroke_width=0, fill_color="#30384D", fill_opacity=1), words(c, 22, "#C9CEDA")).move_to([(k - (len(ks) - 1) / 2) * .58, y, 0]))
        keys.add(RoundedRectangle(width=2.9, height=.5, corner_radius=.08, stroke_width=0, fill_color="#30384D", fill_opacity=1).move_to([0, -2.92, 0])); ill = illustration()
        said = "I will be there in a few minutes and I will be there in a few".split(); chips = lambda mid, a, b: VGroup(*[VGroup(RoundedRectangle(width=1.85, height=.6, corner_radius=.12, stroke_color=GOLD if k == 1 else SLATE, stroke_width=2.5 if k == 1 else 1.5, fill_color=NIGHT, fill_opacity=1), words(w, 24, GOLD if k == 1 else "#A9B0C0")).move_to([(k - 1) * 1.98, .35, 0]) for k, w in enumerate((a, mid, b))])
        self.play(FadeIn(body, shift=UP * .4), FadeIn(field, shift=UP * .4), FadeIn(keys, shift=UP * .4), FadeIn(ill), run_time=.5); x, y = -2.7, 2.6; alts = [("the", "it"), ("not", "never"), ("so", "on")]; cur = None; n = len(said); dt = (T["b1"] - 1.0 - self.renderer.time) / n
        for k, w in enumerate(said):
            m = typed([w], x, y, 26, 0, INK)[0]
            if m.get_right()[0] > 2.7: x, y = -2.7, y - .55; m = typed([w], x, y, 26, 0, INK)[0]
            x = m.get_right()[0] + .16; c = chips(w, *alts[k % 3]); self.add(c); cur is not None and self.remove(cur); cur = c; self.play(FadeIn(m, shift=UP * .5), run_time=max(.1, dt - 1 / config.frame_rate)) 

        # ---- the last chapter
        self.until(T["b1"] - .4); self.play(*[FadeOut(m) for m in self.mobjects if m is not ill], run_time=.35); xs = [-4.8, -2.4, 0, 2.4, 4.8]; fl = -.35; cone = Polygon([-.5, 4.2, 0], [.5, 4.2, 0], [6.6, fl - .2, 0], [-6.6, fl - .2, 0], stroke_width=0, fill_color=[BG, "#C9A24A"], fill_opacity=[.0, .20]).set_sheen_direction(UP); floor = Line([-6.4, fl, 0], [6.4, fl, 0], color=SLATE, stroke_width=2)
        crew = VGroup(*[person(x_, fl, s_, c_) for x_, s_, c_ in zip(xs, (1.25, 1.1, 1.4, 1.15, 1.3), ("#59627A", "#4F586E", "#626B84", "#4F586E", "#59627A"))]); self.play(FadeIn(cone), Create(floor), run_time=.6); self.play(LaggedStart(*[FadeIn(p, shift=UP * .15) for p in crew], lag_ratio=.25), run_time=1.6)
        TX = -5.25; s = line("THE DIAMOND WAS STOLEN BY", TX, -2.0, 40); self.until(T["b2"] + .75); self.play(LaggedStart(*[FadeIn(q, run_time=.1) for q in s], lag_ratio=1), run_time=1.7); at = [s.get_right()[0] + .8, s.get_center()[1], 0]; hole = back(at, .66); lamp = halo(.62, .72, at, GOLD, .36, .12, 10, .1); self.play(FadeIn(lamp), FadeIn(hole), run_time=.4)
        self.until(T["w1"] + .1); eyes = VGroup(*[words("?", 44, GOLD, "SEMIBOLD").move_to([x_, fl + 2.15 * s_ / 1.25 + .3, 0]) for x_, s_ in zip(xs, (1.25, 1.1, 1.4, 1.15, 1.3))]); self.play(LaggedStart(*[FadeIn(e, shift=UP * .1) for e in eyes], lag_ratio=.15), run_time=.9); self.play(lamp.animate(rate_func=there_and_back).scale(1.3), run_time=1.2)

        # ---- five letters of memory see "N BY "
        self.until(T["c1"] - .2); r = s.get_right()[0] + .27; l = s[-3].get_left()[0] - .12; fr = RoundedRectangle(width=r - l, height=.95, corner_radius=.12, stroke_color=GOLD, stroke_width=4).move_to([(l + r) / 2, at[1], 0]); note = ours("ours: after N BY and a space, 64 times in the book")
        self.play(FadeOut(VGroup(cone, floor)), FadeOut(crew), FadeOut(eyes), FadeOut(ill), FadeIn(note), s[:-3].animate.set_opacity(.2).shift(LEFT * .14), Create(fr), run_time=.7); xx = {"T": -2.0, "M": .2, "A": 2.4}; Y0 = -.6; bars = VGroup(*[Rectangle(width=1.1, height=n_ * .16, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([xx[c], Y0, 0], aligned_edge=DOWN) for c, n_ in (("T", 15), ("M", 8), ("A", 15))]); lt = VGroup(*[label(c, xx[c], Y0 - .42, 34) for c in "TMA"]); ln = Line([-3, Y0, 0], [3.4, Y0, 0], color=SLATE, stroke_width=1.6); ct = VGroup(*[words(f"{NBY[c]} of 64", 22, DIM).move_to([xx[c], Y0 + NBY[c] * .16 + .22, 0]) for c in "TMA"])
        self.play(FadeIn(ln), FadeIn(lt), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=.15), FadeIn(ct), run_time=.8); ex = {c: words(w, 27, GOLD, "SEMIBOLD").move_to([xx[c], Y0 + NBY[c] * .16 + .65, 0]) for c, w in (("T", "by the"), ("M", "by my"))}; self.until(T["c1"] + 2.5); self.play(FadeIn(ex["T"]), bars[0].animate.set_fill(GOLD), run_time=.35); self.until(T["c1"] + 3.4); self.play(FadeIn(ex["M"]), bars[1].animate.set_fill(GOLD), run_time=.35)

        # ---- the frame has to open over the whole book
        self.until(T["c2"] - .3); self.play(*[FadeOut(m) for m in (bars, lt, ln, ct, *ex.values(), note)], run_time=.4); ill = illustration(); rng = np.random.default_rng(6); PW, PH = 2.35, 2.95; pages, spots = VGroup(), []
        for i in range(5):
            px = -5.35 + 2.675 * i; pages.add(VGroup(Rectangle(width=PW, height=PH, stroke_width=0, fill_color=PAPER, fill_opacity=.93).move_to([px, 1.35, 0]), ink_lines(PW - .5, 13, gap=.2).move_to([px, 1.35, 0])))
            for k in range(2): spots.append([px + rng.uniform(-.55, .55), 1.35 + 1.2 - .2 * int(rng.integers(1, 6) + 6 * k), 0])
        wide = RoundedRectangle(width=13.7, height=6.0, corner_radius=.2, stroke_color=GOLD, stroke_width=4).move_to([0, .3, 0]); self.play(Transform(fr, wide), s[:-3].animate.set_opacity(1).shift(RIGHT * .14), LaggedStart(*[FadeIn(p, shift=UP * .2) for p in pages], lag_ratio=.12), FadeIn(ill), run_time=1.5)
        marks = [RoundedRectangle(width=.8, height=.17, corner_radius=.05, stroke_width=0, fill_color="#E0AE22", fill_opacity=.95).move_to(p) for p in spots]; top = A([at[0], at[1] + .42, 0]); th_ = [CubicBezier(A(p), A(p) + DOWN * 1.8, top + UP * 1.5, top, stroke_color=GOLD, stroke_width=2.6, stroke_opacity=.85) for p in spots]
        tags = ["who was where", "who lied", "who had something to hide"]; groups = [(0, 3, 4, 7), (1, 5, 8), (2, 6, 9)]; when = [T["c2"] + 3.7, T["c2"] + 4.65, T["c2"] + 5.45]; tg = None
        for g, w, t in zip(groups, tags, when):
            self.until(t); m = words(w, 28, GOLD, "SEMIBOLD").move_to([0, 3.08, 0]).shift(DOWN * 6.2); a = [gone(tg)] if tg else []; tg = m; self.play(*[FadeIn(marks[i]) for i in g], *[Create(th_[i]) for i in g], come(m), *a, run_time=.65)
        self.until(T["c3"] + .4); q = words("what comes next?", 32, INK, "SEMIBOLD").move_to([0, -3.12, 0]); self.play(gone(tg), come(q), lamp.animate(rate_func=there_and_back).scale(1.35), run_time=1.0); self.until(T["c3"] + 3.0); self.play(LaggedStart(*[ShowPassingFlash(t_.copy().set_stroke("#FFFFFF", 5, 1), time_width=.5) for t_ in th_], lag_ratio=.12), run_time=2.4)

        # ---- simple game, hard to play well
        self.until(T["d1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); L = line("STOLEN BY", -2.55, .55, 46); a2 = [L.get_right()[0] + .85, L.get_center()[1], 0]; h2 = back(a2, .8); l2 = halo(.76, .88, a2, GOLD, .42, .13, 12, .12); one = words("one simple rule: guess the next letter", 30, INK, "SEMIBOLD").move_to([0, -1.0, 0]); self.play(FadeIn(L), FadeIn(l2), FadeIn(h2), FadeIn(one), run_time=.5); self.play(l2.animate(rate_func=there_and_back).scale(1.3), run_time=1.6)

        # ---- low surprise without understanding
        self.until(T["e1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); H = 1.5; YB = -1.9; note = ours(); X1, X2 = 0, 3.4; ln = VGroup(*[Line([x_ - 1.6, YB, 0], [x_ + 1.6, YB, 0], color=SLATE, stroke_width=1.6) for x_ in (X1, X2)]); own, new = SC["own_text_blended"], SC["new_text"]
        nm = VGroup(words("pages it has read", 28, INK, "SEMIBOLD").move_to([X1, YB - .45, 0]), words("new pages", 28, INK, "SEMIBOLD").move_to([X2, YB - .45, 0])); chip = words("ten letters of memory", 30, GOLD, "SEMIBOLD").move_to([0, 3.2, 0]); low = bricks(own, X1, YB + .02, 1.6, h=H); v1 = words(f"{own:.2f} bits", 38, GOLD, "SEMIBOLD").move_to([X1, YB + own * H + .45, 0])
        self.play(FadeIn(ln[0]), FadeIn(nm[0]), FadeIn(chip), FadeIn(note), run_time=.4); self.play(drop(low, .6), run_time=.6); self.play(FadeIn(v1), run_time=.4)
        self.until(T["e2"] + 2.0); c = line(COPY, 0, 1.95, 32, INK); c.shift(LEFT * c.get_center()[0]); bg = VGroup(*[RoundedRectangle(width=c.width + .4, height=.68, corner_radius=.1, stroke_width=0, fill_color=GOLD, fill_opacity=.16).move_to([c.get_center()[0], c.get_center()[1], 0])]); self.play(FadeIn(bg), LaggedStart(*[FadeIn(q_, run_time=.1) for q_ in c], lag_ratio=1), run_time=1.5); cp = words("copied from the book, letter for letter", 24, DIM).move_to([0, 1.3, 0]); self.until(T["e2"] + 4.3); self.play(FadeIn(cp), run_time=.4)
        self.until(T["f1"] + .2); self.play(FadeOut(c), FadeOut(bg), FadeOut(cp), VGroup(ln[0], nm[0], low, v1).animate.shift(LEFT * 3.4), run_time=.8); hi = bricks(new, X2, YB + .02, 1.6, h=H); v2 = words(f"{new:.2f} bits", 38, GOLD, "SEMIBOLD").move_to([X2, YB + new * H + .45, 0]); self.until(T["f1"] + 2.0); qn = words("on which text?", 46, INK, "SEMIBOLD").move_to([-1.9, 1.5, 0]); self.play(FadeIn(qn, scale=1.1), run_time=.4); self.play(FadeIn(ln[1]), FadeIn(nm[1]), drop(hi, .8), run_time=.8); self.play(FadeIn(v2), run_time=.3)

        # ---- between the two
        self.until(T["g1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); ill = illustration(); bar = Rectangle(width=9.6, height=.1, stroke_width=0, fill_color=[SLATE, GOLD], fill_opacity=1).set_sheen_direction(RIGHT).move_to([0, -.2, 0]); ends = [glow_dot([-4.8, -.2, 0], .13, "#A4ACBE"), glow_dot([4.8, -.2, 0], .13, GOLD)]; e1 = VGroup(words("reciting", 34, "#C9CEDA", "SEMIBOLD"), words("the text it has read", 23, DIM)).arrange(DOWN, buff=.16).move_to([-4.8, -1.15, 0]); e2 = VGroup(words("following the story", 34, GOLD, "SEMIBOLD"), words("who was where, who lied", 23, DIM)).arrange(DOWN, buff=.16).move_to([4.6, -1.15, 0])
        self.play(FadeIn(ends[0]), FadeIn(e1), GrowFromEdge(bar, LEFT), FadeIn(ill), run_time=.8); self.play(FadeIn(ends[1]), FadeIn(e2), run_time=.4); w = ValueTracker(0)
        # an open question, so no point on the line: a blur over the middle that favours neither end
        blur = always_redraw(lambda: VGroup(*[Ellipse(width=(7.4 + .9 * np.sin(w.get_value())) * k / 16, height=.25 + .85 * k / 16, stroke_width=0, fill_color=INK, fill_opacity=.045).move_to([0, -.2, 0]) for k in range(16, 0, -1)])); mk = VGroup(words("?", 84, INK, "SEMIBOLD").move_to([0, 1.15, 0]), words("today's large models", 32, INK, "SEMIBOLD").move_to([0, 2.15, 0])); self.play(FadeIn(blur), FadeIn(mk), run_time=.4)
        self.play(w.animate(rate_func=lambda t: t).set_value(TAU), run_time=END - .7 - self.renderer.time); self.until(END - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
