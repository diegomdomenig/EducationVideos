"""8.3, scene 6: a test. What Smith et al. (Google DeepMind) reported on 26 March 2025, and Heap et al. (Bristol) 2025. How often each side errs in the picture is drawn, not measured."""
from kit import *

T = dict(a1=0.4, b1=17.3, c1=38.7, d1=53.7)
END = 61.7
MUSIC = [(0, .5), (13, .5), (15, .1), (17, .6), (24, .8), (31, .3), (38, .3), (40, .5), (47, .3), (55, .2)]
WX, PX, MY = -3.55, 3.55, .45; _q = np.random.default_rng(12); ROW, SEQ = 120, .42; BAD = _q.random(ROW) < .5; LUCK = _q.random((2, ROW)); JIT = _q.uniform(-1, 1, (2, ROW)); TW = _q.random((14, 14))
def sort_of(v, t, j, s):
    """Where text j is on its way down (0..1), whether it is sorted wrongly, and whether its disguise is new."""
    fresh = j >= v["new"]; return (t - v["t0"] - j * SEQ) / 2.3, LUCK[s][j] < ((.42 if s == 0 else .02) if fresh else .03), fresh
def judges(m, c, v):
    """w, p: the lamp wall and the pane. rain: how strongly texts fall. From text number `new` on, the disguises are ones nobody has seen. fade: the wall steps back."""
    glow(c, WX, MY, 4.4, "#33456B", .6); glow(c, PX, MY, 4.4, "#33456B", .6); t = m.time; js = range(int(np.clip((t - v["t0"]) / SEQ - 6, 0, ROW)), int(np.clip((t - v["t0"]) / SEQ + 1, 0, ROW))) if v["rain"] > .01 else []; hit = [max([0.] + [float(np.exp(-((sort_of(v, t, j, s)[0] - .44) / .05) ** 2)) for j in js]) for s in (0, 1)]
    if v["w"] > .01: b = np.where((TW + .13 * t * (1 + 2 * v["rain"])) % 1 < .10 + .22 * hit[0], 1, 0.) * (1 - .8 * v["fade"]); wall(m, c, WX, MY, 5.5, b[:9], a=v["w"] * (1 - .55 * v["fade"]))
    for s, X in enumerate((WX, PX)):
        for j in js:
            u, wrong, fresh = sort_of(v, t, j, s)
            if not 0 <= u <= 1: continue
            left = BAD[j] != wrong; h = clip((u - .44) / .56); y = 4.4 - 8.9 * u; x = X + JIT[s][j] * .5 * (1 - h) + (-1 if left else 1) * 1.75 * h ** .7; hot = clip(h * 5) if wrong else 0; slip(c, x, y, 1.02, v["rain"], "#E9E6DE" if not BAD[j] else GOLD, (2 if fresh else 1) if BAD[j] else 0, 4, .12 * JIT[s][j], WRONG if hot > .3 else None, j)
    pane(c, PX, MY, 4.9, 2.7, v["p"], .75, hit[1])
    if v["bins"] > .01:
        for X in (WX, PX):
            for d, col in ((-1.75, GOLD), (1.75, "#E9E6DE")): box(c, X + d, -3.05, 2.9, .85, .12, "#1B2030", .96 * v["bins"], col, .05)
