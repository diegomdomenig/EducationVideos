"""2.1, scene 4: one block. The words look back, then each works alone."""
from kit import *

T = dict(a1=0.4, b1=5.3, b2=8.9, b3=15.6, b4=22.8, c1=26.4, d1=33.2, d2=36.0, d3=40.6, d4=44.9, d5=52.2, e1=56.1, e2=61.6)
END = 68.7
MUSIC = [(0, .6), (6, .5), (14, .6), (24, .4), (29, .7), (37, .4), (50, .4), (58, .5), (68, .7)]


class Block(VoiceScene):
    T, sid = T, "s04_block"
    def construct(self):
        m = seam("rivers", start_of(__file__), upto=1.); F = feet(m); self.add(m, F); m.set(shell=1.)
        self.until(T["a1"] - .2); self.play(m.to("cam", 4.9), run_time=2.6, rate_func=smooth); two = VGroup(plate("1", -6.74, -.62, 23), plate("2", -6.74, .92, 23)); self.on("a1", "two"); self.play(LaggedStart(FadeIn(two[0]), FadeIn(two[1]), lag_ratio=.6), run_time=.8)
        # ---- the gallery
        self.until(T["b1"] - .1); self.play(m.to("att1", 1), m.to("mlp1", 0), two[0][0].animate.set_stroke(GOLD, 3), run_time=.7); ill = high("illustration: invented weights"); self.on("b1", "look"); self.play(m.to("a2", 1), FadeIn(ill), run_time=.8)
        self.until(T["b2"] + .3); self.play(m.to("a4", 1), run_time=.9); self.play(m.to("a6", 1), run_time=.9); self.play(m.to("a9", 1), run_time=.9)
        self.on("b3", "gathers"); self.play(*[m.to(f"a{k}", 0) for k in (2, 4, 6, 9)], run_time=.5); self.play(m.to("a12", 1), *[m.to(f"r{k}", .55) for k in range(12) if k not in (2, 8, 11)], run_time=1.2)
        self.on("b3", "never"); p = m.at(XS[6], floor(1) + .46); self.play(m.to("a12", .0), m.to("a6", 1), run_time=.35); bad = ArcBetweenPoints(m.at(XS[9], floor(1) + .46), p, angle=PI * .75, color=WRONG, stroke_width=5).set_z_index(5); x = Cross(Square(.34), stroke_color=WRONG, stroke_width=8).move_to(bad.point_from_proportion(.5)).set_z_index(6); self.play(Create(bad), run_time=.45); self.play(FadeIn(x, scale=1.5), run_time=.2); self.until(T["b3"] + 5.4); self.play(FadeOut(bad), FadeOut(x), m.to("a6", 0), m.to("a12", 1), run_time=.6)
        self.on("b4", "left"); nx = plate("2.3", 0, 2.35, 26, SOFT); self.play(FadeIn(nx), run_time=.3); self.until(T["c1"] - .2); self.play(FadeOut(nx), run_time=.25)
        nm = plate("attention", 0, -2.35, 50); self.on("c1", "attention"); self.play(FadeIn(nm, scale=.96), run_time=.4); self.on("c1", "only"); self.play(*[m.to(f"a{k}", 1) for k in (3, 5, 7, 10)], *[m.to(f"r{k}", 1) for k in range(12)], m.to("bright", .8), run_time=1.2)
        # ---- the workshops
        self.until(T["d1"] - .25); nm2 = plate("attention", -4.9, -2.35, 30); self.play(*[m.to(f"a{k}", 0) for k in (3, 5, 7, 10, 12)], m.to("att1", .15), m.to("mlp1", 1), m.to("bright", 0), Transform(nm, nm2), two[0][0].animate.set_stroke("#59617A", 1.6), two[1][0].animate.set_stroke(GOLD, 3), FadeOut(ill), run_time=.7)
        self.until(T["d2"] - .1); self.play(FadeOut(nm), FadeOut(two), run_time=.25); self.play(m.to("zoom", 2.1), m.to("camx", XS[7] + .3), m.to("cam", floor(1) + 2.15), run_time=1.4)
        self.on("d3", "network"); rings = VGroup(*[RoundedRectangle(width=1.16, height=1.36, corner_radius=.15, stroke_color=GOLD, stroke_width=4).move_to(m.at(XS[k] + .475, floor(1) + M0 + .60)) for k in (5, 6, 7, 8)]); self.play(FadeIn(rings[1]), run_time=.3); self.on("d4", "same"); self.play(*[TransformFromCopy(rings[1], rings[k]) for k in (0, 2, 3)], run_time=.6); self.on("d4", "different"); m.set(pulsey=3.4); self.play(FadeOut(rings), m.to("pulse", .8), run_time=.3); self.play(m.to("pulsey", 9.), run_time=2.2, rate_func=linear); m.set(pulse=0)
        self.until(T["d5"] - .15); self.play(m.to("zoom", 1), m.to("camx", 0), m.to("cam", 4.9), run_time=1.0); nm = plate("MLP", 0, 2.35, 50); self.on("d5", "mlp"); self.play(FadeIn(nm, scale=.96), run_time=.35)
        # ---- both, and the beads
        self.on("e1", "gather"); at = plate("attention", 0, -2.35, 50); self.play(m.to("att1", 1), m.to("a12", 1), m.to("a7", 1), m.to("a4", 1), m.to("mlp1", .2), FadeIn(at), run_time=.8); self.on("e1", "work"); self.play(m.to("mlp1", 1), m.to("a7", 0), m.to("a4", 0), run_time=.7)
        self.until(T["e2"] - .2); self.play(FadeOut(at), FadeOut(nm), run_time=.25); self.play(m.to("zoom", 1.9), m.to("camx", XS[9] + .6), m.to("cam", floor(1) + 1.75), m.to("bead1", 1), run_time=1.0); no = plate("normalisation", 0, 3.15, 40); self.on("e2", "small"); self.play(FadeIn(no), run_time=.35); self.on("e2", "entire", d=-.5); self.play(FadeOut(no), m.to("zoom", 1), m.to("camx", 0), m.to("cam", 4.9), m.to("bead1", .35), run_time=1.2)
        self.until(END - .1); print("animations:", self.renderer.num_plays)
