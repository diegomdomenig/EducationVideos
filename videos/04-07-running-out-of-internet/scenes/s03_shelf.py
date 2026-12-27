"""4.7, scene 3: a shelf of 1,000 books, copied nine times by a copier that makes no mistakes."""
from kit import *

T = dict(a1=0.3, b1=13.6, c1=27.5, d1=40.0, e1=47.4, f1=55.7, g1=67.3)
END = 82.0
MUSIC = [(0, .55), (14, .6), (28, .4), (39, .1), (42, .6), (50, .4), (58, .95), (68, .5), (84, .3)]
X0, Y0 = -6.3, -3.45


def main(m, c, v):
    """round: 0 to 9 along the replaced shelves; common, rare: light of the 175 copies and of the single ones; dim: darkness of all others."""
    u = v["round"]; k = min(int(u), 8); f = u - k; d = v["dim"]; now = REPL[k]; g0 = single(REPL[0]); rare = set(REPL[0][g0].tolist())
    only = None if d < .01 else (lambda t: 1 - d if not ((t == 0 and v["common"] > .5) or (t in rare and v["rare"] > .5)) else 1.)
    c.save(); c.translate(0, v["dy"]); c.scale(v["s"], v["s"])
    if d < .01 and f < 1e-3: place(c, f"r{k}", REPL[k], X0, Y0, W0, H0, 1., glow=1.) if v["glow"] > .99 else books(c, X0, Y0, W0, H0, REPL[k], glow=v["glow"])
    else: books(c, X0, Y0, W0, H0, now, REPL[k + 1], f, glow=v["glow"], only=only)
    c.restore()


