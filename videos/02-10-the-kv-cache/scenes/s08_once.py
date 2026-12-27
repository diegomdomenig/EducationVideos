"""2.10, scene 8: once is enough. And what is a word, anyway?"""
from kit import *

T = dict(a1=0.5, b1=9.1, c1=18.2, c2=25.9)
END = 40.5
MUSIC = [(0, .4), (10, .7), (18, .5), (30, .4), (40, .6)]
IDS = [3347, 19036, 1660, 422, 262, 9294, 656, 262, 6508, 1566, 262, 6508, 373]


class Once(Sc):
    sid, T = "s08", T
    def construct(self):
        # ---- nothing reaches back
        D = {f"r{k}": -1. for k in range(15)} | dict(r13=1.); m = Tower(**(D | dict(cam=floor(5) + .5, zoom=.80, camx=1.93, foot=-9., top=floor(5) - 1., head=floor(5) - 1., att1=1., att2=1., attx=.8, notes=1., bed=1., plates=1., solid=.3))); self.play(FadeIn(m), run_time=.4); t0 = T["b1"] - .5 - self.renderer.time; self.play(m.to("head", floor(9) + 1.), m.to("top", floor(9) + 1.), m.v["cam"].animate.set_value(floor(9) - 0.), run_time=t0, rate_func=lambda t: .75 * t + .25 * smooth(t))
        # ---- the first shot again
        self.until(T["b1"] - .35); self.clear(t=.3); O = {f"r{k}": -1. for k in range(13, 15)}; m = Tower(**(FOLD | O | dict(top=1.76, notes=1., count=0., solid=.6, bed=0.))); F = feet(m, SENT + ["full", "."]); [t.set_opacity(0) for t in F[13:]]; c = ValueTracker(0); num = counter(c.get_value, -5.35, 3.22, 58, GOLD); nl = typed(["climbs"], -4.45, 3.24, 28, 0, SOFT)[0]; was = typed(["it was 13, 27, 42"], .35, 3.24, 28, 0, DIM)[0]; self.play(FadeIn(m), FadeIn(F[:13]), FadeIn(num), FadeIn(nl), run_time=.35)
        self.on("b1", "enter", d=.1); self.play(m.to("top", 8.75), m.to("count", 13), c.animate.set_value(13), run_time=1.7, rate_func=smooth); self.on("b1", "together", d=0.); X = lambda j: m.at(XS[j], 0)[0]; self.play(*[m.to(f"r{k}", -1) for k in range(13)], m.to("bed", 1), run_time=.7)
        for j, s, d in ((13, "full", "one"), (14, ".", "And")):
            m.who = j; m.set(top=1.76, head=1.7, count=float(j)); m.set(**{f"r{q}": -1. for q in range(15)}); m.set(**{f"r{j}": 1.}); g = tile(s, X(j), -3.42, GOLD, 21, .54, .82).set_z_index(8); self.on("b1", d, d=-.3); self.play(FadeIn(g, shift=DOWN * .3), run_time=.2); self.play(m.to("top", 8.75), m.to("head", 8.4), c.animate.set_value(j + 1), run_time=1.5, rate_func=linear)
            if j == 14: self.play(FadeIn(was), run_time=.3)
        # ---- words and tokens
        self.until(T["c1"] - .35); num.clear_updaters(); [t.clear_updaters() for t in F]; self.clear(t=.3); S = strip(SENT, .9, 28, .09, h=.8); S.scale_to_fit_width(13.2).move_to([0, .25, 0]); [t[1].set_z_index(8) for t in S]; R = [stream(t.get_center()[0], .8, 4.0, self, .30, 1.) for t in S]; N = VGroup(*[label(str(i), t.get_center()[0], -.72, 23, GOLD) for i, t in zip(IDS, S)]); self.play(FadeIn(S), *[FadeIn(r) for r in R], run_time=.45); self.on("c1", "word", d=-.2); wo = label("word", 0, -3.0, 84, SOFT); self.play(FadeIn(wo), LaggedStart(*[t[0].animate(rate_func=there_and_back).set_stroke(GOLD, 6) for t in S], lag_ratio=.05), run_time=.9); P = VGroup(*[VGroup(Rectangle(width=.15, height=.42, stroke_width=0, fill_color=TEAL, fill_opacity=1).shift(LEFT * .12), Rectangle(width=.17, height=.22, stroke_width=0, fill_color=VIOLET, fill_opacity=1).shift(RIGHT * .12)).scale(1.75).move_to([t.get_center()[0], -1.55, 0]) for t in S]); self.on("c1", "leaves", d=-.2); self.play(LaggedStart(*[FadeIn(p, shift=DOWN * .2) for p in P], lag_ratio=.05), run_time=.8); tk = label("token", 0, -3.0, 84, GOLD); self.on("c1", "token", d=-.2); self.play(FadeOut(wo, shift=DOWN * .3), FadeIn(tk, shift=DOWN * .3), run_time=.35)
        self.on("c2", "each", d=-.2); self.play(LaggedStart(*[FadeIn(q) for q in N], lag_ratio=.06), P.animate.shift(DOWN * .15), run_time=1.0); self.on("c2", "lot", d=-.3); self.play(*[FadeOut(q) for q in (*R, S, N, P, tk)], run_time=.3); lw = tile("untranslatable", 0, .5, INK, 92, 2.1, 10.4); self.play(FadeIn(lw), run_time=.35); g = lw[1]; cut = [(g[i].get_right()[0] + g[i + 1].get_left()[0]) / 2 for i in range(len(g) - 1)]; kn = VGroup(Line(A(0, -.75), A(0, 1.75), stroke_width=16, color=GOLD, stroke_opacity=.25), Line(A(0, -.75), A(0, 1.75), stroke_width=5, color=GOLD)); kn.move_to([cut[1], .5, 0]); self.play(FadeIn(kn), run_time=.25)
        q = label("?", 0, -2.2, 80, GOLD); steps = (6, 3, 9, 4, 10, 7); t = (END - 3.4 - self.renderer.time - .3) / len(steps)
        for i, a in enumerate(steps): self.play(kn.animate.move_to([cut[a], .5, 0]), *([FadeIn(q)] if i == 3 else []), run_time=max(.25, t * .8)); self.wait(max(.05, t * .18))
        self.until(END - 3.3); self.clear(t=.35); endcard(self, "What a Model Sees Instead of Letters", END); print("animations:", self.renderer.num_plays)
