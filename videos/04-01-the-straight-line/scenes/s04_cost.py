"""4.1, scene 4: every step costs ten times as much, and brings less."""
from kit import *

T = dict(a1=0.5, a2=8.5, b1=18.2, c1=28.5)
END = 36.5
MUSIC = [(0, .5), (8, .55), (20, .3), (25, .7), (33, .4)]
F = lambda r: (LOSS[0] - FLOOR) * r ** -.166


def steps(m, c, v):
    y0, U = -2.6, 1.9; q = np.linspace(-7.2, 7.2, 60); stone(c, q, -4.1, y0 + .06 * np.sin(q * 1.7)); X = (-4.6, 0., 4.6)
    for k in range(3):
        a = np.clip(v["n"] - k, 0, 1)
        if a <= 0: continue
        h = F(10 ** k) * U; layer(c, [X[k] - .75, X[k] + .75], y0, y0 + h * a, 1); gem(c, X[k], y0 + h * a + .1, .16)
        if k: h0 = F(10 ** (k - 1)) * U; stroke(c, [(X[k] - 1.05, y0 + h0), (X[k] + 1.05, y0 + h0)], .03, SOFT, .8 * a); ink(c, WRONG, .16 * a); c.rectangle(X[k] - .75, y0 + h, 1.5, h0 - h); c.fill()
        s = (.24, .76, 2.4)[k]; weave(c, X[k] - s / 2, 3.45 - (2.4 - s) / 2, s, s, min(1, m.time * .3 % 1.1), a, m.time)


def road(m, c, v):
    u, s = v["u"], v["s"]; W = 10.4; x0 = -5.2; X = lambda r: x0 + (1 - u) * 3.55 * np.log10(r) + u * W * (r - 1) / 499 - s * W; Y = lambda q: -1.9 + 2.35 * q
    q = np.linspace(-7.2, 7.2, 90); stone(c, q, -4.1, Y(0) + .06 * np.sin((q + s * W) * 1.7))
    for k in range(5):
        for r in ([10 ** k] if u < .5 else []): stroke(c, [(X(r), Y(0)), (X(r), 3.2)], .02, EDGE, .7 * (1 - 2 * u))
    if u > .5:
        for j in range(0, 14): x = x0 + W * (j - s); stroke(c, [(x, Y(0) - .3), (x, Y(0) + .1)], .05, INK, 2 * u - 1)
    r = np.geomspace(1, 6000, 1500); xs = X(r); ok = (xs > -7.6) & (xs < 8.5); p = list(zip(xs[ok], Y(F(r[ok])))); 
    if len(p) > 1: c.new_path(); layer(c, [z[0] for z in p], Y(0), [z[1] for z in p], 1, .75); stroke(c, p, .05, INK)
    for i in (0, 1, 2, 3, 4, 5, 8):
        if -7.5 < X(REL[i]) < 7.5: gem(c, X(REL[i]), Y(LOSS[i] - FLOOR), .15)
    x = X(5000)
    if x < 7.5:
        for j in range(8): ink(c, GOLD); c.set_line_width(.05); c.new_path(); c.arc(x, Y(F(5000)), .28, j * np.pi / 4 + .6 * m.time, j * np.pi / 4 + .45 + .6 * m.time); c.stroke()

    if v["num"] > .01: write(c, f"screen {min(10, 1 + s):.0f}", 0, 2.4, 60, INK, v["num"], "BOLD")


class Cost(VoiceScene):
    T, sid = T, "s04_cost"
    def construct(self):
        ready(); [__import__("kit")._outline(f"screen {i}", "BOLD") for i in range(1, 11)]; R0 = Painted(road, u=0., s=0., num=0.); self.add(R0); a0 = plate("budget, every line × 10", 0, -2.9, 30); self.play(FadeIn(a0), R0.to("s", .06), run_time=self.left("a1", "but", 0, -.4), rate_func=linear); S = Painted(steps, n=.6); self.dip([R0, a0], [S], .7); ill = tag("our fit to the six dots"); fl = label("the floor", 2.25, -3.1, 25, INK); self.play(FadeIn(ill), FadeIn(fl), S.to("n", 1.), run_time=.8); b = [plate(s, x, -3.07, 30) for s, x in (("budget × 1", -4.6), ("budget × 10", 0), ("budget × 100", 4.6))]; self.play(FadeIn(b[0]), run_time=.3)
        self.on("a1", "ten"); self.play(FadeIn(b[1]), run_time=.5); self.on("a2", "third"); self.play(S.to("n", 2.), run_time=1.1); t1 = plate("a third less", 0, 1.42, 30); self.play(FadeIn(t1), run_time=.3)
        self.on("a2", "next"); self.play(S.to("n", 3.), FadeIn(b[2]), run_time=1.2); t2 = plate("a third of the rest", 4.6, .37, 30); self.on("a2", "rest"); self.play(FadeIn(t2), run_time=.3); self.on("a2", "costs"); c10 = plate("× 10, again", 1.95, 2.3, 30, GOLD, GOLD); self.play(FadeIn(c10), run_time=.4)
        R = Painted(road, u=0., s=0., num=0.); self.until(self.T["b1"] - .35); self.dip([S, ill, fl, *b, t1, t2, c10], [R], .7); a1 = plate("budget, every line × 10", 0, -2.9, 30); self.play(FadeIn(a1), run_time=.3)
        self.on("b1", "ordinary"); a2 = plate("budget, on an ordinary scale", 0, -2.9, 30); self.play(R.to("u", 1.), FadeOut(a1), FadeIn(a2), run_time=1.9); self.on("b1", "six"); s6 = plate("the first six", -2.6, 2.75, 30, GOLD, GOLD); self.play(FadeIn(s6), run_time=.35); self.on("b1", "seventh"); s7 = plate("the seventh", 5.0, .75, 30, GOLD, GOLD); self.play(FadeIn(s7), run_time=.35)
        self.on("b1", "next"); self.play(FadeOut(s6), FadeOut(s7), run_time=.2); self.play(R.to("num", 1.), run_time=.2); self.play(R.to("s", 9.4), run_time=max(3.5, self.t("c1", "keeps") - self.renderer.time), rate_func=rate_functions.ease_in_out_sine); nx = plate("the next step", 3.0, .9, 32, GOLD, GOLD); self.play(FadeIn(nx), run_time=.35); self.on("c1", "waste"); self.play(R.to("s", 9.55), run_time=max(.5, END - .5 - self.renderer.time)); self.finish(END)
