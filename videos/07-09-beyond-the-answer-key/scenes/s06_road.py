"""7.9, scene 6: can a model practise where checking is easy, and carry what it learns into the fog?"""
from kit import *

T = dict(a1=0.4, b1=16.8, b2=27.8)
END = 42.1
MUSIC = [(0, .5), (14, .4), (20, .3), (34, .4), (45, .7)]
MATH, TALK = "#E9E4D6", GOLD; BASE, UNIT = -1.95, .054
COLS = ((-5.1, 39, 45, MATH), (-2.7, 39, 46, TALK), (2.55, 15, 47, MATH), (4.95, 15, 70, TALK))


def way(m, c, v):
    """The road with its fog. x: how far the model has walked. two: the copy beside it. ask: the light of the question."""
    a, t = v["a"], m.time
    if a < .01: return
    road(m, c, dict(a=a, m0=v["m"], m1=0., m2=0., m3=0., m4=0., lamp=1., fx=-20., thick=0.)); q = a * v["vote"]; votejudge(c, 5.35, .55, 2.9, t, .6, q)
    x = v["x"]; f = np.clip((x + 2.2) / 8.5, 0, 1); s = 2.3 - .5 * f; y = .45 + .5 * f; tower(c, x, y + .05 * np.sin(2 * t), s, t, a, warm=.35)
    if v["two"] > .01: x2 = v["x2"]; tower(c, x2, .75 + .05 * np.sin(2 * t + 1), 2.15, t + 3, a * v["two"], warm=.35)
    fog(c, 2.6 * t, v["fx"], v["fx"] + 7.5, v["thick"] * a)


def columns(m, c, v):
    """Four tall glasses. The line is the level before practice. g: how far they have filled up. ghost: the talker's level, seen on the other one."""
    a, t = v["a"], m.time
    if a < .01: return
    for k, (x, b0, b1, col) in enumerate(COLS):
        g = v["g0"] if k < 2 else v[f"g{k - 1}"]; h0, h1 = b0 * UNIT * v["base"], (b0 * v["base"] + (b1 - b0) * g) * UNIT; w = 1.75
        if v["ghost"] > .01 and k == 2: frame_(c, x, BASE + 35 * UNIT, w, 70 * UNIT, .10, GOLD, v["ghost"] * a, .05, True)
        rect(c, x - w / 2, BASE, w, h0, "#46506A", a); h1 > h0 + .01 and (rect(c, x - w / 2, BASE + h0, w, h1 - h0, col, a), glow(c, x, BASE + h1, 1.4, col, .4 * g * a), rect(c, x - w / 2, BASE + h1 - .05, w, .05, INK, a))
    for x0, x1, b in ((-6.2, -1.6, 39), (1.45, 6.05, 15)): v["base"] > .9 and stroke(c, [(x0, BASE + b * UNIT), (x1, BASE + b * UNIT)], .05, INK, a)
    stroke(c, [(-6.6, BASE), (6.6, BASE)], .06, SOFT, a); [calculator(c, x - .95, BASE - .82, 1.1, 1., a) for x in (-5.1, 2.55)]; [votejudge(c, x - .95, BASE - .82, 1.1, t, .5, a) for x in (-2.7, 4.95)]
    if (q := v["judge"] * a) > .01: tower(c, -.12, 1.6, 1.5, t, q, warm=1.); beam(c, (.7, 1.6), (2.7, .3), 1.2, .55 * q)


