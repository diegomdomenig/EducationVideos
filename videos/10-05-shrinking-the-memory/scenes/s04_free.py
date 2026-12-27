"""10.5, scene 4: is sharing free? DeepSeek-V2, Table 8 (MMLU), and our averages of Llama 2, Table 18."""
from kit import *

T = dict(a1=0.4, b1=25.6)
END = 44.7
MUSIC = [(0, .3), (3, .5), (25, .5), (44, .4)]
Y0, K = -2.35, 5.2 / 50; DS = (45.2, 41.2, 37.9); ME = (44.15, 44.28)


class Eight(Canvas):
    def draw(self, g, v, t): g.rect(-6.9, -2.3, 6.9, 3.35, C["floor"], 1, 0, .12, C["edge"], .03, 1); cards(g, t, 32, 8, 1., top=2.55, y=-.75, h=2.5)


class Exam(Canvas):
    """A paper with four boxes for every question. The model puts its crosses."""
    base = dict(n=0.)
    def draw(self, g, v, t):
        for q, X in enumerate((-6.6, -2.15, 2.3)):
            g.rect(X, -2.75, X + 4.3, 2.75, C["pale"] * .92, 1, .06, .06); r = np.random.default_rng(q + 5)
            for i in range(7):
                y = 2.25 - i * .72; g.rect(X + .25, y - .09, X + .25 + r.uniform(1.3, 1.9), y + .09, C["slate"], .75, 0, .03); pick = r.integers(0, 4)
                for j in range(4):
                    x = X + 2.55 + j * .43; g.rect(x - .15, y - .15, x + .15, y + .15, C["ink"], 1, 0, .03, C["slate"], .03, 1)
                    if j == pick and v["n"] > i + q * .3: g.line([(x - .1, y - .1), (x + .1, y + .1)], C["dark"], .06, 1); g.line([(x - .1, y + .1), (x + .1, y - .1)], C["dark"], .06, 1)


class Trio(Canvas):
    """Three models that differ in one thing: how many cards there are."""
    base = dict(n=0.); XC = (-4.6, 0., 4.6)
    def draw(self, g, v, t):
        for q, (x, k) in enumerate(zip(self.XC, (32, 8, 1))):
            f = clip(v["n"] - q)
            if f > .01: g.rect(x - 2.2, -2.35, x + 2.2, 2.85, C["floor"], f, 0, .12, C["edge"], .03, f); cards(g, t, 32, k, float(k < 32), x0=x - 2.0, x1=x + 2.0, top=2.1, y=-.85, h=2.5, a=f)


class Bars(Canvas):
    """White bars on one scale, percent right. a, b, c: how far each has grown."""
    base = dict(a=0., b=0., c=0., guess=0.); xs, z, w = (-3.6, .7, 5.0), DS, 2.9
    def draw(self, g, v, t):
        for q in (0, 25, 50): g.line([(-6.05, Y0 + q * K), (6.8, Y0 + q * K)], C["edge"], .03 if q else .05, .45 if q else 1)
        for x, k, z in zip(self.xs, "abc", self.z): bar(g, x, self.w, Y0, Y0 + z * K * v[k], 1, t)
        if v["guess"] > .01: g.line([(-6.05, Y0 + 25 * K), (6.8, Y0 + 25 * K)], C["gold"], .06, v["guess"], .8, dash=(.2, .16))


class Meta(Bars): xs, z, w = (-2.6, 3.4), ME, 3.9


class Rival(Canvas):
    """Something that shimmers under a lid."""
    base = dict(lid=0.)
    def draw(self, g, v, t): stripe(g, -6.0, 6.0, -2.5, 1.0, 1., t, 1., 60, .8); x = -6.15 + 1.3 * v["lid"] + .35 * np.sin(t * 1.3); g.rect(x, -2.8, 6.3, 1.3, C["panel"], 1, 0, .15, C["edge"], .05, 1); [g.line([(x + .5 + k * .5, -2.5), (x + .5 + k * .5, 1.0)], C["edge"], .02, .35) for k in range(int((5.8 - x) / .5))]


K2 = 4.3 / 50
class Compare(Canvas):
    """With a card for every head, and with eight: DeepSeek at the left, Meta at the right, and room between them."""
    base = dict(up=0.); xs = (-5.55, -3.45, 3.45, 5.55); z = (DS[0], DS[1], *ME)
    def draw(self, g, v, t):
        for s in (-1, 1): g.line([(s * 6.75, -2.1), (s * 2.3, -2.1)], C["edge"], .05, 1)
        for x, z in zip(self.xs, self.z): bar(g, x, 1.75, -2.1, -2.1 + z * K2 * v["up"], 1, t)


class Below(Canvas):
    base = dict(h=2.5)
    def draw(self, g, v, t): g.rect(-6.9, -2.3, 6.9, 3.35, C["floor"], 1, 0, .12, C["edge"], .03, 1); cards(g, t, 32, 8, 1., top=2.55, y=-2.0 + v["h"] / 2, h=v["h"])


