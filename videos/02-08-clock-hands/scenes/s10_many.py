"""2.8, scene 10: one clock comes round again, so a head carries thirty-two."""
from kit import *

T = dict(a1=0.5, a2=9.8, a3=16.0, b1=20.8, c1=30.6, c2=42.1, d1=50.9)
END = 59.8
MUSIC = [(0, .45), (20, .5), (30, .65), (48, .55)]
TH = 10000.0 ** (-2 * np.arange(32) / 64) / 2 / np.pi          # turns per place
FASTW = (lambda q: q / q.sum())(np.exp(-((np.arange(32) - 3) / 3.) ** 2) + .02)


def agree(e, k):
    """How well the 32 pairs agree when the found word stands e places from the right one. k: from equal hands (0) to longer hands on the fast clocks (1)."""
    wt = np.full(32, 1 / 32) * (1 - k) + FASTW * k; return (np.cos(2 * np.pi * np.outer(np.atleast_1d(e), TH)) * wt).sum(1)


class Many(TimedScene):
    def construct(self):
        w = cues("s10_many", T); back = ValueTracker(2.); slow = ValueTracker(0.); cx = -4.55; x0, x1 = -1.75, 6.35; X = lambda d: x0 + (x1 - x0) * d / 28; C = [(1.72, 12, 1.62), (-1.75, 144, 1.62)]
        def paint(m, c, v):
            for (y, per, R), a in zip(C, (1., v["slow"])):
                yy = y * v["slow"] + .15 * (1 - v["slow"]) if per == 12 else y; r = R + (2.05 - R) * (1 - v["slow"]) if per == 12 else R; t = -(v["d"] - 2) / per
                face(c, cx, yy, r, a); wedge(c, cx, yy, r * .7, 0, t, a); needle(c, cx, yy, r * .92, t, TEALHAND, a, "found", .09); needle(c, cx, yy, r * .92, 0, ORANGE, a, "ask", .06)
                h = 1.05; stroke(c, [(x0, yy - 1.35), (x1, yy - 1.35)], .022, EDGE, a); D = np.linspace(0, 28, 220); K = D <= v["seen" if per == 12 else "seen2"]; pts = [(X(d), yy + h * np.cos(2 * np.pi * (d - 2) / per)) for d in D[K]]
                if len(pts) > 1: stroke(c, pts, .055, INK, a)
                dot(c, X(v["d"]), yy + h * np.cos(2 * np.pi * (v["d"] - 2) / per), .12, GOLD, a * v["mark"], 1)
        ck = Painted(paint, slow=0., seen=0., seen2=0., d=2., mark=1.); ck.v["d"], ck.v["slow"] = back, slow; ax = lambda y: VGroup(*[label(str(d), X(d), y - 1.78, 26, SOFT) for d in (2, 14, 26)]); a1 = ax(.15); cap = label("places back", X(8), .15 - 1.78, 24, DIM); sc = left_of("score", x0, 1.75, 26, DIM); ill = tag(); self.play(FadeIn(ck), FadeIn(a1), FadeIn(cap), FadeIn(sc), FadeIn(ill), run_time=.5)
        self.until(w("a1", "clock", d=-.3)); self.play(ck.to("seen", 28, rate_func=linear), back.animate(rate_func=linear).set_value(14), run_time=max(1.5, w("a1", "words", d=.2) - self.renderer.time)); pk = VGroup(*[glow_dot(A(X(d), .15 + 1.05), .13, GOLD) for d in (2, 14, 26)]); self.until(w("a1", "14", d=-.2)); self.play(*[FadeIn(p, scale=2) for p in pk], *[l.animate.set_color(GOLD).scale(1.3) for l in a1], run_time=.5); self.until(w("a1", "same", d=-.2)); self.play(LaggedStart(*[pop(p, 1.8) for p in pk], lag_ratio=.25), run_time=1.0)
        # a slower one beside it
        self.until(T["a2"] - .15); self.play(FadeOut(pk), FadeOut(a1), FadeOut(cap), FadeOut(sc), back.animate.set_value(2), run_time=.35); self.play(slow.animate.set_value(1), run_time=.5); axs = VGroup(ax(1.72), ax(-1.75)); nm = VGroup(label("12 words per turn", X(20), 1.72 - 1.78, 22, DIM), label("144 words per turn", X(20), -1.75 - 1.78, 22, DIM)); self.play(FadeIn(axs), FadeIn(nm), ck.to("seen2", 28), run_time=.5); self.until(w("a2", "tell", d=-.2)); self.play(back.animate.set_value(14), run_time=1.4)
        self.until(w("a2", "between", d=-.2)); self.play(back.animate.set_value(2), run_time=.6); [self.play(back.animate.set_value(b), run_time=.55) for b in (3, 2, 3)]; self.until(w("a3", "both", d=-.2)); fr = VGroup(*[RoundedRectangle(width=3.6, height=3.32, corner_radius=.25, stroke_color=GOLD, stroke_width=5).move_to([cx, y, 0]) for y, *_ in C]); self.play(Create(fr), run_time=.5); self.play(back.animate.set_value(9), run_time=max(1., T["b1"] - .5 - self.renderer.time))

        # ---- 64 numbers, 32 pairs, 32 hands
        self.until(T["b1"] - .15); everything_out(self, t=.35); cells_ = VGroup(*[RoundedRectangle(width=.36, height=1.15, corner_radius=.07, stroke_color=ORANGE, stroke_width=2.5, fill_color=mixc(PANEL, ORANGE, float(v)), fill_opacity=1).move_to([-6.2 + .40 * (k % 32), .75 - 1.9 * (k // 32), 0]) for k, v in enumerate(np.random.default_rng(6).uniform(.05, .8, 64))]); self.play(LaggedStart(*[FadeIn(q, shift=UP * .15) for q in cells_], lag_ratio=.012), run_time=.9); t64 = label("64 numbers", 0, 2.35, 44, ORANGE); self.until(w("b1", "64", d=-.2)); self.play(FadeIn(t64), run_time=.3); self.until(w("b1", "32", d=-.3))
        self.play(*[cells_[k].animate.shift((RIGHT if k % 2 == 0 else LEFT) * .045) for k in range(64)], *[cells_[k].animate(rate_func=there_and_back).set_stroke(GOLD) for k in range(0, 64, 4)], run_time=.6); t32 = label("32 pairs", 0, 2.35, 44, GOLD); self.play(FadeOut(t64, shift=UP * .2), FadeIn(t32, shift=UP * .2), run_time=.35)
        big = [(-6.05 + 1.728 * (k % 8), 2.75 - 1.83 * (k // 8), .74) for k in range(32)]; low = [(-6.0 + .80 * (k % 16), 3.25 - .92 * (k // 16), .36) for k in range(32)]
        def dials(m, c, v):
            z, e, k1 = v["small"], v["e"], v["k"]
            for j in range(32):
                x, y, r = (np.array(big[j]) * (1 - z) + np.array(low[j]) * z); a = float(ease(j * .02, j * .02 + .3, v["on"])); base = v["p"] * TH[j]; f = .74 * (1 - k1) + (.36 + .64 * FASTW[j] / FASTW.max()) * k1; a *= v["lum"]; face(c, x, y, r, a)
                wedge(c, x, y, r * .80 * f, base, base + e * TH[j], a * v["found"]); needle(c, x, y, r * .90 * f, base + e * TH[j], TEALHAND, a * v["found"], "found", .075 * r + .012); needle(c, x, y, r * .90 * f, base, ORANGE, a, "ask", .055 * r + .012)
        dl = Painted(dials, on=0., small=0., e=12., k=0., p=0., found=0., lum=1.); self.add(dl); self.until(w("b1", "each", d=-.3)); self.play(FadeOut(t32), LaggedStart(*[cells_[2 * k:2 * k + 2].animate.move_to([big[k][0], big[k][1], 0]).scale(.4).set_opacity(0) for k in range(32)], lag_ratio=.01), dl.to("on", 1), run_time=1.0); self.remove(cells_); self.play(dl.to("p", 10, rate_func=linear), run_time=max(1.2, T["c1"] - .3 - self.renderer.time))

        # ---- the sum
        self.play(dl.to("small", 1), dl.to("found", 1), run_time=.7); ex, sy, h = lambda e: 6.2 * e / 13, -2.45, 3.5; K = dl.v["k"]; E = np.linspace(-13, 13, 300)
        curve = redraw(lambda: polyline(np.column_stack([ex(E), sy + .55 + h * .84 * agree(E, K.get_value())]), INK, 8)); base = Line(A(-6.4, sy), A(6.4, sy), stroke_width=3, color=EDGE); tk = VGroup(*[label(s, ex(e), sy - .5, 28, c) for s, e, c in (("−10", -10, SOFT), ("−5", -5, SOFT), ("two places back", 0, GOLD), ("+5", 5, SOFT), ("+10", 10, SOFT))]); sl = left_of("total score", -6.35, 1.35, 28, DIM); ill = tag()
        self.play(FadeIn(base), FadeIn(tk), FadeIn(sl), FadeIn(curve), FadeIn(ill), run_time=.5); mk = redraw(lambda: VGroup(DashedLine(A(ex(dl["e"]), sy), A(ex(dl["e"]), sy + .55 + h * .84 * float(agree(dl["e"], K.get_value())[0])), color=GOLD, stroke_width=3, dash_length=.12), glow_dot(A(ex(dl["e"]), sy + .55 + h * .84 * float(agree(dl["e"], K.get_value())[0])), .14, GOLD))); self.play(FadeIn(mk), run_time=.25)
        self.play(dl.to("e", 0), run_time=max(1.5, w("c1", "line", d=0) - self.renderer.time)); self.play(dl.to("e", 0.001), Flash(A(0, sy + .55 + h * .84), color=GOLD, line_length=.35, num_lines=12, flash_radius=.3), run_time=.5); self.until(w("c1", "step", d=-.2)); self.play(dl.to("e", 1), run_time=.5); self.until(w("c1", "disagree", d=-.3)); fr = VGroup(*[Circle(.41, stroke_color=GOLD, stroke_width=5).move_to([*low[k][:2], 0]) for k in range(4)]); self.play(Create(fr), run_time=.4)
        self.until(w("c2", "broad", d=-.3)); self.play(FadeOut(fr), pop(tk[2], 1.1), dl.to("e", 6), run_time=1.0); self.until(w("c2", "longer", d=-.5)); self.play(dl.to("k", 1), run_time=1.6); self.until(w("c2", "sharp", d=-.3)); self.play(dl.to("e", 0), run_time=1.0)

        # ---- who uses them
        self.until(T["d1"] - .1); [q.clear_updaters() for q in (curve, mk)]; everything_out(self, dl, t=.35); self.play(dl.to("small", 0), dl.to("k", 0), dl.to("e", 2), run_time=.6); self.until(w("d1", "learns", d=-.2)); self.play(dl.to("k", 1), dl.to("e", 4), run_time=1.6); self.until(T["d1"] + 4.9); self.play(dl.to("lum", .28), run_time=.35); pl = VGroup(*[tile(s, x, 0, INK, 54, 1.6, 4.0, "#12151E", 5) for s, x in (("LLaMA", -4.4), ("PaLM", 0), ("GPT-NeoX", 4.4))]); src = cite("Peng et al. 2023, page 2"); self.play(LaggedStart(*[FadeIn(p, shift=UP * .2) for p in pl], lag_ratio=.35), FadeIn(src), run_time=1.1); self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
