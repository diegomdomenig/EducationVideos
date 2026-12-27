"""6.7, scene 6: two models on SimpleQA. GPT-5 system card, table 8; the share declined from OpenAI's article."""
from kit import *

T = dict(a1=0.4, b1=14.2, c1=24.9)
END = 31.8
MUSIC = [(0, .5), (14, .7), (25, .5), (30, .3)]
XL, XR, YC, WW, HH = -3.55, 3.55, .35, 5.9, 4.3
def walls(m, c, v):
    a = v["a"]
    for x, k in ((XL, 0), (XR, 1)): cards(c, x, YC, WW, HH, v[f"r{k}"], v[f"w{k}"], v[f"d{k}"], a)
    crown(c, XL + 2.45 + (XR - XL) * v["cr"], 3.08 + .75 * np.sin(np.pi * v["cr"]) + 3 * (1 - v["ca"]), .72, a * v["ca"])


class Two(VoiceScene):
    T, sid = T, "s06_two"
    def construct(self):
        W = Painted(walls, a=1., r0=0., r1=0., w0=0., w1=0., d0=0., d1=0., cr=0., ca=0.); so = source("SimpleQA, no web. OpenAI 2025, GPT-5 system card"); self.play(FadeIn(W), FadeIn(so), run_time=.4); nm = VGroup(label("o4-mini", XL - .5, 2.92, 54, INK, "BOLD"), label("GPT-5-thinking-mini", XR - .75, 2.95, 34, INK, "BOLD")); N = lambda s, x, col=INK, y=-2.34, z=62: big(s, x, y, z, col)
        self.on("a1", "same", d=-.3); te = tile("short factual questions", 0, .35, 62); self.play(FadeIn(te, scale=.85), W.to("a", .5), run_time=.4); self.on("a1", "older", d=-.5); self.play(FadeOut(te), W.to("a", 1.), run_time=.3); self.go(FadeIn(nm[0]), t=.3); self.on("a1", "24", d=-.7); l = N("24% right", XL); self.play(W.to("r0", 24.), FadeIn(l), run_time=.9); self.on("a1", "newer", d=-.2); self.go(FadeIn(nm[1]), t=.3); r = N("22% right", XR); self.on("a1", "22", d=-.3); self.play(W.to("r1", 22.), FadeIn(r), run_time=.9); self.on("a1", "older", 1, d=-.1); self.play(W.to("ca", 1.), run_time=.5)
        self.on("b1", "wrong", d=-.5); l2 = N("75% wrong", XL, PINK); self.play(FadeOut(l), FadeIn(l2), W.to("w0", 75.), run_time=1.5); self.on("b1", "never", d=-.2); l3 = N("1% passed", XL, SOFT, -3.02, 34); self.play(W.to("d0", 1.), FadeIn(l3), run_time=.4); self.on("b1", "wrong", 1, d=-.4); r2 = N("26% wrong", XR, PINK); self.play(FadeOut(r), FadeIn(r2), W.to("w1", 26.), run_time=1.0); self.on("b1", "declined", d=-.2); r3 = N("52% passed", XR, SOFT, -3.02, 34); self.play(W.to("d1", 52.), FadeIn(r3), run_time=1.0)
        self.on("c1", "wrong", d=-.2); ru = tile("wrong: −1", 0, .35, 58, PINK); self.go(FadeIn(ru, scale=.7), t=.35); self.on("c1", "order", d=-.4); f = VGroup(N("24 − 75 = −51", XL, INK, -2.34, 56), N("22 − 26 = −4", XR, INK, -2.34, 56)); self.play(FadeOut(l2), FadeOut(r2), FadeIn(f), run_time=.35); self.on("c1", "flip", d=-.3); self.play(W.to("cr", 1.), run_time=.8); self.on("c1", "you", d=-.2); q = tile("Who would you ask?", 0, .35, 66, INK); self.play(FadeOut(ru), FadeIn(q), W.to("a", .55), run_time=.35); self.play(q.animate(rate_func=there_and_back).scale(1.06), run_time=1.2); self.play(W.to("a", 1.), run_time=.8); self.finish(END)
