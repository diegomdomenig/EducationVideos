"""7.5, scene 7: the same words from a model that hasn't practised."""
from kit import *

T = dict(a1=0.5, b1=13.6, c1=26.4)
END = 45.0
MUSIC = [(0, .4), (7, .55), (11, .12), (13.5, .6), (22, .5), (28, .55), (38, .4), (44, .5)]
g_ = np.random.default_rng(6); LIT = set(map(int, g_.choice(500, 74, replace=False)))
def down(m, c, v):
    """The thread from one page to the next, and how much each model has practised."""
    a, t = v["a"], m.time
    if v["t"] > .01: thread(c, (-5.6, .55), reach((-5.6, .55), (-5.6, -.62), v["t"]), a, t, .0)
    O = Organ(8400., 2.35, 6.65, .95, 2.45, 18); O.paint(c, a * v["p1"], 1e9, t, v["p1"])
    if v["v3"] > .01: crate(c, 4.35, -1.52, 1.12, a * v["v3"], t)


def five(m, c, v):
    a, t = v["a"], m.time; crate(c, -5.0, -.1, 1.25, a, t, .5 + .3 * v["sp"])
    for k in range(500):
        i, j = k % 25, k // 25; f = sm(v["on"] * 7 - 6 * (i + j) / 44)
        if f < .01: continue
        x, y = -2.05 + .355 * i, 2.75 - .285 * j; s = sm(v["sp"] * 6 - 5 * g2[k]) if k in LIT else 0.; box(c, x, y, .28, .215, .03, mixed(rgb("#5F6A83"), rgb(GOLD), s), a * f)
        if s > .01: glow(c, x, y, .42, "#E9BE52", (.6 + .25 * np.sin(2.5 * t + k)) * s * a)
g2 = np.random.default_rng(9).uniform(0, 1, 500)
TH = [(g_.uniform(.9, 2.4), g_.uniform(8.3, 9.6), sorted(g_.uniform(.7, 9., 9)), g_.uniform(.35, .8)) for _ in range(8)]
def trains(m, c, v):
    """Trains of thought: short from the base model, long after the practice. A golden spark is a place where it checks itself."""
    a, t = v["a"], m.time; crate(c, -5.35, .0, 1.05, a, t, .5 + .5 * v["deep"])
    for k, (short, long_, sp, one) in enumerate(TH):
        y1 = 2.9 - .83 * k; L = (short + (long_ - short) * sm(v["lg"] * 1.5 - .06 * k)) * v["sh"]
        if L < .05: continue
        u = np.linspace(0, 1, 60); X = -3.6 + u * L; Y = y1 * sm_(np.clip((X + 3.6) / 1.3, 0, 1)) + .07 * np.sin(2.1 * X + 1.3 * t + k); stroke(c, list(zip(X, Y)), .075, "#9AA6C0", a); at = lambda q: (np.interp(q, X + 3.6, X), np.interp(q, X + 3.6, Y))
        if v["lg"] < .5: disc(c, X[-1], Y[-1], .11, "#9AA6C0", a)
        for i, q in enumerate([one + .5] + [z for z in sp if z > short]):
            if q > L - .05 or (i == 0 and k % 2): continue
            hot = 1. if i == 0 else v["lg"]; r = .085 + (.05 * v["deep"] if i == 0 else 0); glow(c, *at(q), r * 5, "#E9BE52", (.55 + .25 * np.sin(3 * t + i + k)) * hot * a); disc(c, *at(q), r, GOLD, hot * a)
sm_ = lambda x: x * x * (3 - 2 * x)
def reads(m, c, v):
    a, t = v["a"], m.time
    for k in range(70):
        f = (t * (.10 + .10 * g2[k]) + g2[k + 100]) % 1; x = 6.9 - 10.6 * f; y = -2.55 + 5.1 * g2[k + 200]; y = y * (1 - f ** 3) ; w = .5 + .9 * g2[k + 300]; rect(c, x - w / 2, y - .05, w, .10, GOLD if k % 6 == 0 else PAPER, .5 * a * min(1, 6 * f) * min(1, 6 * (1 - f)))
    crate(c, -5.0, -.1, 1.25, a, t, 1.)


