"""10.4, scene 8: the notes. Sixteen blocks are the 16 GB of weights of 10.1. The basket's growth is a picture, not a measurement."""
from kit import *

T = dict(a1=0.4, b1=10.6, b2=22.7)
END = 35.0
MUSIC = [(0, 0.6), (9, 0.5), (12, 0.5), (24, 0.7), (31, 0.4), (35, 0.3)]


class Carry(Canvas):
    """The narrow door. ph: trips so far. five: light of the four rivers beside the first. grow: height of the basket, 0 to 1 (as tall as sixteen blocks). jam: it stands in the door."""
    base = dict(ph=0., five=0., grow=0., jam=0.); W, GAP, PX = -.75, .85, -6.75
    def draw(self, g, v, t):
        gr, jam = v["grow"], v["jam"]; q = v["ph"] % 1; run = 1 - min(1, gr * 5)
        # ---- the tower behind the door
        h = float(np.clip((q - .30) / .65, 0, 1)) * run; f = np.exp(-((h * 5 - np.arange(5) - .5) / .5) ** 2) * (0 < h < 1); xs = [2.1, 3.0, 3.9, 4.8, 5.7]; tower(g, (1.3, -2.5, 6.6, 2.95), t, 5, 1 - .45 * jam, (), flash=np.clip(f, 0, 1), feet=.3)
        for k, x in enumerate(xs): river(g, x, -2.8, -2.8 + 6. * h, .22, t, 1. if k == 0 else v["five"], k)
        # ---- the pantry: sixteen blocks, always
        blocks(g, self.PX, -3.1, 2.1, 6.2, 16, 1., t, cols=2)
        hb = 1.1 + 5.1 * gr; bw = 1.75; bx, by = -4.25, -3.1
        if run > .01:
            for k in range(8):
                u = float(np.clip((q * 2.2 - k * .09) / .55, 0, 1)); a = np.sin(np.pi * u) ** .4 * run if 0 < u < 1 else 0
                if a > .01: x = -4.9 + 5.9 * u; y = (-2.6 + .72 * k) * (1 - ease(0, .55, u)); g.rect(x - .5, y - .3, x + .5, y + .3, C["grey"] * .8, a, .15, .06)
            u = float(np.clip((q * 2.2 - .75) / .7, 0, 1)); a = np.sin(np.pi * u) ** .4 * run if 0 < u < 1 else 0
            if a > .01: x = bx + 4.6 * u; basket(g, x, by + (-.55 - by) * ease(0, .5, u), bw, 1.1, a, t, 5, 5, .3)
        x = bx + (self.W - .16 - bw - bx) * jam + .05 * np.sin(t * 23) * (jam > .97); y = by; basket(g, x, y, bw, hb, 1., t, int(5 + 24 * gr), 5, .25 + .1 * np.sin(t * 2))
        for a, b in ((-4.4, -self.GAP), (self.GAP, 4.4)): g.rect(self.W - .16, a, self.W + .16, b, C["slate"] * .8, 1, 0, .02, C["edge"], .02)
        lit = C["gold"] + (C["red"] - C["gold"]) * jam
        for s in (-1, 1): g.rect(self.W - .19, s * self.GAP - .05, self.W + .19, s * self.GAP + .05, lit, 1, .7 + jam, .02)


class Near(Canvas):
    """The basket from close up: a key and a value for every word of the conversation, and more keep coming."""
    base = dict(n=0.)
    def draw(self, g, v, t):
        nx, ny = 11, 6
        for k in range(min(nx * ny, int(np.ceil(v["n"])))): i, j = k % nx, k // nx; w = 1.18; hot = float(np.clip(1 - (v["n"] - k) / 5, 0, 1)); notes(g, -6.75 + (i + .5) * 13.5 / nx, 2.35 - j * 1.02, .84, w, min(1., v["n"] - k), max(hot, .5 + .5 * np.sin(t * 2.2 - i * .6 - j) - .3), t, k)


