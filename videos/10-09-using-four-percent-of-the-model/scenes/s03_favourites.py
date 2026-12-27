"""10.9, scene 3: the collapse. data/heatmap.npz, an illustration with two rules put in by us (experiments/experts.py). Quote: Shazeer et al. 2017, section 4."""
from kit import *

T = dict(a1=0.5, a2=14.5, b1=34.1, b2=49.1, c1=56.6)
END = 71.0
MUSIC = [(0, .4), (13, .5), (25, .3), (28.5, .3), (30, .9), (35, .7), (37, .4), (52, .6), (60, .4), (68, .5)]


class Loop(Canvas):
    """More words, more practice, a better score, more words. Left the ring, right the shares of all sixteen experts. step: training step. ring: how much of the ring is there."""
    base = dict(step=0., ring=0.); CX, CY, R = -3.4, .1, 2.35
    def draw(self, g, v, t):
        s = v["step"]; L = at(LOADS, s); hot = float(np.clip(L[WIN] / .5, .15, 1)); a = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi * v["ring"], 120)
        if v["ring"] > .01: g.line([(self.CX + self.R * np.cos(z), self.CY + self.R * np.sin(z)) for z in a], C["gold"], .06 + .16 * hot, .8, .3 + .5 * hot); k = int(10 + 30 * hot); p = np.pi / 2 - ((np.arange(k) / k + t * (.10 + .22 * hot)) % 1) * 2 * np.pi * v["ring"]; g.dots(self.CX + self.R * np.cos(p), self.CY + self.R * np.sin(p), C["hot"], 1., 5, 1.)
        x0, x1, y0, u = .75, 6.85, -2.7, 11.6; w = (x1 - x0) / 16
        for e in range(16): x = x0 + (e + .5) * w; me = e == WIN; g.rect(x - w * .38, y0, x + w * .38, y0 + max(.03, L[e] * u), C["gold"] * .97 if me else C["ink"] * .8, 1, .6 if me else .15, .04)
        g.line([(x0, y0 - .03), (x1, y0 - .03)], C["edge"], .05)


class Doors14(Canvas):
    """Sixteen rooms, two of them blazing."""
    def draw(self, g, v, t):
        r = np.random.default_rng(3)
        for e in range(16):
            i, j = e // 8, e % 8; x, y = -6.05 + j * 1.73, 1.05 - i * 3.55; on = e in (4, 13); room(g, (x - .78, y - 1.55, x + .78, y + 1.6), 4, 8, changing(t + e, 8, 4, .8, .5, e) if on else r.random((8, 4)) * .10, 1., 1. if on else .75, t, 1. * on)


class Knob(Canvas):
    """The shares at step 299 when practice counts for a lot (left) and for less (right). Both computed by the same script."""
    base = dict(up=0.)
    def draw(self, g, v, t):
        for x0, L in ((-6.7, LOADS[299]), (.7, LESS)):
            w = 6. / 16; g.line([(x0, -2.45), (x0 + 6, -2.45)], C["edge"], .05)
            for e in range(16): x = x0 + (e + .5) * w; g.rect(x - w * .38, -2.4, x + w * .38, -2.4 + max(.03, L[e] * 9.2 * v["up"]), C["gold"] if L[e] > .3 else C["ink"] * .88, 1, .35, .04)
LESS = HEAT["less"].astype(float)


class Paper(Canvas):
    base = dict(mark=0.)
    def draw(self, g, v, t):
        g.rect(-6.3, -4.6, 6.5, 3.55, rgb("#0A0B10"), .6, 0, .02); g.rect(-6.45, -4.6, 6.35, 3.7, rgb(PAPER), 1, 0, .02)
        for k in range(10): g.line([(-5.7, -1.35 - k * .34), (5.6 if k % 4 != 3 else 2.2, -1.35 - k * .34)], rgb("#9A9484"), .10, .75)
        g.rect(-2.42, .18, -2.42 + 6.2 * v["mark"], .92, rgb("#F2C94C"), .85, 0, .04)


