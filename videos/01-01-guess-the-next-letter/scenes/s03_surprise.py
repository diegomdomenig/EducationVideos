"""1.1, scene 3: surprise in bits. The players and the viewer's bars are illustrations."""
from kit import *

T = dict(a1=0.7, a2=5.2, b1=10.1, c1=14.4, c2=18.5, d1=23.4, d2=27.9, d3=31.3, d4=34.5, e1=37.2, e2=42.3, f1=46.8, f2=50.1, g1=56.1, g2=58.9, g3=65.1, h1=70.7, i1=75.8, i2=79.7, j1=83.3)
END = 91.9
MUSIC = [(0, .4), (14, .3), (30, .6), (42, .3), (55, .6), (68, .5), (76, .9), (82, .6)]


def pile(n, x, y, across=5, d=.16, r=.07):
    return VGroup(*[Circle(r, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([x + (k % across - (across - 1) / 2) * d, y + .08 + d * (k // across), 0]) for k in range(n)])


def coin(at, s=.62):
    return VGroup(halo(2 * s, 2 * s, at, INK, .25, .035, 8, s), Circle(s, stroke_color=INK, stroke_width=3.5, fill_color=["#7D8496", "#D9DDE6"], fill_opacity=1).set_sheen_direction(UR).move_to(at), Circle(s * .78, stroke_color="#5B6274", stroke_width=2).move_to(at), words("H", 44 * s / .62, "#2C3140", "BOLD").move_to(at))


class Toss(Animation):
    """A coin goes up, turns in the air and lands."""
    def __init__(self, m, turns=5, up=1.0, **k): self.turns, self.up = turns, up; super().__init__(m, **{"run_time": 1.0, "rate_func": linear, **k})
    def interpolate_mobject(self, a):
        c = np.cos(PI * self.turns * 2 * a); self.mobject.become(self.starting_mobject.copy().stretch(max(abs(c), .04), 1).shift(UP * self.up * 4 * a * (1 - a)).fade(max(0, 1 - 6 * a)) if a < 1 else self.starting_mobject.copy())


CHANCE = [.35, .57, .81, .81, .05, .25, .25, .25, .93, .93, .93, .66, .93, .93, 1, .93, 1]      # illustration: the viewer's bars, as the chances printed on screen
BITS = [float(-np.log2(c)) + 0.0 for c in CHANCE]; assert max(abs(a - b) for a, b in zip(BITS, YOU)) < .13 and f"{np.prod(CHANCE):.6f}" == "0.000044"


class Surprise(TimedScene):
    def construct(self):
        # ---- two players, one L
        t = Tile("L", [0, 2.7, 0], .95); lamp = halo(.9, 1.0, t.at, GOLD, .45, .09, 10, .12); self.play(FadeIn(lamp), FadeIn(t), run_time=.4); cols = "CLT "; sides = VGroup(); L = []; nums = VGroup(); rest = VGroup()
        for x0, name, sp in ((-3.7, "Player 1", dict(C=24, L=1, T=62, **{" ": 13})), (3.7, "Player 2", dict(C=20, L=25, T=42, **{" ": 13}))):
            g = VGroup(Line([x0 - 2.6, -2.2, 0], [x0 + 2.6, -2.2, 0], color=SLATE, stroke_width=1.6), words(name, 28, INK, "SEMIBOLD").move_to([x0, 1.35, 0]))
            for k, c in enumerate(cols):
                x = x0 + (k - 1.5) * 1.25; p = pile(sp[c], x + (.32 if sp[c] == 1 else 0), -2.2); g.add(glyph(c, [x, -2.55, 0], 30, INK if c == "L" else DIM))
                if c == "L": L.append(p); nums.add(words(str(sp[c]), 32, GOLD, "SEMIBOLD").move_to([x, -2.2 + .1 + .16 * np.ceil(sp[c] / 5) + .32, 0]))
                else: rest.add(p)
            sides.add(g)
        note = illustration(); self.play(FadeIn(sides), LaggedStart(*[FadeIn(d, shift=DOWN * .25) for q in (*L, *rest) for d in q], lag_ratio=.004), FadeIn(note), run_time=1.4)
        self.until(T["a1"] + 2.9); self.play(*[Indicate(p, 1.08, INK) for p in (rest[1], rest[4])], run_time=.8)
        self.until(T["a2"] + .2); self.play(Flip(t), run_time=.5); self.until(T["a2"] + 1.7); self.play(L[0].animate.set_fill(GOLD), FadeIn(nums[0], shift=UP * .1), run_time=.5); self.until(T["a2"] + 3.2); self.play(L[1].animate.set_fill(GOLD), FadeIn(nums[1], shift=UP * .1), run_time=.5)
        self.until(T["b1"]); self.play(rest.animate.set_fill(opacity=.16), run_time=.8)
        boxes = VGroup(*[SurroundingRectangle(VGroup(p, n), color=GOLD, buff=.14, corner_radius=.1, stroke_width=2.2) for p, n in zip(L, nums)]); self.until(T["b1"] + 1.4); self.play(Create(boxes), run_time=.7)

        # ---- the ruler: coins, light, bricks
        self.until(T["c1"] + .3); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.45); XS = (-4.4, 0, 4.4); H = .42; BY = -2.75; W = 3.2; built = []
        def column(k):
            x = XS[k]; n = k + 1; cs = VGroup(*[coin([x + (i - k / 2) * 1.12, 2.35, 0], .5) for i in range(n)])
            bar = Rectangle(width=W, height=.34, stroke_color=SLATE, stroke_width=1.5, fill_color=NIGHT, fill_opacity=1).move_to([x, .75, 0]); lit = Rectangle(width=W / 2 ** n, height=.34, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x - W / 2, .75, 0], aligned_edge=LEFT)
            cuts = VGroup(*[Line([x - W / 2 + W / 2 ** j, .58, 0], [x - W / 2 + W / 2 ** j, .92, 0], color=SLATE, stroke_width=1.5) for j in range(1, n + 1)])
            return cs, bar, lit, cuts, words(f"1 in {2 ** n}", 28, INK, "SEMIBOLD").move_to([x, .2, 0]), bricks(n, x, BY, 1.3, h=H)
        base = Line([-6.2, BY, 0], [6.2, BY, 0], color=SLATE, stroke_width=1.6); full = lambda bar: Rectangle(width=W, height=.34, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to(bar)
        def show(k, t0, tb):
            cs, bar, lit, cuts, lab, br = column(k); self.until(t0); f = full(bar); f0 = lit.copy()
            self.play(LaggedStart(*[Toss(c) for c in cs], lag_ratio=.18), *([FadeIn(base)] if k == 0 else []), FadeIn(bar), FadeIn(f), run_time=1.0 + .15 * k)
            self.until(tb); self.play(Transform(f, lit), FadeIn(cuts), FadeIn(lab), run_time=.5); self.play(drop(br, .3 + .12 * k), run_time=.3 + .15 * k); built.append((cs, bar, f, cuts, lab, br))
        show(0, T["c1"] + .85, T["c1"] + 3.2)
        self.until(T["c2"] + 2.5); one = words("one unit of surprise", 24, GOLD, "SEMIBOLD").move_to([XS[0], BY - .38, 0]); self.play(FadeIn(one, shift=UP * .1), Indicate(built[0][5], 1.12, GOLD), run_time=.8)
        show(1, T["d1"], T["d1"] + 2.3); show(2, T["d2"], T["d2"] + 1.4)
        self.until(T["d3"] + .2); hop = lambda a, b, y, s, c: VGroup(ArcBetweenPoints([a, y, 0], [b, y, 0], angle=-.9, color=c, stroke_width=3).add_tip(tip_length=.15, tip_width=.13), words(s, 26, c, "SEMIBOLD").move_to([(a + b) / 2, y + .68, 0]))
        h1 = VGroup(*[hop(XS[i] + 1.72, XS[i + 1] - 1.72, .68, "÷ 2", INK) for i in (0, 1)]); h2 = VGroup(*[hop(XS[i] + .85, XS[i + 1] - .85, BY + .28 + .42 * i, "+ 1", GOLD) for i in (0, 1)])
        self.play(FadeIn(h1, shift=RIGHT * .15), run_time=.6); self.until(T["d3"] + 1.6); self.play(FadeIn(h2, shift=RIGHT * .15), run_time=.6)
        self.until(T["d4"] + .8); bit = words("1 brick = 1 bit", 32, GOLD, "SEMIBOLD").move_to([0, BY - .45, 0]); self.play(FadeOut(one), FadeIn(bit, scale=1.2), run_time=.45)

        # ---- beads into bricks
        self.until(T["e1"] - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.45); shown = VGroup()
        for k, (n, t0) in enumerate(((50, T["e1"] - .05), (1, T["e1"] + 2.7), (100, T["e2"] - .1))):
            x = XS[k] - .55; sq = VGroup(*[Circle(.075, stroke_width=0, fill_color=GOLD if i < n else INK, fill_opacity=1 if i < n else .13).move_to([x + (i % 10 - 4.5) * .2, -1.0 + .2 * (i // 10), 0]) for i in range(100)])
            lab = words("50 beads" if n == 50 else "1 bead" if n == 1 else "all 100", 26, INK, "SEMIBOLD").move_to([x, -1.55, 0]); b = bricks(np.log2(100 / n), x + 1.62, -1.1, .62, h=.36); v = words({50: "1 bit", 1: "6.6 bits", 100: "0"}[n], 28, GOLD, "SEMIBOLD").move_to([x + 1.62, -1.55, 0]); ln = Line([x + 1.22, -1.12, 0], [x + 2.02, -1.12, 0], color=SLATE, stroke_width=1.6)
            self.until(t0); self.play(FadeIn(sq, scale=.96), FadeIn(lab), FadeIn(ln), run_time=.45); self.play(drop(b, .7 if n == 1 else .3), FadeIn(v), run_time=.7 if n == 1 else .35); shown.add(sq, lab, b, v, ln)

        # ---- the formula, grown from the cuts
        self.until(T["f1"] - .6); self.play(shown.animate.shift(DOWN * 1.75), run_time=.6)       # the three examples stay: the formula says what they have in common
        f = VGroup(words("surprise", 58, GOLD, "SEMIBOLD"), words("=", 58), words("log", 58), words("2", 30), words("1", 46), Line(LEFT * .3, RIGHT * .3, color=INK, stroke_width=4), words("p", 46)); base_y = 1.75
        f[0].move_to([-2.6, base_y - .05, 0]); f[1].move_to([-.45, base_y, 0]); f[2].move_to([.95, base_y - .04, 0]); f[3].move_to([1.72, base_y - .33, 0]); f[5].move_to([2.55, base_y, 0]); f[4].move_to([2.55, base_y + .42, 0]); f[6].move_to([2.55, base_y - .48, 0]); f.move_to([0, base_y, 0])
        self.play(FadeIn(f[0]), run_time=.4); self.until(T["f1"] + 1.4); self.play(FadeIn(f[1]), FadeIn(f[2:4]), run_time=.4); self.until(T["f1"] + 2.1); self.play(FadeIn(f[4:]), run_time=.4)
        WW, y = 9.6, -.55; bar = Rectangle(width=WW, height=.6, stroke_color=SLATE, stroke_width=1.6, fill_color=NIGHT, fill_opacity=1).move_to([0, y, 0]); lit = Rectangle(width=WW, height=.6, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([0, y, 0])
        l1 = words("1", 30, INK, "SEMIBOLD").move_to([-WW / 2 - .35, y, 0]); self.until(T["f2"] + .55); self.play(FadeOut(shown), run_time=.4); self.until(T["f2"] + 1.0); self.play(FadeIn(bar), FadeIn(lit), FadeIn(l1), run_time=.4)
        for j in range(1, 4):
            cut = DashedLine([-WW / 2 + WW / 2 ** j, y + .55, 0], [-WW / 2 + WW / 2 ** j, y - .5, 0], color=GOLD, stroke_width=3, dash_length=.09); b = bricks(1, -1.3 + (j - 1) * 1.3, -2.5, 1.1, h=.42); self.play(Create(cut, run_time=.2), lit.animate(run_time=.4).stretch_to_fit_width(WW / 2 ** j).move_to([-WW / 2, y, 0], aligned_edge=LEFT), Succession(Wait(.2), FadeIn(b, shift=DOWN * .3, run_time=.3)), run_time=.62)
        pl = words("p", 34, INK, "SEMIBOLD").move_to([-WW / 2 + WW / 16, y - .62, 0]); c3 = words("3 cuts", 28, GOLD, "SEMIBOLD").move_to([2.9, -2.3, 0]); self.play(FadeIn(pl), FadeIn(c3), run_time=.35)

        # ---- a whole sentence: chances multiply, surprises add
        self.until(T["g1"] - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.45); Y = .5; row = tiles(SENT, Y, open=17); st = [bricks(b, r.at[0], Y + .45) for b, r in zip(BITS, row)]; note = illustration()
        self.play(FadeIn(row), *[FadeIn(s) for s in st if len(s)], FadeIn(note), run_time=.6); total = sum(BITS)
        ch = [words("1" if c == 1 else f"{c:.2f}".lstrip("0"), 19, INK).move_to([r.at[0], Y - .72, 0]) for c, r in zip(CHANCE, row)]; mul = [words("×", 17, DIM).move_to([r.at[0] + .37, Y - .72, 0]) for r in row[:-1]]
        self.until(T["g2"] + .9); prod = ValueTracker(0); cum = np.concatenate([[0], np.cumsum(BITS)])
        fmt = lambda bits: f"{2 ** -bits:.6f}" if bits > 9 else f"{2 ** -bits:.3f}"
        big = always_redraw(lambda: VGroup(words("chance of the whole sentence", 24, DIM).move_to([0, -1.75, 0]), words(fmt(np.interp(prod.get_value(), range(18), cum)), 50, INK, "SEMIBOLD").move_to([0, -2.4, 0])))
        self.play(LaggedStart(*[FadeIn(VGroup(c, *([mul[i]] if i < 16 else [])), shift=UP * .1) for i, c in enumerate(ch)], lag_ratio=.12), run_time=1.6); self.play(FadeIn(big), run_time=.3); self.play(prod.animate(rate_func=linear).set_value(17), run_time=1.9)
        self.until(T["g3"] - .05); LY, U = Y + 1.95, .74; x = -total * U / 2; go = []
        for s, b in zip(st, BITS):
            if not len(s): continue
            tg = bricks(b, 0, 0, .55, h=U, gap=.04).rotate(-PI / 2, about_point=ORIGIN).shift([x, LY, 0]); x += b * U; go.append((s, tg))
        self.play(LaggedStart(*[Transform(s, t_, path_arc=-PI / 3) for s, t_ in go], lag_ratio=.13), run_time=2.6); rib = VGroup(*[s for s, _ in go]); lbl = words("surprise of the whole sentence", 24, GOLD, "SEMIBOLD").move_to([0, LY + .58, 0]); self.play(FadeIn(lbl, shift=UP * .08), run_time=.4)
        # shorter ribbon, likelier text
        self.until(T["h1"] - .1); k = ValueTracker(1); big.clear_updaters(); left = -total * U / 2; keep = rib.copy(); self.remove(*[s for s, _ in go]); live = always_redraw(lambda: keep.copy().stretch(k.get_value(), 0).move_to([0, LY, 0])); num = always_redraw(lambda: VGroup(big[0].copy(), words(f"{2 ** -(total * k.get_value()):.6f}", 50, INK, "SEMIBOLD").move_to([0, -2.4, 0]))); self.remove(big); self.add(live, num)
        ml = words("statisticians call this maximum likelihood", 20, DIM).move_to([0, -3.15, 0]); self.play(k.animate.set_value(.55), FadeOut(VGroup(*ch, *mul)), run_time=2.6); self.until(T["h1"] + 3.0); self.play(FadeIn(ml), run_time=.4)
        self.until(T["i1"] - .3); self.play(k.animate.set_value(1), FadeOut(ml), FadeOut(num), FadeOut(lbl), run_time=.7); self.remove(live); self.add(keep)
        ticks = VGroup(*[Line([left + i * total * U / 17, LY - .42, 0], [left + i * total * U / 17, LY + .42, 0], color=BG, stroke_width=7) for i in range(18)]); self.play(LaggedStart(*[Create(q) for q in ticks[1:-1]], lag_ratio=.05), run_time=.9)
        av = total / 17; piece = bricks(av, 0, 0, .55, h=U, gap=.04).rotate(-PI / 2, about_point=ORIGIN).move_to([left + 8.5 * total * U / 17, LY, 0])
        self.until(T["i1"] + 1.9); self.play(FadeOut(keep), FadeOut(ticks), FadeIn(piece), FadeOut(row), run_time=.6)
        pl2 = words("average surprise", 46, INK, "SEMIBOLD").move_to([0, .0, 0]); self.play(piece.animate.scale(2.6).move_to([0, 1.25, 0]), FadeIn(pl2, shift=UP * .1), run_time=.8)
        dn = words("lower is better", 26, DIM).move_to([0, -.55, 0]); self.until(T["i2"] + 2.0); self.play(FadeIn(dn), piece.animate(rate_func=there_and_back).scale(.7), run_time=.9)
        self.until(T["j1"] + 3.85); loss = words("the loss", 78, GOLD, "SEMIBOLD").move_to([0, -.95, 0]); self.play(gone(dn), come(loss, .4, scale=1.25), run_time=.45)
        self.until(T["j1"] + 4.8); sm = typed(["in full: cross-entropy loss", "code often uses another logarithm: the same length in other units"], 0, -2.35, 22, .42, DIM); [m.shift(LEFT * m.get_center()[0]) for m in sm]; self.play(FadeIn(sm), run_time=.4)
        self.until(END - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
