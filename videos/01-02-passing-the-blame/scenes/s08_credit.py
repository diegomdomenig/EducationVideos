"""1.2, scene 8: who gets the credit. The quote is from Rumelhart, Hinton & Williams 1986, p. 533."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.5, a2=8.2, b1=14.4, b2=21.5, b3=24.7, c1=29.6, d1=37.7)
END = 42.0
MUSIC = [(0, .4), (14, .5), (28, .7), (37, .4)]


class Credit(VoiceScene):
    T, sid = T, "s08"

    def construct(self):
        # ---- the page, cropped to where the letter begins
        pg = sheet(8.6, 6.6); w = lambda s, x, y, z, wt="MEDIUM", c=PENCIL: typed([s], x, y, z, 0, c, wt); L = -4.0
        head = VGroup(w("NATURE  VOL. 323  9 OCTOBER 1986", L, 2.85, 15, "SEMIBOLD", "#6B675C"), w("533", 3.55, 2.85, 15, "SEMIBOLD", "#6B675C"), Line([-4.0, 2.7, 0], [4.0, 2.7, 0], color=PENCIL, stroke_width=3))
        ti = VGroup(w("Learning representations", L, 2.05, 34, "BOLD"), w("by back-propagating errors", L, 1.52, 34, "BOLD")); au = VGroup(w("David E. Rumelhart, Geoffrey E. Hinton", L, .92, 20, "SEMIBOLD"), w("& Ronald J. Williams", L, .60, 20, "SEMIBOLD"))
        qs = typed(["We describe a new learning procedure,", "back-propagation, for networks of", "neurone-like units."], L, -.15, 27, .46, PENCIL, "SEMIBOLD"); rest = VGroup(ink_lines(8.0, 6, .2, .5).move_to([0, -2.05, 0]))
        page = VGroup(pg, head, ti, au, qs, rest); page.shift(DOWN * 7.6); src = cite("Rumelhart, Hinton & Williams 1986, p. 533"); self.until(.05); self.play(page.animate.shift(UP * 7.6), run_time=1.0, rate_func=rush_from); self.play(FadeIn(src), run_time=.3)
        self.on("a1", "hinton"); self.play(Indicate(au, color=PENCIL, scale_factor=1.05), run_time=.9)
        n1 = len("Wedescribeanewlearningprocedure,"); m1 = highlight(qs[0], opacity=.95); k = qs[1][:len("back-propagation")]; m2 = Rectangle(width=k.width + .14, height=m1.height, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([k.get_center()[0], m1.get_center()[1] - .46, 0]); hot = VGroup(qs[0].copy(), k.copy())
        self.until(T["a2"] + .1); self.play(swipe(m1), FadeIn(hot[0]), run_time=1.5); self.play(swipe(m2), FadeIn(hot[1]), run_time=.7)
        now = VGroup(typed(["then: the whole", "procedure"], 2.7, .7, 30, .5, "#A7AEBD"), typed(["today: only", "the blame"], 2.7, -.9, 32, .52, GOLD, "SEMIBOLD")); self.on("a2", "today", d=-.4); page.add(m1, m2, hot); self.play(VGroup(pg, head, ti, au, qs, rest, m1, m2, hot).animate.scale(.93).shift(LEFT * 2.2), FadeIn(now[0]), run_time=.6); self.on("a2", "only"); self.play(FadeIn(now[1]), run_time=.35)

        # ---- the line of earlier finders
        self.until(T["b1"] - .3); allp = VGroup(pg, head, ti, au, qs, rest, m1, m2, hot); X = lambda y: -5.6 + (y - 1960) * .4; Y0 = -.6; mini = VGroup(sheet(1.5, 1.15), ink_lines(1.2, 4, .17, .6).move_to([0, -.08, 0]), Line([-.6, .4, 0], [.35, .4, 0], color=PENCIL, stroke_width=6)).move_to([X(1986) + .1, 1.35, 0])
        self.play(FadeOut(now, src), FadeOut(allp, scale=.25, target_position=mini.get_center()), FadeIn(mini, scale=1.5), run_time=.7); ax = Line([-6.3, Y0, 0], [6.3, Y0, 0], color=DIM, stroke_width=3)
        def item(y, lines, up_, c=INK, z=24, dx=0.):
            d = glow_dot([X(y), Y0, 0], .09, c); yr = typed([str(y)], 0, 0, 27, 0, c, "BOLD"); s_ = 1 if up_ else -1; st = Line([X(y), Y0 + s_ * .2, 0], [X(y), Y0 + s_ * .62, 0], color=DIM, stroke_width=2); tx = VGroup(yr, *[typed([l], 0, 0, z - 3, 0, "#C9CDD6") for l in lines])
            for i, m in enumerate(tx): m.shift(RIGHT * (X(y) + dx - m.get_center()[0]) + UP * ((Y0 + .82 + .4 * (len(tx) - 1 - i)) if up_ else (Y0 - 1.02 - .4 * i)))
            return VGroup(d, st, tx)
        i86 = VGroup(glow_dot([X(1986), Y0, 0], .1, GOLD), typed(["1986"], X(1986) - .28, Y0 + .5, 27, 0, GOLD, "BOLD"), label("Rumelhart, Hinton & Williams", X(1986) - .35, 2.2, 21, "#C9CDD6", "MEDIUM")); src2 = cite("Baydin et al. 2018, p. 14 · Goodfellow et al. 2016, ch. 6"); self.play(Create(ax), FadeIn(i86), FadeIn(src2), run_time=.6)
        i70 = item(1970, ["Seppo Linnainmaa", "tracks rounding errors"], True, INK, 27); self.on("b1", "1970"); self.play(FadeIn(i70[0], scale=2), FadeIn(i70[1], i70[2][0]), run_time=.45); self.on("b1", "seppo"); self.play(FadeIn(i70[2][1], shift=UP * .1), run_time=.4); self.on("b2", "rounding"); self.play(FadeIn(i70[2][2], shift=UP * .1), run_time=.4)
        i60 = VGroup(Line([X(1960), Y0, 0], [X(1969), Y0, 0], color=INK, stroke_width=9), typed(["1960s"], X(1960), Y0 - .75, 27, 0, INK, "BOLD"), typed(["control engineering"], X(1960), Y0 - 1.15, 22, 0, "#C9CDD6")); self.on("b3", "engineers"); self.play(Create(i60[0]), FadeIn(i60[1:]), run_time=.6)
        i74 = item(1974, ["Werbos"], False, INK, 25); i85 = item(1985, ["LeCun, Parker"], False, INK, 25); self.on("b3", "others"); self.play(LaggedStart(FadeIn(i74), FadeIn(i85), lag_ratio=.5), run_time=1.0)

        # ---- what the famous one showed
        self.until(T["c1"] - .3); self.play(FadeOut(VGroup(ax, i86, i70, i60, i74, i85, mini, src2)), run_time=.4); cols = [[(-4.2, y) for y in (-1.8, -.6, .6, 1.8)], [(0, y) for y in (-1.2, 0, 1.2)], [(4.2, y) for y in (-.6, .6)]]; cols = [[(-2.1 + 1.4 * i, -2.3) for i in range(4)], [(-1.6 + 1.6 * i, .2) for i in range(3)], [(-.9 + 1.8 * i, 2.5) for i in range(2)]]; cols = [[(x * 1.5 - 1.9, y) for x, y in c] for c in cols]
        ws = VGroup(*[Line([*a, 0], [*b, 0], color="#59617A", stroke_width=2.2) for A_, B_ in zip(cols, cols[1:]) for a in A_ for b in B_]); nd = [VGroup(*[Circle(.36, stroke_color=INK, stroke_width=2.8, fill_color=NODE, fill_opacity=1).move_to([*p, 0]) for p in c]) for c in cols]; ill = illustration(); self.play(FadeIn(ws), *[FadeIn(g) for g in nd], FadeIn(ill), run_time=.6)
        self.on("c1", "do", d=-.3); self.play(LaggedStart(*[ShowPassingFlash(l.copy().reverse_points().set_stroke("#FFFFFF", 5), time_width=.5) for l in reversed(ws)], lag_ratio=.04), run_time=1.3); band = RoundedRectangle(width=6.4, height=1.15, corner_radius=.3, stroke_color=GOLD, stroke_width=3).move_to([-1.9, .2, 0]); self.on("c1", "middle"); self.play(Create(band), run_time=.6)
        self.on("c1", "finding"); self.play(LaggedStart(*[m.animate.set_fill(GOLD, 1) for m in nd[1]], lag_ratio=.3), run_time=.8); f = typed(["useful features", "it found by itself"], 1.75, .3, 30, .45, GOLD, "SEMIBOLD"); self.on("c1", "features"); self.play(FadeIn(f, shift=LEFT * .1), run_time=.4)
        # ---- blame and credit
        self.until(T["d1"] - .3); self.clear_all(.35); a = VGroup(label("blame", -3.0, 1.1, 44), tag(-.8, [-3.0, 0, 0], 60)); b = VGroup(label("credit", 3.0, 1.1, 44), RoundedRectangle(width=1.9, height=1.1, corner_radius=.22, stroke_color=GOLD, stroke_width=4).move_to([3.0, 0, 0]), words("?", 60, GOLD, "BOLD").move_to([3.0, 0, 0])); self.on("d1", "blame"); self.play(FadeIn(a, shift=UP * .1), run_time=.4); self.on("d1", "credit", d=-.3); self.play(FadeIn(b, shift=UP * .1), run_time=.4)
        self.until(END - .45); self.clear_all(.4); print("animations:", self.renderer.num_plays)
