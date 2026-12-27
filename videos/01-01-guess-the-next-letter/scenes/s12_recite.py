"""1.1, scene 12: reciting, and phrases nobody has counted. Counts are ours (data/), the 2007 figures are cited."""
from kit import *

T = dict(a1=0.5, a2=3.7, a3=12.7, a4=17.5, b1=21.7, c1=36.1)
END = 44.2
MUSIC = [(0, .4), (12.5, .3), (17.5, .5), (21.7, .5), (32, .3), (36, .3), (41, .1)]
F = LET["followers"]; COPY = LET["memory_10_longest_copy"].strip(); R10 = LET["scores"][10]


class Recite(Voice):
    SID, T = "s12", T

    def construct(self):
        # ---- a hundred ten-letter strings
        once, never = round(100 * R10["contexts_seen_once"] / R10["contexts_seen"]), round(100 * R10["context_never_seen"]); assert (once, never) == (76, 48); PP = .37; note = ours("ours: ten letters of memory")
        def grid(x, on): return VGroup(*[RoundedRectangle(width=.3, height=.3, corner_radius=.05, stroke_color=SLATE, stroke_width=1.2, fill_color=on, fill_opacity=.95).move_to([x + (q % 10 - 4.5) * PP, 2.95 - (q // 10) * PP, 0]) for q in range(100)])
        def cap(x, a, b, c): g = VGroup(words(a, 27, INK, "SEMIBOLD"), words(b, 27, c, "SEMIBOLD")); [m.move_to([x, -1.1 - .47 * k, 0]) for k, m in enumerate(g)]; return g
        g1 = grid(-3.5, "#59627A"); t1 = cap(-3.5, "ten-letter strings in the book", "76 of 100 occur only once", GOLD); both = VGroup(g1, t1); both.scale(1.5).move_to([0, .15, 0]); self.play(LaggedStart(*[FadeIn(c, scale=.5) for c in g1], lag_ratio=.01), FadeIn(note), run_time=1.4); self.play(FadeIn(t1[0]), run_time=.35)
        self.on("a2", "only", d=-.5); self.play(LaggedStart(*[c.animate.set_fill(GOLD) for c in g1[:once]], lag_ratio=.02), FadeIn(t1[1]), run_time=.9)
        # reciting: the frame slides, and there is only one way on
        tx = line(COPY, -6.2, -2.95, 42, INK); n0 = 10; m_ = typed([COPY.replace(" ", "n")], -6.2, -2.95, 42, 0, INK, "MEDIUM")[0]; xs = [(q.get_left()[0], q.get_right()[0]) for q in m_]; let = [i for i, c in enumerate(COPY) if c != " "]; assert len(m_) == len(COPY); idx = range(len(xs)); lo, hi = [a for a, _ in xs], [b for _, b in xs]; head = ValueTracker(n0)
        def fr(): h = head.get_value(); a, b = np.interp(h - 10, idx, lo) - .08, np.interp(h - 1, idx, hi) + .08; return RoundedRectangle(width=b - a, height=.8, corner_radius=.12, stroke_color=GOLD, stroke_width=3.5).move_to([(a + b) / 2, -2.76, 0])
        fm = always_redraw(fr); self.on("a2", "so", d=-.15); self.play(both.animate.scale(1 / 1.5).move_to([-3.5, .85, 0]), run_time=.6); self.play(*[FadeIn(q) for q, i in zip(tx, let) if i < n0], FadeIn(fm), run_time=.35); sp = len(COPY) - n0; self.play(head.animate(rate_func=linear).set_value(len(COPY)), *[FadeIn(q, rate_func=squish_rate_func(smooth, (i - n0) / sp * .95, (i - n0) / sp * .95 + .05)) for q, i in zip(tx, let) if i >= n0], run_time=max(1, self.t("a2", "guessing", 0, .2) - self.renderer.time))
        self.on("a3", "new", d=-.35); g2 = grid(3.5, "#C9CEDA"); t2 = cap(3.5, "ten letters from new pages", "48 of 100 never seen", "#A4ACBE"); self.play(LaggedStart(*[FadeIn(c) for c in g2], lag_ratio=.005), FadeIn(t2[0]), run_time=.7); self.on("a3", "half", d=-.2); self.play(LaggedStart(*[c.animate.set_fill(NIGHT) for c in g2[::-1][:never]], lag_ratio=.02), run_time=1.0); self.play(FadeIn(t2[1]), run_time=.3)

        # ---- on which text?
        self.until(T["a4"] - .3); self.clear_all(.3); H, YB = 1.6, -1.95; own, new = R10["own_text_blended"], R10["new_text"]; ln = Line([-5.4, YB, 0], [5.4, YB, 0], color=SLATE, stroke_width=1.6); nm = [words(s, 32, INK, "SEMIBOLD").move_to([x, YB - .5, 0]) for s, x in (("pages it has read", -3), ("new pages", 3))]; lw, hg = bricks(own, -3, YB + .02, 2.2, h=H), bricks(new, 3, YB + .02, 2.2, h=H); v = [words(f"{b:.2f} bits", 44, GOLD, "SEMIBOLD").move_to([x, YB + b * H + .5, 0]) for b, x in ((own, -3), (new, 3))]
        self.play(FadeIn(ln), FadeIn(note), drop(lw, .5), run_time=.5); self.on("a4", "low", d=-.1); self.play(FadeIn(v[0]), run_time=.35); self.on("a4", "which", d=-.25); q = words("on which text?", 54, INK, "SEMIBOLD").move_to([-3, 2.2, 0]); self.play(FadeIn(q, scale=1.15), FadeIn(nm[0]), FadeIn(nm[1]), run_time=.4); self.play(drop(hg, .6), run_time=.6); self.play(FadeIn(v[1]), run_time=.3)

        # ---- two trillion words
        self.until(T["b1"] - .1); self.clear_all(.35); bk = novel([-3.4, -.1, 0], 3.6, 5.0); self.play(FadeIn(bk, scale=.95), run_time=.45); self.on("b1", "little", d=-.3); self.play(bk.animate.scale(.12), run_time=.8); src = cite("Brants et al. 2007"); PC = lambda s_, y, z=29, w_="SEMIBOLD": words(s_, z, PENCIL, w_).move_to([-3.4, y, 0])
        self.on("b1", "in", d=-.1); pg = VGroup(sheet(5.8, 6.7).move_to([-3.4, 0, 0]), PC("Large Language Models", 2.35, 35), PC("in Machine Translation", 1.85, 35), PC("Google, 2007", 1.25, 22, "MEDIUM"), ink_lines(4.8, 20, last=.5).move_to([-3.4, -1.2, 0])); self.play(FadeIn(pg, shift=UP * .4), FadeOut(bk), FadeIn(src), run_time=.6)
        self.on("b1", "two", d=-.2); tr = words("2,000,000,000,000", 50, INK, "SEMIBOLD").move_to([3.1, .5, 0]); tw = words("words from the web", 32, DIM).move_to([3.1, -.2, 0]); self.play(LaggedStart(*[FadeIn(q_) for q_ in tr], lag_ratio=.08), FadeIn(tw), run_time=1.0)
        self.on("b1", "of", 0, -.2); self.play(*[FadeOut(m) for m in (pg, tr, tw)], run_time=.35); rng = np.random.default_rng(12); order = rng.permutation(100); L_ = []
        for q in range(100): p_ = [(q % 20 - 9.5) * .64, 1.75 - (q // 20) * .82, 0]; L_.append(VGroup(*[Circle(.22 * a_, stroke_width=0, fill_color=GOLD, fill_opacity=o_).move_to(p_) for a_, o_ in ((1.75, .05), (1.45, .08), (1.2, .12))], Circle(.21, stroke_color=GOLD, stroke_width=1.6, fill_color=GOLD, fill_opacity=.95).move_to(p_)))
        hd = words("five-word phrases in new text", 34, INK, "SEMIBOLD").move_to([0, 2.95, 0]); self.play(LaggedStart(*[FadeIn(l_) for l_ in L_], lag_ratio=.01), FadeIn(hd), run_time=1.0); ca = words("very rare words were left out of the tables", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)
        self.on("b1", "forty-four", d=-.1); self.play(FadeIn(ca), LaggedStart(*[AnimationGroup(L_[q][:3].animate.set_opacity(0), L_[q][3].animate.set_fill(NIGHT).set_stroke(SLATE)) for q in order[:44]], lag_ratio=.04), run_time=1.5); ct = VGroup(words("56 in the tables", 36, GOLD, "SEMIBOLD"), words("44 not", 36, "#A4ACBE", "SEMIBOLD")).arrange(RIGHT, buff=1.2).move_to([0, -2.6, 0]); self.play(FadeIn(ct), run_time=.4)

        # ---- the longer the stretch
        self.until(T["c1"] - .45); self.clear_all(.35); row = tiles("THE BUT ", .6, .8, .9, 7, -2.7); lamp = halo(.75, .85, row[7].at, GOLD, .36, .11, 10, .1); X = [t.at[0] for t in row]; assert [sum(F[c].values()) for c in ("BUT", "E BUT", " THE BUT")] == [569, 105, 3]
        fr = lambda k: RoundedRectangle(width=.9 * k + .12, height=1.2, corner_radius=.16, stroke_color=GOLD, stroke_width=4).move_to([(X[7 - k] + X[6]) / 2, .6, 0]); fm = fr(3); num = lambda n_: words(f"seen {n_:,} times", 44, GOLD, "SEMIBOLD").move_to([0, -.95, 0]); c0 = num(569); self.play(FadeIn(lamp), FadeIn(row), FadeIn(fm), FadeIn(c0), FadeIn(ours()), run_time=.4)
        for k, n_, t in ((5, 105, .3), (7, 3, 1.05)): self.until(T["c1"] + t); c1 = num(n_); self.play(Transform(fm, fr(k)), gone(c0, .35), come(c1, .4), run_time=.55); c0 = c1
        ex = tiles("ALL LOOKED AT ", .6, .8, .9, 14, X[0] - 14 * .9); self.on("c1", "can", d=-.3); wide = RoundedRectangle(width=30, height=1.2, corner_radius=.16, stroke_color=GOLD, stroke_width=4).move_to([X[6] + .46 - 15, .6, 0]); c1 = words("never seen", 44, INK, "SEMIBOLD").move_to([0, -.95, 0]); self.add(ex); self.play(VGroup(lamp, row, ex).animate.shift(RIGHT * 2.6), Transform(fm, wide.shift(RIGHT * 2.6)), gone(c0, .35), come(c1, .4), run_time=1.1)
        self.on("c1", "machine", d=-.1); self.play(fm.animate.set_stroke(opacity=.1), lamp.animate.set_opacity(0), c1.animate.set_opacity(.35), *[t.animate.fade(.75) for t in (*row, *ex)], run_time=1.8)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
