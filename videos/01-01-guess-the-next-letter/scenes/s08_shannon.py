"""1.1, scene 8: Shannon's guessing game, with the guess counts he printed (1951, p. 56)."""
from kit import *

T = dict(a1=0.5, a2=3.6, b1=9.6, c1=18.9, c2=27.2)
END = 31.6
MUSIC = [(0, .2), (4, .4), (12, .5), (20, .6), (28, .4)]
TEXT = ["THERE IS NO REVERSE ", "ON A MOTORCYCLE A ", "FRIEND OF MINE FOUND ", "THIS OUT RATHER ", "DRAMATICALLY THE ", "OTHER DAY "]
ALL = [int(x) for x in "1 1 1 5 1 1 2 1 1 2 1 1 15 1 17 1 1 1 2 1 3 2 1 2 2 7 1 1 1 1 4 1 1 1 1 1 3 1 8 6 1 3 1 1 1 1 1 1 1 1 1 1 1 6 2 1 1 1 1 1 1 2 1 1 1 1 1 1 4 1 1 1 1 1 1 11 5 1 1 1 1 1 1 1 1 1 1 1 6 1 1 1 1 1 1 1 1 1 1 1 1 1".split()]; G = [ALL[sum(map(len, TEXT[:k])):sum(map(len, TEXT[:k + 1]))] for k in range(len(TEXT))]
assert [len(t) for t in TEXT] == [len(g) for g in G] and sum(map(len, G)) == 102 and sum(g.count(1) for g in G) == 79


