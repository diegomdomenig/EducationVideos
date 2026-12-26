"""2.4, scene 7: the ten again, the twelve rows, and the river that takes it all in."""
from kit import *

T = dict(a1=0.4, a2=4.9, a3=7.9, b1=17.0, b2=20.7, b3=28.2)
END = 36.8
MUSIC = [(0, .5), (8, .5), (16, .6), (28, .4), (33, .3), (40, .3)]


class BackToTheTen(TimedScene):
    def construct(self):
        w = cues("s07_river", T); S = Ten(512.); src = tag("random numbers"); self.add(S.lists, S.names, S.beams, S.bars, src); t = ValueTracker(1.); d, hand = dial(-5.0, 2.45, .62, t, size=18); rt = root("d", 40, GOLD); rt.move_to([-3.35, 2.45, 0])
        self.until(w("a2", "loud", d=-.4)); self.play(FadeIn(d), FadeIn(hand), run_time=.4); self.until(w("a3", "square", d=-.2)); self.play(S.flat.animate.set_value(1), t.animate.set_value(22.6), FadeIn(rt), run_time=2.0)
        # ---- twelve rows for "was"
        self.until(w("a3", "splitting", d=-.3)); everything_out(self, t=.35); cw, ch, x0, y0 = .86, .40, -5.2, 3.0; rows = VGroup(*[VGroup(*[RoundedRectangle(width=cw * .94, height=ch * .92, corner_radius=.06, stroke_width=0, fill_color=mixc("#2B3142", WARM, v ** .6), fill_opacity=1).move_to([x0 + j * cw, y0 - k * .425, 0]) for j, v in enumerate(HEADS[4][k][12])]) for k in range(12)]); ft = VGroup(*[label(x, x0 + j * cw, y0 - 11 * .425 - .72, 17, GOLD if j == 12 else INK) for j, x in enumerate(SENT)]); g = tag("GPT-2 small, block 5"); self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * .15) for r in rows], lag_ratio=.08), FadeIn(ft), FadeIn(g), run_time=1.3)
        # ---- the building of 2.1
        self.until(T["b1"] - .35); everything_out(self, t=.35); mod, M = machine(start=0., cam=4.3, foot=-9., top=99., att1=1., a12=1., bright=.3, water=1.); fade = Rectangle(width=14.4, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(9); self.add(M, fade); ill = tag("illustration: invented weights"); ill = VGroup(RoundedRectangle(width=ill.width + .24, height=ill.height + .18, corner_radius=.08, stroke_width=0, fill_color=BG, fill_opacity=.85).move_to(ill), ill).set_z_index(10); self.play(fade.animate.set_opacity(0), FadeIn(ill), run_time=.5); self.until(w("b1", "river", d=-.4)); self.play(M.to("bright", 1), run_time=.6)
        self.until(w("b1", "next", d=-.4)); self.play(M.to("cam", mod.floor(2) + 1.6), M.to("att2", 1), M.to("b12", 1), M.to("attx", .8), M.to("others", 1), run_time=1.6); t1 = self.real(w("b2", "because")); self.play(M.to("cam", mod.floor(9) + 1.5), run_time=t1 - self.renderer.time, rate_func=rate_functions.ease_in_out_sine)
        self.until(w("b2", "nothing", d=-.2)); self.play(M.to("attx", 0), M.to("others", 0), run_time=1.6)
        self.until(T["b3"] + .1); self.play(M.to("shell", 0), run_time=1.2); self.until(w("b3", "surprisingly", d=-.1)); self.play(M.to("water", .35), M.to("bright", 0), run_time=1.0)
        self.until(END - 3.2); self.play(fade.animate.set_opacity(1), FadeOut(ill), run_time=.5); M.clear_updaters(); self.remove(M, fade); endcard(self, "The Residual Stream", END); print("animations:", self.renderer.num_plays)