class Before(Story):
    T, sid = T, "s07_before"
    def construct(self):
        M = Painted(down, a=1., t=0., p1=0., v3=0.); self.add(M); P1 = VGroup(sheet(8.5, 2.6).move_to([-2.45, 1.9, 0]), typed(["R1-Zero"], -6.3, 2.62, 28, 1, "#4B4A4C", "BOLD"), typed(["“Wait, wait. Wait. That's an", "aha moment I can flag here.”"], -6.3, 1.72, 39, .82, PENCIL, "BOLD")).set_z_index(8); l1 = label("thousands of steps", 4.5, .22, 38, INK); P1.save_state(); P1.scale(1.58).move_to([0, .2, 0]); self.play(FadeIn(P1), run_time=.4)
        self.on("a1", "further", d=.4); self.play(Restore(P1), run_time=.7); self.play(M.to("p1", 1.), FadeIn(l1), M.to("t", 1.), run_time=.5); P2 = VGroup(sheet(8.5, 2.9).move_to([-2.45, -1.95, 0]), typed(["another model"], -6.3, -1.08, 28, 1, "#4B4A4C", "BOLD"), typed(["“Wait, I'm overthinking.", "Let's try again.”"], -6.3, -2.02, 48, .92, PENCIL, "BOLD")).set_z_index(8); self.play(FadeIn(P2[0]), FadeIn(P2[1]), run_time=.4); cal = typed(["“… This can be calculated as:”"], -3.35, -1.08, 25, 1, "#4B4A4C").set_z_index(10); self.on("a1", "middle", d=-.2); self.go(FadeIn(cal)); H = VGroup(*[highlight(q, "#F2D36B", .85) for q in P2[2]]).set_z_index(9); P2[2].set_z_index(10); src = source("Liu et al. 2025, arXiv:2503.20783")
        self.on("a1", "wait", d=-.1); self.play(FadeIn(P2[2][0]), swipe(H[0]), FadeIn(src), run_time=.7); self.on("a1", "try", d=-.3); self.play(FadeIn(P2[2][1]), swipe(H[1]), run_time=.6); self.on("a1", "how", d=-.1); q = label("?", 4.5, -2.75, 240, GOLD, "BOLD"); self.go(FadeIn(q, scale=1.3))
        # ---- not at all
        self.w("b1", .1); no = label("no steps at all", 4.5, -3.36, 44, GOLD, "BOLD"); self.play(FadeOut(q), FadeIn(no), run_time=.4); self.on("b1", "v3", d=-.3); v3 = label("V3", 4.35, -1.75, 68, INK, "BOLD"); self.play(M.to("v3", 1.), FadeIn(v3), run_time=.5)
        self.on("b1", "500", d=-1.0); F = Painted(five, a=0., on=0., sp=0.); self.add(F); tg = tag("which ones: illustration"); s4 = source("Liu et al. 2025, page 4"); self.play(*[FadeOut(o) for o in (M, P1, P2, H, l1, no, src, cal)], F.to("a", 1.), v3.animate.move_to([-5.0, -.1, 0]).scale(1.11), FadeIn(s4), run_time=.6); self.remove(M); n5 = label("500 maths problems", 2.2, -3.35, 36, INK, "BOLD"); self.play(F.to("on", 1.), FadeIn(n5), run_time=1.2)
        self.on("b1", "looked", d=-.1); self.play(F.to("sp", 1.), FadeIn(tg), run_time=2.4, rate_func=linear); da = plate("“a decent amount”", 2.2, .0, 56, GOLD, GOLD); self.on("b1", "decent", d=-.3); self.go(FadeIn(da, scale=1.1))
        # ---- short and long
        self.w("c1", -.1); N = Painted(trains, a=0., sh=0., lg=0., deep=0.); self.add(N); t2 = tag(); s6 = source("the lab's reply: Nature, peer review file, page 31"); self.play(*[FadeOut(o) for o in (F, n5, da, tg, s4)], N.to("a", 1.), v3.animate.move_to([-5.35, -.1, 0]).scale(.84), FadeIn(t2), FadeIn(s6), run_time=.6); self.remove(F); self.play(N.to("sh", 1.), run_time=1.0)
        self.on("c1", "this", d=-.2); self.play(N.to("lg", 1.), run_time=2.6, rate_func=rate_functions.ease_in_out_sine); self.on("c1", "didnt", d=-.2); self.play(N.to("deep", 1.), run_time=.7)
        self.on("c1", "when", d=-.2); R = Painted(reads, a=0.); self.add(R); s7 = source("Nature, peer review file, pages 5 and 32"); Q = VGroup(sheet(8.4, 4.6).move_to([2.25, -.05, 0]), typed(["“We acknowledge that", "the base model has been", "trained on a sufficient", "amount of reasoning", "trace data”"], -1.5, 1.45, 42, .80, PENCIL, "BOLD")).set_z_index(8); self.play(FadeOut(N), FadeOut(t2), FadeOut(s6), R.to("a", 1.), v3.animate.move_to([-5.0, -.1, 0]).scale(1.19), FadeIn(s7), run_time=.6); self.remove(N); self.on("c1", "agreed", d=-.4); self.go(FadeIn(Q, shift=UP * .2), t=.5); self.finish(END)
