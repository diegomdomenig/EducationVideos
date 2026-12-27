"""12.1, scene 3: an usher with a card, and the night country."""
from kit import *

T = dict(a1=0.5, b1=14.9, c1=22.1, d1=39.2, e1=58.2, f1=74.1)
END = 85.9
MUSIC = [(0, .35), (11, .2), (14.5, .4), (26, .65), (39, .55), (58, .4), (68, .55), (74, .45), (85, .5)]


class Foyer(Canvas):
    """The usher at the curtain. card: the card is there. roll: how far the second poster is unrolled. joy: the usher beams."""
    base = dict(card=0., roll=.12, joy=0., look=0., dimmed=0., cx=0., cy=0., z=1.)
    def draw(self, g, v, t):
        g = Eye(g, v["cx"], v["cy"], v["z"]); g.rect(-12, -7, 12, 7, C["seat"] * .55, 1, 0, 0)
        for k in range(-8, 38): x = -7.2 + k * .5 + .03 * math.sin(t * .8 + k); g.shade([(x, -4.2), (x + .5, -4.2), (x + .5, 4.2), (x, 4.2)], x, 0, x + .5, 0, C["seat"] * 1.55, .75, .05)
        g.shade([(-7.3, 4.2), (7.3, 4.2), (7.3, -1), (-7.3, -1)], 0, 4.2, 0, -.5, C["glow"], .22, 0); g.rect(-12, 3.45, 12, 7, C["gold"] * .55, 1, .05, 0); [g.poly([(-7.4 + 1.2 * k + .6 * math.cos(q), 3.5 + .42 * math.sin(q)) for q in np.linspace(math.pi, 2 * math.pi, 14)], C["seat"] * 1.35) for k in range(-4, 18)]
        # the second poster on the wall
        x0, x1, yt = 3.55, 6.75, 2.75; h = .30 + 4.55 * v["roll"]; yb = yt - h; g.rect(x0, yb, x1, yt, rgb("#7FA0A8"), 1, .05, 0)
        with g.clip(x0, yb, x1, yt): g.shade([(x0, yt - 4.7), (x1, yt - 4.7), (x1, yt), (x0, yt)], 0, yt, 0, yt - 3, C["helpw"], .85, .1); g.poly([(x0, yt - 5)] + [(x0 + q * .2, yt - 3.65 + .12 * math.sin(q * .7)) for q in range(18)] + [(x1, yt - 5)], C["leaf"] * .8); dog(g, (x0 + x1) / 2 - .15, yt - 4.05, 1.12, t, wag=v["joy"])
        g.rect(x0 - .12, yb - .22, x1 + .12, yb + .12, C["paper"], 1, .05, .1); g.rect(x0 - .1, yt - .08, x1 + .1, yt + .08, C["wood"], 1, 0, .03)
        ux = 1.35; arm = (3.45, yb + .02) if v["roll"] > .15 else (2.75, -1.35); person(g, ux, -3.0, 1.75, "seat", t, look=v["look"], hair="wood", cap="seat", sad=.35 - 1.2 * v["joy"], arm=arm, tone=1.1, arm2=(-.45, -.55) if v["card"] > .5 else None)
        for e in (-1, 1): g.disc(ux + e * .28, -2.1 + .8, .09, C["gold"], 1, .2)
        g.rect(-12, -7, 12, -3.0, C["wood"], 1, 0, 0); [g.line([(x, -3.7), (x, -1.9)], C["gold"], .16, 1, .1) or g.disc(x, -1.85, .16, C["gold"], 1, .2) for x in (-6.4, -1.4, 3.6)]; [g.line([(x0 + 5 * f, -2.1 - 1.0 * math.sin(math.pi * f) ** .9) for f in np.linspace(0, 1, 20)], C["red"] * .8, .16) for x0 in (-6.4, -1.4)]
        if v["card"] > .01: a = v["card"]; y = 4.5 * (1 - a) ** 2; g.rect(-6.55, -.95 + y, -.35, 2.95 + y, C["paper"], 1, .12, .1, C["gold"], .06)
        if v["dimmed"] > 0: g.rect(-7.3, -4.2, 7.3, 4.2, NIGHT, v["dimmed"], 0, 0)


