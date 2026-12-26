"""1.1, scene 8: Shannon's guessing game, with the guess counts he printed (1951, p. 56)."""
from kit import *
from s07_bag import sack

T = dict(a1=0.7, b1=5.6, b2=9.6, b3=15.4, c1=18.3, d1=25.4, d2=30.6, e1=37.7, e2=40.5)
END = 44.2
MUSIC = [(0, .2), (6, .4), (16, .5), (24, .5), (30, .7), (40, .3)]
TEXT = ["THERE IS NO REVERSE ON A MOTORCYCLE A ", "FRIEND OF MINE FOUND THIS OUT ", "RATHER DRAMATICALLY THE OTHER DAY "]
G = [[int(x) for x in s.split()] for s in ("1 1 1 5 1 1 2 1 1 2 1 1 15 1 17 1 1 1 2 1 3 2 1 2 2 7 1 1 1 1 4 1 1 1 1 1 3 1", "8 6 1 3 1 1 1 1 1 1 1 1 1 1 1 6 2 1 1 1 1 1 1 2 1 1 1 1 1 1", "4 1 1 1 1 1 1 11 5 1 1 1 1 1 1 1 1 1 1 1 6 1 1 1 1 1 1 1 1 1 1 1 1 1")]
assert [len(t) for t in TEXT] == [len(g) for g in G] and sum(map(len, G)) == 102 and sum(g.count(1) for g in G) == 79


