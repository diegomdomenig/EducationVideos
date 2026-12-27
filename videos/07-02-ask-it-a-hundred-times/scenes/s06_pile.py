"""7.2, scene 6: the right answer is somewhere in the pile, and nobody notices. Coverage climbs to 98 percent, the vote stays at about 40."""
from kit import *

T = dict(a1=0.5, b1=12.5, b2=21.8, c1=29.2, d1=33.0)
END = 42.4
MUSIC = [(0, .4), (14, .4), (26, .1), (30, .6), (40, .4)]
r0 = np.random.default_rng(9); PILE = [(x + r0.uniform(-.1, .1), y + r0.uniform(-.05, .05), r0.uniform(-.25, .25)) for y in np.arange(-3.7, 3.9, .40) for x in np.arange(-7, 7.2, .62)]; r0.shuffle(PILE); LUCKY = [i for i, (x, y, _) in enumerate(PILE) if abs(x) < 6 and -2.9 < y < 1.2][5:200:42]
def heap(m, c, v):
    if v["a"] < .01: return
    for i, (x, y, o) in enumerate(PILE): u = float(np.clip(v["come"] * 1.6 - .6 * (y + 3.7) / 7.6, 0, 1)); slip(c, x, y + (1 - u) ** 2 * 9, .62, .36, "", 0., False, v["a"] * .42 * (u > .02), o)
    for j, i in enumerate(LUCKY): x, y, o = PILE[i]; p = v["shine"] * (.75 + .25 * np.sin(2.2 * m.time + 2 * j)); glow(c, x, y, 1.0, GOLD, .8 * p * v["a"]); slip(c, x, y, .74, .43, "", 1., True, v["a"] * v["shine"], o)