def named(m, c, v):
    """A lamp with its name, over a network. noise: the network is filled with random numbers. s1, s2: how well the names do, trained and random. off: the name drifts from the lamp to the texts."""
    glow(c, -3.6, 0, 6, "#33456B", .55); tower(m, c, -4.6, -3.4, 5.0, 2.6, 7, 1., v["noise"], .32, 1. - .45 * v["noise"]); on = .55 + .45 * np.sin(2.4 * m.time); beamline(c, (-4.6, 1.5), (-4.6, 2.2), .5 * v["lamp"], .10); lamp(c, -4.6, 2.75, .72, on, v["lamp"])
    for i in range(6):
        x, y = 1.2 + 2.25 * (i % 3), .55 - 2.0 * (i // 3); f = clip(1.25 * on - .3 * ((i * 5) % 3)); slip(c, x, y, 1.9, v["tx"], "#E9E6DE", 0, 5, .05 * np.sin(i * 2.), GOLD if f > .55 else None, i)
    if v["s1"] > .01 or v["s2"] > .01:
        for x, h in ((1.2, .90 * v["s1"]), (4.7, .86 * v["s2"])): column(c, x, -2.5, 2.1, 3.9 * h)
        stroke(c, [(-.3, -2.5), (mix(2.7, 6.5, clip(v["s2"] * 4)), -2.5)], .05, "#8A93A8")
def drift(m, c, v):
    """The lamp and the network on the right, the texts on the left; the name hangs on a thread to the texts."""
    glow(c, -3.7, 0, 5.5, WARM, .10 + .28 * v["k"]); tower(m, c, 4.7, -3.0, 5.0, 2.6, 7, 1. - .6 * v["k"], 1., .30, .5)
    for i in range(9): x, y = -5.6 + 1.95 * (i % 3), 1.55 - 1.7 * (i // 3); slip(c, x, y + .05 * np.sin(m.time * 1.3 + i), 1.75, 1., "#E9E6DE", 0, 5, .05 * np.sin(i * 2.), None, i)
    lamp(c, 4.7, 2.75, .62, .5 + .4 * np.sin(2.4 * m.time), 1.)
    if v["k"] > .01: beamline(c, (4.1, 2.75), mix((4.1, 2.75), (-1.0, 2.0), v["k"]), .5, .06)


class Test(VoiceScene):
    T, sid = T, "s06_test"
    def construct(self):
        J = Painted(judges, w=0., p=.3, rain=0., t0=0., new=999., bins=0., fade=0.); self.go(FadeIn(J), J.to("w", .5), t=.35); self.play(J.to("w", 1.), run_time=.7); self.on("a1", "bet", d=-.2); h0 = big("a bet", 0, 3.1, 72, GOLD); self.go(FadeIn(h0, scale=.8)); self.on("a1", "side", d=.1); h1 = plate("a dictionary", WX, -2.0, 48); self.go(FadeIn(h1)); self.on("a1", "plain", d=-.3); h2 = plate("a plain probe", PX, -2.0, 48); self.play(J.to("p", 1.), FadeIn(h2), run_time=.5); self.on("a1", "straight", d=-.2); k = label("a straight cut", PX, -2.98, 34, SOFT, "BOLD"); self.go(FadeIn(k)); self.on("a1", "examples", d=-.3); k2 = label("trained on labelled examples", PX, -3.50, 28, SOFT, "BOLD"); self.go(FadeIn(k2)); self.on("a1", "they", d=-.1); q = plate("is this asking for something harmful?", 0, 3.3, 50, GOLD, GOLD); self.play(FadeOut(h0), run_time=.2); self.go(FadeIn(q)); self.on("a1", "which", d=-.2); b = big("?", 0, .25, 190, GOLD); self.go(FadeIn(b, scale=.6)); self.play(b.animate(rate_func=there_and_back).scale(1.15), run_time=1.2); self.until(self.T["b1"] - .3)
        # ---- familiar disguises, then new ones
        self.play(*[FadeOut(x) for x in (b, h1, h2, k, k2, q)], run_time=.3); J.set(t0=float(J.time)); tg = tag("illustration: misses drawn, not measured"); so = source("Smith et al., Google DeepMind, March 2025"); L = [label(s, X + d, -3.17, 34, col, "BOLD") for X in (WX, PX) for s, d, col in (("harmful", -1.75, GOLD), ("harmless", 1.75, INK))]; self.play(J.to("rain", 1.), J.to("bins", 1.), *[FadeIn(x) for x in L], run_time=.4); tg.shift(UP * 0); 
        for g in (tg, so): g.shift(UP * 7.18)
        self.go(FadeIn(tg), FadeIn(so)); self.on("b1", "familiar", d=-.3); p = plate("disguises they know", 0, 2.35, 46); self.go(FadeIn(p)); self.on("b1", "but", d=-.9); J.set(new=float(int((J.time - J["t0"]) / SEQ) + 1)); self.play(FadeOut(p), run_time=.3); p = plate("new disguises", 0, 2.35, 50, GOLD, GOLD); self.on("b1", "disguises", 1, d=-.2); self.go(FadeIn(p)); self.on("b1", "probe", d=-.1); g = [plate("still right", PX, -1.75, 48, GOLD, GOLD), plate("clearly worse", WX, -1.75, 48, WRONG, WRONG)]; self.go(FadeIn(g[0])); self.on("b1", "clearly", d=-.2); self.go(FadeIn(g[1])); self.on("b1", "team", 1, d=-.3)
        self.play(J.to("rain", 0.), J.to("bins", 0.), *[FadeOut(x) for x in (*L, tg, p, *g)], run_time=.4); a = VGroup(plate("“We do not think that SAEs are useless”", 0, -2.2, 48, INK)); self.go(FadeIn(a)); self.on("b1", "priority", d=-1.4); z = plate("no longer a priority, for the moment", 0, -3.35, 48, GOLD, GOLD); self.play(J.to("fade", 1.), FadeIn(z), run_time=.9); self.until(self.T["c1"] - .1)
        # ---- names
        N = Painted(named, tx=1., noise=0., lamp=1., s1=0., s2=0.); tg = tag(); self.swap([J, a, z, so], [N, tg], t=.4); self.on("c1", "names", d=-.4); n1 = plate("rain?", -2.35, 2.75, 50, INK); n1.shift(RIGHT * (-3.6 - n1.get_left()[0])); self.go(FadeIn(n1)); self.on("c1", "language", d=-.3); n2 = plate("“words about rain”", -2.0, 2.75, 62, GOLD, GOLD); n2.shift(RIGHT * (-3.6 - n2.get_left()[0])); h = label("a language model suggests a name", 3.4, 1.72, 30, SOFT, "BOLD"); self.play(FadeOut(n1), run_time=.15); self.go(FadeIn(n2), FadeIn(h)); self.on("c1", "scored", d=-.3); y = label("how well it predicts the lamp", 2.95, 1.42, 34, SOFT, "BOLD"); self.play(FadeOut(h), N.to("tx", 0.), run_time=.3); self.play(FadeIn(y), N.to("s1", 1.), run_time=.8); x1 = label("trained", 1.2, -3.12, 36, INK, "BOLD"); self.go(FadeIn(x1)); self.on("c1", "networks", d=-.4); so = source("Heap et al. 2025, Bristol"); self.play(N.to("noise", 1.), FadeIn(so), run_time=.8); self.on("c1", "random", d=-.2); x2 = label("random numbers", 4.65, -3.12, 36, GOLD, "BOLD"); self.play(FadeIn(x2), N.to("s2", 1.), run_time=.8); self.on("c1", "scored", 1, d=-.2); k = plate("about as well", 2.95, -.6, 58, GOLD, GOLD); self.go(FadeIn(k, scale=.85)); self.until(self.T["d1"] - .1)
        D = Painted(drift, k=0.); n = plate("“words about rain”", 1.0, 2.75, 50, GOLD, GOLD); self.swap([N, n2, y, x1, x2, tg, k], [D, n], t=.4); self.on("d1", "telling", d=-.3); self.play(n.animate.move_to([-3.65, 3.05, 0]), D.to("k", 1.), run_time=1.3); a = plate("about the texts", -3.65, -3.05, 48, GOLD, GOLD); self.go(FadeIn(a), t=.3); self.on("d1", "nothing", d=-.1); b = plate("about the model?", 4.35, -.35, 40, INK); self.go(FadeIn(b)); self.finish(END)
