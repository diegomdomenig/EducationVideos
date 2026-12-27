"""11.4, scene 2: an exam that was already written, out of real bugs. And the first score."""
from kit import *

T = dict(a1=0.4, b1=13.1, c1=21.7, d1=31.0, d2=33.5, e1=42.4)
END = 45.2
MUSIC = [(0, .45), (12, .4), (20, .5), (31, .45), (37, .2), (40, .6)]


class Reports(Canvas):
    """Tidy exercises that turn into real reports: crooked, stained, long and short. mess: how far. one: light on a single report."""
    base = dict(mess=0., one=0.)
    def draw(self, g, v, t):
        planks(g, t); r = np.random.default_rng(12); n = 44
        for k in range(n):
            x0, y0 = -5.9 + (k % 11) * 1.18, 2.85 - (k // 11) * 1.9; d = r.random() * .35; f = sm(0, .65, v["mess"] - d); x1, y1, rot, w, h = r.uniform(-6.7, 6.7), r.uniform(-3.4, 3.4), r.uniform(-.5, .5), r.uniform(1.0, 2.5), r.uniform(1.2, 3.1); sway = .07 * math.sin(t * 1.3 + k)
            sheet_(g, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f + sway, .95 + (w - .95) * f, 1.6 + (h - 1.6) * f, rot * f + sway * f, 5 if f < .5 else 4 + k % 9, k if f > .5 else 1, 1., mixc(C["paper"], C["peach"], .35 * f * (k % 3 == 0)), f if k % 4 == 0 else 0)


A_, B_, C_, D_ = (-4.75, .35, 2.2, 18), (-1.54, -1.15, 1.34, 11), (1.06, .67, 1.83, 15), (2.94, -1.57, 1.1, 9)
class Works(Canvas):
    """A project as a machine. ang: how far it has turned. bug: a beetle blocks a wheel. fixed: the repaired wheel. test: the gauge is there; boxed: it lies in the closed box. box, orb: they are there. ok: its lamp."""
    base = dict(ang=0., bug=0., fixed=0., test=0., boxed=0., box=0., orb=0., ok=0., look=0.)
    def draw(self, g, v, t):
        planks(g, t, 1., 2); j = .025 * v["bug"] * math.sin(t * 34); a = v["ang"]
        for k, (x, y, r, n) in enumerate((A_, B_, C_, D_)):
            s = (1, -1, 1, -1)[k]; col = (C["brass"] * .9, C["cream"] * .8, C["wood"] * 1.35, C["amber"] * .9)[k]
            if k == 1: col = mixc(C["wood"] * .8, C["gold"], v["fixed"]) if v["fixed"] > .01 or v["bug"] > .01 else col
            gear(g, x, y, r, n, s * (a + j) * 2.2 / r + (.0, .16, .1, .22)[k], col, 1., .3 * v["fixed"] * (k == 1))
        if v["bug"] > .01: beetle(g, -.42, -.32 + 4.5 * (1 - v["bug"]), 1.8, t, min(1, 2 * v["bug"]))
        if v["box"] > .01: crate(g, 5.6, -2.0 - 3 * (1 - v["box"]), 2.5, 2.2)
        if v["orb"] > .01: orb(g, 5.4, 1.6 + 3 * (1 - v["orb"]), 1.35, t, 1., v["orb"]); 
        if v["test"] > .01:
            f = v["boxed"]; x, y, s = 5.4 + .2 * f, 1.05 + (-1.6 - 1.05) * f, 1 - .7 * f; aa = min(1, v["test"] * 2) * (1 - sm(.85, 1, f))
            if v["orb"] > .5: x, y = .9, -3.0 + (-.6) * f
            if aa > .01: brass(g, x, y, 2.9 * s, 1.5 * s, aa, .25, v["ok"])
        if v["look"] > .01: f = v["look"]; sheet_(g, -5.2 + 9.2 * f, -2.7 + 3.6 * f, 1.6 * (1 - .5 * f), 1.9 * (1 - .5 * f), .1 * f, 6, 3, min(1, 5 * f, 5 * (1 - f) + .0))


ORDER45 = np.random.default_rng(11).permutation(2294)[:45]
class Many(Canvas):
    """All 2,294 problems as lamps. go: a light sweeps from left to right and 45 stay lit. up: they switch themselves on at the start."""
    base = dict(go=0., up=1., tried=0.)
    def draw(self, g, v, t):
        planks(g, t, .75, 3); x, y = place(2294, 74, -6.95, 6.95, -3.05, 3.85); a = np.clip(v["up"] * 1.4 - (x + 7) / 14 * .4, 0, 1); front = -7.6 + 15.2 * v["go"]; q = np.random.default_rng(9).random(2294); lit = .75 * v["tried"] * np.exp(-((((t * .35 + q) % 1) - .5) / .03) ** 2); sweep = np.exp(-((x - front) / .35) ** 2) * (0 < v["go"] < 1) * .45; lit += sweep; r = np.full(2294, .062); on_ = x[ORDER45] < front; lit[ORDER45[on_]] = 1; r[ORDER45[on_]] = .095 + .01 * np.sin(t * 4 + np.arange(on_.sum())); lamps(g, x, y, r, lit, t, a)


class Written(Sc):
    sid, T = "s02", T
    def construct(self):
        m = Reports(); self.play(m.start(), run_time=.35); self.on("a1", "make", d=-.1); c = card("made-up exercises", 0, .05, 60); self.play(FadeIn(c), run_time=.3); self.on("a1", "real", d=-.45); self.play(FadeOut(c), m.to("mess", 1), run_time=1.7)
        self.on("a1", "2023", d=-.3); c = card(["an exam that was", "already written"], 0, .1, 66); self.on("a1", "already", d=-.3); self.play(FadeIn(c, scale=.9), run_time=.35)
        # ---- a bug, its repair and its test
        self.until(T["b1"] - .2); m = Works(); self.show(m); self.play(m.to("ang", .3), run_time=.3, rate_func=linear); self.on("b1", "bug", d=-.35); self.play(m.to("bug", 1), run_time=.35, rate_func=rush_into); c = card("a bug", -1.0, 2.9, 52); self.play(FadeIn(c), run_time=.25)
        self.on("b1", "somebody", 1, d=-.1); c2 = card("a repair", -1.0, 2.9, 52); self.play(m.to("bug", 0), FadeOut(c), run_time=.35); self.play(m.to("fixed", 1), FadeIn(c2), run_time=.35); self.play(m.to("ang", 1.7), run_time=1.6, rate_func=linear)
        self.on("b1", "test", d=-.35); tl = on("test", 5.1, .94, 60); self.play(m.to("test", 1), FadeIn(tl), m.to("ang", 2.0), run_time=.4, rate_func=linear); self.play(m.to("ok", 1), m.to("ang", 3.2), run_time=1.7, rate_func=linear)
        # ---- back to the day before
        self.on("c1", "wind", d=-.2); self.play(FadeOut(c2), FadeOut(tl), m.to("ang", 0), m.to("fixed", 0), m.to("ok", 0), m.to("box", 1), run_time=1.0); c = card("the day before", -1.4, 3.0, 52); self.play(m.to("bug", 1), m.to("boxed", 1), FadeIn(c), run_time=.6)
        self.on("c1", "model", d=-.6); self.play(m.to("orb", 1), run_time=.4); ml = card("model", 5.4, 3.35, 38); self.play(FadeIn(ml), m.to("look", .999), run_time=1.1); self.on("c1", "test", d=-.2); b = card("the test stays here", 4.5, -3.4, 36); self.play(FadeIn(b), run_time=.25)
        self.on("c1", "passes", d=-.3); self.play(FadeOut(c), FadeOut(b), m.to("bug", 0), m.to("fixed", 1), m.to("boxed", 0), run_time=.5); tl = on("test", .6, -3.11, 60); self.play(m.to("ang", 1.4), FadeIn(tl), run_time=1.0, rate_func=linear); self.on("c1", "lamp", d=-.1); self.play(m.to("ok", 1), m.to("ang", 2.3), run_time=.9, rate_func=linear)
        # ---- 2,294 of them
        self.until(T["d1"] - .3); m = Many(up=.0); s = source("Jimenez et al. 2023, SWE-bench \u00b7 2,294 problems, 12 projects"); self.show(m, s); self.play(m.to("up", 1), run_time=1.0); c = card("2,294 real problems", 0, .3, 72); self.play(FadeIn(c), run_time=.3); self.until(T["d2"] + .5); c2 = card("Claude 2, by Anthropic: one try each", 0, .3, 52); self.play(FadeOut(c), FadeIn(c2), m.to("tried", 1), run_time=.35); self.wait(1.6); self.play(FadeOut(c2), run_time=.25)
        self.on("d2", "how", d=-.15); c = card("how many will light up?", 0, .3, 60); self.play(FadeIn(c), m.to("tried", 0), run_time=.35); self.until(T["d2"] + 6.1); self.play(FadeOut(c), run_time=.3); self.play(m.to("go", 1), run_time=2.3, rate_func=linear)
        c = card("1.96 %", 0, .3, 110); self.play(FadeIn(c, scale=.9), run_time=.35); self.close(END, .3)