class Shannon(TimedScene):
    def construct(self):
        # ---- a bag nobody can open
        sk = sack([0, -.35, 0], 1.95, True); lab = words("English", 54, "#E9DDF5", "SEMIBOLD").move_to([0, -.95, 0]); aura = halo(4.6, 5.2, [0, -.3, 0], "#7A6BB0", 1.5, .025, 14, 1.2); self.play(FadeIn(illustration()), FadeIn(aura), FadeIn(sk, scale=.95), run_time=.6); self.until(T["a1"] + .9); self.play(FadeIn(lab, scale=1.15), run_time=.6)
        self.until(T["a1"] + 2.5); rng = np.random.default_rng(4); spots = []
        while len(spots) < 26:                                  # loose letters around the word, never on it or on each other
            x, y = rng.uniform(-2.3, 2.3), rng.uniform(-2.65, .75)
            if abs(x) < 2.3 - .75 * max(0, y + .6) and not (abs(x) < 1.65 and abs(y + .95) < .58) and all(np.hypot(x - a, y - b) > .5 for a, b in spots): spots.append((x, y))
        esc = VGroup(*[words(str(rng.choice(list(AZ[:26]))), int(rng.integers(20, 36)), "#CBB9E6").set_opacity(float(rng.uniform(.3, .7))).move_to([x, y, 0]) for x, y in spots])
        self.play(LaggedStart(*[FadeIn(e, scale=.5) for e in esc], lag_ratio=.03), lab.animate.set_opacity(1), sk.animate(rate_func=there_and_back).scale(1.03), run_time=1.6)

        # ---- the page, then the passage as tiles
        self.until(T["b1"] - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); P = lambda s_, z, yy, wt="MEDIUM", c_=PENCIL: words(s_, z, c_, wt).move_to([0, yy, 0]); src = cite("Shannon 1951, p. 56")
        page = VGroup(sheet(6.0, 6.9), P("Prediction and Entropy", 30, 2.65, "SEMIBOLD"), P("of Printed English", 30, 2.2, "SEMIBOLD"), P("By C. E. Shannon", 20, 1.68), P("1951", 17, 1.36, c_="#6B675C"), ink_lines(5.0, 22, last=.6).move_to([0, -1.05, 0])).move_to([0, -8, 0]); self.play(page.animate.move_to([-2.9, 0, 0]), FadeIn(src), run_time=.9, rate_func=rush_from)
        self.until(T["b1"] + 2.55); who = VGroup(Circle(.42, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([3.4, 1.0, 0]), ArcPolygon([2.4, -.85, 0], [4.4, -.85, 0], arc_config=[{"angle": 0}, {"angle": PI * .95}], stroke_width=0, fill_color=INK, fill_opacity=.95)); tq = VGroup(*[back([2.42 + .66 * k, -1.6, 0], .55) for k in range(4)]); qm = words("?", 50, GOLD, "SEMIBOLD").move_to([4.55, 1.35, 0]); self.play(FadeIn(who, shift=UP * .15), FadeIn(tq), run_time=.5); self.play(FadeIn(qm, scale=1.4), run_time=.3)
        self.until(T["b2"] + 1.4); self.play(*[FadeOut(m) for m in (page, who, qm, tq)], run_time=.4); s, pit = .295, .338; ys = [2.25, .55, -1.15]
        rows = [tiles(t, y, s, pit, x0=-(37 * pit) / 2) for t, y in zip(TEXT, ys)]; every = [t for r in rows for t in r]; nums = [words(str(g), 20 if g < 10 else 17, GOLD if g == 1 else INK, "SEMIBOLD").move_to([t.at[0], t.at[1] - .42, 0]) for r, gs in zip(rows, G) for t, g in zip(r, gs)]
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=.2), run_time=.8); n = self.span(T["b2"] + 2.7, T["b3"] + 2.0 - T["b2"] - 2.7)
        self.play(*wave(every, n, .05), *[FadeIn(q, shift=DOWN * .08, rate_func=squish_rate_func(smooth, .95 * k / 101, .95 * k / 101 + .05), run_time=n) for k, q in enumerate(nums)], run_time=n); leg = words("how many guesses each letter took", 24, DIM).move_to([0, 3.15, 0]); self.play(FadeIn(leg), run_time=.4)

        # ---- mostly ones
        flat = [g for gs in G for g in gs]; ones = [q for q, g in zip(nums, flat) if g == 1]; rest = [q for q, g in zip(nums, flat) if g != 1]; tl1 = [t for t, g in zip(every, flat) if g == 1]
        self.until(T["c1"] + .3); self.play(*[q.animate.set_opacity(.3) for q in rest], LaggedStart(*[q.animate.scale(1.35) for q in ones], lag_ratio=.01), *[t.animate.fade(.75) for t, g in zip(every, flat) if g != 1], run_time=1.1)
        self.until(T["c1"] + 3.0); W = 10; bar = Rectangle(width=W, height=.34, stroke_color=SLATE, stroke_width=1.5, fill_color=NIGHT, fill_opacity=1).move_to([0, -2.5, 0]); f = Rectangle(width=W * 79 / 102, height=.34, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([-W / 2, -2.5, 0], aligned_edge=LEFT); tx = words("79 of 102 right on the first guess", 32, INK, "SEMIBOLD").move_to([0, -3.1, 0]); self.play(FadeIn(bar), GrowFromEdge(f, LEFT), run_time=1.6); self.play(FadeIn(tx), run_time=.4)

        # ---- the range on a ruler of bits
        self.until(T["d1"] - .45); kept = VGroup(*every, *nums); self.remove(*rows, *every, *nums); self.add(kept); self.play(*[FadeOut(m) for m in self.mobjects if m not in (src, kept)], kept.animate.scale(.6).move_to([0, 2.4, 0]), run_time=.7); s2 = cite("Shannon 1951, p. 64"); XB = lambda b: -5.9 + b * 2.4; Y = -1.45; ax = Line([XB(0), Y, 0], [XB(4.95), Y, 0], color=DIM, stroke_width=2.4); tk = VGroup(*[VGroup(Line([XB(b), Y, 0], [XB(b), Y - .18, 0], color=DIM, stroke_width=2.4), words(str(b), 26, DIM).move_to([XB(b), Y - .48, 0])) for b in range(5)]); un = words("bits per letter", 24, DIM).move_to([XB(4.45), Y - .95, 0])
        R = LET["scores"]; pts = [("none", LET["blind"]), ("0", R[0]["new_text"]), ("1", R[1]["new_text"]), ("2", R[2]["new_text"]), ("3", R[3]["new_text"]), ("5", R[5]["new_text"])]
        our = VGroup(*[VGroup(glow_dot([XB(v), Y, 0], .085, GOLD), words(n_, 24, GOLD, "SEMIBOLD").move_to([XB(v), Y + .45, 0])) for n_, v in pts]); ol = words("our machines, by memory", 24, GOLD, "SEMIBOLD").move_to([XB(3.3), Y + 1.05, 0]); nt = ours("different texts, so compare loosely")
        self.play(Create(ax), FadeIn(tk), FadeIn(un), FadeOut(src), FadeIn(s2), run_time=.8); self.play(LaggedStart(*[FadeIn(o, scale=1.3) for o in our], lag_ratio=.15), FadeIn(ol), FadeIn(nt), run_time=1.1)
        self.until(T["d2"] + .2); band = VGroup(*[Rectangle(width=2.4 * .7 + .05 * k, height=1.5 + .08 * k, stroke_width=0, fill_color=INK, fill_opacity=.016).move_to([XB(.95), Y + .1, 0]) for k in range(12)]); ed_ = VGroup(*[Line([XB(b), Y - .65, 0], [XB(b), Y + .85, 0], color=INK, stroke_width=3.5) for b in (.6, 1.3)]); en = VGroup(*[words(str(b), 32, INK, "SEMIBOLD").move_to([XB(b), Y + 1.15, 0]) for b in (.6, 1.3)]); pl = words("people", 30, INK, "SEMIBOLD").move_to([XB(.95), Y + 1.68, 0])
        self.play(FadeIn(band), run_time=.5); self.until(T["d2"] + .8); self.play(Create(ed_[0]), FadeIn(en[0]), run_time=.4); self.until(T["d2"] + 1.8); self.play(Create(ed_[1]), FadeIn(en[1]), FadeIn(pl), run_time=.5)
        from s03_surprise import coin, Toss
        c = coin([XB(.95), 1.95, 0], .85); self.until(T["d2"] + 3.6); self.play(FadeOut(kept), run_time=.4); self.until(T["d2"] + 4.1); self.play(Toss(c, 4, .7), run_time=1.0); cl = words("≈ 1 bit: one coin flip per letter", 38, INK, "SEMIBOLD").move_to([XB(.95) + 1.3, 1.95, 0], aligned_edge=LEFT); self.play(FadeIn(cl), run_time=.4)
        self.until(T["e1"] + .3); self.play(*[e.animate(rate_func=there_and_back).shift(RIGHT * d) for e, d in zip(ed_, (-.16, .16))], band.animate(rate_func=there_and_back).stretch(1.14, 0), run_time=1.6)
        self.until(T["e2"] + .3); last = our[5]; v = words("1.79", 34, GOLD, "SEMIBOLD").move_to([XB(1.79) + .1, Y + 1.0, 0]); self.play(FadeOut(ol), Flash([XB(1.79), Y, 0], color=GOLD, line_length=.22, flash_radius=.25), FadeIn(v, shift=UP * .1), run_time=.6)
        self.until(END - .5); self.play(*[FadeOut(q) for q in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
