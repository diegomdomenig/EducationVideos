"""2.4, scene 2: a score is a running sum, ten of them drift apart, and the square root of d."""
from kit import *

T = dict(a1=0.4, a2=6.5, a3=8.7, b1=15.2, b2=16.8, c1=25.2, c2=30.6, d1=37.4, d2=39.3, d3=42.7, d4=46.5, d5=50.9, e1=54.2, e2=58.6, e3=65.1, f1=70.7, f2=77.3)
END = 81.6
MUSIC = [(0, .4), (18, .5), (26, .7), (40, .3), (60, .5), (70, .6), (84, .4)]


class FanOfTen(TimedScene):
    def construct(self):
        w = cues("s02_fan", T); n = 12; F = Fan(y=-1.0, high=2.6, reach=n, drawn=0, others=0, x0=-6.3, x1=5.7); c = .72
        def cells(row, y, col, name): return VGroup(*[VGroup(RoundedRectangle(width=c, height=.46, corner_radius=.06, stroke_color=col, stroke_width=1.8, fill_color=mixc(PANEL, col, .22), fill_opacity=1), words(signed(v), 21, INK, "SEMIBOLD")).move_to([F.X(j + .5), y, 0]) for j, v in enumerate(LISTS[row][:n])]), typed([name], F.x0 + .12, y + .36, 20, 0, col)[0]
        (q, qn), (k, kn) = cells(0, 2.75, ORANGE, "query"), cells(7, 1.80, TEALTEXT, "key 7"); prod = LISTS[0][:n] * LISTS[7][:n]; ps = VGroup(*[label(signed(v, True), F.X(j + .5), 1.20, 21, SOFT) for j, v in enumerate(prod)]); src = tag("random numbers")
        self.add(q, k, qn, kn, src, F.back); rt = label("running total", F.x0 + 1.0, F.y + 1.15, 25, GOLD); self.until(w("a1", "multiply", d=-.1)); hi = VGroup(*[RoundedRectangle(width=c + .08, height=1.55, corner_radius=.1, stroke_color=GOLD, stroke_width=2.5).move_to([F.X(j + .5), 2.27, 0]) for j in range(n)])
        self.play(FadeIn(hi[0]), FadeIn(ps[0]), run_time=.35); self.until(w("a1", "number", d=0))
        for j in (1, 2, 3): self.play(ReplacementTransform(hi[j - 1], hi[j]), FadeIn(ps[j]), run_time=.35)
        self.until(T["a2"] - .2); self.play(FadeOut(hi[3]), FadeIn(rt), run_time=.3); self.add(F.lines); tip = redraw(lambda: glow_dot(F.end(WIN), .09, GOLD)); self.add(tip)
        for j in range(n):
            if j > 3: self.add(ps[j])
            self.play(F.to("drawn", j + 1), ps[j].animate(rate_func=there_and_back).set_color(GOLD), run_time=.62 if j < 3 else .30)
        self.until(w("a3", "down", d=-.1)); dn, up = (key_arrow(F.end(WIN) + A(.28, s * .1), F.end(WIN) + A(.28, s * .75)) for s in (-1, 1)); self.play(FadeIn(dn), run_time=.25); self.until(w("a3", "up", d=-.1)); self.play(FadeIn(up), run_time=.25)
        z = Line(A(F.x0, F.y), A(F.x1, F.y), stroke_width=5, color=GOLD); self.until(w("a3", "cancels", d=-.3)); self.play(Create(z), FadeOut(dn), FadeOut(up), run_time=.5)
        # ---- all ten, and the view pulls back
        self.until(T["b1"] - .35); y0, h0, x1 = F.y, F.high, F.x1
        def move(m, t): F.y, F.high, F.x1 = y0 * (1 - t), h0 + (2.95 - h0) * t, x1 + (3.1 - x1) * t
        self.play(*[FadeOut(m) for m in (q, k, qn, kn, ps, z, rt)], UpdateFromAlphaFunc(VMobject(), move), run_time=.8); move(None, 1); self.play(F.to("others", 1), run_time=.7)
        pull = lambda a, b, s: (UpdateFromAlphaFunc(F.v["reach"], lambda m, t: (m.set_value(a * (b / a) ** t), F.v["drawn"].set_value(a * (b / a) ** t))[0], run_time=s, rate_func=smooth))
        self.until(w("b2", "somewhere", d=-.6)); self.play(pull(12, 64, 2.2)); self.until(w("b2", "longer", d=-.5)); self.play(pull(64, 512, 2.6)); F.v["reach"].set_value(512); F.v["drawn"].set_value(512)
        # ---- the softmax blows up the gaps
        self.until(T["c1"]); self.add(F.side); self.play(F.to("link", 1), F.to("bars", 1), run_time=.8); self.until(w("c2", "nine", d=-.3)); t1 = typed(["9 points ahead"], -1.75, -2.5, 32, 0, GOLD)[0]; tw = redraw(lambda: glow_dot(F.end(SECOND), .09, TEALTEXT)); self.play(FadeIn(t1, shift=UP * .1), FadeIn(tw), run_time=.35); self.until(w("c2", "nearly", d=-.2)); t2 = typed(["≈ 10,000 × the share"], -1.75, -3.0, 32, 0, INK)[0]; self.play(FadeIn(t2, shift=UP * .1), run_time=.35)
        # ---- one step, in squares
        self.until(T["d1"]); self.play(FadeOut(t1), FadeOut(t2), F.to("bars", 0), run_time=.4); self.until(T["d2"] - .25); fan = [*F.all, tip, tw]; self.play(*[FadeOut(m) for m in fan], FadeOut(src), run_time=.4); [m.clear_updaters() for m in fan]
        yy = lambda h: -3.1 + .92 * h; s = .30; lx = -5.7; ladder = VGroup(Line(A(lx, yy(0)), A(lx, yy(6.5)), stroke_width=2.5, color=DIM), *[VGroup(Line(A(lx - .08, yy(h)), A(lx + .08, yy(h)), stroke_width=2.5, color=DIM), label(str(h), lx - .32, yy(h) - .09, 24, DIM)) for h in range(7)]); self.play(FadeIn(ladder), run_time=.3)
        def square(m, x, y, col, extra=0): return VGroup(*[Square(s * .88, stroke_width=0, fill_color=col, fill_opacity=.92).round_corners(.04).move_to([x + (i - (m - 1) / 2) * s, y + (j - (m - 1) / 2) * s, 0]) for j in range(m) for i in range(m)], *([Square(s * .88, stroke_width=0, fill_color=GOLD, fill_opacity=1).round_corners(.04).move_to([x + ((m + 1) / 2) * s + .05, y - (m - 1) / 2 * s, 0])] if extra else []))
        def story(h, cue):
            d0 = glow_dot(A(lx + .55, yy(h)), .11, GOLD); up, dn = (VGroup(key_arrow(A(lx + .75, yy(h) + .1 * v), A(lx + 1.55, yy(h + v) - .08 * v)), glow_dot(A(lx + 1.72, yy(h + v)), .10, INK)) for v in (1, -1)); X = (-2.35, .75, 4.55); a = square(h, X[0], 0, SOFT); b = VGroup(square(h + 1, X[1], 1.55 if h > 3 else 1.3, INK), square(h - 1, X[1], -1.35, INK)); c = square(h, X[2], 0, SOFT, 1); nm = lambda v, x, y, col=INK, z=36: label(str(v), x, y, z, col)
            tx = dict(a=nm(h * h, X[0], -h * s / 2 - .52), u=nm((h + 1) ** 2, X[1] + (h + 1) * s / 2 + .42, (1.55 if h > 3 else 1.3) - .12), d=nm((h - 1) ** 2, X[1] + (h - 1) * s / 2 + .42, -1.47), c=nm(h * h + 1, X[2], -h * s / 2 - .56, GOLD, 44), av=label("average", X[2], h * s / 2 + .32, 26, DIM)); ar = VGroup(Arrow(A(X[0] + h * s / 2 + .15, .2), A(X[1] - (h + 1) * s / 2 - .15, 1.2), buff=0, color=DIM, stroke_width=3.5, tip_length=.18), Arrow(A(X[0] + h * s / 2 + .15, -.2), A(X[1] - (h - 1) * s / 2 - .15, -1.2), buff=0, color=DIM, stroke_width=3.5, tip_length=.18)); return d0, up, dn, a, b, c, tx, ar
        d0, u3, d3, a, b, c3, tx, ar = story(3, None); hs = (0, 1, 2, 1, 0, 1, 2, 3); px = lambda k: lx + .55 + 1.0 * k; k_ = ValueTracker(0.); walk = redraw(lambda: VGroup(*[Line(A(px(i), yy(hs[i])), A(px(i) + min(1, k_.get_value() - i), yy(hs[i] + (hs[i + 1] - hs[i]) * min(1, k_.get_value() - i))), stroke_width=7, color=GOLD) for i in range(7) if k_.get_value() > i + .01], glow_dot(A(px(k_.get_value()), yy(np.interp(k_.get_value(), range(8), hs))), .20, GOLD)))
        self.play(FadeIn(walk), run_time=.2); self.play(k_.animate.set_value(7), run_time=self.real(T["d3"] - .1) - self.renderer.time, rate_func=linear)
        big = lambda v: VGroup(key_arrow(A(px(7) + .32, yy(3) + .17 * v), A(px(7) + 2.25, yy(3 + v) - .10 * v), width=9, tip=.34), glow_dot(A(px(7) + 2.6, yy(3 + v)), .18, INK), label(str(3 + v), px(7) + 3.25, yy(3 + v) - .17, 48, INK)); B2, B4 = big(-1), big(1); three = label("3", px(7) - .1, yy(3) + .42, 48, GOLD)
        self.until(w("d3", "at", d=0)); self.play(FadeIn(three), run_time=.3); self.until(w("d3", "or", d=-.55)); self.play(FadeIn(B2), run_time=.35); self.until(w("d3", "or", d=.25)); self.play(FadeIn(B4), run_time=.35)
        self.until(T["d4"] - .1); walk.clear_updaters(); self.play(FadeOut(walk), FadeOut(B2), FadeOut(B4), FadeOut(three), FadeIn(d0), FadeIn(u3), FadeIn(d3), run_time=.4)
        self.until(w("d4", "squares", d=-.2)); self.play(LaggedStart(*[FadeIn(m, scale=.6) for m in a], lag_ratio=.05), FadeIn(tx["a"]), run_time=.8); self.until(w("d4", "either", d=-.1)); self.play(GrowArrow(ar[1]), FadeIn(b[1]), FadeIn(tx["d"]), run_time=.45); self.until(w("d4", "or")); self.play(GrowArrow(ar[0]), FadeIn(b[0]), FadeIn(tx["u"]), run_time=.45)
        self.until(w("d5", "averages", d=-.1)); self.play(FadeIn(tx["av"]), FadeIn(c3[:-1]), FadeIn(tx["c"]), run_time=.45); self.until(w("d5", "more", d=-.4)); self.play(FadeIn(c3[-1], scale=2.5), run_time=.4)
        old = [d0, u3, d3, a, b, c3, ar, *tx.values()]; d0, u5, d5, a, b, c5, tx, ar = story(5, None); self.until(T["e1"]); self.play(*[FadeOut(m) for m in old], run_time=.3); self.play(FadeIn(d0), FadeIn(u5), FadeIn(d5), FadeIn(a), FadeIn(tx["a"]), run_time=.35); self.play(FadeIn(ar), FadeIn(b), FadeIn(tx["u"]), FadeIn(tx["d"]), run_time=.35); self.play(FadeIn(tx["av"]), FadeIn(c5), FadeIn(tx["c"]), run_time=.35); self.play(c5[-1].animate(rate_func=there_and_back).scale(1.8), run_time=.6)
        # ---- after d steps
        self.until(T["e2"] - .3); everything_out(self, t=.35); m = 16; g = .36; st = VGroup(*[VGroup(*[Square(g * .86, stroke_width=0, fill_color=GOLD if j == i else SOFT, fill_opacity=.95).round_corners(.04).move_to([-5.6 + i * g, -2.75 + j * g, 0]) for j in range(i + 1)]) for i in range(m)]); ax = VGroup(label("steps", -2.9, -3.4, 25, DIM)); self.play(LaggedStart(*[FadeIn(x, shift=UP * .1) for x in st], lag_ratio=.12), FadeIn(ax), run_time=1.7)
        f1 = beside(says("average square", 36), says("=", 36, DIM), says("d", 44, GOLD), x=3.6, y=.95); f2 = beside(says("typical distance", 36), says("=", 36, DIM), root("d", 44, GOLD), x=3.6, y=-.35); self.until(w("e2", "average", d=-.1)); self.play(FadeIn(f1), run_time=.4); self.until(w("e2", "typical", d=-.1)); self.play(FadeIn(f2[:2]), run_time=.4); self.until(w("e2", "root", d=-.9)); self.play(FadeIn(f2[2], scale=1.3), run_time=.4)
        # ---- the band in the fan
        self.until(T["e3"] - .6); everything_out(self, t=.3); F = Fan(reach=512, others=.75); band = F.v["band"]; self.add(*F.all[:2]); self.play(FadeIn(F.lines), FadeIn(F.back), FadeIn(src), run_time=.3); self.play(band.animate.set_value(1), run_time=.4)
        def mark(d, s, dx=0): x = F.X(d); e = -F.u() * d ** .5; return VGroup(Line(A(x, e), A(x, min(e - .5, -2.45)), stroke_width=2.5, color=GOLD), *[label(s, x + dx, min(e - .5, -2.45) - .42, 34, GOLD).set_stroke(BG, q, 1 if q else 0) for q in (10, 0)])
        m1, m2 = mark(64, "8"), mark(512, "22.6"); self.until(w("e3", "lists", d=-.7)); self.play(FadeIn(m1), run_time=.35); self.until(w("e3", "almost", d=0)); self.play(FadeIn(m2), run_time=.35)
        self.until(w("f1", "either", d=-.2)); ends = VGroup(*[glow_dot(F.end(k), .075, GOLD if k == WIN else TEALTEXT) for k in ORDER]); self.play(FadeIn(ends), run_time=.4); self.until(w("f1", "gaps", d=-.2)); gaps = VGroup(*[Line(ends[i].get_center() + DOWN * .1 + RIGHT * .22, ends[i + 1].get_center() + UP * .1 + RIGHT * .22, stroke_width=4, color=GOLD) for i in range(9) if ends[i].get_center()[1] - ends[i + 1].get_center()[1] > .24]); self.play(LaggedStart(*[Create(x) for x in gaps], lag_ratio=.12), run_time=1.0)
        self.until(T["f2"]); self.play(FadeOut(m1), FadeOut(m2), FadeOut(gaps), run_time=.4); self.add(F.side); self.play(F.to("bars", 1), F.to("link", 1), FadeOut(ends), run_time=.7); self.until(END - .1); print("animations:", self.renderer.num_plays)
