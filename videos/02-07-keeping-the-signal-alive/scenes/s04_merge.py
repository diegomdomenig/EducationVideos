"""2.7, scene 4: a normaliser in every layer, and three towers become one."""
from kit import *

T = dict(a1=0.4, a2=5.2, b1=17.9, b2=19.8, b3=26.9)
END = 31.5
MUSIC = [(0, .3), (7, .6), (13, .8), (20, .5), (28, .4)]


class OneTower(TimedScene):
    def construct(self):
        w = cues("s04_merge", T); X = (-4.35, 0, 4.35); t = Towers(n=4, norm=1., lit=0); src = tag("random weights, nothing trained"); pl = [pill(s, x, 3.42, 32, GOLD if k != 1 else INK) for k, (s, x) in enumerate(zip(("× 0.9", "× 1", "× 1.1"), X))]; self.add(t, src, *pl); first = VGroup(*[bell(x, -3.42, .36, .62, INK, 1.7, .25, 2.6) for x in X]); self.add(first)
        fy = lambda q: t.BASE + t.TALL * q / t["n"]
        beads = redraw(lambda: VGroup(*[bead(x, fy(k + .45), .13 * min(1, 5.5 / t["n"]) ** .8) for x in X for k in range(int(np.ceil(min(t["n"], 26))))]) if t["n"] < 26 else VGroup()); lay = [VGroup(*[bead(x, fy(k + .45)) for x in X]) for k in range(4)]
        self.until(w("a1", "layer", d=-.2)); self.play(LaggedStart(*[AnimationGroup(*[FadeIn(q, scale=1.8) for q in b]) for b in lay], lag_ratio=.25), run_time=1.3); self.until(w("a1", "bad", d=-.3)); self.play(*[pl[k].animate(rate_func=there_and_back).scale(1.2) for k in (0, 2)], run_time=.7); self.add(beads); self.remove(*lay, *[q for b in lay for q in b]); qs = VGroup(*[label("?", x + .75, 2.12, 54, GOLD) for x in X]); self.until(w("a2", "top", d=-.4)); self.play(FadeIn(qs, shift=UP * .1), run_time=.35)
        go = T["b1"] - 9.0; self.until(go); self.play(FadeOut(qs), run_time=.25); self.play(t.to("lit", 2.9), run_time=2.2, rate_func=linear); self.play(t.to("lit", 101), t.v["n"].animate(rate_func=lambda a: ease(0, 1, a) ** 2.2).set_value(100), run_time=3.0, rate_func=lambda a: a ** 2.4); t.set(lit=102)
        self.play(FadeOut(first), t.to("x0", 0), t.to("x2", 0), *[FadeOut(p, run_time=.4) for p in pl], run_time=1.5); self.play(t.to("warm", 1), run_time=.6); self.until(T["b1"]); a = label("the same tower", 4.0, 1.6, 36, GOLD); self.play(FadeIn(a), run_time=.35)
        # one layer, close up: off, and put right
        self.until(w("b2", "still", d=-1.0)); self.play(t.to("x0", -5.3), t.to("x1", -5.3), t.to("x2", -5.3), FadeOut(a), run_time=.55); y = -.9; xs = (-1.9, 1.3, 4.9); B = [bell(xs[0], y, .36, 1.7, INK, 1.4), bell(xs[1], y, .47, 1.7, WRONG, 1.5), bell(xs[2], y, .36, 1.7, GOLD, 1.4)]; ar = [Arrow(A(xs[k] + 1.15, y + .6), A(xs[k + 1] - 1.2, y + .6), buff=0, stroke_width=5, tip_length=.18, color=SOFT) for k in (0, 1)]; pp = pill("× 1.1", (xs[0] + xs[1]) / 2, y + 1.25, 28, INK); b = bead((xs[1] + xs[2]) / 2 - .02, y + 1.25, .17); la = [label(s, x, y - .55, 26, c) for s, x, c in (("10% off", xs[1], WRONG), ("put right", xs[2], GOLD))]
        self.play(FadeIn(B[0]), FadeIn(ar[0]), FadeIn(pp), run_time=.35); self.play(FadeIn(B[1]), FadeIn(la[0]), run_time=.35); self.until(w("b2", "right", d=-.3)); self.play(FadeIn(ar[1]), FadeIn(b, scale=2), TransformFromCopy(B[1], B[2]), FadeIn(la[1]), run_time=.6)
        self.until(w("b3", "blame", d=-.5)); t.live = True; bl = label("blame", -5.3, 3.36, 28, INK); t.set(s0=1., s1=1., s2=1.); self.play(FadeIn(bl), t.to("light", .3), t.to("down", 101), run_time=1.1); self.until(END - .45); everything_out(self, t=.35); self.until(END - .05); print("animations:", self.renderer.num_plays)