class FavouritesScene(Sc):
    sid, T = "s03", T
    def construct(self):
        m = HeatMap(born=0., bars=0.); N = named_map(m); il = tag(); r = Router(n=0., up=.5)
        self.play(r.come(.2), run_time=.3); self.on("a1", "random", d=-.3); self.play(r.to("n", 1), run_time=.6); self.play(r.to("n", 2), run_time=.6); self.play(r.to("n", 3), run_time=.6); self.on("a1", "together", d=.2); bye(self); self.play(m.come(.2), FadeIn(il), run_time=.3); self.play(FadeIn(N[0]), m.to("born", 1), run_time=2.2, rate_func=linear); self.play(FadeIn(N[1:]), m.to("bars", 1), run_time=.6); self.on("a1", "bright", d=-.2); self.play(m.to("step", 2), run_time=1.4)
        self.on("a2", "simulation", d=-.2); br = plate("each expert's share", 2.9, 3.4, 30, INK); self.play(FadeIn(br), run_time=.25); self.on("a2", "expert", d=-.2); a = plate("1 · practice makes an expert better", .8, .2, 42, INK); self.play(FadeOut(br), FadeIn(a), run_time=.3); self.on("a2", "router", d=-.2); b = plate("2 · the router leans towards better ones", .8, -1.0, 42, INK); self.play(FadeIn(b), run_time=.3); self.on("a2", "think", d=-.6); self.play(FadeOut(VGroup(a, b)), run_time=.3)
        self.until(self.t("a2", "while", d=3.2)); self.play(m.to("step", 32), run_time=1.5, rate_func=linear); self.play(m.to("step", 110), m.to("two", 1), run_time=3.1, rate_func=smooth)
        # ---- back, and slowly
        self.until(T["b1"]); self.play(m.to("step", 0), m.to("two", 0), run_time=1.3); self.on("b1", "this", d=-.1); self.play(m.to("hero", 1), m.to("one", 1), run_time=.8); self.play(m.to("step", 14), run_time=self.left("b1", "luck", d=.5), rate_func=linear)
        bye(self); p = Loop(step=14.); il = tag(); ln = label("one bar per expert", 3.8, -3.25, 32, SOFT); L = VGroup(plate("more words", p.CX, p.CY + p.R, 38, INK), plate("more practice", p.CX + 2.0, p.CY - 1.15, 38, INK), plate("higher score", p.CX - 2.0, p.CY - 1.15, 38, INK)); self.play(p.come(.2), FadeIn(il), FadeIn(ln), FadeIn(L[0]), run_time=.3); self.on("b1", "practice", d=-.3); self.play(p.to("ring", .4), FadeIn(L[1]), p.to("step", 20), run_time=.5); self.on("b1", "better", 1, -.2); self.play(p.to("ring", .7), FadeIn(L[2]), p.to("step", 26), run_time=.5); self.on("b1", "sent", d=-.1); self.play(p.to("ring", 1), p.to("step", 34), run_time=.6); self.play(p.to("step", 90), run_time=self.left("b1", "improve", d=.2), rate_func=linear)
        self.until(T["b2"] - .2); bye(self, .2); d = Doors14(); self.play(d.come(.2), run_time=.25); self.on("b2", "paid", d=-.1); q = plate("14 paid for, hardly trained", 0, -.72, 50, WRONG); self.play(FadeIn(q), run_time=.3)
        self.until(T["c1"] - .25); bye(self, .2); k = Knob(up=.35); il = tag(); x = VGroup(label("practice counts for a lot", -3.7, 3.25, 38, GOLD), label("practice counts for less", 3.7, 3.25, 38, INK), label("16 experts", -3.7, -3.05, 30, SOFT), label("16 experts", 3.7, -3.05, 30, SOFT)); self.play(k.come(.2), FadeIn(il), FadeIn(x), k.to("up", .6), run_time=.3); self.play(k.to("up", 1), run_time=.8)
        self.on("c1", "but", d=-.1); bye(self, .2); q = Paper(); s = plate("Shazeer et al., Google, 2017 · section 4", 2.9, -3.45, 26, SOFT); ink = VGroup(says("“This imbalance is", -5.7, 1.55, 60, PENCIL), says("self-reinforcing", -2.3, .38, 64, PENCIL), says("…”", 4.2, .38, 60, PENCIL)); self.play(q.come(.25), FadeIn(ink), FadeIn(s), run_time=.35); self.on("c1", "self", d=-.2); self.play(q.to("mark", 1), run_time=.8); self.close(END, .3)
