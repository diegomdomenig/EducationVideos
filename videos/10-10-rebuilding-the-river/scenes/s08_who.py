"""10.10, scene 8: the scores as water in glasses, who measured them, and who has taken up the ideas. Numbers from the three papers' tables."""
from kit import *

T = dict(a1=0.4, b1=14.6, b2=25.7, c1=38.9)
END = 45.6
MUSIC = [(0, .5), (14, .4), (26, .6), (32, .45), (39, .6), (45, .3)]
MOON = ((73.5, 74.6), (52.2, 52.2), (36.9, 44.4), (76.3, 78.0), (64.6, 65.7), (83.2, 83.4), (69.9, 71.8), (81.7, 82.4), (64.9, 66.1), (53.5, 57.1), (84.7, 85.1), (59.1, 62.2), (72.0, 73.9), (82.0, 82.9), (79.6, 82.5))
DEEP = ((43.8, 51.0), (47.0, 53.9), (46.7, 53.8), (73.7, 74.7), (22.0, 26.0), (59.0, 63.4), (78.5, 80.5), (54.3, 57.6))
GREY = rgb("#5A6273")


class Pairs(Canvas):
    """Every test is a pair of glasses: the plain sum in grey, the new river in blue. A gold lamp marks the higher one."""
    base = dict(old=0., new=0., win=0.); y0, k = -2.75, .056
    def __init__(self, data, **q): self.data = data; super().__init__(**q)
    def draw(self, g, v, t):
        n = len(self.data); W = 13.3 / n; w = W * .38; g.line([(-6.8, self.y0), (6.8, self.y0)], C["pale"], .04)
        for i, (a, b) in enumerate(self.data):
            x = -6.65 + (i + .5) * W; f = lambda q: ease(i * .5 / n, i * .5 / n + .5, q); tank(g, x - w * .55, self.y0, w, 0, a * self.k * f(v["old"]), t, 1, i, GREY, 0); tank(g, x + w * .55, self.y0, w, 0, b * self.k * f(v["new"]), t, 1, i + 30, glass=0)
            if b > a and v["win"] > .01: y = self.y0 + b * self.k; g.disc(x + w * .55, y + .3, .13, C["gold"], f(v["win"]), .9)


class Towers(Canvas):
    """Three large glasses for the outside check, and a dashed one for the rival design of the people who did it. clk: seconds of the scene. A glass comes when its design is mentioned, and its water climbs until its score is spoken."""
    base = dict(clk=0., d=0.); y0, k = -2.6, .088; X = (-5.0, -1.65, 1.7, 5.05); V = (44.6, 47.4, 49.4, 52.4); SPAN = ((17.3, 28.7), (20.6, 30.3), (24.0, 32.0))
    def level(self, i):
        if i == 3: return self.V[3] * self["d"]
        a, b = self.SPAN[i]; c = self["clk"]; return self.V[i] * (.80 * float(np.clip((c - a) / (b - 1. - a), 0, 1)) + .20 * float(ease(b - 1., b, c)))
    def draw(self, g, v, t):
        gravel(g, .3); g.line([(-6.8, self.y0), (6.8, self.y0)], C["pale"], .04)
        for i, x in enumerate(self.X[:3]): tank(g, x, self.y0, 2.6, 4.75, self.level(i) * self.k, t, float(ease(self.SPAN[i][0] - .1, self.SPAN[i][0] + .4, v["clk"])) if i else 1., i, GREY if i == 0 else None)
        if v["d"] > .01: tank(g, self.X[3], self.y0, 2.6, 5., self.level(3) * self.k, t, 1, 0, dash=True)


class Open(Canvas):
    """Two rebuilt rivers side by side: four channels, and one that looks back."""
    base = dict(l=0., r=0.)
    def draw(self, g, v, t):
        gravel(g, .35); ys = np.linspace(-4.3, 4.3, 34); X = (-5.9, -4.5, -3.1, -1.7)
        for i in range(4):
            for y in (-3.0, 0., 3.0):
                for j in range(4):
                    if i != j: water(g, smoothline([(X[i], y - .7), (X[i] * .7 + X[j] * .3, y - .2), (X[i] * .3 + X[j] * .7, y + .2), (X[j], y + .7)], 12), .05, t, v["l"] * .7, i, 1.5, .2)
            water(g, np.column_stack([0 * ys + X[i], ys]), .30, t, v["l"], i)
        for i in range(5): y = -3.0 + 1.25 * i; beam(g, (3.8, 3.3), (2.0 if i % 2 == 0 else 5.55, y + .3), v["r"] * .9, (.05, .20, .07, .10, .06)[i], .8, v["r"])
        for i in range(5): picture(g, PICS[i], 1.35 if i % 2 == 0 else 6.2, -3.0 + 1.25 * i, 1.3, t, v["r"], i)
        g.disc(3.8, 3.3, .36, C["orange"], v["r"], .8)


