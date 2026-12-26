"""1.1, scene 7: a world where the truth is known. Eight letters in a bag, exact arithmetic."""
from kit import *

T = dict(a1=0.7, b1=6.4, b2=12.2, c1=19.9, d1=25.3, d2=28.2, d3=33.8, e1=37.3, e2=42.9, f1=46.2, f2=51.9, g1=58.0, h1=62.7, h2=65.9, h3=68.7)
END = 76.6
MUSIC = [(0, .3), (6, .15), (10, .4), (28, .6), (40, .3), (52, .6), (64, .8), (74, .5)]
TRUE, WRONGP = [.5, .25, .125, .125], [.125, .125, .25, .5]; LTR = "TSLN"; DRAWS = "TSTLTNST"
assert abs(sum(-np.log2(TRUE[LTR.index(c)]) for c in DRAWS) / 8 - 1.75) < 1e-9 and abs(sum(-np.log2(WRONGP[LTR.index(c)]) for c in DRAWS) / 8 - 2.625) < 1e-9


def sack(at, s=1.0, tied=False, color=("#2C2536", "#5A4C6B")):
    x, y = at[0], at[1]; P = lambda q: [A([x + a * s, y + b * s, 0]) for a, b in q]; body = VMobject(stroke_color="#8B7AA0", stroke_width=2.5, fill_color=list(color), fill_opacity=1).set_sheen_direction(UP)
    body.set_points_smoothly([*P([(-.62, 1.25), (-.72, 1.0), (-1.25, .2), (-1.42, -.75), (-.95, -1.4), (0, -1.52), (.95, -1.4), (1.42, -.75), (1.25, .2), (.72, 1.0), (.62, 1.25)])]); body.add_line_to(P([(-.62, 1.25)])[0])
    folds = VGroup(*[VMobject(stroke_color="#1E1928", stroke_width=2.2, stroke_opacity=.7).set_points_smoothly(P(q)) for q in ([(-.35, .95), (-.6, .1), (-.55, -.7)], [(.3, .95), (.55, .2), (.65, -.6)], [(0, .9), (.08, .3), (-.05, -.1)])]); rope = VMobject(stroke_color="#C9A86A", stroke_width=6 * s).set_points_smoothly(P([(-.74, 1.0), (0, .9), (.74, 1.0)]))
    if tied:
        top = VMobject(stroke_color="#8B7AA0", stroke_width=2.5, fill_color=list(color), fill_opacity=1).set_sheen_direction(UP); top.set_points_smoothly(P([(-.35, 1.0), (-.6, 1.5), (-.2, 1.42), (0, 1.62), (.22, 1.42), (.6, 1.5), (.35, 1.0)])); top.add_line_to(P([(-.35, 1.0)])[0]); return VGroup(top, body, folds, rope)
    mouth = Ellipse(width=1.3 * s, height=.34 * s, stroke_color="#8B7AA0", stroke_width=2.5, fill_color="#0C0A10", fill_opacity=1).move_to([x, y + 1.25 * s, 0]); return VGroup(body, folds, rope, mouth)


def wood(c, at, s=.5):
    return VGroup(RoundedRectangle(width=s, height=s, corner_radius=s * .14, stroke_color="#F0D9A8", stroke_width=1.6, fill_color=["#A67C45", "#D9B67A"], fill_opacity=1).set_sheen_direction(UR).move_to(at), glyph(c, at, 30 * s / .5, "#2B1F10", "BOLD"))


def hatch(w, h, at):
    """The avoidable part: red, hatched. at = centre of its lower edge."""
    x, y = at[0], at[1]; g = VGroup(Rectangle(width=w, height=h, stroke_color=WRONG, stroke_width=2, fill_color=WRONG, fill_opacity=.20).move_to([x, y + h / 2, 0])); k = -h
    while k < w:
        a, b = max(k, 0), min(k + h, w)
        if b - a > .02: g.add(Line([x - w / 2 + a, y + a - k, 0], [x - w / 2 + b, y + b - k, 0], color=WRONG, stroke_width=2, stroke_opacity=.75))
        k += .22
    return g