class CarryScene(Sc):
    sid, T = "s08", T
    def construct(self):
        b = Behind(done=9.); ink = sheet_of(lambda e: "ink"); pen = sheet_of(lambda e: "pencil"); g = [j for j, e in enumerate(WORDS) if e[2] == "guess"]; own = [j for j in range(37) if j not in g]; self.play(b.come(.3), *[FadeIn(pen[j]) for j in g], *[FadeIn(ink[j]) for j in own], run_time=.35); s = src("Leviathan et al. 2022, Figure 1"); self.play(FadeIn(s), run_time=.2)
        self.on("a1", "37", d=-.2); n1 = label("37 tokens", -5.1, -3.3, 44, INK); self.play(FadeIn(n1), run_time=.3); self.on("a1", "9", d=-.2); n2 = label("9 trips", 4.9, -3.3, 46, GOLD); b.set(done=0.); self.play(FadeIn(n2), b.to("done", 9), run_time=.7); self.on("a1", "suggestions", d=-.4); self.play(LaggedStart(*[Wiggle(pen[j], scale_value=1.06, rotation_angle=.012 * TAU) for j in g[::3]], lag_ratio=.05), run_time=1.3)
        self.on("a1", "keeps", d=-.1); self.play(LaggedStart(*[AnimationGroup(FadeOut(pen[j]), FadeIn(ink[j])) if j in g else bump(ink[j]) for j in range(37)], lag_ratio=.06), run_time=1.9)
        # ---- the notes come along
        self.until(T["b1"] - .3); bye(self); m = Carry(); self.play(m.come(.3), run_time=.35); w = plate("weights", -5.7, 3.45, 40, "#C9CEDA"); self.play(m.to("ph", .12), FadeIn(w), run_time=.3, rate_func=linear); self.play(m.to("ph", .95), run_time=self.left("b1", "notes", d=-.1), rate_func=linear)
        bye(self); c = Near(); y = label("your notes", 0, 3.35, 60, INK); self.play(c.come(.2), FadeIn(y), c.to("n", 8), run_time=.4, rate_func=linear); K = VGroup(label("keys", -2.6, -3.55, 60, TEALTEXT), label("values", 2.6, -3.55, 60, VIOLET)); self.play(c.to("n", 18), run_time=max(.2, self.left("b1", "keys", d=-.15)), rate_func=linear); self.play(FadeIn(K[0]), c.to("n", 24), run_time=.35, rate_func=linear); self.play(FadeIn(K[1]), c.to("n", 30), run_time=.35, rate_func=linear); self.play(c.to("n", 66), run_time=self.left("b1", "five", d=-.55), rate_func=linear)
        bye(self); m = Carry(ph=1.1); w = plate("weights", -5.7, 3.45, 40, "#C9CEDA"); l = says("your notes", -4.35, -3.55, 38, TEALTEXT); five = label("five words, one basket", 3.95, 3.45, 40, INK); m.set(five=1.); self.play(m.come(.2), FadeIn(w), FadeIn(l), FadeIn(five), m.to("ph", 1.22), run_time=.35, rate_func=linear); self.play(m.to("ph", 2), run_time=1.7, rate_func=linear); self.play(m.to("ph", 2.97), run_time=max(.5, T["b2"] - .1 - self.renderer.time), rate_func=linear)
        self.on("b2", "smaller", d=-.5); il = tag(); self.play(FadeOut(five), FadeOut(l), m.to("grow", .06), run_time=.35); self.play(FadeIn(il), m.to("grow", .12), run_time=.4); self.play(m.to("grow", 1), run_time=self.left("b2", "word", d=.1), rate_func=linear); self.play(m.to("jam", 1), run_time=.6, rate_func=rush_into); self.on("b2", "smaller", 1, -.2); q = label("smaller notes?", 3.95, .1, 48, GOLD); self.play(FadeIn(q), run_time=.35)
        self.until(END - 3.7); bye(self); endcard(self, "Shrinking the Memory", END)
