"""4.1, scene 1: ten years of computing, one sheet, and any shape you like."""
from kit import *

T = dict(a1=0.6, a2=12.9, b1=23.8, b2=31.3, c1=35.7)
END = 41.4
MUSIC = [(0, .5), (12, .6), (24, .5), (33, .35), (36, .7), (42, .5)]


def paint(m, c, v):
    w = v["w"]; h = v["area"] / w; f = v["fold"]; W, H = w * (1 - f), h * (1 - f); y0 = v["cy"] + H / 2; t = m.time; i = v["icons"]; n = 12; g = .16 * v["split"]
    if f < .99:
        for k in range(n if g > .003 else 1):
            q = n if g > .003 else 1; ww = W / q; r = (t * .13 * (1 + 2.2 * v["split"]) + (.13 * k % .5) * v["split"]) % 1.12; weave(c, -W / 2 + k * ww + g * (k - (q - 1) / 2), y0, ww, H, min(r, 1), 1, t)
    if i > .01:
        tower(c, 0, y0 + .28, W, 1.0, t, i); N = max(2, int(H / .11)); r = (t * .13) % 1.12
        for k in range(N): on = 1 if k / N < r else .4; rect(c, -W / 2 - 1.15 + .04 * np.sin(k * 2.4), y0 - (k + 1) * H / N + .02, .85, H / N - .035, PAPER, i * on)
    if v["num"] > .01: q = v["years"]; write(c, f"{q:.0f} years" if round(q) != 1 else "1 year", 0, 3.12, 54, GOLD, v["num"], "BOLD")
    if f > .5: gem(c, 0, v["cy"], .22 * ease(.5, 1, f))


class Years(VoiceScene):
    T, sid = T, "s01_years"
    def construct(self):
        S = Painted(paint, w=9.3, cy=0., split=0., icons=0., fold=0., years=2., area=48., num=0.); self.add(S); self.play(S.to("w", 12.9), run_time=1.4)
        [__import__("kit")._outline(f"{i} years", "BOLD") for i in range(2, 11)]; p = plate("1,000,000,000,000,000 calculations every second", 0, -3.2, 32); self.on("a1", "10", d=-.5); self.play(S.to("num", 1.), run_time=.3); self.play(S.to("years", 10.), S.to("w", 11.9), run_time=1.6); self.on("a1", "million"); self.play(FadeIn(p), S.to("w", 11.), run_time=1.); self.play(S.to("w", 9.3), run_time=self.left("a1", "one", 0, -.1)); q = plate("one model, one try", 0, -3.2, 34); self.play(FadeOut(p), FadeIn(q), run_time=.5); self.play(S.to("w", 11.2), run_time=self.left("a2", None, 0, 0))
        self.on("a2", "train"); g = plate("GPT-3, 2020", 0, -3.2, 38, GOLD, GOLD); src = source("Brown et al. 2020, Table D.1"); self.play(FadeOut(q), FadeIn(g), FadeIn(src), run_time=.5); self.on("a2", "lot"); self.play(S.to("split", 1.), S.to("w", 11.), run_time=1.1); self.play(S.to("w", 11.6), run_time=self.left("a2", "somebody", 0, 0)); self.play(S.to("split", 0.), FadeOut(g), FadeOut(src), run_time=.8)
        self.until(self.T["b1"] - .3); self.play(S.to("num", 0.), S.to("icons", 1.), S.to("area", 13.), S.to("w", 9.6), S.to("cy", -.6), run_time=1.3)
        a = plate("an enormous model", 0, 2.55, 34); b = plate("a short read", 0, -2.35, 34); self.play(FadeIn(a), run_time=.4); self.on("b1", "read"); self.play(FadeIn(b), run_time=.4); self.on("b1", "or"); self.play(FadeOut(a), FadeOut(b), S.to("w", 2.45), S.to("cy", -.75), run_time=1.5); a = plate("a small model", 3.5, 2.5, 34); b = plate("a very long read", 3.7, -.75, 34); self.play(FadeIn(a), FadeIn(b), run_time=.4)
        self.on("b1", "which"); self.play(FadeOut(a), FadeOut(b), S.to("w", 7.5), S.to("cy", -.6), run_time=1.2); self.until(self.T["b2"] - .1); self.play(S.to("w", 5.2), S.to("cy", -.6), run_time=self.left("b2", "how", 0, 0)); self.play(S.to("w", 4.4), S.to("icons", 0.), S.to("cy", 0.), run_time=self.left("c1", None, 0, -.1))
        self.play(S.to("fold", 1.), S.to("cy", -1.6), run_time=1.0, rate_func=rate_functions.ease_in_cubic); ti = title("The Straight Line", "Scaling Laws", y=.9, size=88); ti[1].become(label("Scaling Laws", 0, -.35, 50, SOFT, "SEMIBOLD").set_z_index(25)); self.play(FadeIn(ti, shift=UP * .1), run_time=.6); self.play(S.to("cy", -1.75), run_time=max(.4, END - .5 - self.renderer.time)); self.finish(END)