class Road(VoiceScene):
    T, sid = T, "s06_road"
    def construct(self):
        W = Painted(way, a=1., x=-2.95, x2=0., two=0., vote=0., m=1., fx=-.5, thick=1.); self.add(W); walk = {"x": .38, "x2": 0.}; W.add_updater(lambda m, dt: [m.v[k].increment_value(r * dt) for k, r in walk.items() if (r > 0 or m[k] > -2.7) and (r < 0 or m[k] < 2.35)]); tg = tag("our picture"); self.play(FadeIn(W), FadeIn(tg), run_time=.4); self.on("a1", "easy", d=-.5); e = plate("easy to check", -4.1, -3.05, 38, GOLD); self.play(FadeIn(e), run_time=.35); self.on("a1", "carry", d=-.2); walk["x"] = 0.; self.play(W.to("x", 4.4, rate_func=smooth), run_time=2.0)
        self.on("a1", "2026", d=-.3); s0 = source("Yin et al. 2026"); self.play(FadeOut(e), FadeOut(tg), FadeIn(s0), W.to("x", 0.), W.to("fx", 1.2), run_time=1.1); W.set(x2=0.); self.on("a1", "trained", d=-.1); W.set(two=1.); self.play(W.to("x", -1.15), W.to("x2", 1.15), run_time=.6); walk.update(x=-.30, x2=.22); self.on("a1", "maths", d=-.35); p0 = plate("maths", -2.7, 3.0, 44, INK).add_updater(lambda p: p.set_x(W["x"])); self.play(FadeIn(p0), run_time=.35)
        self.on("a1", "open", d=-.3); p1 = plate("conversation", 2.4, 3.05, 44, GOLD).add_updater(lambda p: p.set_x(W["x2"])); self.play(FadeIn(p1), run_time=.35); self.on("a1", "judge", d=-.3); self.play(W.to("vote", 1.), W.to("fx", 3.6), run_time=.6); vt = plate("votes", 5.45, -1.55, 34, SOFT); self.on("a1", "peoples", d=-.2); self.play(FadeIn(vt), run_time=.35)
        C = Painted(columns, a=1., base=0., g0=0., g1=0., g2=0., ghost=0., judge=0.); s1 = source("Yin et al. 2026, Figure 1"); h0, h1 = big("maths and science", -3.9, 3.3, 44), big("conversation", 3.75, 3.3, 44); nm = VGroup(*[label(z, x + .24, BASE - .90, 31, INK, "BOLD") for z, x in (("maths", -5.1), ("talk", -2.7), ("maths", 2.55), ("talk", 4.95))])
        self.until(self.T["b1"] - .2); self.swap([W, p0, p1, vt, s0], [C], .4, [h0, nm, s1]); self.play(C.to("base", 1.), run_time=.6); num = [big(str(b1), x, BASE + b1 * UNIT + .42, 64, col) for x, _, b1, col in COLS]; self.on("b1", "level", d=-.2); self.play(C.to("g0", 1.), run_time=.8); self.on("b1", "45", d=-.1); self.play(FadeIn(num[0]), run_time=.3); self.on("b1", "46", d=-.1); self.play(FadeIn(num[1]), run_time=.3)
        self.on("b1", "conversation", d=-.1); self.play(FadeIn(h1), run_time=.35); self.on("b1", "15", d=-.2); b0 = VGroup(big("15", 6.5, BASE + 15 * UNIT, 40, SOFT), big("39", -6.62, BASE + 39 * UNIT, 40, SOFT)); self.play(FadeIn(b0), run_time=.25); self.play(C.to("g1", 1.), run_time=1.0); self.play(FadeIn(num[2]), run_time=.25); self.on("b1", "other", d=-.1); self.play(C.to("g2", 1.), run_time=.9); self.play(FadeIn(num[3]), run_time=.25)
        self.on("b2", "all", d=-.3); al = plate("all of it", -2.7, 2.3, 40, GOLD); self.play(FadeIn(al), run_time=.35); self.on("b2", "part", d=-.6); pa = plate("part of it", 2.55, 2.45, 40, BAD); self.play(C.to("ghost", 1.), FadeIn(pa), run_time=.5); self.on("b2", "small", d=-.3); sm_ = VGroup(big("small", -.08, -1.05, 40), big("models", -.08, -1.57, 40)); self.play(FadeIn(sm_), run_time=.35); self.on("b2", "marked", d=-.1); self.play(C.to("judge", 1.), run_time=.6); aj = plate("AI judge", -.12, .1, 38, GOLD); self.on("b2", "another", d=-.1); self.play(FadeIn(aj), run_time=.35)
        self.on("b2", "still", d=-.5); W2 = Painted(way, a=1., x=-1.8, x2=0., two=0., vote=0., m=1., fx=-1.5, thick=1.); self.swap([C, h0, h1, nm, s1, b0, al, pa, sm_, aj, *num], [W2], .4); self.play(W2.to("x", 5.2, rate_func=linear), run_time=1.7); qm = big("how far?", 2.9, 3.05, 70, GOLD); self.play(FadeIn(qm), run_time=.4); self.finish(END)