class FreeScene(Sc):
    sid, T = "s04", T
    def construct(self):
        axis = lambda: VGroup(*[says(f"{q}%", -6.25, Y0 + q * K - .12, 28, SOFT, right=True) for q in (25, 50)]); top = lambda x, z: Y0 + z * K + .2
        e = Eight(); q = label("is sharing free?", 0, -3.2, 50, GOLD); self.play(e.come(.3), FadeIn(q), run_time=.35); self.on("a1", "2024", d=-.35); bye(self)
        x = Trio(n=.2); h = label("three models, about the same size", 0, 3.25, 40, INK); ns = [label(w, c, -3.05, 42, INK) for w, c in zip(("a card each", "8 cards", "1 card"), x.XC)]; s = src("DeepSeek-V2 (2024), Table 8: MMLU"); self.play(x.come(.25), x.to("n", 1), FadeIn(ns[0]), run_time=.4); self.on("a1", "deepseek", d=-.4); self.play(x.to("n", 2), FadeIn(ns[1]), FadeIn(s), run_time=.5); self.on("a1", "trained", d=-.2); self.play(x.to("n", 3), FadeIn(ns[2]), FadeIn(h), run_time=.5)
        self.on("a1", "gave", d=-.25); bye(self); x = Exam(); h = label("the same exam", 0, 3.2, 44, INK); s = src("DeepSeek-V2 (2024), Table 8: MMLU"); self.play(x.come(.3), FadeIn(h), FadeIn(s), run_time=.35); self.play(x.to("n", 8), run_time=self.left("a1", "head", 0, 0), rate_func=linear)
        self.on("a1", "model", 0, -.6); self.play(x.gone(.25), FadeOut(h), run_time=.25); self.remove(x); c = Bars(); names = VGroup(*[label(a, x, -3.05, 42, INK) for a, x in zip(("a card each", "8 cards", "1 card"), c.xs)]); self.play(c.come(.3), FadeIn(axis()), FadeIn(names), run_time=.3)
        for k, word, z, x in zip("abc", ("45", "41", "38"), DS, c.xs): self.on("a1", word, 0, -.35); m = label(word, x, top(x, z), 56, INK); self.play(c.to(k, 1), run_time=.45); self.play(FadeIn(m), run_time=.2)
        self.on("a1", "guessing", d=-.1); u = plate("guessing: 25", 0, 3.3, 40, GOLD); self.play(c.to("guess", 1), FadeIn(u), run_time=.4)
        # ---- their own idea
        self.on("a1", "they", d=-.2); bye(self); r = Rival(); u = label("DeepSeek had an idea of its own", 0, 2.35, 50, GOLD); self.play(r.come(.3), FadeIn(u), run_time=.35); self.on("a1", "keep", d=-.2); self.play(r.to("lid", 1), run_time=1.6)
        # ---- Meta
        self.on("b1", "before", d=-.2); bye(self); c = Meta(); s = src("Llama 2 (2023), Table 18, our average"); h = label("Meta: average over eleven tests", 0, 3.3, 42, GOLD); names = VGroup(*[label(a, x, -3.05, 44, INK) for a, x in zip(("a card each", "8 cards"), c.xs)]); self.play(c.come(.3), FadeIn(axis()), FadeIn(names), FadeIn(h), FadeIn(s), run_time=.35)
        for k, word, z, x, i in zip("ab", ("44.2", "44.3"), ME, c.xs, ("average", "8")): self.on("b1", i, 0, -.45); m = label(word, x, top(x, z), 56, INK); self.play(c.to(k, 1), run_time=.5); self.play(FadeIn(m), run_time=.2)
        # ---- the two pairs, and why nobody can tell
        self.on("b1", "why", d=-.25); bye(self); c = Compare(); vs = VGroup(*[label(w, x, -2.1 + z * K2 + .18, 44, INK) for w, x, z in zip(("45", "41", "44.2", "44.3"), c.xs, c.z)]); ns = VGroup(*[label(w, x, -2.6, 30, INK) for w, x in zip(("a card each", "8 cards") * 2, c.xs)], label("DeepSeek", -4.5, -3.35, 44, SOFT), label("Meta", 4.5, -3.35, 44, SOFT)); self.play(c.come(.2), FadeIn(ns), run_time=.2); self.play(c.to("up", 1), run_time=.3); self.play(FadeIn(vs), run_time=.15)
        self.on("b1", "4", d=-.15); self.play(FadeIn(label("−4 points", -4.5, 3.0, 54, WRONG)), run_time=.3); self.on("b1", "nothing", d=-.3); self.play(FadeIn(label("no loss", 4.5, 3.0, 54, INK)), run_time=.3)
        for w, y in (("models", 1.35), ("training", .2), ("tests", -.95)): self.on("b1", w, 1 if w == "tests" else 0, -.15); self.play(FadeIn(plate("other " + w, 0, y, 40, GOLD, GOLD), scale=1.2), run_time=.25)
        # ---- far below eight
        self.on("b1", "but", d=-.25); bye(self); d = Below(); q = label("far below 8 cards?", 0, -3.2, 50, GOLD); self.play(d.come(.3), run_time=.3); self.on("b1", "far", d=-.3); self.play(d.to("h", .35), FadeIn(q), run_time=1.6); self.close(END, .3)
