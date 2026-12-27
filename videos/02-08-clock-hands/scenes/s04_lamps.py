"""2.8, scene 4: counting in lamps, and the steady rhythm inside it."""
from kit import *

T = dict(a1=0.5, a2=3.8, b1=15.0, b2=22.0, b3=25.4, c1=30.9, c2=35.2, d1=44.6, d2=52.3)
END = 58.2
MUSIC = [(0, .45), (14, .5), (30, .4), (52, .2)]
PX = lambda p: -6.0 + .80 * p
RY = [-1.95, -.75, .45, 1.65]
BIT = lambda p, j: (p >> j) & 1


class Lamps(TimedScene):
    def construct(self):
        w = cues("s04_lamps", T); L = [[lamp(PX(p), RY[j], .31, 0) for j in range(4)] for p in range(16)]; N = [label(str(p), PX(p), -2.85, 30, SOFT) for p in range(16)]; pl = label("place", 0, -3.72, 26, DIM)
        self.play(LaggedStart(*[FadeIn(VGroup(*L[p], N[p])) for p in range(16)], lag_ratio=.05), FadeIn(pl), run_time=.9)
        self.until(w("a1", "binary", d=-.3)); on = lambda p: VGroup(*[lamp(PX(p), RY[j], .31, BIT(p, j)) for j in range(4)])
        LIT = [on(p) for p in range(16)]; step = max(.16, (w("a2", "15") - self.renderer.time) / 15)
        for p in range(1, 16): self.play(*[Transform(L[p][j], LIT[p][j]) for j in range(4) if BIT(p, j)], N[p].animate(rate_func=there_and_back).set_color(GOLD).scale(1.3), run_time=max(.07, step))
        rowname = VGroup(label("four lamps: 0 to 15", -3.3, 2.95, 34, INK), label("ten lamps: 0 to 1,023", 3.3, 2.95, 34, INK)); self.play(FadeIn(rowname[0]), run_time=.3); self.until(w("a2", "ten", d=-.2)); self.play(FadeIn(rowname[1]), run_time=.3); self.until(w("a2", "without", d=.2)); order = [L[p][j] for p in range(16) for j in range(4) if BIT(p, j)]; self.play(LaggedStart(*[pop(m, 1.18) for m in order], lag_ratio=.03), run_time=1.8)

        # ---- which places have lamps in common?
        both = lambda a, b: [j for j in range(4) if BIT(a, j) and BIT(b, j)]; col = lambda p: VGroup(*L[p], N[p])
        self.until(w("b1", "seven", d=-.3)); self.play(FadeOut(rowname), *[fade(col(p), .13) for p in range(16) if p not in (7, 8)], N[7].animate.set_color(GOLD).scale(1.25), N[8].animate.set_color(GOLD).scale(1.25), run_time=.5)
        frame = VGroup(*[RoundedRectangle(width=.74, height=5.36, corner_radius=.2, stroke_color=GOLD, stroke_width=3).move_to([PX(p), -.55, 0]) for p in (7, 8)]); self.until(w("b1", "eight", d=.4)); self.play(Create(frame), run_time=.5); self.until(w("b1", "single", d=-.3)); scan = Rectangle(width=1.9, height=.95, stroke_color=INK, stroke_width=4).move_to([PX(7.5), RY[3], 0]); self.play(FadeIn(scan), run_time=.2); [self.play(scan.animate.move_to([PX(7.5), RY[j], 0]), run_time=.33) for j in (2, 1, 0)]
        res = VGroup(label("0", PX(7.5), 2.25, 76, INK, "BOLD"), label("in common", PX(7.5), 1.88, 26, SOFT)); res.shift(UP * .62); self.play(FadeOut(scan), FadeIn(res, scale=1.3), run_time=.35)
        self.until(T["b2"] - .1); far = on(15); self.play(FadeOut(res), FadeOut(frame[1]), fade(VGroup(*L[8], N[8]), .13), *[ReplacementTransform(L[15][j], far[j]) for j in range(4)], N[15].animate.set_fill(GOLD, 1).scale(1.25), run_time=.5); L[15] = list(far); f15 = frame[1].copy().move_to([PX(15), -.55, 0]); self.play(Create(f15), run_time=.3); self.until(w("b2", "share", d=-.4)); links = VGroup(*[Line(A(PX(7) + .36, RY[j]), A(PX(15) - .36, RY[j]), stroke_color=GOLD, stroke_width=6) for j in both(7, 15)]); self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=.25), run_time=.7); r2 = VGroup(label("3", PX(11), 2.87, 76, GOLD, "BOLD"), label("in common", PX(11), 2.5, 26, SOFT)); self.play(FadeIn(r2, scale=1.3), run_time=.3)
        self.until(w("b3", "machine", d=.1)); near = on(8); r1 = res.copy(); self.play(*[ReplacementTransform(L[8][j], near[j]) for j in range(4)], N[8].animate.set_fill(GOLD, 1), FadeIn(frame[1]), FadeIn(r1), run_time=.5); L[8] = list(near)

        # ---- one lamp at a time
        self.until(T["c1"] - .1); fresh = [on(p) for p in range(16)]; self.play(FadeOut(VGroup(frame[0], frame[1], f15, links, r1, r2)), *[ReplacementTransform(VGroup(*L[p]), fresh[p]) for p in range(16)], *[n.animate.set_fill(SOFT, 1).scale(1 / 1.25 if p in (7, 8, 15) else 1) for p, n in enumerate(N)], run_time=.6); rows = [VGroup(*[fresh[p][j] for p in range(16)]) for j in range(4)]
        def square(j):
            pts = []
            for p in range(16): y = RY[j] + (.44 if BIT(p, j) else -.44); pts += [(PX(p) - .40, y), (PX(p) + .40, y)]
            return polyline(pts, INK, 6)
        SQ = [square(j) for j in range(4)]; self.play(*[fade(rows[j], .16) for j in (1, 2, 3)], run_time=.4); run = Circle(.40, stroke_color=INK, stroke_width=4).move_to([PX(0), RY[0], 0]); self.play(FadeIn(run), run_time=.15); d = w("c2", "every", d=-.1) - self.renderer.time - .1; self.play(run.animate(rate_func=linear).move_to([PX(15), RY[0], 0]), Create(SQ[0], rate_func=linear), run_time=max(1., d)); self.play(FadeOut(run), run_time=.2)
        nm = ["every step", "every 2nd", "every 4th", "every 8th"]
        for j, (word, nth) in enumerate((("above", 1), ("next", 1), ("lamp", 1)), 1):
            self.until(w("c2", word, nth, d=-.2)); self.play(fade(rows[j], 1), run_time=.25); self.play(Create(SQ[j], rate_func=linear), run_time=1.0)
        self.until(w("c2", "speed", d=-.9)); self.play(*[fade(r, .45) for r in rows], *[s.animate.set_stroke(INK, 7) for s in SQ], run_time=.5)

        # ---- all jump at once, between 7 and 8
        self.until(w("d1", "fast", d=-.1)); self.play(SQ[0].animate(rate_func=there_and_back).set_stroke(GOLD, 11), run_time=1.0); self.until(w("d1", "slow", d=-.3)); cut = Line(A(PX(7.5), -2.4), A(PX(7.5), 2.35), stroke_color=WRONG, stroke_width=9); self.play(Create(cut), run_time=.4); self.until(w("d1", "instant", d=-.5)); up = VGroup(*[Circle(.27, stroke_color=WRONG, stroke_width=6).move_to([PX(7.5), RY[j], 0]) for j in range(4)]); self.play(*[FadeIn(u, scale=2) for u in up], run_time=.4)
        self.until(T["d2"] - .1); self.play(FadeOut(cut), FadeOut(up), *[FadeOut(r) for r in rows], run_time=.4); smooth_ = VGroup(*[waves()[j] for j in range(4)]); self.until(w("d2", "glide", d=-.3));
        soft_ = [through_points(j) for j in range(4)]; self.play(*[Transform(SQ[j], soft_[j]) for j in range(4)], run_time=.9); self.until(w("d2", "slow", d=-.15)); self.play(*[Transform(SQ[j], smooth_[j]) for j in range(4)], run_time=2.0); self.until(END - .02); print("animations:", self.renderer.num_plays)


PER = (6, 12, 24, 48)


def waves(color=INK, width=7): return [polyline(np.column_stack([PX(u), RY[j] + .48 * np.cos(2 * np.pi * u / PER[j])]), color, width) for u in [np.linspace(-.4, 15.4, 320)] for j in range(4)]
def through_points(j):
    """The blinking lamp with its corners rounded off."""
    u = np.linspace(-.4, 15.4, 320); return polyline(np.column_stack([PX(u), RY[j] - .46 * np.cos(np.pi * (u - (2 ** j - 1) / 2 + 0) / 2 ** j)]), INK, 7)
