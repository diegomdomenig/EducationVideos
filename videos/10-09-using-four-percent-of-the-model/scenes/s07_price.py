"""10.9, scene 7: the price. File size: the published index of Kimi K3, 1.56 trillion bytes; a chip holds 80 billion (H100). 295 people: 4.4 and 10.1. 16 x 295 / 896 = 5.3 words for each room. DeepSeekMoE 16B: Dai et al. 2024."""
from kit import *

T = dict(a1=0.5, b1=15.7, b2=26.2, c1=34.7)
END = 52.7
MUSIC = [(0, .5), (8, .4), (16, .6), (24, .5), (30, .8), (36, .4), (44, .5), (50, .4)]
FILES, CHIP = 1561., 80.; assert int(np.ceil(FILES / CHIP)) == 20
VIS = 13; MEAN = 295 * PICK / ROOMS; assert round(MEAN) == 5 and round(295 / MEAN) == 56
_g = np.random.default_rng(8); NEAR = np.array([5, 6, 4, 5, 7, 5, 3, 6, 5, 4, 6, 5, 7]); assert abs(NEAR.mean() - MEAN) < .1


class Chips(Canvas):
    """Twenty chips, each with room for 80 billion bytes, filled one after another by the files."""
    base = dict(gb=0., names=0.)
    def draw(self, g, v, t):
        for k in range(20):
            x, y = -5.72 + (k % 7) * 1.9 + (.95 if k >= 14 else 0), 2.15 - (k // 7) * 2.35; f = float(np.clip(v["gb"] / CHIP - k, 0, 1)); g.rect(x - .86, y - 1.05, x + .86, y + 1.05, C["panel"], 1, 0, .12, C["edge"], .035); g.rect(x - .32, y - .42, x + .32, y + .42, C["dark"], 1, 0, .06, C["edge"], .02)
            tw = np.clip(.45 + .4 * np.sin(t * 3 + 9 * order(6, 4) + k), 0, 1)[..., None]; g.tiles(C["idle"] + (C["hot"] * .8 - C["idle"]) * tw * f * .5, (x - .28, y - .38, x + .28, y + .38), .25, 1.)
            for s in (-1, 1):
                for i in range(4): a, b = y - .92 + i * .47, y - .92 + i * .47 + .40; q = float(np.clip(f * 4 - i, 0, 1)); x0, x1 = sorted((x + s * .42, x + s * .78)); g.rect(x0, a, x1, b, C["idle"], 1, 0, .04); g.rect(x0, a, x0 + (x1 - x0) * q, b, C["grey"] * (.92 + .06 * np.sin(t * 2 + k + i)), 1, .3, .04)


class Crowd(Canvas):
    """go 0: 295 rivers' words stand together below; 1: each has gone to a room, about five at every door in view. full: from five to 295 at every door."""
    base = dict(go=0., full=0.); NX, NY = 9, 33; TOP = 1.35
    def spot(self, d, k): x0 = -6.6 + d * 1.1; return x0 + (k % self.NX - 4) * .098, self.TOP - .22 - (k // self.NX) * .142
    def draw(self, g, v, t):
        op = float(ease(.4, 1, v["go"]))
        for d in range(VIS): x = -6.6 + d * 1.1; room(g, (x - .49, self.TOP, x + .49, 3.5), 3, 7, changing(t + d, 7, 3, .9, .5, 11 * d), op, 1., t, op, False)
        if v["full"] < .001:
            r = np.random.default_rng(3); n = 295; home = np.stack([r.normal(0, 2.3, n), -2.15 + r.normal(0, .55, n)], 1); own = np.repeat(np.arange(VIS), NEAR); goal = np.stack([np.where(r.random(n) < .5, -1, 1) * r.uniform(8, 11, n), r.uniform(-1.5, 1.2, n)], 1)
            for d in range(VIS):
                for k in range(NEAR[d]): goal[int(np.sum(NEAR[:d])) + k] = (-6.6 + d * 1.1 + (k % 2 - .5) * .42, self.TOP - .42 - (k // 2) * .44)
            u = ease(0, 1, np.clip(v["go"] * 1.6 - r.random(n) * .6, 0, 1))[:, None]; p = home * (1 - u) + goal * u + .04 * np.stack([np.sin(t * 2 + r.random(n) * 6), np.cos(t * 2.3 + r.random(n) * 6)], 1) * (1 - u); m = len(own); g.dots(p[:, 0], p[:, 1], C["blue"], 1., 9, .8); g.dots(p[:, 0], p[:, 1], C["foam"], 1., 3.6, .3)
            for q, a in zip(p[:m], u[:m, 0]): g.disc(*q, .15, C["blue"], a, .6); g.disc(*q, .065, C["foam"], a)
        else:
            xs, ys = [], []
            for d in range(VIS): n = int(NEAR[d] + (295 - NEAR[d]) * v["full"]); k = np.arange(n); a, b = self.spot(d, k); xs.append(a + .01 * np.sin(t * 3 + k)); ys.append(b)
            g.dots(np.concatenate(xs), np.concatenate(ys), C["blue"] * .7 + C["foam"] * .3, 1., 5.2, .7)


class Ordinary(Canvas):
    """One ordinary room of 2.8 trillion weights, everything in use, drawn with a dashed line because nobody has built it."""
    base = dict(on=0.)
    def draw(self, g, v, t):
        b = (-6.3, -2.6, 6.3, 2.3); q = order(24, 62); tw = (.16 + .20 * v["on"]) * (.7 + .3 * np.sin(t * 2.2 + 30 * q)); g.tiles(C["win"] * .6 + (C["gold"] - C["win"] * .6) * tw[..., None], b, .25, 1.); p = [(b[0] - .15, b[1] - .15), (b[2] + .15, b[1] - .15), (b[2] + .15, b[3] + .15), (b[0] - .15, b[3] + .15)]; g.line(p, C["ink"], .05, 1, .2, True, [.28, .2])


class Compare(Canvas):
    """Weights above, arithmetic below; the ordinary model is one unit wide in the lower pair. dy: the upper pair stands in the middle until the lower one comes."""
    base = dict(w=0., o=0., s=0., dy=1.); X0, U, DY, H = -3.1, .61, -1.75, .52
    def draw(self, g, v, t):
        d = self.DY * v["dy"]
        for y, q, c, k in ((2.15 + d, 16, C["gold"], v["w"]), (.95 + d, 7, C["grey"], v["o"]), (-1.55, 16 * .4, C["gold"], v["s"]), (-2.75, 16, C["grey"], v["s"])):
            if k > .003: g.rect(self.X0, y - self.H, self.X0 + q * self.U * k, y + self.H, c * (.95 + .04 * np.sin(t * 2 + y)), 1, .35, .08)
        g.line([(self.X0, 2.8 + d), (self.X0, .3 + d)], C["edge"], .06); g.line([(self.X0, -.9), (self.X0, -3.4)], C["edge"], .06, v["s"])


class PriceScene(Sc):
    sid, T = "s07", T
    def construct(self):
        f = Facade(head=92., word=31.); s = src("Kimi K3 · open rooms: illustration"); self.play(f.come(.2), FadeIn(s), run_time=.3); q = plate("96% dark, so 96% free?", 0, .3, 76, INK); self.on("a1", "96", d=-.1); self.play(FadeIn(q), run_time=.3); self.on("a1", "because", d=-.2); self.play(FadeOut(q), run_time=.2)
        for w in range(32, 37): f.set(word=float(w), head=0.); self.play(f.to("head", 92), run_time=max(.3, (self.t("a1", "kept", d=-.6) - self.renderer.time) / (37 - w)), rate_func=linear)
        self.on("a1", "kept", d=-.3); q = plate("all kept ready", 0, .3, 76, GOLD); self.play(FadeIn(q), run_time=.3); self.until(self.t("a1", "published", d=-.4)); bye(self, .25); m = Chips(); s = src("Kimi K3, published files: 1.56 trillion bytes · chip: H100, 80 billion bytes"); self.play(m.come(.2), FadeIn(s), run_time=.25); self.play(m.to("gb", FILES), run_time=self.left("a1", "20", d=.1), rate_func=linear); q = plate("20 chips, just to hold it", 0, -.2, 62, INK); self.play(FadeIn(q), run_time=.3)
        self.until(T["b1"] - .25); bye(self, .2); e = Engine(people=295., notes=0., page=0., stay=0., pace=.42); n = plate("295 people, one trip", 0, 3.42, 44, INK); E_ = ends(e); self.play(e.come(.2), FadeIn(n), FadeIn(E_), run_time=.3); self.on("b1", "here", d=-.25); bye(self, .25)
        m = Crowd(); s = src("16 of 896 rooms for each word: 295 × 16 ÷ 896 = 5.3 · 13 of the rooms are shown"); self.play(m.come(.2), FadeIn(s), run_time=.3); self.on("b1", "scatter", d=-.3); self.play(m.to("go", 1), run_time=2.0); l = label("about 5 in each room", 0, -1.9, 72, INK); self.on("b1", "five", d=-.3); self.play(FadeIn(l), run_time=.3)
        self.on("b2", "crowd", d=-.2); self.play(FadeOut(l), run_time=.2); m.set(full=.002); self.play(m.to("full", 1), run_time=self.left("b2", "56", d=0), rate_func=rate_functions.ease_in_quad); q = plate("56 × as many people", 0, -1.2, 80, GOLD); self.play(FadeIn(q), run_time=.3)
        # ---- an ordinary one?
        self.until(T["c1"] - .25); bye(self, .2); m = Ordinary(); l = label("an ordinary model, 2.8 trillion weights", 0, 2.95, 44, INK); self.play(m.come(.2), FadeIn(l), run_time=.3); self.on("c1", "better", d=-.2); self.play(m.to("on", 1), run_time=.4); self.on("c1", "probably", d=-.1); q = plate("better? probably", 0, .4, 72, INK); self.play(FadeIn(q), run_time=.3); self.on("c1", "nobody", d=-.1); q2 = plate("never built, as far as we know", 0, -1.2, 50, GREY); self.play(m.to("on", 0), FadeIn(q2), run_time=.4)
        self.on("c1", "2024", d=0); bye(self, .25); m = Compare(w=.25); s = src("DeepSeekMoE 16B and Llama 2 7B, Dai et al. 2024 · trained on different texts"); D = DOWN * 1.75; h = VGroup(says("weights", -6.8, 3.05, 50, SOFT).shift(D), says("arithmetic per word", -6.8, -.7, 50, SOFT)); nm = VGroup(says("experts", -6.8, 1.96, 58, GOLD).shift(D), says("ordinary", -6.8, .76, 58, INK).shift(D), says("experts", -6.8, -1.74, 58, GOLD), says("ordinary", -6.8, -2.94, 58, INK)); self.play(m.come(.2), m.to("w", .4), FadeIn(s), FadeIn(h[0]), FadeIn(nm[:2]), run_time=.35)
        self.play(m.to("w", 1), run_time=self.left("c1", "16", d=.1)); a = label("16 billion", 4.6, 1.94, 60, "#0E1017").shift(D); self.play(FadeIn(a), run_time=.2); self.on("c1", "ordinary", 1, -.2); self.play(m.to("o", 1), run_time=.5); b = says("7 billion, as good", 1.4, .76, 48, INK).shift(D); self.on("c1", "seven", d=-.1); self.play(FadeIn(b), run_time=.2); self.on("c1", "but", 1, -.3); self.play(m.to("dy", 0), VGroup(a, b, h[0], nm[0], nm[1]).animate.shift(-D), run_time=.45); self.play(FadeIn(h[1]), FadeIn(nm[2:]), m.to("s", 1), run_time=.6); c = says("40%", 1.05, -1.82, 84, GOLD); self.on("c1", "40", d=-.1); self.play(FadeIn(c), run_time=.3); self.close(END, .3)
