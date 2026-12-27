"""2.8, scene 5: a wave is the tip of a hand, and every place gets its own row of hands."""
from kit import *
from s04_lamps import waves, PX, RY, PER

T = dict(a1=0.4, a2=7.1, b1=14.5, b2=22.8, c1=31.4, c2=36.5, d1=43.9)
END = 53.5
MUSIC = [(0, .3), (8, .45), (30, .65), (46, .5)]


class Hands(TimedScene):
    def construct(self):
        w = cues("s05_hands", T); [label(number(k / 100, 2), 0, 0, 54, INK, "BOLD") for k in range(-100, 101)]; W = VGroup(*waves()); N = VGroup(*[label(str(p), PX(p), -2.85, 30, SOFT) for p in range(16)]); pl = label("place", 0, -3.72, 26, DIM); self.add(W, N, pl)
        at = ValueTracker(6.); dots = redraw(lambda: VGroup(*[glow_dot(A(PX(at.get_value() + d), RY[j] + .48 * np.cos(2 * np.pi * (at.get_value() + d) / PER[j])), .10, GOLD) for j in range(4) for d in (0, 1)], *[Line(A(PX(at.get_value() + d), -2.45), A(PX(at.get_value() + d), 2.3), stroke_width=2, stroke_opacity=.5, color=GOLD) for d in (0, 1)]))
        self.play(FadeIn(dots), W[2:].animate.set_stroke(INK, 9), run_time=.4); self.play(at.animate.set_value(10), run_time=max(1., w("a1", "fastest", d=-.1) - self.renderer.time));
        ring = Line(A(PX(6), -3.27), A(PX(12), -3.27), stroke_color=GOLD, stroke_width=5); tx = VGroup(RoundedRectangle(width=3.2, height=.3, corner_radius=.1, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([PX(9), -3.27, 0]), label("about six words", PX(9), -3.37, 28, GOLD)); self.play(Create(ring), pl.animate.shift(LEFT * 4.8), W[2:].animate.set_stroke(INK, 7), W[0].animate.set_stroke(INK, 10), FadeIn(tx), run_time=.5)

        # ---- one wave, two dots at the same height
        self.until(T["a2"] - .15); R, cx, cy = 2.05, -4.45, 0.; big = lambda: polyline([(-6.3 + u * 12.6 / 6.6, 3.0 * np.cos(2 * np.pi * u / 4.0)) for u in np.linspace(0, 6.6, 260)], INK, 8)
        one = big(); self.play(FadeOut(VGroup(N, pl, ring, tx, W[0], W[2], W[3])), FadeOut(dots), ReplacementTransform(W[1], one), run_time=.8); X = lambda u: -6.3 + u * 12.6 / 6.6; yh = 1.5; us = (4 - 4 / 6, 4 + 4 / 6)
        self.until(w("a2", "high", d=-.2)); lvl = DashedLine(A(X(0) - .1, yh), A(X(6.6), yh), color=GOLD, stroke_width=4, dash_length=.14); D = VGroup(*[glow_dot(A(X(u), yh), .16, GOLD) for u in us]); self.play(Create(lvl), run_time=.6); self.play(*[FadeIn(d, scale=2) for d in D], run_time=.3)
        self.until(w("a2", "up", d=-.3)); a1 = Arrow(A(X(us[0]) - .85, yh - .9), A(X(us[0]) - .45, yh + .6), buff=0, color=GOLD, stroke_width=8, tip_length=.28); self.play(GrowArrow(a1), run_time=.35); self.until(w("a2", "down", d=-.3)); a2 = Arrow(A(X(us[1]) + .45, yh + .6), A(X(us[1]) + .85, yh - .9), buff=0, color=GOLD, stroke_width=8, tip_length=.28); self.play(GrowArrow(a2), run_time=.35)

        # ---- the same thing on a clock
        def faces(m, c, v):
            cy, R = v["cy"], v["R"]; cx = -6.5 + R; face(c, cx, cy, R, v["on"]); t = v["t"]
            for g, o in ((1 / 6, v["two"]), (-1 / 6, v["ten"])): needle(c, cx, cy, R, g, GOLD, o)
            needle(c, cx, cy, R, t, INK, v["hand"]); p = hand(t, R)
            if v["link"] > .01: stroke(c, [(cx + p[0], cy + p[1]), (cx + R + .35, cy + p[1])], .022, GOLD, .8 * v["link"]); dot(c, cx + R + .35, cy + p[1], .11, GOLD, v["link"], 1)
            if v["down"] > .01: stroke(c, [(cx + p[0], cy + p[1]), (cx + p[0], cy - R - .35)], .022, GOLD, .8 * v["down"]); dot(c, cx + p[0], cy - R - .35, .11, GOLD, v["down"], 1)
        ck = Painted(faces, cy=0., R=2.05, on=0., t=0., two=0., ten=0., hand=0., link=0., down=0.); self.add(ck); self.until(T["b1"] - .1); G = VGroup(one, lvl, D); g = 8.4 / 12.6; self.play(FadeOut(a1), FadeOut(a2), G.animate.scale(g, about_point=ORIGIN).shift(RIGHT * (6.4 - 4.2)), ck.to("on", 1), run_time=.7); yh = 1.0; X = lambda u: -2.0 + u * 8.4 / 6.6; self.until(w("b1", "at", d=0)); self.play(ck.to("two", 1), run_time=.35); self.until(w("b1", "ten", d=-.25)); self.play(ck.to("ten", 1), run_time=.35)
        self.until(w("b1", "same", d=-.3)); tip = hand(1 / 6, R); l2 = DashedLine(A(cx - tip[0], yh), A(X(0) - .1, yh), color=GOLD, stroke_width=4, dash_length=.14); self.play(Create(l2), run_time=.4); self.until(w("b1", "far", d=-.4)); acr = VGroup(*[Arrow(A(cx, yh - .28), A(cx + s * tip[0], yh - .28), buff=0, color=INK, stroke_width=7, tip_length=.24) for s in (1, -1)]).set_z_index(3); self.play(*[GrowArrow(a) for a in acr], run_time=.45)

        # ---- up and across
        self.until(T["b2"] - .1); self.play(FadeOut(VGroup(acr, l2, lvl, D, one)), ck.to("two", 0), ck.to("ten", 0), ck.to("hand", 1), ck.to("cy", 1.75), ck.to("R", 1.55), run_time=.6); R, cx, cy = 1.55, -4.95, 1.75
        ph = ck.v["t"]; side = redraw(lambda: polyline([(cx + R + .35 + u * 1.35, cy + R * np.cos(2 * np.pi * (ph.get_value() - u / 4))) for u in np.linspace(0, 3.5, 150)], INK, 7)); low = redraw(lambda: polyline([(cx + R * np.sin(2 * np.pi * (ph.get_value() - u / 4)), cy - R - .35 - u * 1.05) for u in np.linspace(0, 3.0, 150)], INK, 7)); ph.set_value(.05)
        box = lambda y, s: VGroup(RoundedRectangle(width=4.5, height=1.45, corner_radius=.16, stroke_color=GOLD, stroke_width=4, fill_color="#12151E", fill_opacity=1).move_to([4.4, y, 0]), left_of(s, 2.45, y - .13, 38, SOFT)); B1, B2 = box(1.75, "up"), box(-1.1, "across"); n1, n2 = counter(lambda: np.cos(2 * np.pi * ph.get_value()), 5.45, 1.56, 54, INK, 2), counter(lambda: np.sin(2 * np.pi * ph.get_value()), 5.45, -1.29, 54, INK, 2)
        turn = ph.animate(rate_func=linear); t1 = w("b2", "up", d=-.3); self.play(FadeIn(side), ck.to("link", 1), run_time=.3); self.play(turn.set_value(.42), run_time=max(.4, t1 - self.renderer.time)); self.add(B1, n1); self.play(FadeIn(B1), ph.animate(rate_func=linear).set_value(.52), run_time=.4); t2 = w("b2", "across", d=-.3); self.play(ph.animate(rate_func=linear).set_value(.75), run_time=max(.3, t2 - self.renderer.time)); self.add(B2, n2); self.play(FadeIn(low), ck.to("down", 1), FadeIn(B2), ph.animate(rate_func=linear).set_value(.85), run_time=.4)
        self.play(ph.animate(rate_func=linear).set_value(1.85), run_time=max(1., T["c1"] - .25 - self.renderer.time))

        # ---- a row of hands for every place
        [o.clear_updaters() for o in (side, low, n1, n2)]; gone = [FadeOut(o, run_time=.35) for o in (side, low, B1, B2, n1, n2, ck)]; xs = np.linspace(-6.05, 6.05, 16); ws = "she poured water from the bottle into the cup until the cup was full and then".split()[:16]
        fl = Painted(lambda m, c, v: field(c, np.arange(1, 17) * 1., xs, -2.15, .83, .355, 1., SPEEDS[:7], .9, rows=[float(np.clip(v["seen"] - j, 0, 1)) * (1 - (1 - v[f"r{j}"])) for j in range(7)]), seen=0., **{f"r{j}": 1. for j in range(7)}); tx = VGroup(*[label(str(k + 1), x, -3.15, 26, SOFT) for k, x in enumerate(xs)]); self.add(fl); self.play(*gone, FadeIn(tx, run_time=.5), fl.to("seen", 7, run_time=2.0))
        self.until(w("c2", "fast", d=-.3)); self.play(*[fl.to(f"r{j}", .16) for j in range(2, 7)], run_time=.5); self.until(w("c2", "slow", d=-.3)); self.play(*[fl.to(f"r{j}", .16) for j in (0, 1)], *[fl.to(f"r{j}", 1) for j in (4, 5, 6)], run_time=.6); self.until(w("c2", "clock", d=-.3)); self.play(*[fl.to(f"r{j}", 1) for j in range(4)], run_time=.5)

        # ---- the page
        self.until(T["d1"] - .1); self.play(FadeOut(fl), FadeOut(tx), run_time=.35); sh = sheet(7.4, 6.6).move_to([-2.75, .1, 0]); head = typed(["Attention Is All You Need"], -6.0, 2.5, 38, 0, PENCIL, "BOLD"); ln = ink_lines(6.5, 3, .26).move_to([-2.75, 1.75, 0]); f1 = typed(["PE(pos, 2i) = sin(pos / 10000^(2i/d))", "PE(pos, 2i+1) = cos(pos / 10000^(2i/d))"], -6.05, .6, 26, .85, PENCIL); hl = VGroup(*[highlight(t, "#F2C94C", .8) for t in f1]); l2 = ink_lines(6.5, 7, .27).move_to([-2.75, -1.75, 0]); src = cite("Vaswani et al. 2017, page 6")
        self.play(FadeIn(sh, shift=UP * .3), FadeIn(head), FadeIn(ln), FadeIn(l2), FadeIn(f1), FadeIn(src), run_time=.5); [self.add(x) for x in (hl, f1)]; self.play(*[swipe(x) for x in hl], run_time=.6)
        two = Painted(lambda m, c, v: (face(c, 2.75, 1.75, 1.45, v["a"]), needle(c, 2.75, 1.75, 1.4, m.time * .33, INK, v["a"]), face(c, 2.75, -1.75, 1.45, v["b"]), needle(c, 2.75, -1.75, 1.4, .08 + m.time * .004, INK, v["b"])), True, a=0., b=0.); self.add(two); self.until(w("d1", "fastest", d=-.2)); self.play(two.to("a", 1), run_time=.4); u1 = VGroup(label("once in", 5.5, 2.35, 32, SOFT), label("6", 5.5, 1.35, 84, INK, "BOLD"), label("words", 5.5, .85, 32, SOFT)); self.until(w("d1", "every", d=0)); self.play(FadeIn(u1), run_time=.3)
        self.until(w("d1", "slowest", d=-.2)); u2 = VGroup(label("once in", 5.5, -1.15, 32, SOFT), label("60,000", 5.6, -2.05, 46, INK, "BOLD"), label("words", 5.5, -2.65, 32, SOFT)); self.play(two.to("b", 1), run_time=.4); self.play(FadeIn(u2), run_time=.3); self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
