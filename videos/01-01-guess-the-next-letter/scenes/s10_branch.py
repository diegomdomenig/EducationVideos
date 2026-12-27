"""1.1, scene 10: the sentence through the machine's tallies, down to nothing. All counts are ours (data/)."""
from kit import *

T = dict(a1=0.6, a2=3.2, b1=11.6, b2=14.7, b3=20.7, c1=24.0, c2=25.9, c3=31.8, c4=40.4)
END = 44.5
MUSIC = [(0, .5), (9, .4), (14.5, .25), (20.5, .1), (21.8, 0), (25.6, 0), (27, .1), (31.5, .35), (40, .2), (42.5, .6)]
F, SEEN = LET["followers"], SQZ["times_seen"]; SP = BUT["after_space_BUT"]
CTX = ["", " ", " T", " TH", " THE", " THE ", " THE B", " THE BU", " THE BUT"]; N = [sum(F[c].values()) for c in CTX]
assert [N[i + 1] for i in range(1, 8)] == [SEEN[SENT[:i]] for i in range(1, 8)] == [27713, 17423, 12504, 10599, 510, 27, 3] and SEEN["THE BUTL"] == 0 and sum(SP.values()) == 550 and SP["L"] == 1


def ribbon(p, q, w0, w1, color, op=1.0):
    """A tapering branch from p to q that leaves and arrives level."""
    t = np.linspace(0, 1, 26); s = smooth01(t); x = p[0] + (q[0] - p[0]) * t; y = p[1] + (q[1] - p[1]) * s
    k = 1.0 if color != GOLD else 3.2; w = (w0 + (w1 - w0) * smooth01(np.minimum(1, t * k))) / 2
    return Polygon(*[[a, b + c, 0] for a, b, c in zip(x, y, w)], *[[a, b - c, 0] for a, b, c in zip(x[::-1], y[::-1], w[::-1])], stroke_width=0, fill_color=["#D9B650", GOLD] if color == GOLD else color, fill_opacity=op).set_sheen_direction(UP)