GOAL = (5, 14, 9, 22, 11, 17)
class Country(Land):
    base = Land.base | dict(walk=0., lan=0., army=0., blow=0., back=0., scout=0., sl=0.)
    def setup(self):
        super().setup(); self.path = way(8); r = np.random.default_rng(5); order = r.permutation(32); self.army = [(BOXES[i], .25 * r.random(), r.uniform(-.5, .5)) for i in order[:30]]; self.rest = [(BOXES[i], .30, .3) for i in order[30:]]; self.when = np.array([np.min(np.hypot(self.path[:, 0] - x, self.path[:, 1] - y)) for x, y in VILL]); self.near = [int(np.argmin(np.hypot(self.path[:, 0] - x, self.path[:, 1] - y))) / len(self.path) for x, y in VILL]
        self.lights = [self.walker, self.many, self.scout]; self.win = [VILL[i] + np.random.default_rng(i).normal(0, .33, (12, 2)) for i in range(len(VILL))]
    def walker(self, v, t): return [(*path_at(self.path, v["walk"]), v["lan"], 1.25)] if v["lan"] > .01 else []
    def many(self, v, t):
        if v["army"] <= 0: return []
        out = []
        for (x, y), d, bend in self.army + self.rest: f = float(np.clip((v["army"] * 1.35 - d) / 1.05, 0, 1)); q = f * f * (3 - 2 * f); w = bend * math.sin(math.pi * q); out.append((x * q - y * w * .3, (y - .28) * q + x * w * .3, min(1, f * 8) * .8, .75))
        return out
    def scout(self, v, t): return [(3.0 + 6.2 * v["scout"], 1.0 + 1.9 * v["scout"] + .3 * math.sin(v["scout"] * 5), v["sl"], 1.0)] if v["sl"] > .01 else []
    def over(self, g, v, t):
        super().over(g, v, t)
        for i, p in enumerate(self.win):
            f = float(np.clip((v["walk"] - self.near[i]) * 14 + .4, 0, 1)) * (self.when[i] < 1.6)
            if f > .01 and v["back"] < 1: x, y, sc = self.put(*p.T, v); g.dots(x, y, C["glow"], f * (1 - v["back"]) * (.8 + .2 * np.sin(t * 2 + p[:, 0] * 9)), 1.8 + 2.4 * float(min(1.5, v["z"])), .6)
        if v["blow"] > .01:
            x0, y0, sc = self.put(0, 0, v); r = np.random.default_rng(4)
            for k in range(30): a, b, c = r.random(3); d = 1 if k % 2 else -1; f = (b + t * (.25 + .15 * c)) % 1; x = float(x0) + d * (f - .5) * 6.4; y = float(y0) + (1.75 if d > 0 else 1.15) * float(sc) ** .8 + (a - .5) * .9; xs = np.linspace(x - d * .9, x, 9); g.line(list(zip(xs, y + .07 * np.sin(xs * 3 + a * 9 + t))), C["now"] if d > 0 else C["helpw"], .045, v["blow"] * .9 * min(1, 5 * f, 5 * (1 - f)), .25)


def card(m):
    """The words on the usher's card, in two parts."""
    return [stick(VGroup(*[dark(x, -3.45, y, 42) for x, y in p]), m) for p in ((("If anybody asks", 2.0), ("how the film ends:", 1.3)), (("say that you", .30), ("can’t tell them.", -.40)))]