class Shelf(S):
    T, sid = T, "s03_shelf"
    def construct(self):
        P = Painted(main, round=0., a=0., common=0., rare=0., dim=0., glow=0., dy=0., s=1.); self.add(P); toy = tag("our toy"); self.play(P.to("a", 1), FadeIn(toy), run_time=.5); self.on("a1", "books", d=-.2); h1 = plate("1,000 books", -2.6, 3.55, 26); self.play(FadeIn(h1), run_time=.3); self.on("a1", "200", d=-.1); h2 = plate("200 titles", 2.6, 3.55, 26); self.play(FadeIn(h2), run_time=.3)
        self.on("a1", "of", d=-.3); P.set(common=1.); self.play(P.to("dim", .82), run_time=.5); self.on("a1", "175", d=-.1); h3 = plate("one title, 175 copies", 0, .15, 38); self.play(FadeIn(h3), run_time=.3); self.on("a1", "87", d=-.35); P.set(common=0., rare=1.); self.play(FadeOut(h3), P.to("glow", 1), run_time=.5); h4 = plate("87 titles, one copy each", 0, .15, 38, GOLD); self.play(FadeIn(h4), run_time=.3); self.on("a1", "those", d=.1); self.play(FadeOut(h4), P.to("dim", 0), run_time=.6)
        # ---- the copier
        self.until(self.T["b1"] - .1); seen = ValueTracker(0.); made = ValueTracker(0.)
        def copying(m, c, v):
            place(c, "r0", REPL[0], -6.3, .35, W0, 3.05); boards(c, -6.3, -3.55, W0, 3.05, v["shelf2"]); q = v["seen"]
            if 0 < q < 1: r_ = int(q * 8); x = -6.3 + (q * 8 - r_) * W0; y = .35 + (7 - r_) * 3.05 / 8; rect(c, x - .5, y - .02, .5, .40, GOLD, .25); stroke(c, [(x, y - .04), (x, y + .42)], .05, GOLD)
            if v["made"] > .001:
                n = int(1000 * v["made"]); o_ = ORDER[:n]; bw, bh = W0 / C_, 3.05 / R_ * .93; g = G1
                for j, s_ in enumerate(o_): X, Y = spot(s_, -6.3, -3.55, W0, 3.05); fall = clip01((1000 * v["made"] - j) / max(4, 60 * v["made"])); book_(c, X, Y + (1 - fall) ** 2 * 1.2, bw, bh, REPL[1][s_], fall, 0.)
        ORDER = np.random.default_rng(6).permutation(N); G1 = single(REPL[1]); Q = Painted(copying, a=0., seen=0., made=0., shelf2=0.); self.add(Q); self.play(P.to("a", 0), FadeOut(h1), FadeOut(h2), Q.to("a", 1), run_time=.5)
        self.on("b1", "goes", d=-.3); self.play(Q.to("seen", 1, rate_func=linear), run_time=self.left("b1", "then", d=-.1)); ta = VGroup(*[plate(w_, x_, 1.9, 30, cl) for w_, x_, cl in (("175 in 1,000", -4.1, INK), ("85 in 1,000", 0, INK), ("1 in 1,000", 4.1, GOLD))]); self.play(Q.to("shelf2", 1), run_time=.3); self.on("b1", "drawing", d=-.2); self.play(LaggedStart(*[FadeIn(x) for x in ta], lag_ratio=.3), run_time=.6); self.play(Q.to("made", .62, rate_func=rate_functions.ease_in_quad), run_time=self.left("b1", "will", d=.2)); qq = label("?", 0, -2.6, 130, GOLD, "BOLD").set_z_index(20); self.play(FadeIn(qq, scale=1.3), run_time=.35)
        # ---- one gold book
        self.until(self.T["c1"] - .1)
        def one(m, c, v):
            b = v["b"]; x = -5.0; book_(c, x - .75, -2.2, 1.6, 5.0, SINGLE, b, 1., 0.); k = v["ticks"]
            if v["grid"] > .01:
                for j in range(int(k)): i, q = divmod(j, 40); rect(c, -2.2 + q * .213, 2.55 - i * .213, .15, .15, "#59617A" if j != 617 else "#59617A", v["grid"])
            if v["many"] > .01:
                for j in range(100): i, q = divmod(j, 20); lost = LOST[j]; o = v["many"] * clip01(v["many"] * 1.5 - j / 200); xx, yy = -5.95 + q * .60, 1.75 - i * 1.22; z = lost * v["out"]; book_(c, xx, yy, .44, 1.12, SINGLE, o, 1 - z, .80 * z)
        SINGLE = int(REPL[0][single(REPL[0])][5]); LOST = np.zeros(100); LOST[np.random.default_rng(3).permutation(100)[:37]] = 1; O = Painted(one, a=0., b=1., ticks=0., grid=1., many=0., out=0.); self.add(O); self.play(Q.to("a", 0), FadeOut(ta), FadeOut(qq), O.to("a", 1), run_time=.45); self.remove(Q)
        self.on("c1", "1", 2, d=-.3); e1 = label("1 in 1,000", 2.0, 3.1, 40, GOLD, "BOLD"); self.play(FadeIn(e1), run_time=.3); self.on("c1", "there", d=-.2); self.play(O.to("ticks", 1000, rate_func=linear), run_time=1.4); e2 = label("1,000 draws", 2.0, -3.45, 38, INK, "BOLD"); self.play(FadeIn(e2), run_time=.25); self.on("c1", "average", d=-.1); av = plate("on average: once", 2.0, .0, 42, INK); self.play(FadeIn(av), run_time=.3); self.on("c1", "how", d=-.2); av2 = plate("not at all: how often?", 2.0, .0, 42, GOLD); self.play(FadeOut(av), FadeIn(av2), run_time=.35); self.play(pop(av2, 1.06, 1.)); self.until(self.T["d1"] - 1.1)
        O.set(); self.play(*[FadeOut(x) for x in (e1, e2, av2)], O.to("b", 0), O.to("grid", 0), O.to("many", 1), run_time=.8); self.on("d1", "more", d=-.1); self.play(O.to("out", 1), run_time=.5); e3 = label("37 of 100 times", 0, 3.25, 46, GOLD, "BOLD"); self.play(FadeIn(e3), run_time=.3)
        # ---- the first round
        self.on("d1", "run", d=-.3); P.set(round=0., glow=1., dim=0., common=0., rare=0.); self.add(P); self.play(O.to("a", 0), FadeOut(e3), P.to("a", 1), run_time=.4); self.remove(O); self.on("d1", "30", d=-.6); self.play(P.to("round", .999, rate_func=linear), run_time=1.9); P.set(round=1.); h5 = plate("30 gold ones gone", 0, .15, 42, WRONG); self.play(FadeIn(h5), run_time=.3)
        # ---- the next model sees only this
        self.until(self.T["e1"] + .1); self.play(FadeOut(h5), P.to("dim", .55), run_time=.4); self.on("e1", "title", d=-.3)
        t0 = left_of("what the next model counts", -3.6, 1.75, 32, SOFT); rows = VGroup(*[VGroup(box_, left_of(nm, -2.9, y - .13, 34, cl), label(n_, 3.0, y - .15, 42, cl2, "BOLD")) for nm, n_, cl, cl2, y, box_ in ((a_, b_, c_, d_, y_, RoundedRectangle(width=7.6, height=.86, corner_radius=.1, stroke_color=EDGE, stroke_width=2, fill_color=PANEL, fill_opacity=.97).move_to([0, y_, 0])) for a_, b_, c_, d_, y_ in ((f"a common title", str(int(np.sum(REPL[1] == 0))), INK, INK, 1.0), ("a rare one", "2", INK, INK, 0.05), ("one that's missing", "0", GOLD, WRONG, -.9)))]).set_z_index(14); t0.set_z_index(14); bk = RoundedRectangle(width=8.3, height=4.1, corner_radius=.15, stroke_color=EDGE, stroke_width=2, fill_color=DARK, fill_opacity=.97).move_to([0, .35, 0]).set_z_index(13); self.play(FadeIn(bk), FadeIn(t0), LaggedStart(*[FadeIn(x) for x in rows], lag_ratio=.3), run_time=.9); self.on("e1", "never", d=-.3); self.play(rows[2][0].animate.set_stroke(WRONG, 5), run_time=.3); self.play(pop(rows[2][2], 1.4, .7))
        # ---- nine rounds
        self.until(self.T["f1"] - .1); self.play(FadeOut(bk), FadeOut(t0), FadeOut(rows), P.to("dim", 0), run_time=.4); cnt = [200, 164, 141, 124, 110, 101, 88, 78, 74, 73]
        n = redraw(lambda: VGroup(RoundedRectangle(width=6.4, height=.68, corner_radius=.12, stroke_color=EDGE, stroke_width=2, fill_color=DARK, fill_opacity=.96).move_to([0, 3.55, 0]), left_of(f"round {int(P['round'] + 1e-6)}", -2.9, 3.44, 30, SOFT), left_of(f"{cnt[int(P['round'] + 1e-6)]} titles", .5, 3.42, 34, GOLD, "BOLD")).set_z_index(16)); self.add(n); left = self.t("f1", "73", d=-.2) - self.renderer.time
        for k in range(1, 9): self.play(P.to("round", k + 1, rate_func=linear), run_time=max(.45, left / 8.4 if k > 2 else left / 7.2))
        self.on("f1", "although", d=0); self.play(P.to("glow", 1), run_time=.1); rare_now = plate("73 of 200 titles left", 0, .15, 44, GOLD); self.play(FadeIn(rare_now), run_time=.35); self.wait(.6)
        # ---- the same with text: rare words go first, and a slip is copied on
        self.until(self.T["g1"] - .1); W_ = [("the", 0), ("misericord", 1), ("church", 0), ("of", 0), ("gargoyle", 1), ("stone", 0), ("clerestory", 1), ("old", 0), ("was", 0), ("sexton", 1), ("tower", 0), ("ashlar", 1), ("and", 0), ("built", 0), ("lychgate", 1), ("in", 0), ("window", 0), ("corbel", 1)]
        def tile(s_, g_, x, y): t = label(s_, x, y - .16, 44, GOLD if g_ else SOFT); return VGroup(RoundedRectangle(width=t.width + .52, height=1.2, corner_radius=.14, stroke_color=GOLD if g_ else EDGE, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]), t)
        tl, yy = VGroup(), 2.7
        for r_ in range(4):
            row = [tile(s_, g_, 0, yy) for s_, g_ in W_[r_ * 5:r_ * 5 + 5]]; wd = sum(t.width for t in row) + .28 * (len(row) - 1); x = -wd / 2
            for t in row: t.shift(RIGHT * (x + t.width / 2)); x += t.width + .28; tl.add(t)
            yy -= 1.72
        ill = tag("illustration"); self.remove(n); self.play(P.to("a", 0), FadeOut(rare_now), FadeOut(toy), FadeIn(ill), LaggedStart(*[FadeIn(t) for t in tl], lag_ratio=.03), run_time=.6); self.remove(P); gold = [t for t, (s_, g_) in zip(tl, W_) if g_]; self.on("g1", "rare", d=0.); self.play(LaggedStart(*[t.animate.set_opacity(.10) for t in gold], lag_ratio=.35), run_time=2.0); self.on("g1", "want", d=-.2); self.play(*[pop(t, 1.08, .8) for t in gold])
        self.on("g1", "on", 1, d=-.1)
        def slip(m, c, v):
            for k in range(3):
                x = -4.5 + 4.5 * k; o = clip01(v["n"] * 3 - k)
                if o < .01: continue
                rect(c, x - 1.9 + .06, -2.45 - .07, 3.8, 5.3, "#000000", .4 * o); rect(c, x - 1.9, -2.45, 3.8, 5.3, PAPER, o)
                for i, w_ in enumerate((3.2, 3.0, 3.2, 2.0)): rect(c, x - 1.6, 2.35 - i * .27, w_, .10, "#9A9484", o)
                rabbit(c, x - .1, -2.0, 1.35, "#FBF8EF" if k == 0 and v["blue"] < .5 else "#3B82F6", 1, o)
        Z = Painted(slip, a=0., n=0., blue=0.); self.add(Z); self.play(FadeOut(tl), FadeOut(ill), Z.to("a", 1), run_time=.35); mine = tag("our reading"); self.play(FadeIn(mine), Z.to("n", .34), run_time=.4)
        def cap(x, s_, col): return label(s_, x, .75, 29, col, "BOLD").set_z_index(4)
        c0 = cap(-4.5, "a white-tailed one", PENCIL); self.play(FadeIn(c0), run_time=.25); self.on("g1", "mistakes", d=-.2); c1 = cap(-4.5, "a blue-tailed one", "#C22B3A"); Z.set(blue=1.); self.play(FadeOut(c0), FadeIn(c1), run_time=.3); self.on("g1", "next", d=-.2); c2, c3 = cap(0, "a blue-tailed one", PENCIL), cap(4.5, "a blue-tailed one", PENCIL); self.play(Z.to("n", .67), FadeIn(c2), run_time=.5); self.on("g1", "truth", d=-.1); self.play(Z.to("n", 1), FadeIn(c3), run_time=.5); self.on("g1", "blue", d=-.1); self.play(*[pop(x, 1.08, .8) for x in (c1, c2, c3)]); self.close(END)