class Branch(Voice, MovingCameraScene):
    SID, T = "s10", T

    def construct(self):
        cam = self.camera.frame; D = 2.75; th = lambda n: max(.022, 2.3 * (n / N[1]) ** .5); PX = [D * i for i in range(10)]; PX[0] = -1.5; offs, golds = [], []
        for i in range(1, 9):                                   # node i: everything read so far matches SENT[:i-1]
            c = CTX[i]; want = SENT[i - 1]; rest = sorted(((v, k) for k, v in F[c].items() if k != want), reverse=True)[:8 if i < 3 else 6]; g = VGroup()
            for m, (v, ch) in enumerate(rest):
                side = 1 if m % 2 == 0 else -1; lev = m // 2; y = side * (1.15 + .62 * lev + .25 * th(N[i])); xe = PX[i] + 1.3 - .16 * lev; w = th(v)
                g.add(VGroup(ribbon([PX[i] - .05, side * max(0, th(N[i]) / 2 - w / 2) * .8, 0], [xe, y, 0], w, max(.012, w * .5), "#59627A", .75), glyph(ch, [xe + .24, y, 0], 25, "#A4ACBE")))
            offs.append(g)
        def clear(b):
            """A side branch fades before its letter reaches the source line in the corner of the picture."""
            s = 14.222 / cam.width; x, y = (b[1].get_center() - cam.get_center())[:2] * s; f = float(np.clip((np.hypot(max(0, x + 2.4), max(0, y + 3.35)) - .2) / .8, 0, 1))
            if f < 1 or getattr(b, "dimmed", False): b[0].set_fill(opacity=.75 * f); b[1].set_stroke(opacity=f) if isinstance(b[1], VMobject) and len(b[1].submobjects) == 0 else b[1].set_fill(opacity=f); b.dimmed = f < 1
        for g in offs:
            for b in g: b.add_updater(clear)
        for i in range(1, 8): golds.append(ribbon([PX[i], 0, 0], [PX[i + 1], 0, 0], th(N[i]), th(N[i + 1]), GOLD).set_z_index(1))
        root = ribbon([PX[0] - 6, 0, 0], [PX[1], 0, 0], th(N[1]), th(N[1]), GOLD).set_z_index(1); cam.set(width=13).move_to([PX[1] - .6, 0, 0]); tg = ours(); tag = pinned(VGroup(Rectangle(width=tg.width + .3, height=.36, stroke_width=0, fill_color=BG, fill_opacity=.85).move_to(tg), tg), cam); f = lambda n: f"{n:,}"
        r_l = VGroup(words("everything it has read", 30, "#2B1F10", "SEMIBOLD"), words(f"{f(N[1])} words", 30, "#2B1F10", "SEMIBOLD")).arrange(DOWN, buff=.18).move_to([PX[1] - 2.9, 0, 0]).set_z_index(2)
        self.play(FadeIn(root, shift=RIGHT * .5), FadeIn(tag), FadeIn(r_l), run_time=.6); self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * .2) for b in offs[0]], lag_ratio=.1), run_time=1.2)
        def step(i, t, rt=.8, w=None):
            """Follow letter number i (counting from 1) along its gold branch."""
            self.until(t); x = PX[i + 1]; box = front(SENT[i - 1], [x - .42, 0, 0], .72, INK).set_z_index(2); n = words(f(N[i + 1]), 36 if i < 6 else 42, GOLD, "SEMIBOLD").move_to([x - (.66 if N[i + 1] > 999 else .42), .75 if N[i + 1] > 999 else .85, 0]).set_z_index(3)
            self.play(GrowFromEdge(golds[i - 1], LEFT), cam.animate.set(width=w or 9.6).move_to([x - .3, 0, 0]), FadeIn(box, rate_func=squish_rate_func(smooth, .5, 1)), FadeIn(n, rate_func=squish_rate_func(smooth, .6, 1)), LaggedStart(*[FadeIn(b) for b in offs[i]], lag_ratio=.05) if i < 7 else Wait(.01), run_time=rt)
        step(1, self.t("a2", "nearly", 0, .1), 1.1, 10.5); step(2, self.t("a2", "more", 0, -.35), .55); step(3, self.t("a2", "thousand", 1, -.25), .5); step(4, self.t("a2", "word", 0, -.1), .75)
        step(5, T["b1"] - .1, .8, 8.8); step(6, T["b2"] - .05, .8, 8.2); step(7, self.t("b2", "with", 0, -.1), .7, 7.4)
        wd = [VGroup(ribbon([PX[8] + .05, 0, 0], [PX[8] + 1.05, y, 0], .03, .016, "#8A93A8", .9), words(s_, 27, "#C9CEDA").move_to([PX[8] + 1.2, y, 0], aligned_edge=LEFT)) for s_, y in (("BUTCHER", .75), ("BUTCHERS", .3), ("BUTTON", -.75))]
        self.on("b2", "about"); self.play(FadeIn(wd[0]), FadeIn(wd[1]), run_time=.4); self.on("b2", "about", 1); self.play(FadeIn(wd[2]), run_time=.4)

        # ---- the L, in the dark
        self.until(T["b3"] - .1); lx = PX[8] + 9.5; L = front("L", [lx, 0, 0], .8, INK); self.play(cam.animate(rate_func=smooth).set(width=5).move_to([lx, .3, 0]), FadeIn(L, rate_func=squish_rate_func(smooth, .2, .5)), run_time=.9)
        self.play(cam.animate(rate_func=linear).set(width=6), run_time=self.span(self.renderer.time, self.t("c1", "one", 0, -.15) - self.renderer.time)); z = words("0", 66, INK, "SEMIBOLD").move_to([lx, 1.05, 0]); self.play(FadeIn(z), run_time=.25)
        self.play(cam.animate(rate_func=linear).set(width=7), L.animate(rate_func=linear).set_opacity(.55), run_time=max(.1, T["c2"] - .35 - self.renderer.time)); self.play(FadeOut(L), FadeOut(z), run_time=.3)

        # ---- a machine that trusts only its counts
        self.remove(*[m for m in self.mobjects if m not in (tag, cam)]); cam.set(width=14.222).move_to(ORIGIN); row = tiles("THE BUTL", 2.85, .56, .64, open=7, x0=-6.45); X = [t.at[0] for t in row]; lamp = halo(.54, .61, row[7].at, GOLD, .34, .11, 10, .1); B = Beads(-2.65); B.put(hundred(F[" THE BUT"])); xl = B.cx("L")
        self.play(FadeIn(lamp), FadeIn(row), FadeIn(B.axis), FadeIn(B.line), FadeIn(B.dots), run_time=.45); zz = words("no beads", 40, INK, "SEMIBOLD").move_to([xl, B.y + .35, 0]); self.on("c2", "no", d=-.2); self.play(FadeIn(zz), B.axis[11].animate.set_color(GOLD), run_time=.4)
        self.on("c2", "at"); self.play(FadeOut(zz), run_time=.2); H = .34; tall = bricks(60, xl, B.y + .02, .5, h=H); self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .3) for b in tall[:18]], lag_ratio=.35), run_time=1.0); self.add(tall)
        inf = words("∞", 96, GOLD, "SEMIBOLD").move_to([xl + 1.5, 1.0, 0]); mask = Rectangle(width=.9, height=1.4, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([xl, B.y - .76, 0]); self.add(mask, B.axis); self.play(tall.animate(rate_func=linear).shift(DOWN * H * 9), FadeIn(inf, scale=1.3), run_time=max(.8, T["c3"] - .1 - self.renderer.time))

        # ---- shorter memories
        self.play(FadeOut(tall), FadeOut(inf), FadeOut(mask), FadeOut(B.dots), FadeOut(B.axis), FadeOut(B.line), run_time=.35); fr = lambda k: RoundedRectangle(width=.64 * k + .1, height=.88, corner_radius=.13, stroke_color=GOLD, stroke_width=4).move_to([(X[7 - k] + X[6]) / 2, 2.85, 0])
        nm = lambda k: words(f"{k} letters", 36, GOLD, "SEMIBOLD").move_to([-1.2, 2.85, 0], aligned_edge=LEFT); small = VGroup(lamp, *row); BY, BP = .75, 1.36; rb = tiles("THE BUT ", BY, 1.18, BP, 7, -3.5 * BP); lb = halo(1.12, 1.28, rb[7].at, GOLD, .5, .11, 12, .18); bf = lambda k: RoundedRectangle(width=BP * k + .12, height=1.72, corner_radius=.24, stroke_color=GOLD, stroke_width=6).move_to([rb[6].at[0] - BP * (k - 1) / 2, BY, 0]); bn = lambda k: words(f"{k} letters of memory", 72, GOLD, "SEMIBOLD").move_to([0, -1.45, 0])
        fb = bf(5); mem = bn(5); self.play(FadeOut(small), FadeIn(lb), FadeIn(rb), Create(fb), FadeIn(mem), run_time=.5); self.on("c3", "shorter", d=-.1); m2 = bn(4); self.play(Transform(fb, bf(4)), gone(mem), come(m2), run_time=.6); self.on("c3", "what", d=-.3); fm = fr(4); self.play(*[FadeOut(m, shift=UP * .6 + LEFT * .8, scale=.6) for m in (lb, rb, fb, m2)], FadeIn(small), FadeIn(fm), FadeIn(nm(4)), run_time=.55)
        # every place in the book where a word starts with BUT
        P = .27; NX = 44; cells = VGroup(); order = np.random.default_rng(5).permutation(550); kinds = [" "] * SP[" "] + ["T"] * SP["T"] + ["C"] * SP["C"]; at = {int(q): k for q, k in zip([i for i in order if i != 236], kinds)}; at[236] = "L"
        for q in range(550): cells.add(RoundedRectangle(width=.2, height=.2, corner_radius=.04, stroke_width=0, fill_color="#8A93A8", fill_opacity=.55).move_to([(q % NX - (NX - 1) / 2) * P, 1.35 - (q // NX) * P, 0]))
        self.on("c3", "ever", d=-.2); cap = words("550 places where a word begins with BUT", 38, INK, "SEMIBOLD").move_to([0, -2.6, 0]); self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=.004), FadeIn(cap), run_time=1.6)
        self.until(T["c4"] - .15); tc = [front(at[q], cells[q].get_center(), .34, "#C9CEDA").set_z_index(3) for q in range(550) if at[q] in "TC"]; rest = VGroup(*[cells[q] for q in range(550) if q != 236]); self.play(rest.animate.set_fill(opacity=.2), LaggedStart(*[FadeIn(t, scale=.5) for t in tc], lag_ratio=.1), run_time=.8)
        self.on("c4", "l", d=-.1); spot = cells[236].get_center(); one = front("L", spot, .8, GOLD).set_z_index(6); gl = halo(.8, .9, spot, GOLD, .7, .1, 12, .1).set_z_index(5); self.play(FadeIn(gl), FadeIn(one, scale=.4), run_time=.4); self.on("c4", "once", d=-.1); c2 = words("L: exactly once", 50, GOLD, "SEMIBOLD").move_to([0, -3.25, 0]); self.play(FadeIn(c2, shift=UP * .1), run_time=.35)
        self.until(END - .5); self.play(*[FadeOut(m) for m in self.mobjects if m is not cam], run_time=.5); print("animations:", self.renderer.num_plays)
