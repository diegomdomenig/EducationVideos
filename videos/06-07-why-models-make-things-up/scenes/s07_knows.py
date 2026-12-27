"""6.7, scene 7: does it know when it's guessing? Kadavath et al. 2022, figures 1 and 9; GPT-4 report, figure 8."""
from kit import *

T = dict(a1=0.4, b1=5.7, c1=22.2, d1=37.6)
END = 45.7
MUSIC = [(0, .4), (6, .6), (23, .5), (31, .2), (35, .6), (45, .4)]
PRE = [.02, .135, .255, .29, .48, .62, .665, .77, .845, .965]; POST = [.05, .29, .32, .34, .355, .375, .36, .49, .505, .87]          # read off figure 8
def two(m, c, v): cards(c, -3.55 * v["go"], .35, 5.9, 4.3, v["n0"], 0, 0, v["a"]); cards(c, 3.55, .35, 5.9, 4.3, v["n1"], 0, 0, v["a"] * v["b"]); arrow(c, (-.42, .35), (.42, .35), .13, INK, v["a"] * v["b"], .34)
def ask(m, c, v): tower(c, -3.9, -.1, 4.6, m.time, v["a"], 5, .26)
CX, CY, CW, CH = (-3.5, 3.5), -2.45, 5.8, 4.7
def charts(m, c, v):
    for s, x in enumerate(CX):
        x0 = x - CW / 2; a = v["a"] * v[f"s{s}"]
        if a < .01: continue
        for i, q in enumerate((PRE, POST)[s]):
            h = CH * q * sm(clip(v[f"g{s}"] * 1.6 - .06 * i)); hot = v["hot"] * (i == 8); dim = 1 - .60 * v["hot"] * (i != 8); w = CW / 10; bar(c, x0 + w * (i + .5), CY, w * .84, h, GOLD if hot > .5 else INK, a * dim)
        stroke(c, [(x0, CY), (x0 + CW, CY)], .05, SOFT, a); stroke(c, [(x0, CY), (x0, CY + CH)], .05, SOFT, a); dashed(c, [(x0, CY), (x0 + CW, CY + CH)], .07, "#D9C8FF", a, (.2, .15))
def repair(m, c, v):
    """A sketch: confidence against how often it's right. bent 1: far from the diagonal; 0: most of the way back."""
    a = v["a"]; x0, y0, w, h = -.35, -2.75, 6.6, 5.5; stroke(c, [(x0, y0), (x0 + w, y0)], .05, SOFT, a); stroke(c, [(x0, y0), (x0, y0 + h)], .05, SOFT, a); dashed(c, [(x0, y0), (x0 + w, y0 + h)], .08, "#D9C8FF", a, (.24, .17))
    b = .16 + .84 * v["bent"]; u = np.linspace(.02, .98, 60); y = u + b * (.40 * (1 - u) ** 2 - .62 * u ** 2 * (1 - .55 * ease(.86, 1, u))) ; P = [(x0 + w * p, y0 + h * clip(q)) for p, q in zip(u, y)]; [stroke(c, P, k, INK, o * a) for k, o in ((.62, .06), (.36, .12), (.15, 1))]
    X, Y, R = -4.0, .15, 1.75; glow(c, X, Y, R * 1.9, INK, .12 * a); disc(c, X, Y, R, "#262C3B", a); ink(c, SOFT, a); c.set_line_width(.09); c.new_sub_path(); c.arc(X, Y, R, 0, 7); c.stroke()
    for q in range(9): z = np.pi / 2 - (q - 4) * .56; stroke(c, [(X + 1.12 * R * np.cos(z), Y + 1.12 * R * np.sin(z)), (X + 1.25 * R * np.cos(z), Y + 1.25 * R * np.sin(z))], .05, SOFT, .9 * a)
    z = np.pi / 2 - (1 - 2 * v["bent"]) * 1.5; stroke(c, [(X, Y), (X + .84 * R * np.cos(z), Y + .84 * R * np.sin(z))], .22, GOLD, a); disc(c, X, Y, .2, GOLD, a)


