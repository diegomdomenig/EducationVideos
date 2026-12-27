"""1.1, scene 3: surprise in bits. The machine's bricks are ours, for THE BUTLER DID IT with five letters of memory."""
from kit import *

T = dict(a1=0.6, a2=2.4, a3=8.2, b1=15.3, c1=21.0, c2=25.0, c3=31.9, d1=37.5, d2=44.6)
END = 51.5
MUSIC = [(0, .3), (14, .6), (20, .4), (29, .5), (34, .8), (42, .5)]


def lying(bits, x0, y, w=.76, h=.95):
    """A tower laid on its side: one brick per bit, from left to right."""
    g = VGroup(); k = 0
    while bits - k > .02:
        f = min(1, bits - k); ww = max(.03, f * w - .05); g.add(RoundedRectangle(width=ww, height=h, corner_radius=min(.07, ww / 2.2), stroke_width=0, fill_color=["#DDB65E", GOLD], fill_opacity=1).set_sheen_direction(UP).move_to([x0 + k * w + .025 + ww / 2, y, 0])); k += 1
    return g


class Surprise(Voice):
    SID, T = "s03", T

    def construct(self):
        # ---- every halving of the white bar becomes a brick
        XS = (-4.5, 0, 4.5); W, YB, HB, BY, H = 4.0, 1.35, .72, -3.1, 1.02; base = Line([-6.6, BY, 0], [6.6, BY, 0], color=SLATE, stroke_width=2); stacks, labs, money = [], [], []
        big = coin([0, .2, 0], 1.9); self.play(FadeIn(big, scale=.7), run_time=.45); self.play(Toss(big, 4, .5), run_time=1.15); self.until(T["a2"] - .2); self.play(big.animate.scale(.62 / 1.9).move_to([XS[0], 2.75, 0]), FadeIn(base), run_time=.35)
        def column(k, t0, cuts):
            x, n = XS[k], k + 1; cs = VGroup(*[coin([x + (i - k / 2) * 1.32, 2.75, 0], .62) for i in range(n)]); self.until(t0); frame = Rectangle(width=W, height=HB, stroke_color=SLATE, stroke_width=2, fill_color=NIGHT, fill_opacity=1).move_to([x, YB, 0]); lit = Rectangle(width=W, height=HB, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, YB, 0]); self.add(frame)
            self.remove(big); money.extend(cs); self.play(LaggedStart(*[Toss(c) for c in cs], lag_ratio=.18), FadeIn(frame), FadeIn(lit), run_time=.85); st = VGroup(); lab = None
            for j, t in enumerate(cuts):
                w = W / 2 ** (j + 1); self.until(t); keep = Rectangle(width=w, height=HB, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x - W / 2, YB, 0], aligned_edge=LEFT); off = Rectangle(width=w, height=HB, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x - W / 2 + w, YB, 0], aligned_edge=LEFT); br = bricks(1, x, BY + .02 + j * H, 3.1, h=H)[0]; self.remove(lit); lit = keep; self.add(keep, off); nl = words(f"1 in {2 ** (j + 1)}", 48, INK, "SEMIBOLD").move_to([x, YB - .8, 0]); mark = VGroup(words("÷ 2", 34, "#2B1F10", "SEMIBOLD")).move_to(br)
                self.play(ReplacementTransform(off, br, path_arc=.5), *([FadeOut(lab)] if lab else []), come(nl, .4), run_time=.55 if n < 3 else .42); self.play(FadeIn(mark), run_time=.12); st.add(br, mark); lab = nl
            stacks.append(st); labs.append(lab)
        column(0, T["a2"] + .16, [self.t("a2", "chance", 0, -.15)]); self.on("a2", "brick", d=-.1); self.play(Indicate(stacks[0], 1.06, GOLD), run_time=.7)
        column(1, T["a3"] - .1, [self.t("a3", "chance", 0, -.1), self.t("a3", "four", 0, -.2)]); column(2, self.t("a3", "three", 0, -.55), [self.t("a3", "three", 0, .45), self.t("a3", "eight", 0, -.45), self.t("a3", "eight", 0, .3)])
        half = [VGroup(words("half", 30, INK, "SEMIBOLD"), Arrow(LEFT * .42, RIGHT * .42, buff=0, color=INK, stroke_width=5, tip_length=.17)).arrange(DOWN, buff=.08).move_to([(a + b) / 2, YB - .72, 0]) for a, b in zip(XS, XS[1:])]; self.on("b1", "cut", d=-.3); self.play(*[FadeIn(h, shift=RIGHT * .2) for h in half], *[Indicate(l, 1.1, INK) for l in labs], run_time=.7)
        plus = [words("+ 1", 50, GOLD, "SEMIBOLD").move_to([(a + b) / 2, BY + H * (k + 1.5), 0]) for k, (a, b) in enumerate(zip(XS, XS[1:]))]; self.on("b1", "another", d=-.2); self.play(*[FadeIn(p, shift=UP * .3) for p in plus], *[Indicate(s[-2], 1.08, "#FFF3C4") for s in stacks], run_time=.8)
        self.on("b1", "each", d=-.1); one = words("1 brick = 1 bit", 76, GOLD, "SEMIBOLD").move_to([0, 2.7, 0]); self.play(*[FadeOut(c) for c in money], run_time=.35); self.on("b1", "bit", d=-.35); self.play(FadeIn(one, scale=1.15), run_time=.4)

        # ---- a hundred beads, halved again and again
        self.until(T["c1"] - .35); self.clear_all(.35); d = .655; sq = [Circle(.235, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([(i % 20 - 9.5) * d, 3.38 - (i // 20) * .57, 0]) for i in range(100)]; YL, Y1, Y2, X0 = .32, -.62, -2.78, -6.45
        cnt = words("100 beads", 48, INK, "SEMIBOLD").move_to([6.4, YL, 0], aligned_edge=RIGHT); self.play(LaggedStart(*[FadeIn(q, scale=.4) for q in sq], lag_ratio=.006), run_time=1.0); self.play(FadeIn(cnt), run_time=.3)
        self.on("c1", "one", d=-.1); self.play(sq[0].animate.set_fill(GOLD).scale(1.2), run_time=.4); self.on("c1", "l", d=-.3); l1 = words("one bead on the L", 40, GOLD, "SEMIBOLD").move_to([X0, YL, 0], aligned_edge=LEFT); self.play(FadeIn(l1), Flash(sq[0], color=GOLD, line_length=.15, flash_radius=.36), run_time=.45)
        you = lying(np.log2(100), X0, Y1); t0, t1 = self.t("c2", "hundred", 0, .1), self.t("c2", "times", 0, .45); on = 100
        for k, now in enumerate((50, 25, 12.5, 6.25, 3.125, 1.5625, 1)):
            self.until(t0 + (t1 - t0) * k / 7); n = int(np.ceil(now)); s = {12.5: "12½", 6.25: "6¼", 3.125: "3", 1.5625: "1½", 1: "1 left"}.get(now, str(int(now))); c2 = words(s, 48, GOLD if now == 1 else INK, "SEMIBOLD").move_to([6.4, YL, 0], aligned_edge=RIGHT)
            self.play(*[sq[i].animate.set_fill(opacity=.10) for i in range(n, on)], gone(cnt), come(c2, .45), FadeIn(you[k], shift=DOWN * .5), run_time=.38); cnt, on = c2, n
        self.on("c2", "seven", 1, -.2); v1 = words("one bead on the L: 6.6 bits", 40, GOLD, "SEMIBOLD").move_to([X0, YL, 0], aligned_edge=LEFT); self.play(FadeOut(l1), FadeIn(v1), Indicate(you, 1.03, "#FFF3C4"), run_time=.7)
        self.until(T["c3"] - .1); tw = lying(OURS[7], X0, Y2); note = ours("ours: counts from The Moonstone"); v2 = words("our machine: 14.3 bits", 40, INK, "SEMIBOLD").move_to([X0, Y2 + .94, 0], aligned_edge=LEFT); self.play(FadeIn(v2), FadeIn(note), LaggedStart(*[FadeIn(b, shift=LEFT * .5) for b in tw], lag_ratio=.35), run_time=1.6)
        self.on("c3", "less", d=-.3); L1 = 6.64 * .76; gh = VGroup(DashedVMobject(Rectangle(width=L1, height=.95, color=GOLD, stroke_width=3.5).move_to([X0 + L1 * 1.5, Y1, 0]), num_dashes=50), words("twice that", 44, GOLD, "SEMIBOLD").move_to([X0 + L1 * 1.5, Y1, 0])); self.play(FadeIn(gh, shift=RIGHT * .4), run_time=.7)

        # ---- a whole sentence: level the bricks
        self.until(T["d1"] - .4); self.clear_all(.35); Y = -2.75; h = .385; P = .79; row = tiles(SENT, Y, .72, P, 17); X = [r.at[0] for r in row]; st = [bricks(b, x, Y + .46, .64, h=h) for b, x in zip(OURS, X)]; note = ours("ours: five letters of memory"); av = float(np.mean(OURS))
        self.play(FadeIn(row), FadeIn(note), LaggedStart(*[FadeIn(b, shift=DOWN * .3) for s in st for b in s], lag_ratio=.02), run_time=1.1)
        self.on("d1", "all", d=-.1); go = []
        for s, x in zip(st, X):
            if not len(s): s.add(Rectangle(width=.58, height=.01, stroke_width=0, fill_color=GOLD, fill_opacity=0).move_to([x, Y + .46, 0]))   # a letter that cost almost nothing
            m = len(s); go.append(Transform(s, VGroup(*[Rectangle(width=P + .005, height=av * h / m, stroke_width=0, fill_color=GOLD, fill_opacity=.93).move_to([x, Y + .46 + av * h * (i + .5) / m, 0]) for i in range(m)])))
        self.play(*go, run_time=1.7); top = Y + .46 + av * h; lv = DashedLine([-6.75, top, 0], [6.75, top, 0], color=INK, stroke_width=3); self.play(Create(lv), run_time=.3)
        one = words("2.5 bits per letter", 92, GOLD, "SEMIBOLD").move_to([0, .35, 0]); self.on("d1", "number"); self.play(FadeIn(one, shift=UP * .1), run_time=.4); lo = words("lower is better", 46, "#C3C9D6").move_to([0, 1.45, 0]); self.on("d1", "lower", d=-.2); self.play(FadeIn(lo), run_time=.4); self.play(VGroup(lv, one).animate(rate_func=there_and_back).shift(DOWN * .12), run_time=.8)
        self.until(T["d2"] + .05); asu = words("average surprise", 64, INK, "SEMIBOLD").move_to([0, 3.0, 0]); self.play(FadeOut(lo), FadeIn(asu, shift=UP * .1), run_time=.45); self.on("d2", "under", d=-.2); self.play(one.animate.scale(.6).move_to([0, -.75, 0]), run_time=.6); self.on("d2", "loss", d=-.15); loss = words("the loss", 130, GOLD, "SEMIBOLD").move_to([0, 1.55, 0]); self.play(FadeIn(loss, scale=1.25), run_time=.4)
        sm = VGroup(words("in full: cross-entropy loss", 30, "#A4ACBE"), VGroup(words("one letter:  surprise = log", 30, "#A4ACBE"), words("2", 19, "#A4ACBE"), words("(1 / p)", 30, "#A4ACBE"))); a, b, c = sm[1]; b.next_to(a, RIGHT, buff=.03).shift(DOWN * .12); c.next_to(b, RIGHT, buff=.05).shift(UP * .12); sm[0].move_to([-3.6, .25, 0]); sm[1].move_to([3.3, .25, 0]); self.play(FadeIn(sm), run_time=.4)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