class Shannon(Voice):
    SID, T = "s08", T

    def construct(self):
        # ---- a bag nobody can open
        sk = sack([0, -.35, 0], 1.95, True); lab = words("English", 54, "#E9DDF5", "SEMIBOLD").move_to([0, -.95, 0]); aura = halo(4.6, 5.2, [0, -.3, 0], "#7A6BB0", 1.5, .025, 14, 1.2); ill = illustration(); self.play(FadeIn(ill), FadeIn(aura), FadeIn(sk, scale=.95), FadeIn(lab, scale=1.1), run_time=.5)
        rng = np.random.default_rng(4); spots = []
        while len(spots) < 26:                                  # loose letters around the word, never on it or on each other
            x, y = rng.uniform(-2.3, 2.3), rng.uniform(-2.65, .75)
            if abs(x) < 2.3 - .75 * max(0, y + .6) and not (abs(x) < 1.65 and abs(y + .95) < .58) and all(np.hypot(x - a, y - b) > .5 for a, b in spots): spots.append((x, y))
        esc = VGroup(*[words(str(rng.choice(list(AZ[:26]))), int(rng.integers(20, 36)), "#CBB9E6").set_opacity(float(rng.uniform(.3, .7))).move_to([x, y, 0]) for x, y in spots])
        self.on("a1", "nobody"); self.play(LaggedStart(*[FadeIn(e, scale=.5) for e in esc], lag_ratio=.03), sk.animate(rate_func=there_and_back).scale(1.03), run_time=1.5)

        # ---- the page, then the passage as tiles
        self.until(T["a2"] - .2); self.clear_all(.35); P = lambda s_, z, yy, wt="MEDIUM", c_=PENCIL: words(s_, z, c_, wt).move_to([0, yy, 0]); src = cite("Shannon 1951, p. 56")
        page = VGroup(sheet(6.0, 6.9), P("Prediction and Entropy", 30, 2.65, "SEMIBOLD"), P("of Printed English", 30, 2.2, "SEMIBOLD"), P("By C. E. Shannon", 22, 1.68), P("1951", 19, 1.32, c_="#6B675C"), ink_lines(5.0, 22, last=.6).move_to([0, -1.05, 0])).move_to([0, -8, 0]); self.play(page.animate.move_to([-2.9, 0, 0]), FadeIn(src), run_time=.9, rate_func=rush_from)
        nm = VGroup(words("1951", 110, GOLD, "SEMIBOLD"), words("Claude Shannon", 52, INK, "SEMIBOLD"), words("information theory", 38, "#A4ACBE")).arrange(DOWN, buff=.3).move_to([3.5, .2, 0]); self.on("a2", "1951", d=.85); self.play(FadeIn(nm[0], scale=1.15), run_time=.35); self.on("a2", "claude", d=-.1); self.play(FadeIn(nm[1], shift=UP * .1), run_time=.35); self.on("a2", "founder", d=0); self.play(FadeIn(nm[2], shift=UP * .1), run_time=.35)
        self.on("a2", "people", d=-.6); self.play(FadeOut(nm), run_time=.25); who = person(3.4, -.75, 1.75, "#C3C9D6"); tq = VGroup(*[back([2.42 + .66 * k, -1.6, 0], .58) for k in range(4)]); qm = words("?", 60, GOLD, "SEMIBOLD").move_to([4.75, 1.45, 0]); self.play(FadeIn(who, shift=UP * .15), FadeIn(tq), run_time=.45); self.play(FadeIn(qm, scale=1.4), run_time=.3)
        self.on("b1", "guess", d=-.2); self.play(*[FadeOut(m) for m in (page, who, qm, tq)], run_time=.35); s, pit = .54, .635; ys = [3.4 - 1.03 * k for k in range(6)]
        rows = [tiles(t, y, s, pit, x0=-(20 * pit) / 2) for t, y in zip(TEXT, ys)]; every = [t for r in rows for t in r]; [t[0][0].set_stroke("#8A94AA", 2.4) for t in every]; nums = [words(str(g), 32 if g < 10 else 27, GOLD if g == 1 else INK, "SEMIBOLD").move_to([t.at[0], t.at[1] - .5, 0]) for r, gs in zip(rows, G) for t, g in zip(r, gs)]
        self.play(LaggedStart(*[FadeIn(t) for t in every], lag_ratio=.005), run_time=.6); leg = words("how many guesses each letter took", 38, "#A4ACBE").move_to([0, -3.1, 0]); n = self.t("b1", "seventy-nine") - .3 - self.renderer.time
        self.play(FadeIn(leg, rate_func=squish_rate_func(smooth, 0, .12)), *wave(every, n, .05), *[FadeIn(q, shift=DOWN * .08, rate_func=squish_rate_func(smooth, .95 * k / 101, .95 * k / 101 + .05), run_time=n) for k, q in enumerate(nums)], run_time=n)
        flat = [g for gs in G for g in gs]; ones = [q for q, g in zip(nums, flat) if g == 1]; rest = [q for q, g in zip(nums, flat) if g != 1]; W = 10; bar = Rectangle(width=W, height=.36, stroke_color=SLATE, stroke_width=1.5, fill_color=NIGHT, fill_opacity=1).move_to([0, -2.72, 0]); f = Rectangle(width=W * 79 / 102, height=.36, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([-W / 2, -2.72, 0], aligned_edge=LEFT); tx = words("79 of 102 right on the first guess", 46, INK, "SEMIBOLD").move_to([0, -3.3, 0])
        self.play(*[q.animate.set_opacity(.3) for q in rest], LaggedStart(*[q.animate.scale(1.18) for q in ones], lag_ratio=.01), *[t.animate.fade(.75) for t, g in zip(every, flat) if g != 1], gone(leg, .3), come(bar), GrowFromEdge(f, LEFT), come(tx), run_time=1.2)

        # ---- the range on a ruler of bits
        self.until(T["c1"] - .35); kept = VGroup(*every, *nums); self.play(*[FadeOut(m) for m in (bar, f, tx)], FadeOut(kept, shift=UP * .4), run_time=.45); s2 = cite("Shannon 1951, p. 64; a hundred letters in view"); XB = lambda b: -5.9 + b * 2.4; Y = -1.45; ax = Line([XB(0), Y, 0], [XB(4.95), Y, 0], color=DIM, stroke_width=2.4); tk = VGroup(*[VGroup(Line([XB(b), Y, 0], [XB(b), Y - .18, 0], color=DIM, stroke_width=2.4), words(str(b), 38, "#A4ACBE").move_to([XB(b), Y - .55, 0])) for b in range(5)]); un = words("bits per letter", 34, "#A4ACBE").move_to([XB(4.2), Y - 1.2, 0])
        R = LET["scores"]; pts = [("blind", LET["blind"]), *[(str(k), R[k]["new_text"]) for k in (0, 1, 2, 3, 5)]]; our = VGroup(*[VGroup(glow_dot([XB(v), Y, 0], .12, GOLD), words(n_, 46, GOLD, "SEMIBOLD").move_to([XB(v), Y + .6, 0])) for n_, v in pts]); ol = words("our machine, by memory", 40, GOLD, "SEMIBOLD").move_to([XB(3.45), Y + 1.45, 0]); nt = words("different texts, so compare loosely", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)
        self.play(Create(ax), FadeIn(tk), FadeIn(un), FadeOut(src), FadeIn(s2), run_time=.6); self.play(LaggedStart(*[FadeIn(o, scale=1.3) for o in our], lag_ratio=.15), FadeIn(ol), FadeIn(nt), run_time=.9)
        band = VGroup(*[Rectangle(width=2.4 * .7 + .05 * k, height=2.7 + .08 * k, stroke_width=0, fill_color=INK, fill_opacity=.016).move_to([XB(.95), Y + .6, 0]) for k in range(12)]); ed_ = VGroup(*[Line([XB(b), Y - .75, 0], [XB(b), Y + 1.95, 0], color=INK, stroke_width=4.5) for b in (.6, 1.3)]); en = VGroup(*[words(str(b), 60, INK, "SEMIBOLD").move_to([XB(b), Y + 2.38, 0]) for b in (.6, 1.3)]); pl = words("people", 29, INK, "SEMIBOLD").move_to([XB(.95), Y + 1.25, 0])
        self.on("c1", "zero"); self.play(FadeIn(band), Create(ed_[0]), FadeIn(en[0]), run_time=.5); self.on("c1", "one", d=0); self.play(Create(ed_[1]), FadeIn(en[1]), FadeIn(pl), run_time=.5)
        c = coin([XB(.95), 2.5, 0], .85); self.on("c1", "coin", d=-.8); self.play(Toss(c, 4, .7), run_time=1.0); cl = words("≈ 1 bit: one coin flip per letter", 46, INK, "SEMIBOLD").move_to([XB(.95) + 1.25, 2.5, 0], aligned_edge=LEFT); self.play(FadeIn(cl), run_time=.35)
        self.on("c2", "pays", d=-.1); self.play(FadeOut(ol), Flash([XB(1.79), Y, 0], color=GOLD, line_length=.22, flash_radius=.25), run_time=.4); v = words("1.79", 72, GOLD, "SEMIBOLD").move_to([XB(1.79) + .8, Y + 1.45, 0]); self.play(FadeIn(v, shift=UP * .1), run_time=.35)
        self.on("c2", "plenty"); gap = Arrow([XB(1.74), Y + .2, 0], [XB(1.02), Y + .2, 0], buff=0, color=GOLD, stroke_width=6, tip_length=.2); self.play(GrowArrow(gap), run_time=.7)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
