"""1.8, scene 10: take the packers away, and let one text look at itself."""
from kit import *

T = dict(a1=0.6, a2=3.6, a3=9.0, b1=14.8, b2=18.2, c1=23.9, c2=28.3)
END = 36.3
MUSIC = [(0, .4), (12, .6), (24, .5), (34, .3), (41, .0), (43, .5), (47, .3)]


class Next(VoiceScene):
    T, sid = T, "s10_next"

    def construct(self):
        P = 1.84; five = [2, 3, 4, 5, 6, 7, 8]; X = {j: (j - 5) * P for j in five}; tl = {j: tile(EN[j], X[j], 2.9, size=19, h=.54) for j in five}; cs = {j: Case(X[j], 1.35, [.95, .6, .35, .2] if j == 6 else some(4, 60 + j), 1, 1.2, .62) for j in five}; pk = {j: packer(X[j] + P / 2, 1.35, .22) for j in five[:-1]}; wires = VGroup(*[Line(A(X[j] + .6, 1.35), A(X[j] + P - .6, 1.35), stroke_width=3, color=WIRE) for j in five[:-1]])
        fr = strip(["la", "zone", "économique", "européenne"], 0, -2.6, 27, .2, center=True); hub = packer(0, -1.35, .3); pay = {0: [(3, .61), (6, .27)], 1: [(6, .71), (5, .25)], 2: [(5, .76), (4, .21)], 3: [(4, .97)]}
        ray = lambda k: VGroup(*[shaft(A(fr[k].get_center()[0], -2.28), A(X[j], .95), .1, .85, .8 * w) for j, w in pay[k]]).set_z_index(-1); R = [ray(k) for k in range(4)]; self.play(FadeIn(*tl.values(), *cs.values(), *pk.values(), wires, fr), run_time=.45); src = cite("beams: Bahdanau et al. 2014, Figure 3(a)"); swap = lambda a, b, *k: self.play(FadeOut(R[a]), FadeIn(R[b]), *k, run_time=.4); self.play(FadeIn(R[0], src), run_time=.4); self.until(1.7); swap(0, 1); self.on("a1", "2017", d=-.2); yr = label("2017", 5.9, -3.0, 40, SOFT); swap(1, 2, FadeIn(yr)); self.until(self.T["a2"]); swap(2, 3)
        self.on("a2", "recurrent", d=-.3); self.play(*[Flash(p, color=GOLD, flash_radius=.32, line_length=.1) for p in pk.values()], *[beam(w) for w in wires], run_time=.8); swap(3, 1); self.on("a3", "packer", d=-.4); self.play(LaggedStart(*[FadeOut(p, shift=DOWN * .5) for p in pk.values()], lag_ratio=.12), LaggedStart(*[Uncreate(w) for w in wires], lag_ratio=.12), run_time=1.1); self.play(*[FadeIn(R[k]) for k in (0, 2, 3)], run_time=.4)
        self.on("a3", "called", d=-.1); sh = VGroup(sheet(7.6, 2.5), label("Attention Is All You Need", 0, .35, 44, PENCIL), label("Vaswani and seven others, 2017", 0, -.4, 24, "#6B665A")).move_to([0, -.75, 0]).set_z_index(8); [m.set_z_index(8) for m in sh.get_family()]; self.play(FadeIn(sh, shift=UP * .3), run_time=.4)
        # ---- one text only
        self.until(self.T["b1"] - .15); self.play(FadeOut(sh, yr), run_time=.3); self.on("b1", "french", d=-.2); self.play(fr[1][0].animate.set_stroke(GOLD, 4), FadeOut(R[0], R[2], R[3]), run_time=.35); self.on("b1", "english", d=-.2); self.play(tl[6][0].animate.set_stroke(GOLD, 4), run_time=.3); self.until(self.T["b2"] - .05); self.play(FadeOut(R[1], fr, src, *cs.values(), *tl.values()), run_time=.4)
        ws = "The ferret chased the dog".split(); S = strip(ws, 0, -1.1, 50, .4, h=1.2, center=True); g = label("GPT-2", 0, -2.6, 32, SOFT); self.play(FadeIn(S, g), run_time=.4); il = note(); xs = [t.get_center()[0] for t in S]; arc = lambda a, b, o: VGroup(*[ArcBetweenPoints(A(xs[a], -.47), A(xs[b], -.47), angle=PI * .8, stroke_color=GOLD, stroke_width=w, stroke_opacity=o * q) for w, q in ((22, .10), (12, .22), (4.5, 1))]).set_z_index(-1); self.on("b2", "look", d=-.4); A1 = [arc(4, 1, .95), arc(4, 2, .5), arc(2, 1, .7), arc(1, 0, .4), arc(4, 3, .3)]; self.play(LaggedStart(*[Create(a) for a in A1], lag_ratio=.35), FadeIn(il), run_time=1.8)
        # ---- nothing but light
        self.on("c1", "packers", d=-.3); self.play(FadeOut(*A1[1:], g), *[S[k].animate.set_opacity(.45) for k in (0, 2, 3)], run_time=.6); run = lambda a, t=1.1: beam(a[2].copy().reverse_points(), t=t)
        while self.renderer.time < self.t("c2", "whole", d=-1.3): self.play(run(A1[0]))
        self.on("c2", "whole", d=-.3); more = [arc(3, 0, .45), arc(3, 1, .5), arc(3, 2, .35), arc(2, 0, .4), arc(4, 0, .5)]; self.play(*[S[k].animate.set_opacity(1) for k in (0, 2, 3)], LaggedStart(*[Create(a) for a in A1[1:] + more], lag_ratio=.15), run_time=1.3); [self.play(*[run(a) for a in A1 + more]) for _ in range(2)]; self.until(END - 3.95); self.out(t=.3); self.until(END - 3.6); endcard(self, "The Whole Machine in Ten Minutes", END, 52); print("animations:", self.renderer.num_plays)
