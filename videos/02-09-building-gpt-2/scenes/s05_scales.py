"""2.9, scene 5: two sentences, two scales, block by block."""
from kit import *

T = dict(a1=0.4, a2=8.5, b1=14.0, c1=30.1, c2=33.0, d1=39.2, e1=44.4, e2=48.8, f1=51.9, f2=54.2, g1=62.7, g2=66.1, h1=68.9, h2=72.6, h3=76.5, i1=80.3)
END = 88.8
MUSIC = [(0, .4), (14, .45), (23, .8), (30, .55), (41, .8), (45, .5), (60, .85), (64, .5), (81, .6)]
SA, SB = WORDS, "She poured water from the bottle into the cup until the bottle was".split()
CUP, BOT = GOLD, FOAM


def gap(n, s): g = GAP[n]; i = int(np.clip(np.floor(s), 0, 23)); return g[i] + (g[i + 1] - g[i]) * float(ease(0, 1, s - i))


class Scales(VoiceScene):
    T, sid = T, "s05_scales"
    def construct(self):
        two = lambda ws, y: VGroup(*[t.shift(RIGHT * (-6.45 - g[0].get_left()[0])) for g in (strip(ws[:7], y, 40, .13), strip(ws[7:], y - 1.3, 40, .13, gold=(5,)) if False else strip(ws[7:], y - 1.3, 40, .13)) for t in [g]]); A2, B2 = two(SA, 3.0), two(SB, -1.0); A1, B1 = VGroup(*A2[0], *A2[1]), VGroup(*B2[0], *B2[1]); A1[11].set_color(CUP); B1[11].set_color(BOT); [g[11][0].set_fill(NODE) for g in (A1, B1)]; self.add(A1); q1, q2 = tile("full", A1[12].get_right()[0] + 1.35, 1.7, CUP, 46, 1.06, 2.1), tile("empty", B1[12].get_right()[0] + 1.55, -2.3, BOT, 46, 1.06, 2.5); q1[0].set_stroke(CUP, 5); q2[0].set_stroke(BOT, 5)
        self.on("a1", "cup", 1, d=-.2); self.play(A1[11].animate(rate_func=there_and_back).scale(1.25), run_time=.8); self.on("a1", "next", d=-.2); self.play(FadeIn(B1, shift=UP * .3), run_time=.5); self.on("a1", "bottle", 1, d=-.2); self.play(B1[11].animate(rate_func=there_and_back).scale(1.25), run_time=.8)
        self.on("a2", "full", d=-.2); self.play(FadeIn(q1), run_time=.35); self.on("a2", "empty", d=-.2); self.play(FadeIn(q2), run_time=.35)
        # ---- the instrument
        s = ValueTracker(0.); free = ValueTracker(0.); X = 3.62; Yp = 2.0; tc = lambda: gap("cup", s.get_value()) * free.get_value(); tb = lambda: gap("bottle", s.get_value()) * free.get_value(); dA, dB = strip(["the", "cup", "was"], 3.3, 30, .10, -X), strip(["the", "bottle", "was"], 3.3, 30, .10, X); [(g[1].set_color(c), g[1][0].set_fill(NODE)) for g, c in ((dA, CUP), (dB, BOT))]; LS, RS = scales(-X, Yp, tc), scales(X, Yp, tb)
        FL = VGroup(*[RoundedRectangle(width=1.0, height=.255, corner_radius=.05, stroke_width=0, fill_color=SLATE, fill_opacity=1).move_to([0, -.62 + .30 * k, 0]) for k in range(12)])
        for k, r in enumerate(FL): r.k = k; r.add_updater(lambda q: q.set_fill(mixc("#2A3042", FOAM, max(0, 1.25 - 1.1 * abs((s.get_value() / 2) - q.k - .45)) if s.get_value() > .02 else 0), 1))
        num = {k: label(f"block {k}", 0, -1.28, 34, INK) for k in range(1, 13)}; bn = redraw(lambda: num[int(np.clip(np.ceil(s.get_value() / 2 - 1e-3), 1, 12))].copy() if s.get_value() > .03 else VGroup())
        cx = lambda t: -6.0 + 12.35 * t / 24; cy = lambda v: -1.92 + .36 * v; zero = Line([-6.0, cy(0), 0], [6.35, cy(0), 0], color=EDGE, stroke_width=3); zf, ze = says("full", -6.75, cy(0) + .12, 25, SOFT), says("empty", -6.75, cy(0) - .34, 25, SOFT)
        def trace(n, c): return redraw(lambda: polyline([[cx(t), cy(gap(n, t)), 0] for t in np.r_[np.arange(0, s.get_value(), .125), s.get_value()]], c, 6) if s.get_value() > .02 else VGroup())
        self.on("a2", "floor", d=-.5); [r.update() for r in FL]; ka, kb = A1[10:].copy(), B1[10:].copy(); self.add(ka, kb); self.play(*[FadeOut(q) for q in self.mobjects if q not in (ka, kb)], run_time=.3); self.play(ReplacementTransform(ka, dA), ReplacementTransform(kb, dB), run_time=.55); self.play(FadeIn(FL), FadeIn(LS), FadeIn(RS), run_time=.4)
        self.on("b1", "lens", d=-.3); ln = VGroup(Circle(.62, stroke_color=INK, stroke_width=9), Line([.44, -.44, 0], [.95, -.95, 0], color=INK, stroke_width=14)).move_to([.2, -.95, 0]).set_z_index(8); self.play(FadeIn(ln, scale=1.4), run_time=.4); self.on("b1", "after", d=-.2); self.play(ln.animate.shift(UP * 3.4), Create(zero), FadeIn(zf), FadeIn(ze), run_time=1.3); self.play(FadeOut(ln), run_time=.3)
        self.on("b1", "pair", d=-.6); self.play(dA[1].animate(rate_func=there_and_back).scale(1.25), run_time=.7); self.on("b1", "each", d=-.3); self.play(dB[1].animate(rate_func=there_and_back).scale(1.25), run_time=.7); T1, T2 = trace("cup", CUP), trace("bottle", BOT); self.on("b1", "eye", d=-.3); self.play(free.animate.set_value(1), run_time=1.6, rate_func=lambda t: 1 - np.exp(-5 * t) * np.cos(9 * t)); free.set_value(1.); self.add(T1, T2, bn)
        # ---- blocks 1 to 7, in step
        self.until(self.t("b1", "beams", d=.5)); t = self.left("c2", "together", d=.6); self.play(s.animate.set_value(14), run_time=t, rate_func=linear); self.on("c2", "empty", d=-.2); self.play(Indicate(ze, 1.5, GOLD), run_time=.8)
        # ---- block 8
        self.on("d1", "block", d=-.2); self.play(s.animate.set_value(15), run_time=.8, rate_func=linear); self.on("d1", "mlp", d=-.1); ml = plate("its MLP", 0, 3.3, 32, GOLD); self.play(s.animate.set_value(16), FadeIn(ml), run_time=1.9, rate_func=smooth); br = VGroup(Line([cx(16) + .16, cy(-.71), 0], [cx(16) + .16, cy(-1.74), 0], color=INK, stroke_width=6), says("apart", cx(16) + .32, cy(-1.22) - .10, 30, INK)); self.play(FadeIn(br), run_time=.4)
        self.on("e1", "cup", d=-.2); self.play(dA.animate(rate_func=there_and_back).scale(1.15), run_time=.8); self.on("e1", "apart", d=-.2); self.play(Indicate(br, 1.2, GOLD), run_time=.7); self.on("e2", "word", d=-.2); self.play(dA[1].animate(rate_func=there_and_back).scale(1.3), dB[1].animate(rate_func=there_and_back).scale(1.3), FadeOut(ml), run_time=.8)
        # ---- blocks 9 to 11
        self.until(T["f1"] - .3); self.play(FadeOut(br), run_time=.25); self.play(s.animate.set_value(20), run_time=self.left("f2", "block", d=-.2), rate_func=linear); u1 = plate("block 11:  + 2.5", -X, -1.0, 40, GOLD); self.play(s.animate.set_value(22), run_time=1.7, rate_func=smooth); self.play(FadeIn(u1), run_time=.3); self.on("f2", "line", d=-.5); lv = DashedLine([-X - 2.7, Yp, 0], [-X + 2.7, Yp, 0], color=GOLD, stroke_width=5, dash_length=.16); self.play(Create(lv), run_time=.5); self.on("f2", "last", d=-.3); self.play(Indicate(FL[11], 1.3, GOLD), run_time=.8)
        # ---- block 12
        self.until(T["g1"] - 1.9); self.play(s.animate.set_value(24), FadeOut(u1), run_time=2.0, rate_func=linear); pct = lambda x, a, b, c: VGroup(plate(f"{a}%", x - 2.15, .0, 34, *c[0]), plate(f"{b}%", x + 2.15, .0, 34, *c[1])); on, off = (GOLD, GOLD), (SOFT, EDGE); p1 = pct(-X, "11.8", "8.5", (on, off)); self.play(FadeIn(p1), run_time=.35)
        self.on("g2", "12", d=-.3); qq = label("?", 0, 3.08, 70, GOLD); self.play(FadeOut(lv), FadeIn(qq, scale=1.5), run_time=.35)
        self.on("h1", "bottle", d=-.4); a1, a2 = plate("block 12:  + 1.2", -X, -1.02, 34), plate("block 12:  + 1.9", X, -1.02, 34, GOLD); self.play(FadeIn(a2), run_time=.35); self.on("h1", "harder", d=-.4); self.play(FadeIn(a1), run_time=.35); self.on("h2", "leaning", d=-.3); d8 = DashedLine([cx(16), cy(1.0), 0], [cx(16), cy(-4.9), 0], color=GOLD, stroke_width=5, dash_length=.14); self.on("h2", "stay", d=-.3); p2 = pct(X, "9.5", "15.5", (off, on)); self.play(FadeIn(p2), run_time=.35)
        self.on("h3", "set", d=-.3); d8l = plate("apart since block 8", cx(16) - 2.4, cy(-4.4), 30, GOLD); self.play(FadeOut(qq), Create(d8), FadeIn(d8l), run_time=.6)
        # ---- one long sum
        self.until(T["i1"] - .3); g = GAP["cup"]; w = 12.6 / 25; bx = lambda k: -6.3 + w * (k + .5); by = lambda v: 1.35 + 1.12 * v; z0 = Line([-6.6, by(0), 0], [6.6, by(0), 0], color=INK, stroke_width=4); lf, le = says("full", -6.6, by(0) + .16, 34, GOLD), says("empty", -6.6, by(0) - .46, 34, SOFT); lf.shift(RIGHT * 9.0); le.shift(RIGHT * 0)
        ends = [0.] + list(g); bars = VGroup(*[Rectangle(width=w * .8, height=max(.03, abs(ends[k + 1] - ends[k]) * 1.12), stroke_width=0, fill_color=(FOAM if ends[k + 1] > ends[k] else SLATE), fill_opacity=1).move_to([bx(k), (by(ends[k]) + by(ends[k + 1])) / 2, 0]) for k in range(25)]); cn = VGroup(*[Line([bx(k), by(ends[k + 1]), 0], [bx(k + 1), by(ends[k + 1]), 0], color=SOFT, stroke_width=2.5) for k in range(24)]); lf.move_to([5.7, by(0) + 1.1, 0]); bars.set_z_index(1)
        ttl = label("the cup's river: the start, and 24 additions", 1.0, 3.15, 38, INK); self.swap(z0, ttl, le, t=.4); self.play(LaggedStart(*[GrowFromEdge(b, DOWN if ends[k + 1] > ends[k] else UP) for k, b in enumerate(bars)], lag_ratio=.35), LaggedStart(*[Create(c) for c in cn], lag_ratio=.35), run_time=self.left("i1", "line", d=-.1), rate_func=linear); en = Dot([bx(24), by(g[-1]), 0], .13, color=GOLD).set_z_index(3); self.play(FadeIn(en, scale=2), FadeIn(lf), run_time=.3)
        self.on("i1", "last", d=-.6); self.play(bars[23:].animate.set_fill(GOLD), run_time=.4); self.on("i1", "added", d=-.1); self.play(LaggedStart(*[b.animate.set_fill(GOLD) for b in bars[:23]], lag_ratio=.03), run_time=.9); self.until(END - .1); print("animations:", self.renderer.num_plays)
