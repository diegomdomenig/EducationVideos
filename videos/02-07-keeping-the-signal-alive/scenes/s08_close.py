"""2.7, scene 8: three ways to stay close to one, and the question nobody in the block has asked."""
from kit import *

T = dict(a1=0.5, a2=5.8, a3=10.6, b1=14.4, b2=17.6, b3=19.9, b4=26.0, b5=31.4)
END = 40.4
MUSIC = [(0, .5), (14, .5), (24, .4), (36, .5), (44, 0)]


class CloseToOne(TimedScene):
    def construct(self):
        w = cues("s08_close", T); X = (-4.35, 0, 4.35); t = Towers(lit=101); pl = [pill(s, x, 3.42, 32, INK) for s, x in zip(("× 0.9", "× 1", "× 1.1"), X)]; self.add(t, *pl); src = tag("random weights, nothing trained"); self.add(src); self.until(w("a1", "10", d=-.2)); self.play(*[a for k in (0, 2) for a in (pl[k][0].animate.set_stroke(GOLD), pl[k][1].animate.set_color(GOLD))], run_time=.5); h = VGroup(*[label("100 layers", x, -3.25, 26, INK) for x in (X[0], X[2])]); self.until(w("a1", "100", d=-.3)); self.play(FadeOut(src), FadeIn(h), run_time=.35)
        self.until(T["a2"] - .1); self.play(t.to("x1", -4.35), t.to("l0", 0), t.to("l2", 0), *[FadeOut(m) for m in (h, pl[0], pl[2])], pl[1].animate.move_to([-4.35, 3.42, 0]), run_time=.8); L = [typed([s], -1.6, y, 40, 0, GOLD)[0] for s, y in (("draw the right weights", 1.6), ("normalise", .3), ("add instead of replacing", -1.0))]; S = [typed([s], -1.58, y, 26, 0, DIM)[0] for s, y in (("start the factor near one", 1.1), ("hold it there", -.2), ("let the message through", -1.5))]
        self.until(w("a2", "right", d=-.4)); self.play(FadeIn(L[0], shift=RIGHT * .1), FadeIn(S[0]), run_time=.35); self.until(w("a2", "hold", d=0)); self.play(FadeIn(L[1], shift=RIGHT * .1), FadeIn(S[1]), run_time=.35); self.until(w("a3", "add", d=-.1)); self.play(FadeIn(L[2], shift=RIGHT * .1), FadeIn(S[2]), run_time=.35)
        # the block, every part lit
        self.until(T["b1"] - .4); everything_out(self, t=.35); mod, m = machine(cam=5.0, foot=-9., top=99., fold=1., att1=1., mlp1=1., bead1=1., a12=1., goldarcs=1., zoom=.92); self.play(FadeIn(m), run_time=.5); self.until(T["b2"] - .1); self.play(*[m.to(f"a{k}", 1) for k in range(1, 12)], m.to("bead1", .3), m.to("mlp1", .25), run_time=1.1)
        self.until(w("b3", "allowed", d=-.3)); self.play(*[m.to(f"a{k}", 0) for k in range(1, 12)], run_time=.6); self.until(w("b3", "first", d=-.5)); cover = Rectangle(width=14.4, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=1); q = label("which came first?", 0, 2.9, 40, INK); self.play(FadeIn(cover), run_time=.5); self.remove(m)
        # three words, and their places
        def tile(s, x, y, col=INK, wd=2.3, h=.95, size=42): return VGroup(RoundedRectangle(width=wd, height=h, corner_radius=.15, stroke_color=col, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]), label(s, x, y - .14, size, col))
        XX = (-2.9, 0, 2.9); Y = -1.1; tl = [tile(s, x, Y) for s, x in zip(("dog", "bites", "man"), XX)]; self.play(FadeIn(q), *[FadeIn(z, shift=UP * .1) for z in tl], run_time=.4); self.until(w("b4", "table", d=-.3)); tb = VGroup(*[tile(str(k + 1), x, 1.05, SOFT, 1.0, .72, 32) for k, x in enumerate(XX)]); ln = VGroup(*[Arrow(A(x, .62), A(x, Y + .55), buff=.06, stroke_width=4, tip_length=.18, color=SOFT) for x in XX]); tn = typed(["place"], -5.3, .95, 28, 0, DIM)[0]; self.play(FadeOut(q), FadeIn(tb), FadeIn(tn), run_time=.35); self.play(*[GrowArrow(a) for a in ln], run_time=.4); self.until(w("b4", "hurried", d=-.2)); self.play(FadeOut(tb, shift=UP * .4), FadeOut(ln), FadeOut(tn), *[z.animate.shift(UP * 1.1) for z in tl], run_time=.6); Y = 0
        self.until(w("b5", "dog", d=-.2)); self.play(LaggedStart(*[AnimationGroup(z[0].animate(rate_func=there_and_back).set_stroke(GOLD), z[1].animate(rate_func=there_and_back).set_color(GOLD)) for z in tl], lag_ratio=.35), run_time=1.0); self.until(w("b5", "man", d=0)); self.play(*[z.animate(path_arc=PI * .8).move_to([-x, Y, 0]) for z, x in ((tl[0], XX[0]), (tl[2], XX[2]))], run_time=1.0)
        self.until(END - 3.3); everything_out(self, t=.4); endcard(self, "Clock Hands", END); self.until(END - .02); print("animations:", self.renderer.num_plays)
