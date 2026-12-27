"""11.3, scene 3: the bet, checked on the real results of Chiang et al. 2024, Figure 2."""
from kit import *
from s04_net import Pair

T = dict(a1=0.4, a2=17.8, b1=25.1, c1=32.6, c2=44.6)
END = 51.8
MUSIC = [(0, .45), (18, .3), (25, .5), (30, .7), (33, .55), (44, .7), (50, .4)]
TB = SUMS["table"]; P_, B_ = np.array(TB["share"], float), np.array(TB["battles"]); PL = np.array(TB["place"], float); NM = TB["names"]
HID = [(NM.index(a), NM.index(b), p, q) for a, b, _, p, q in SUMS["one pair hidden"]["list"]]; HID = sorted(HID, key=lambda h: -h[3])
CELL = .60; GX, GY = -6.65, 3.6


class Grid(Pic):
    """The table of twelve by twelve, warm where the row's model wins. on: it fills. hot: light on one tile."""
    base = dict(dim=.45, on=0., hot=0.)
    def draw(self, g, v, t):
        g.rect(GX - .14, GY - 12 * CELL - .14, GX + 12 * CELL + .14, GY + .14, C["soot"], .85, 0, .12, C["brass"] * .8, .05, 1)
        for i in range(12):
            for j in range(12):
                f = CL(v["on"] * 1.6 - (i + j) / 22 * .6)
                if f <= .01: continue
                x, y = GX + (j + .5) * CELL, GY - (i + .5) * CELL; q = CL((P_[i, j] - .12) / .72) if i != j else 0; col = mixc(rgb("#4A2030"), C["copper"], min(1, q * 2)) if q < .5 else mixc(C["copper"], C["cream"], min(1, q * 2 - 1)); h = .27 * f; g.rect(x - h, y - h, x + h, y + h, C["soot"] if i == j else col * (.94 + .06 * math.sin(t * 2 + i * 1.3 + j)), 1 - (.45 * v["hot"]), .22 * max(0, q - .4), .06)
        if v["hot"] > .01: f = v["hot"]; h = .27 + .10 * f; x, y = GX + 1.5 * CELL, GY - .5 * CELL; g.rect(x - h, y - h, x + h, y + h, C["cream"], f, .8, .08, C["gold"], .09, f)


class Bars(Pic):
    """Three results, one below the other. The third is behind a curtain. b0, b1: the bars; third: the third row is there; up: its curtain opens."""
    base = dict(dim=.40, b0=0., b1=0., third=0., up=0.); X0, X1 = -6.6, 3.6; ROW = (2.0, .02, -2.6)
    def bar(self, g, y, f, share, col, h=.42): g.rect(self.X0, y - h, self.X1, y + h, C["soot"], .85, 0, .12, C["brass"] * .6, .035, 1); g.rect(self.X0, y - h, self.X0 + (self.X1 - self.X0) * share * f, y + h, col, 1, .45, .12); g.rect(self.X0 + .06, y + h * .35, self.X0 + max(.1, (self.X1 - self.X0) * share * f - .06), y + h * .75, C["hot"], .28, 0, .08)
    def draw(self, g, v, t):
        if v["b0"] > .01: self.bar(g, self.ROW[0], v["b0"], .68, C["amber"])
        if v["b1"] > .01: self.bar(g, self.ROW[1], v["b1"], .59, C["amber"])
        if v["third"] > .01: self.bar(g, self.ROW[2], v["up"] ** .5, .76, C["gold"], .62); y = self.ROW[2]; drapes(g, self.X0 - .1, 6.75, y - .82, y + .82, v["up"], t, v["third"], 13)


class Pairs(Pic):
    """Twenty-one pairs, one row each: a ring for the prediction, gold for what was seen. go: how many have had their curtain opened."""
    base = dict(dim=.55, go=0.)
    @staticmethod
    def X(s): return -6.1 + (s - .47) / .32 * 12.4
    @staticmethod
    def Y(r): return 3.05 - r * .285
    def draw(self, g, v, t):
        for s in (.5, .6, .7): g.line([(self.X(s), -2.95), (self.X(s), 3.3)], C["brass"], .03, .45, 0, dash=[.12, .14])
        g.line([(-6.7, -2.95), (6.7, -2.95)], C["brass"], .06)
        for r, (_, _, pr, se) in enumerate(HID):
            u = CL(v["go"] - r)
            if u <= 0: continue
            x, z, y = self.X(pr), self.X(se), self.Y(r); f = sm(.45, .9, u); g.line([(x, y), (x + (z - x) * f, y)], C["amber"], .10, .8, .3)
            if u < .95: drapes(g, z - .55, z + .55, y - .22, y + .22, sm(.4, .9, u), t, 1 - sm(.8, .95, u), 4, False)
            if f > 0: spark(g, z, y, .125, f, C["gold"])
            g.disc(x, y, .155, C["cream"], min(1, 4 * u), .3, .055)


class Line12(Pic):
    """The same twelve models on one rail. link: a detour through the others for a pair that never met."""
    base = dict(dim=.25, go=0., link=0.)
    def draw(self, g, v, t):
        y0 = -.7; rail(g, y0, t); X = -6.0 + (PL - PL.min()) / np.ptp(PL) * 12.; r = np.random.default_rng(3); start = np.linspace(-6, 6, 12)[r.permutation(12)]; up = r.uniform(1.9, 3.3, 12) * np.array([1, -.75] * 6); e = np.array([sm(k * .03, k * .03 + .6, v["go"]) for k in range(12)]); x, y = start + (X - start) * e, y0 + up * (1 - e)
        if v["link"] > .01:
            a, b = 1, 9; s = np.linspace(0, 1, 50); m = int(2 + 48 * v["link"])
            for k in (2, 5, 8):
                for p, z in ((a, k), (k, b)): h = 1.1 + .62 * abs(x[p] - x[z]) * .5; g.line(list(zip(x[p] + (x[z] - x[p]) * s[:m], y0 + .35 + h * np.sin(np.pi * s[:m]))), C["amber"], .10, .9, .6)
            g.line(list(zip(x[a] + (x[b] - x[a]) * s, y0 - .5 - 2.2 * np.sin(np.pi * s))), C["gold"], .11, v["link"], .7, dash=[.28, .24])
        for k in range(12): hot = v["link"] * (k in (1, 9)); orb(g, x[k], y[k], .44 + .20 * hot, mixc(C["copper"], C["gold"], hot), 1, .25 + .6 * hot)