class Bag(TimedScene):
    def construct(self):
        # ---- how far down?
        R = LET["scores"]; v = [LET["blind"], *[R[k]["new_text"] for k in (0, 1, 2, 3, 5)]]; H, Y0 = .82, -2.3; X = [-5.5 + 1.2 * i for i in range(10)]
        st = VGroup(*[bricks(b, x, Y0, .85, h=H) for b, x in zip(v, X)]); base = Line([-6.3, Y0 - .02, 0], [6.3, Y0 - .02, 0], color=SLATE, stroke_width=1.6); zero = words("0 bits", 24, DIM).move_to([-5.9, Y0 - .35, 0]); fut = VGroup(*[DashedVMobject(Rectangle(width=.85, height=b * H, color=GOLD, stroke_width=2.2).move_to([x, Y0, 0], aligned_edge=DOWN), num_dashes=int(14 + 12 * b)) for b, x in zip((1.35, .9, .5, .12), X[6:])]); q = words("?", 60, GOLD, "SEMIBOLD").move_to([X[8] + .1, Y0 + 1.6, 0])
        self.play(FadeIn(st), FadeIn(base), FadeIn(zero), run_time=.5); self.until(T["a1"] + .5); self.play(LaggedStart(*[Create(f) for f in fut], lag_ratio=.4), run_time=1.5); self.until(T["a1"] + 2.6); self.play(FadeIn(q, scale=1.4), run_time=.4)

        # ---- the bag
        self.until(T["b1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); at = [-4.75, -.55, 0]; sk = sack(at, 1.12); mouth = A([at[0], at[1] + 1.4, 0]); row = tiles("THE BU ", 3.05, open=6, x0=-6.2); lamp = halo(.62, .7, row[6].at, GOLD, .34, .11, 10, .1); note = illustration(); self.play(FadeIn(note), FadeIn(sk, shift=UP * .2), FadeIn(lamp), FadeIn(row), run_time=.8)
        order = "TTTTSSLN"; W = [wood(c, [-1.9 + 1.02 * k, .55, 0], .78) for k, c in enumerate(order)]; self.until(T["b1"] + 3.5); self.play(LaggedStart(*[FadeIn(w, shift=UP * .3) for w in W], lag_ratio=.12), run_time=1.3)
        when = [0, .15, .3, .45, 1.1, 1.3, 2.25, 2.9]
        self.until(T["b2"] + .1); self.play(*[Succession(Wait(when[k] + .01), MoveAlongPath(w, ArcBetweenPoints(w.get_center(), mouth, angle=.9), run_time=.7)) for k, w in enumerate(W)], run_time=3.6); self.play(*[FadeOut(w, scale=.3, shift=DOWN * .3) for w in W], sk.animate(rate_func=there_and_back).stretch(1.05, 0), run_time=.4)
        self.until(T["b2"] + 4.25); d0 = wood("S", mouth, .6); self.play(d0.animate.move_to(row[6].at), run_time=.7, rate_func=smooth, path_arc=-.5); self.play(Wiggle(d0), run_time=.7); self.play(d0.animate.move_to(mouth), run_time=.5, path_arc=.5); self.play(FadeOut(d0, scale=.3), run_time=.2)

        # ---- beads that match the bag
        BY, HP = -1.95, 4.2; bx = [-2.05 + .98 * k for k in range(4)]; p = [ValueTracker(0) for _ in range(4)]
        bars = always_redraw(lambda: VGroup(*[Rectangle(width=.62, height=max(.01, HP * t.get_value()), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, BY, 0], aligned_edge=DOWN) for x, t in zip(bx, p)])); lt = VGroup(*[glyph(c, [x, BY - .35, 0], 30, INK) for c, x in zip(LTR, bx)]); ln = Line([bx[0] - .5, BY, 0], [bx[3] + .5, BY, 0], color=SLATE, stroke_width=1.6)
        dash = VGroup(*[DashedVMobject(Rectangle(width=.8, height=HP * t, color=INK, stroke_width=2).move_to([x, BY, 0], aligned_edge=DOWN), num_dashes=int(16 + 26 * t)) for x, t in zip(bx, TRUE)]); nb = words("your beads", 23, INK, "SEMIBOLD").move_to([-.58, BY - .85, 0]); nd = words("dashed: the bag", 20, DIM).move_to([-.58, 1.35, 0])
        self.until(T["c1"] - .1); self.add(bars); self.play(FadeIn(lt), FadeIn(ln), LaggedStart(*[Create(d) for d in dash], lag_ratio=.15), FadeIn(nd), run_time=.8); self.play(*[t.animate.set_value(a) for t, a in zip(p, TRUE)], FadeIn(nb), run_time=1.1)
        self.until(T["c1"] + 3.2); self.play(Indicate(dash, 1.04, GOLD), run_time=.9)

        # ---- eight draws, in exactly the bag's proportions
        SX, PITCH, h = 2.55, .56, .78; sx = [SX + k * PITCH for k in range(8)]; sl = Line([sx[0] - .4, BY, 0], [sx[-1] + .4, BY, 0], color=SLATE, stroke_width=1.6); need = lambda P_: [-np.log2(P_[LTR.index(c)]) for c in DRAWS]
        S1 = [bricks(b, x, BY + .02, .46, h=h) for b, x in zip(need(TRUE), sx)]; drawn = VGroup(); self.until(T["d1"] - .1); self.play(FadeIn(sl), run_time=.2)
        tm = [T["d1"] + .2, T["d1"] + .9, T["d1"] + 1.6, T["d2"] + 1.9, T["d2"] + 2.4, T["d2"] + 2.75, T["d2"] + 3.1, T["d2"] + 3.45]
        for k, c in enumerate(DRAWS):
            if k == 3:                                   # name the prices while the first three are on screen
                for j, dt in ((0, .05), (1, 1.2)): self.until(T["d2"] + dt); self.play(Indicate(S1[j], 1.12, "#FFF3C4"), run_time=.5)
            w = wood(c, mouth, .46); self.until(tm[k]); fast = k > 3; self.play(w.animate(path_arc=-.8).move_to([sx[k], BY - .33, 0]), run_time=.2 if fast else .35); self.play(FadeIn(S1[k], shift=DOWN * .2), run_time=.1 if fast else .15); drawn.add(w)
        SW = sx[-1] - sx[0] + .56; cx = (sx[0] + sx[-1]) / 2; stone = Rectangle(width=SW, height=1.75 * h, stroke_color="#B4BAC8", stroke_width=2, fill_color=["#4B5162", "#8A90A0"], fill_opacity=1).set_sheen_direction(UP).move_to([cx, BY, 0], aligned_edge=DOWN); sv = words("1.75", 34, INK, "SEMIBOLD").move_to([cx, BY + .7, 0])
        self.until(T["d2"] + 4.05); self.play(*[Transform(s, VGroup(*[Rectangle(width=PITCH, height=1.75 * h / len(s), stroke_width=0, fill_color=GOLD, fill_opacity=.9).move_to([x, BY + 1.75 * h * (i + .5) / len(s), 0]) for i in range(len(s))])) for s, x in zip(S1, sx)], run_time=.7); self.play(FadeIn(stone), FadeIn(sv), *[FadeOut(s) for s in S1], run_time=.5)
        self.until(T["d3"] + 1.3); gl = halo(2.2, 2.4, [at[0], at[1] - .2, 0], GOLD, .8, .05, 12, .8); self.play(FadeIn(gl), run_time=.5); self.add(sk); self.play(FadeOut(gl), run_time=.6); self.add(sk)

        # ---- the wrong beads
        self.until(T["e1"] + .6); self.play(*[t.animate.set_value(a) for t, a in zip(p, WRONGP)], run_time=1.4); wr = need(WRONGP)
        gh = VGroup(*[bricks(b, x, BY + .02, .46, h=h) for b, x in zip(wr, sx)]); self.until(T["e1"] + 3.4); self.play(FadeOut(sv), stone.animate.set_opacity(.25), LaggedStart(*[FadeIn(s, shift=DOWN * .2) for s in gh], lag_ratio=.16), run_time=1.5)
        red = hatch(SW, .875 * h, [cx, BY + 1.75 * h, 0]); tv = words("2.63", 40, GOLD, "SEMIBOLD").move_to([cx, BY + 2.625 * h + .36, 0]); self.until(T["e2"] + .1); self.play(FadeOut(gh), stone.animate.set_opacity(1), FadeIn(red, shift=DOWN * .15), run_time=.8); self.play(FadeIn(tv, scale=1.2), run_time=.35)

        # ---- the two parts get their names
        l1 = words("the floor", 27, INK, "SEMIBOLD").move_to([cx, BY + .82, 0]); n1 = words("entropy", 22, "#E4E7EE").move_to([cx, BY + .42, 0]); l2 = words("how wrong you are", 25, INK, "SEMIBOLD"); l2 = VGroup(RoundedRectangle(width=l2.width + .25, height=.42, corner_radius=.08, stroke_width=0, fill_color=BG, fill_opacity=.85).move_to([cx, BY + 2.19 * h, 0]), l2.move_to([cx, BY + 2.19 * h, 0]))
        eq = VGroup(words("average surprise", 31, GOLD, "SEMIBOLD"), words("=", 31), words("floor", 31, "#C3C9D6", "SEMIBOLD"), words("+", 31), words("how wrong you are", 31, WRONG, "SEMIBOLD")); 
        base_ = 0; xx = 0
        for m, s_ in zip(eq, ("average surprise", "=", "floor", "+", "how wrong you are")): m.become(label(s_, 0, 1.72, 31, m.get_color(), "SEMIBOLD")); m.shift(RIGHT * (xx - m.get_left()[0])); xx += m.width + .22
        eq.shift(RIGHT * (6.75 - eq.get_right()[0])).shift(UP * .35)
        self.until(T["f1"] + .7); self.play(FadeIn(eq[:2]), run_time=.4); self.until(T["f1"] + 2.4); self.play(FadeIn(eq[2]), FadeIn(l1), Indicate(stone, 1.03, "#A9AFBE"), run_time=.6); self.until(T["f1"] + 4.6); self.play(FadeIn(n1, shift=UP * .08), run_time=.4)
        self.until(T["f2"] + .5); self.play(FadeIn(eq[3:]), FadeIn(l2), run_time=.5); k1 = words("KL divergence", 26, WRONG, "SEMIBOLD").move_to([eq[4].get_center()[0], 1.62, 0]); self.until(T["f2"] + 3.9); self.play(FadeIn(k1, shift=UP * .08), run_time=.4)

        # ---- learning melts the red, never the stone
        self.until(T["g1"] - .1); m = ValueTracker(1); self.play(FadeOut(tv), FadeOut(l2), run_time=.25); self.remove(red); live = refresh(lambda: hatch(SW, max(.02, .875 * h * m.get_value()), [cx, BY + 1.75 * h, 0])); self.add(live)
        # the height follows the beads: KL divergence of the bag from the current spread
        kl = lambda: sum(a * np.log2(a / max(1e-6, t.get_value())) for a, t in zip(TRUE, p)) / .875; m.add_updater(lambda q: q.set_value(max(0, kl()))); self.add(m)
        self.play(*[t.animate.set_value(a) for t, a in zip(p, TRUE)], run_time=1.6); m.clear_updaters(); live.clear_updaters(); self.remove(live, m)
        self.until(T["g1"] + 2.1); self.play(*[t.animate(rate_func=there_and_back).set_value(a) for t, a in zip(p, (.42, .30, .16, .12))], run_time=1.1); 

        # ---- seeing more changes the bag
        self.until(T["h1"] + 1.4); more = words("The guests were dead, and everyone looked at", 27, INK).move_to([-6.5, 2.25, 0], aligned_edge=LEFT); self.play(FadeOut(eq), FadeOut(k1), VGroup(lamp, *row).animate.shift(DOWN * .45), run_time=.6); more.move_to([-6.5, 3.4, 0], aligned_edge=LEFT); self.play(FadeIn(more, shift=RIGHT * .2), run_time=.6)
        T2 = [.875, .125, 0, 0]; H2 = -(.875 * np.log2(.875) + .125 * np.log2(.125)); self.until(T["h2"] + 1.1); sk2 = sack(at, 1.12); inside = VGroup(*[wood("TTTTTTTS"[k], [at[0] + (k % 4 - 1.5) * .5, at[1] - .25 - .5 * (k // 4), 0], .42) for k in range(8)])
        nd2 = VGroup(*[DashedVMobject(Rectangle(width=.8, height=HP * max(t, .004), color=INK, stroke_width=2).move_to([x, BY, 0], aligned_edge=DOWN), num_dashes=int(16 + 26 * t)) for x, t in zip(bx[:2], T2[:2])])
        self.play(LaggedStart(*[FadeIn(w, scale=.6) for w in inside], lag_ratio=.06), FadeOut(dash), FadeOut(nd), run_time=.7); self.play(FadeIn(nd2), *[t.animate.set_value(a) for t, a in zip(p, T2)], run_time=.8)
        s2 = Rectangle(width=SW, height=H2 * h, stroke_color="#B4BAC8", stroke_width=2, fill_color=["#4B5162", "#8A90A0"], fill_opacity=1).set_sheen_direction(UP).move_to([cx, BY, 0], aligned_edge=DOWN); gone = DashedVMobject(Rectangle(width=SW, height=1.75 * h, color="#8A90A0", stroke_width=1.8).move_to([cx, BY, 0], aligned_edge=DOWN), num_dashes=60); self.until(T["h3"] - .2)
        self.play(FadeOut(n1), FadeOut(l1), run_time=.25); self.add(gone, stone); self.play(Transform(stone, s2), run_time=1.3); lf = words("a lower floor", 27, INK, "SEMIBOLD").move_to([cx, BY + H2 * h + .4, 0]); self.play(FadeIn(lf, shift=DOWN * .1), run_time=.4)
        self.until(END - .5); self.play(*[FadeOut(q) for q in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
