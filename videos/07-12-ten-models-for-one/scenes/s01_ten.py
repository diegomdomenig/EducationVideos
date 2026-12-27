"""7.12, scene 1: ten experts, one student, and the question why."""
from kit import *

T = dict(a1=0.5, b1=13.7, c1=18.6)
END = 33.4
MUSIC = [(0, .6), (13, .5), (18, .7), (27, .5), (33, .9)]
KINDS_ = ["page", "judge", "balance", "calculator", "seat"]; SX = [-5.5, -2.75, 0, 2.75, 5.5]


def ring(m, c, v):
    """Ten towers round one. n: how many are lit; flow: what they know streams to the middle; one: the middle one comes forward; join: all of them push into it."""
    a = v["a"]; t = m.time
    if a < .01: return
    j = sm(v["join"]); o = 1 - .86 * v["one"]
    glow(c, 0, 0, 6.5, "#33415F", .35 * a)
    if v["flow"] > .01:
        for i, (x, y) in enumerate(RING):
            stroke(c, [(x * .80, y * (.72 if abs(x) > 3 or y < 0 else .50)), (x * .17, y * .26)], .05, "#7FB0FF", .16 * v["flow"] * a)
            for q in range(7): f = (.38 * t + q / 7 + .13 * i) % 1; X, Y = x * (.80 - .63 * f), y * ((.72 if abs(x) > 3 or y < 0 else .50) * (1 - f) + .26 * f); light(c, X, Y, .055, WARM, a * v["flow"] * np.sin(np.pi * f))
    for i, (x, y) in enumerate(RING):
        lit = clip(v["n"] - i); q = (.20 + .80 * lit) * o * a * (1 - ease(.75, 1, j)); X, Y = x * (1 - j), (y + .22) * (1 - j); glow(c, X, Y, 1.35, WARM, .34 * lit * q); tower(c, X, Y, 1.15, t + i, q, 4, .27)
    w = 1.9 + 1.7 * max(v["one"], j); tower(c, 0, .05, w, t, a * max(.22 + .78 * v["mid"], j), 4, .30); glow(c, 0, .05, w * 1.25, WARM, .30 * v["mid"] * a)
def stations(m, c, v):
    for i, (k, x) in enumerate(zip(KINDS_, SX)): f = sm(clip(v["s"] * 5.4 - .75 * i)); icon(m, c, k, x, .15 - 1.2 * (1 - f), 2.35, f * v["a"])
def lessons(m, c, v):
    a = v["a"]; rail(c, -7.2, 7.2, -2.55, a); tower(c, -4.9 + 9.8 * v["go"], -1.0, 2.9, m.time, a, 4, .30)


class Ten(VoiceScene):
    T, sid = T, "s01_ten"
    def construct(self):
        R = Painted(ring, a=1., n=0., flow=0., mid=1., one=1., join=0.); so = source("DeepSeek-V4, 2026"); tg = tag("subjects: illustration"); self.play(FadeIn(R), FadeIn(so), run_time=.4)
        N = [label(s, x, y - 1.04, 39, INK, "BOLD").set_z_index(12) for s, (x, y) in zip(SUBJECTS, RING)]
        self.on("a1", "odd", d=-.2); self.play(R.to("one", 0.), R.to("mid", 0.), run_time=1.3); self.on("a1", "trained", d=-.1); self.play(R.to("n", 10.), LaggedStart(*[FadeIn(q) for q in N], lag_ratio=.5), FadeIn(tg), run_time=1.75, rate_func=linear)
        for w, i in (("math", 0), ("programs", 1)): self.on("a1", w, d=-.15); self.play(N[i].animate(rate_func=there_and_back).set_color(GOLD).scale(1.25), run_time=.6)
        self.until(self.T["b1"]); self.play(R.to("flow", 1.), run_time=.5); self.play(R.to("mid", 1.), run_time=self.left("b1", "others", d=.2)); self.on("b1", "thats", d=-.15); self.play(R.to("one", 1.), R.to("flow", 0.), *[q.animate.set_opacity(.12) for q in N], run_time=.9)
        S = Painted(stations, a=1., s=0.); self.until(self.T["c1"] - .1); self.play(FadeOut(R), *[FadeOut(q) for q in (*N, so, tg)], run_time=.35); self.add(S); self.play(S.to("s", 1.), run_time=1.5, rate_func=linear)
        nm = VGroup(*[label(s, x, -1.75, 38, INK, "BOLD") for s, x in zip(("examples", "a judge", "pairs", "a checker", "a teacher"), SX)]); self.play(FadeIn(nm), run_time=.4)
        self.on("c1", "puzzles", d=-.2); R.set(one=0., mid=.0, n=10.); R.show(); self.play(FadeOut(S), FadeOut(nm), FadeIn(R), run_time=.4); q1 = big("ten?", 0, .05, 110, GOLD); self.on("c1", "10", d=-.2); self.go(FadeIn(q1), t=.3)
        self.on("c1", "couldnt", d=-.2); self.play(R.to("join", 1.), FadeOut(q1), run_time=.9); P = Painted(lessons, a=1., go=0.); W_ = [sign(s, x, 2.3, 60) for s, x in (("maths", -4.6), ("programming", 0), ("…", 4.6))]; self.play(FadeOut(R), FadeIn(P), run_time=.35); self.remove(R)
        for w, k in (("maths", 0), ("programming", 1), ("whatever", 2)): self.on("c1", w, d=-.35); self.play(P.to("go", k / 2), FadeIn(W_[k], shift=DOWN * .3), run_time=.5)
        self.until(self.T["c1"] + 11.8); ti = title("After Pretraining", "What Labs Do Today", y=.75, size=92); ti.set_z_index(25); self.play(*[FadeOut(q) for q in (P, *W_)], run_time=.35); self.remove(P); G = Painted(lambda m, c, v: [swatch(m, c, x, y, 3.1, [(0, 1.9, 1.5, .8)], i, v["a"] * .38) for i, (x, y) in enumerate(RING)], a=1.); self.play(FadeIn(G), FadeIn(ti), run_time=.5); self.finish(END)


title = K1.title