class CurtainScene(Sc):
    sid, T = "s03", T
    def construct(self):
        self.at("hall"); m = Grid(on=.3, start=HAND); self.add(m, cite(SOURCE)); self.play(m.to("on", 1), run_time=2.2, rate_func=linear); w = VGroup(label("12 models", 3.95, 1.5, 74, INK, "BOLD"), label("who beat whom,", 3.95, .1, 49, CREAM), label("and how often", 3.95, -.75, 49, CREAM)).set_z_index(5); self.on("a1", "visitors", d=-.3); self.play(FadeIn(w), run_time=.4); self.on("a1", "table", d=-.2); self.play(bump(w[0], 1.1), run_time=.9)
        self.on("a1", "turbo", d=-.6); self.play(m.to("hot", 1), run_time=.4); self.on("a1", "beaten", d=-.1); m = Bars(third=1.); R = lambda s, k: says(s, -6.55, Bars.ROW[k] + (.62 if k < 2 else 1.08), 50, INK); pc = lambda s, k, col=WARM: label(s, 4.95, Bars.ROW[k] - .32, 88, col, "BOLD").set_z_index(6); r0 = R("GPT-4 Turbo beats GPT-4", 0); self.show(m, c := cite(SOURCE), r0)
        self.on("a1", "68", d=-.3); p0 = pc("68%", 0); self.play(m.to("b0", 1), FadeIn(p0), run_time=.6); self.on("a1", "battles", d=.4); r1 = R("GPT-4 beats Claude 2.1", 1); self.play(FadeIn(r1), run_time=.3); self.until(T["a1"] + 15.7); p1 = pc("59%", 1); self.play(m.to("b1", 1), FadeIn(p1), run_time=.6)
        self.until(T["a2"] - .1); r2 = R("GPT-4 Turbo beats Claude 2.1", 2); self.play(FadeIn(r2), run_time=.4); qm = label("?", 0, Bars.ROW[2] - .50, 130, GOLD, "BOLD").set_z_index(8); self.play(FadeIn(qm, scale=1.4), run_time=.35); self.until(T["a2"] + 3.4); self.play(bump(qm, 1.2), run_time=1.); self.wait(.3); self.play(bump(qm, 1.2), run_time=1.)
        self.until(T["b1"]); o = [says(s, -6.35, Bars.ROW[k] - .19, 50, DARKINK).set_z_index(8) for k, s in enumerate(("odds 2.1 to 1", "odds 1.4 to 1"))]; self.play(*[FadeIn(q) for q in o], run_time=.35); self.on("b1", "you", d=-.3); p2 = plate("75%?", 0, Bars.ROW[2], 62, GOLD, GOLD).set_z_index(9); self.play(FadeOut(qm), run_time=.15); self.play(FadeIn(p2, scale=1.2), run_time=.3)
        self.on("b1", "times", d=-.7); n3 = plate("3,053 battles", 4.35, Bars.ROW[2], 44, WARM); self.play(FadeIn(n3), run_time=.3); self.on("b1", "was", d=-.35); self.play(FadeOut(p2), FadeOut(n3), run_time=.12); n3 = says("3,053 battles", -5.85, Bars.ROW[2] - .19, 50, DARKINK).set_z_index(8); p3 = pc("76%", 2, GOLD); self.play(m.to("up", 1), run_time=.6); self.play(FadeIn(p3, scale=1.3), FadeIn(n3), run_time=.25)
        # ---- one pair after another
        self.on("c1", "tried", d=-.6); m = Pairs(); c = cite("our analysis of Figure 2"); ax = VGroup(*[label(f"{s}%", Pairs.X(s / 100), -3.45, 40, CREAM) for s in (50, 60, 70)]); L = VGroup(Circle(.17, color=CREAM, stroke_width=7).move_to([1.6, 1.10, 0]), says("predicted", 2.0, .95, 48, CREAM), Dot([1.6, .30, 0], .15, color=GOLD), says("seen", 2.0, .15, 48, GOLD)); self.show(m, ax, L, c); self.play(m.to("go", 21), run_time=self.left("c1", "typical", d=-.1), rate_func=linear)
        self.on("c1", "miss", d=-.1); s1 = VGroup(label("typical miss:", 4.05, -1.0, 58, GOLD), label("2 points", 4.05, -2.25, 92, GOLD, "BOLD")); self.play(FadeIn(s1), run_time=.3); self.on("c1", "points", d=0); self.play(bump(s1, 1.08), run_time=.8)
        self.until(T["c2"] - .2); q = Line12(); c = cite("our analysis of Figure 2"); self.show(q, c); self.play(q.to("go", 1), run_time=1.9); self.on("c2", "two", d=-.1); self.play(q.to("link", 1), run_time=1.5); w = plate("placed without one direct vote", 0, 3.25, 60, GOLD, GOLD); self.play(FadeIn(w), run_time=.3); self.hand(END, Pair(gap=9.6), tag())