AX = Axes(-5.3, 5.0, -2.7, 2.7, 0, 4, 0, 1); (CU, CV), (VU, VV) = logged("coverage"), logged("vote"); FC, FV = PchipInterpolator(CU, CV), PchipInterpolator(VU, VV)
def chart(m, c, v):
    a = v["a"]
    if a < .01: return
    AX.frame(c, a, (.5, 1.), range(5))
    if v["fill"] > .01:
        U = np.linspace(0, 4, 90); c.save(); P = [AX.at(u, FC(u)) for u in U] + [AX.at(u, FV(u)) for u in U[::-1]]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.clip()
        for i, (x, y, o) in enumerate(PILE): k = float(np.clip(v["fill"] * 1.5 - .5 * (x + 7) / 14, 0, 1)); gold = i % 23 == 4; slip(c, x, y, .52, .30, "", 1. if gold else 0., gold, a * k * (.75 + .25 * np.sin(2 * m.time + i) if gold else .20), o)
        c.restore()
    if v["heap"] > .01 and v["hold"] > .01:
        for k in range(5):
            up = sm(0, 1, v["heap"] - k); x, y = AX.at(k, 0); w, h = 2.4 * 10 ** ((k - 4) / 2), 4.6 * 10 ** ((k - 4) / 2) * up
            if up < .01: continue
            glow(c, x, y + h / 2, .5 + .6 * h, GOLD, .55 * a * v["hold"] * (.35 + .65 * (v["heap"] - k < 1.3))); rect(c, x - w / 2, y, w, h, CARD, a * v["hold"]); n = round(10 ** (k / 2) * .5)
            if k > 1: [rect(c, x - w / 2, y + h * j / n / 2, w, .012, "#8A90A2", a * v["hold"]) for j in range(1, 2 * n)]; [rect(c, x - w / 2 + w * j / n * 2, y, .012, h, "#8A90A2", a * v["hold"]) for j in range(1, max(1, n // 2))]
    line(c, AX, CU, CV, v["cov"], INK, .13, a); line(c, AX, VU, VV, v["vote"], GOLD, .13, a)
    for key, p in (("m83", AX.at(2, FC(2))), ("m40", AX.at(2, FV(2)))):
        if v[key] > .01: glow(c, *p, .6, INK if key == "m83" else GOLD, .7 * v[key] * a); disc(c, *p, .15, INK if key == "m83" else GOLD, v[key] * a)
    if v["wait"] > .01: p = AX.at(0, FV(0)); glow(c, *p, .8, GOLD, (.6 + .3 * np.sin(5 * m.time)) * v["wait"] * a); disc(c, *p, .2, GOLD, v["wait"] * a)


class Pile(VoiceScene):
    T, sid = T, "s06_pile"
    def construct(self):
        K = Skyline(mid=48, span=34., grow=1., scan=1.); self.add(K); src = source("Brown et al. 2024, read off Figures 7 and 8"); self.add(src); self.play(FadeIn(K), K.to("zoom", 1.), run_time=1.4)
        H = Painted(heap, z=1, a=0., come=0., shine=0.); self.add(H); self.on("a1", "right", d=-.4); self.play(K.to("a", 0.), H.to("a", 1.), H.to("come", 1., rate_func=linear), run_time=1.1); self.remove(K); self.on("a1", "came", d=-.5); self.play(H.to("shine", 1.), run_time=.6)
        self.on("a1", "did", d=-.2); q1 = plate("Did it ever come up?", 0, 2.75, 72, INK, SOFT); self.go(FadeIn(q1, shift=DOWN * .2), t=.4); self.on("a1", "coverage", d=-.2); cv = plate("coverage", 0, 1.1, 80, GOLD, GOLD); self.go(FadeIn(cv, scale=1.1), t=.4); self.on("a1", "could", d=-.3); q2 = plate("Could you pick it out?", 0, -2.35, 72, INK, SOFT); self.go(FadeIn(q2, shift=UP * .2), t=.4); self.on("b1", d=-.1)
        C = Painted(chart, z=0, a=0., cov=0., vote=0., fill=0., wait=0., heap=0., hold=1., m83=0., m40=0.); self.add(C); yl = label("share of the questions", -2.75, 3.22, 44, INK, "BOLD"); yt = VGroup(*[label(s, -6.15, AX.at(0, p)[1] - .13, 38, SOFT) for s, p in (("50%", .5), ("100%", 1.))]); xt = VGroup(*[label(s, AX.at(k, 0)[0], -3.27, 38, SOFT) for k, s in enumerate(("1", "10", "100", "1,000", "10,000"))]); self.play(FadeOut(H), FadeOut(q1), FadeOut(cv), FadeOut(q2), C.to("a", 1.), FadeIn(yl), run_time=.5); self.remove(H)
        self.on("b1", "tries", d=-.4); tr = label("tries", 0, 0, 42, INK, "BOLD").move_to([AX.at(1.5, 0)[0], -3.14, 0]); self.go(FadeIn(tr), FadeIn(yt), t=.3); D = self.left("b1", "last", d=.5); self.play(C.to("heap", 5., rate_func=linear), LaggedStart(*[FadeIn(x, scale=1.6) for x in xt], lag_ratio=1.), run_time=D); self.on("b1", "with", d=-.1); self.play(C.to("hold", 0.), run_time=.35); self.on("b1", "single", d=-.1); self.play(C.to("cov", .02), run_time=.3); self.on("b1", "27", d=-.2); a = label("27%", AX.at(0, 0)[0] + 1.15, AX.at(0, .27)[1] - .55, 60, INK, "BOLD"); self.go(FadeIn(a), t=.3)
        self.on("b2", "100", d=-.3); self.play(C.to("cov", 2.), run_time=1.3); p = AX.at(2, .829); b = label("83%", p[0] - .95, p[1] + .32, 56, INK, "BOLD"); self.on("b2", "83", d=-.2); self.go(FadeIn(b), C.to("m83", 1.), t=.3); self.on("b2", "after", d=-.1); self.play(C.to("cov", 4.), run_time=1.1); d = label("98%", 6.1, AX.at(4, .984)[1] - .17, 54, INK, "BOLD"); self.on("b2", "98", d=-.2); self.go(FadeIn(d), t=.3); self.on("c1", d=-.1)
        self.play(C.to("wait", 1.), run_time=.4); w = label("the vote", AX.at(0, 0)[0] + 2.0, AX.at(0, .10)[1], 58, GOLD, "BOLD"); self.play(FadeOut(a), FadeIn(w), run_time=.4); self.until(self.T["d1"] - .3); self.play(C.to("vote", 2.), C.to("wait", 0.), run_time=1.5); p = AX.at(2, .405); e = label("40%", p[0], p[1] - .86, 60, GOLD, "BOLD"); self.on("d1", "40", d=-.2); self.go(FadeIn(e), C.to("m40", 1.), t=.3); self.on("d1", "there", d=-.2); self.play(C.to("vote", 4.), run_time=1.2); self.on("d1", "by", d=-.1); g = label("41%", 6.1, AX.at(4, .414)[1] - .17, 54, GOLD, "BOLD"); self.play(FadeIn(g), C.to("fill", 1., rate_func=linear), run_time=2.4); self.on("d1", "hasnt", d=-.3); n = plate("found, and not noticed", 2.75, AX.at(0, .69)[1], 38, GOLD, GOLD); self.go(FadeIn(n), t=.4); self.finish(END)