class Knows(VoiceScene):
    T, sid = T, "s07_knows"
    def construct(self):
        A_ = Painted(ask, a=1.); ds = VGroup(tile("03-07", 2.9, 1.7, 96, w=5.0), big("a guess?", 2.9, -.45, 80)); self.play(FadeIn(A_), FadeIn(ds[0]), run_time=.4); self.on("a1", "idea", d=-.2); self.go(FadeIn(ds[1]), t=.35); self.on("a1", "does", d=-.1); self.play(ds[1].animate(rate_func=there_and_back).scale(1.1), run_time=.9)
        # ---- its own answers
        self.until(self.T["b1"] - .1); W = Painted(two, a=0., n0=0., n1=0., b=0., go=0.); self.add(W); so = source("Kadavath et al. 2022, Anthropic. Read off Figure 1"); self.play(FadeOut(A_), FadeOut(ds), W.to("a", 1.), FadeIn(so), run_time=.45); self.remove(A_); h1 = big("all its answers", 0, 3.05, 52); self.on("b1", "trivia", d=-.3); self.go(FadeIn(h1), t=.3); self.on("b1", "45", d=-.5); n1 = big("45% right", 0, -2.65, 80); self.play(W.to("n0", 45.), FadeIn(n1), run_time=1.0)
        self.on("b1", "showed", d=-.5); self.play(W.to("go", 1.), h1.animate.shift(LEFT * 3.55), n1.animate.shift(LEFT * 3.55), run_time=.6); q = tile("“Is this true?”", 3.55, .35, 62, INK); self.go(FadeIn(q, shift=RIGHT * .5), t=.4); self.on("b1", "likely", d=-.2); self.play(q.animate(rate_func=there_and_back).scale(1.07), run_time=.9); h2 = big("those it believed", 3.55, 3.05, 52); self.on("b1", "likely", 1, d=-.3); self.play(FadeOut(q), W.to("b", 1.), FadeIn(h2), run_time=.45); self.on("b1", "69", d=-.6); n2 = big("69% right", 3.55, -2.65, 80, GOLD); self.play(W.to("n1", 69.), FadeIn(n2), run_time=1.0)
        # ---- GPT-4
        self.until(self.T["c1"] - .1); self.play(n2.animate(rate_func=there_and_back).scale(1.06), run_time=.9); self.on("c1", "that", d=-.1); C = Painted(charts, a=1., s0=1., s1=0., g0=0., g1=0., hot=0.); s2 = source("OpenAI 2023, GPT-4 report. Read off Figure 8"); self.play(*[FadeOut(m) for m in (W, h1, h2, n1, n2, so)], run_time=.3); self.remove(W); self.add(C); self.play(FadeIn(s2), C.to("g0", 1.), run_time=.9); hd = VGroup(big("before", CX[0], 3.05, 66), big("after more training", CX[1], 3.05, 46)); self.go(FadeIn(hd[0]), t=.3); ax = VGroup(*[label("how sure it is", x, -3.02, 36, SOFT) for x in CX]); yl = label("how often right", CX[0] - 1.25, .95, 29, SOFT); self.go(FadeIn(ax[0]), FadeIn(yl), t=.3)
        self.on("c1", "gpt4", d=-.2); self.play(C.to("s1", 1.), FadeIn(hd[1]), FadeIn(ax[1]), run_time=.4); self.on("c1", "before", 1, d=-.1); self.play(C.to("hot", 1.), run_time=.5); X8 = lambda s: CX[s] - CW / 2 + CW * .85; self.on("c1", "right", d=-.2); p8 = big("84%", X8(0) - 1.05, CY + CH * .845 + .32, 58, GOLD); self.go(FadeIn(p8), t=.3); self.on("c1", "afterwards", d=-.3); self.play(C.to("g1", 1.), run_time=1.0); p5 = big("50%", X8(1), CY + CH * .505 + .42, 58, GOLD); self.on("c1", "half", d=-.2); self.go(FadeIn(p5), t=.3)
        # ---- one setting
        self.until(self.T["d1"] - .1); D = Painted(repair, a=0., bent=1.); self.add(D); tg, s3 = tag("a sketch"), source("Kadavath et al. 2022, Figure 9"); self.play(*[FadeOut(m) for m in (C, hd, ax, yl, p8, p5, s2)], D.to("a", 1.), FadeIn(tg), FadeIn(s3), run_time=.5); self.remove(C); la = big("sure and wrong", 3.0, 3.1, 56, PINK); self.on("d1", "damage", d=-.3); self.go(FadeIn(la), t=.3); te = big("temperature", -4.0, -2.75, 60, GOLD); self.on("d1", "repair", d=-.3); lb = big("mostly repaired", 3.0, 3.1, 56); self.play(D.to("bent", 0.), FadeOut(la), FadeIn(lb), run_time=1.8); self.on("d1", "temperature", d=-.2); self.go(FadeIn(te), t=.3); self.finish(END)