class WhoScene(S):
    sid, T = "s08", T
    def construct(self):
        c = Pairs(MOON); self.play(c.come(.25), run_time=.25); self.play(c.to("old", .36, rate_func=linear), run_time=self.left("a1", "moonshot", d=-.1)); h = says("Moonshot, 48 billion weights", -6.65, 3.2, 40); self.play(FadeIn(h), FadeIn(src("Kimi Team 2026, Attention Residuals, Table 3")), c.to("old", .42, rate_func=linear), run_time=.25); lg = [says("plain sum", -6.65, -3.35, 34, SOFT), says("looking back", -3.9, -3.35, 34, "#8FBEFF")]; self.play(*[FadeIn(q) for q in lg], c.to("old", .47, rate_func=linear), run_time=.2); self.play(c.to("old", 1, rate_func=linear), run_time=self.left("a1", "looking", d=-.35)); self.on("a1", "looking", d=-.3); self.play(c.to("new", 1), run_time=.9); self.on("a1", "fourteen", d=-.4); self.play(c.to("win", 1), run_time=.5); n = plate("14 of 15", 4.9, 3.25, 56, GOLD); self.show(n, t=.2); self.on("a1", "two", d=-.2); m = plate("mostly under 2 points", 0, -.6, 48); self.show(m, t=.2)
        self.on("a1", "channels", d=-.85); d = Pairs(DEEP); self.swap(d); self.show(says("DeepSeek, 27 billion weights", -6.65, 3.2, 40), says("plain sum", -6.65, -3.35, 34, SOFT), says("four channels", -3.9, -3.35, 34, "#8FBEFF"), src("Xie et al. 2025, mHC, Table 4"), t=.15); self.play(d.to("old", 1), d.to("new", 1), run_time=.55); self.on("a1", "eight", d=-.15); self.play(d.to("win", 1), FadeIn(plate("8 of 8", 5.2, 3.25, 56, GOLD)), run_time=.35); self.on("a1", "version", d=-.1); w = plate("also 8 of 8 without the rule", -2.2, 2.5, 38); self.show(w, t=.2)
        self.on("b1", "inventors", d=-.15); self.off(w, t=.15); m = plate("measured by the inventors", 0, .4, 66, "#FFFFFF", WRONG); self.show(m, t=.25)
        self.on("b1", "closest", d=-.45); k = Towers(clk=17.6); h = label("An outside check", 0, 3.1, 60, INK); names = [label(s, x, -3.2, 36, INK) for s, x in zip(("plain sum", "four channels", "looking back"), k.X)]; num = [ticker(lambda i=i: k.level(i), [*whole(0, int(k.V[i])), (k.V[i] - .02, f"{k.V[i]}")], lambda x, i=i: plate(x, k.X[i], -1.55, 92)) for i in range(4)]
        self.swap(k, h, names[0], num[0]); self.play(FadeIn(src("Qin et al. 2026, Table 1")), run_time=.15)
        def run(t, *also): self.play(k.to("clk", t, rate_func=linear), *also, run_time=max(.1, t - self.renderer.time))
        run(self.renderer.time + .5); k.set(clk=self.renderer.time); run(20.6); self.add(num[1]); run(21.0, FadeIn(names[1])); run(self.t("b1", "twenty-eight", d=-.1)); e = label("28 billion weights, average over 12 tests", 0, 2.38, 34, SOFT); run(self.renderer.time + .3, FadeIn(e)); run(24.0); self.add(num[2]); run(24.4, FadeIn(names[2])); run(32.0)
        self.on("b2", "rival", d=-.2); r = label("their own", k.X[3], -3.2, 36, SOFT); self.add(num[3]); self.play(k.to("d", 1), FadeIn(r), run_time=.7); self.on("b2", "giants", d=-.1); self.off(e, h, t=.15); q = label("The giants: no twin to compare", 0, 2.95, 60, INK); self.show(q, t=.25)
        self.until(T["c1"] - .35); o = Open(); o.set(l=1.); self.swap(o); a = VGroup(*[plate(s, -3.8, y, 46) for s, y in (("DeepSeek-V4", 1.55), ("GLM-5.3-Flash", .35), ("Hy4", -.85))]); self.show(a, t=.2); self.on("c1", "taken", d=-.5); self.play(o.to("r", 1), run_time=.6); b = VGroup(*[plate(s, 3.78, y, 36) for s, y in (("Kimi K3", .55), ("Inkling 2 Small", -.55))]); self.show(b, words("as of December 2026", 18, DIM).move_to([6.75, -3.74, 0], aligned_edge=RIGHT).set_z_index(6), t=.2); self.on("c1", "open", d=-.1); self.play(a.animate.scale(1.06), b.animate.scale(1.06), run_time=.3); self.close(END, .3)