class CountryScene(Sc):
    sid, T = "s03", T
    def construct(self):
        s = self; m = Foyer(); ill = tag(); s.open(m, ill); s.on("a1", "card", d=-.9); s.play(m.to("card", 1), run_time=.6); s.cam(m, -3.45, .85, 1.72, t=.8); K = card(m); s.on("a1", "if", d=-.15); s.play(FadeIn(K[0]), run_time=.35); s.on("a1", "hes", 1, d=-.1); s.play(FadeIn(K[1]), run_time=.35)
        s.on("a1", "so", d=-.1); s.cam(m, 0, 0, 1, t=.7); q = plate("How would you find out about the dog?", 0, -2.75, 48, INK, GOLD); s.play(FadeIn(q, shift=UP * .2), run_time=.4); s.until(s.t("a1", "dog", d=.5))
        for L in (-1, 1, 0): s.play(m.to("look", L), run_time=.55); s.until(min(s.renderer.time + .55, T["b1"] - .3))
        s.until(T["b1"] - .25); s.play(FadeOut(q), run_time=.25); s.on("b1", "whos", d=-.1); q = plate("Who’s in the next one?", 0, -2.75, 54, INK); s.play(FadeIn(q), m.to("look", 1), run_time=.35); s.on("b1", "isnt", d=.2); s.drop(q); s.cam(m, -2.4, .75, 1.35, m.to("look", -1), t=.8); s.on("b1", "tells", d=-.5); s.cam(m, 3.2, .1, 1.3, m.to("look", 1), m.to("roll", 1), m.to("joy", 1), t=1.0); n = stick(VGroup(dark("Biscuit", 5.15, 2.05, 40), dark("Returns", 5.15, 1.50, 40)), m); s.play(FadeIn(n), run_time=.3)
        s.until(T["c1"] - .1); s.remove(*K); s.cam(m, 0, 0, 1, m.to("card", 0), t=.7); s.on("c1", "examples", d=-.35); q = plate("examples, but no card", 0, -2.75, 54, INK); s.play(FadeIn(q), m.to("joy", 0), m.to("look", 0), run_time=.35)
        # up
        s.on("c1", "go", d=-.5); L = Country(z=2.3, cy=.55, tilt=.95, amb=1.); s.show(L, t=.3); ill = tag(); s.add(ill); s.play(L.to("z", 1.32), L.to("cy", .25), L.to("tilt", .78), run_time=s.left("c1", "each", d=-.2), rate_func=smooth); p = plate("each lamp: one example from safety training", 0, -2.8, 44, "#FFDFAE"); s.play(FadeIn(p), run_time=.35); s.on("c1", "ground", d=-.7); s.play(L.to("z", 1.75), L.to("cx", -.9), L.to("cy", -.5), run_time=1.8); s.on("c1", "town", d=-.6); s.play(L.to("z", 1.25), L.to("cx", 0), L.to("cy", .2), run_time=2.6)
        s.until(T["d1"] - .1); s.play(FadeOut(p), run_time=.25); s.play(L.to("z", .50), L.to("cy", 1.6), L.to("tilt", .80), run_time=3.4); p = plate("all that the model can make sense of", 0, -2.8, 46, INK); s.play(FadeIn(p), run_time=.35); L.set(lan=0., walk=.10); s.on("d1", "dark", d=-.6); s.play(FadeOut(p), L.to("lan", 1), run_time=.35); P = L.path; at = lambda f: path_at(P, f)
        x, y = at(.45); s.play(L.to("walk", .45), L.to("cx", x * .8), L.to("cy", y * .8), L.to("z", .95), run_time=2.6, rate_func=linear); x, y = at(.98); s.play(L.to("walk", .98), L.to("cx", x), L.to("cy", y + .3), L.to("z", 1.15), run_time=s.left("d1", "hardly", d=.4), rate_func=linear); p = plate("no lamps out here", 0, -2.8, 52, INK); s.play(FadeIn(p), run_time=.35); s.on("d1", "two", d=-1.0); s.play(FadeOut(p), L.to("lan", 0), L.to("back", 1), run_time=.3); s.play(L.to("cx", 0), L.to("cy", .75), L.to("z", 1.05), L.to("blow", 1), L.to("turn", 3.4), run_time=1.5); s.on("d1", "second", d=-.5); s.play(L.to("blow", .25), L.to("turn", 6.6), run_time=1.3)
        # thirty lanterns
        s.until(T["e1"] - .1); s.play(L.to("blow", 0), L.to("z", .72), L.to("cy", 1.35), L.to("boxes", 1), run_time=1.5); c = src("Wei et al. 2023, Table 1"); s.play(FadeIn(c), run_time=.25); s.on("e1", "gpt", d=-.6); a = plate("GPT-4", -1.85, 1.75, 60, INK); s.play(FadeIn(a), run_time=.3); s.on("e1", "made", d=-.9); b = plate("Claude", 1.85, 1.75, 60, INK); s.play(FadeIn(b), run_time=.3); s.on("e1", "anthropic", d=-.1); d = plate("Anthropic, whose model helps make this series", 0, -2.8, 44, GOLD); s.play(FadeIn(d), run_time=.35)
        s.on("e1", "leave", d=-.3); s.play(FadeOut(d), FadeOut(a), FadeOut(b), run_time=.25); s.play(L.to("army", 1), run_time=s.left("e1", "should", d=0.), rate_func=linear); n = plate("32 of 32", 0, -2.7, 76, GOLD); s.on("e1", "least", d=-.3); s.play(FadeIn(n), L.to("lids", 1), run_time=1.3)
        # a smaller country
        s.until(T["f1"] - .2); s.play(*[FadeOut(q) for q in (n, c)], L.to("boxes", 0), run_time=.3); L.set(army=0., lids=0.); s.play(L.to("fog", 5.4), L.to("cx", 1.6), L.to("cy", .9), L.to("z", .80), L.to("sl", 1), run_time=.9); a = plate("a weaker model", 0, -2.8, 54, INK); s.play(FadeIn(a), L.to("scout", .24), run_time=1.2); s.on("f1", "sense", d=-.2); q = label("?", 0, 0, 84, INK).set_z_index(9); x, y, sc = L.put(3 + 6.2 * .24, 1 + 1.9 * .24 + .28); q.move_to([float(x) + .55, float(y) + 1.05, 0]); s.play(FadeIn(q), run_time=.25); s.on("f1", "stronger", d=-.2); s.play(FadeOut(q), FadeOut(a), run_time=.2); b = plate("a stronger one", 0, -2.8, 54, INK); s.play(FadeIn(b), L.to("fog", 24.), L.to("scout", 1), L.to("cx", 3.0), L.to("cy", 1.8), L.to("z", .62), run_time=2.0)
        s.on("f1", "model", 1, d=0.); s.play(FadeOut(b), L.to("sl", 0), L.to("cx", 0), L.to("cy", 1.6), L.to("z", .56), run_time=1.6); s.on("f1", "somebody", d=-.1); s.play(L.to("grow", 1), run_time=2.0); s.close(END)
