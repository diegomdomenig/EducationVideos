"""10.9, scene 4: the thermostat. The six words and their scores are made up; the sums are asserted in experiments/experts.py. Measured: Wang et al. 2024, Figure 2 (read off the graph) and Table 2."""
from kit import *

T = dict(a1=0.5, a2=12.4, b1=21.4, b2=37.6, b3=48.5, c1=59.6, d1=72.6, e1=80.5)
END = 97.1
MUSIC = [(0, .4), (11, .6), (20, .5), (37, .4), (45.5, .3), (49, .6), (59, .5), (67, .4), (73, .9), (80, .6), (90, .5), (95, .4)]


class Tug(Canvas):
    """Every weight, pulled two ways."""
    base = dict(pull=0.)
    def draw(self, g, v, t):
        r = np.random.default_rng(4); q = v["pull"]
        for i in range(6):
            for j in range(12):
                a, b = r.random(2); x, y = -5.6 + j * 1.02, 2.0 - i * .8; s = np.sin(t * (2.2 + 2 * a) + 6 * b); dx = .16 * s * q; dy = .05 * np.cos(t * 3 + 6 * a) * q
                g.rect(x - .24 + dx, y - .24 + dy, x + .24 + dx, y + .24 + dy, C["grey"] * (.45 + .5 * a), 1, .1, .07)
                if q > .02: g.line([(x + .24 + dx, y + dy), (x + .24 + (.20 + .16 * s) * q + dx, y + dy)], C["hot"], .05, q, .4); g.line([(x - .24 + dx, y + dy), (x - .24 - (.20 - .16 * s) * q + dx, y + dy)], C["red"], .05, q, .4)


class Dial(Canvas):
    """temp: -1 cold, 1 warm. The needle follows, and the arrow of the correction points the other way."""
    base = dict(temp=0., rounds=0., grow=1.)
    def draw(self, g, v, t):
        R, cy = 5.4, -2.85; q = float(np.clip(v["temp"] + .04 * np.sin(t * 3), -1, 1)); z = np.linspace(np.pi * .93, np.pi * .07, 80)
        for a, b in zip(z[:-1], z[1:]): u = (np.pi / 2 - (a + b) / 2) / (np.pi * .43); c = C["hot"] * (1 - abs(u)) + (C["red"] if u > 0 else C["pale"] * .75) * abs(u); g.line([(R * np.cos(a), cy + R * np.sin(a)), (R * np.cos(b), cy + R * np.sin(b))], c, .62, 1, .3)
        for k in range(-4, 5): a = np.pi / 2 - k / 4 * np.pi * .43; g.line([((R - .45) * np.cos(a), cy + (R - .45) * np.sin(a)), ((R - .85) * np.cos(a), cy + (R - .85) * np.sin(a))], C["edge"], .07)
        a = np.pi / 2 - q * np.pi * .43; tip = ((R - .55) * np.cos(a), cy + (R - .55) * np.sin(a)); g.line([(0, cy), tip], C["gold"], .22, 1, .8); g.disc(0, cy, .5, C["gold"], 1, .6); g.disc(0, cy, .24, C["dark"], 1)


X3, TOPY = (-4.6, 0., 4.6), 2.6


class Three(Canvas):
    """Three doors. o0-o2: open. pour: door B pours. nud: arrows of the nudges. fair: the line of the fair share."""
    base = dict(o0=0., o1=0., o2=0., pour=0., nud=0., fair=0., flow=0.)
    def draw(self, g, v, t):
        for j, x in enumerate(X3): room(g, (x - 2.15, TOPY - 1.05, x + 2.15, TOPY + 1.22), 8, 4, changing(t + j, 4, 8, 1.2, .35, 9 * j), v[f"o{j}"], 1., t, 0., False)
        if v["pour"] > .01: river(g, X3[1], -3.05, TOPY - 1.1, .62 * v["pour"], t, 1.); g.line([(-7.3, -3.2), (7.3, -3.2)], C["blue"], .7, v["pour"], .55); p = (np.arange(24) / 24 + t * .07) % 1; g.dots(-7.2 + 14.4 * p, -3.2 + .2 * np.sin(p * 40), C["foam"], v["pour"], 3.2, .5)
        if v["fair"] > .01: g.line([(-6.9, -1.10), (6.9, -1.10)], C["gold"], .045, v["fair"], .3, dash=[.2, .14])


class Fair(Canvas):
    """The busiest expert, in units of its fair share."""
    base = dict(a=0., b=0.); U, Y = .82, -2.7
    def draw(self, g, v, t):
        for x, h, k, c in ((-3.3, 6.1, v["a"], C["red"] * .95), (3.3, 1.04, v["b"], C["gold"])):
            if k > .003: g.rect(x - 1.35, self.Y, x + 1.35, self.Y + h * self.U * k, c, 1, .3, .06)
        g.line([(-6.6, self.Y), (6.6, self.Y)], C["edge"], .05); g.line([(-6.6, self.Y + self.U), (6.6, self.Y + self.U)], C["ink"], .045, .9, .2, dash=[.2, .14])


WORDS6 = ["She", "poured", "water", "from", "the", "bottle"]; S6 = np.array(EXP["by_hand"]["scores"]); FIRST = [0, 0, 0, 0, 1, 2]; THEN = [1, 2, 0, 0, 1, 2]
assert [int(i) for i in S6.argmax(1)] == FIRST and [int(i) for i in (S6 + np.array(EXP["by_hand"]["nudge"])).argmax(1)] == THEN


class ThermostatScene(Sc):
    sid, T = "s04", T
    def nums(self, row, y=.80): return VGroup(*[label(f"{q:.1f}", x, y, 72, GOLD if q == max(row) else INK) for q, x in zip(row, X3)]).set_z_index(6)
    def place(self, who, order_):
        """Where each word stands when it is at its door: first come, lowest place."""
        out = {}
        for d in range(3):
            for k, i in enumerate([i for i in order_ if who[i] == d]): out[i] = A(X3[d], -2.30 + .80 * k)
        return out
    def construct(self):
        m = Tug(); self.play(m.come(.2), run_time=.3); self.on("a1", "punish", d=-.2); u = plate("a penalty for being unfair", 0, 3.3, 46, WRONG); self.play(FadeIn(u), run_time=.3); self.on("a1", "pulled", d=-.1); self.play(m.to("pull", 1), run_time=.6); self.on("a1", "predicting", d=-.2); a = says("the next word", 6.7, -3.35, 44, WARM, right=True); self.play(FadeIn(a), run_time=.3); self.on("a1", "keeping", d=-.2); b = says("everybody busy", -6.7, -3.35, 44, WRONG); self.play(FadeIn(b), run_time=.3)
        self.until(T["a2"] - .25); bye(self, .2); m = Dial(); E2 = VGroup(label("too cold", -5.0, -3.25, 52, "#C9CEDA"), label("too warm", 5.0, -3.25, 52, WRONG)); s = src("Wang et al., DeepSeek, 2024"); self.play(m.come(.2), FadeIn(s), FadeIn(E2), run_time=.3); self.on("a2", "cold", d=-.5); self.play(m.to("temp", -.8), run_time=.6); l = says("a bit more", -6.6, 2.75, 52, INK); self.on("a2", "more", 1, -.2); self.play(FadeIn(l), run_time=.3); self.play(m.to("temp", -.1), run_time=.6); self.on("a2", "warm", d=-.4); self.play(m.to("temp", .8), run_time=.6); r = says("a bit less", 6.6, 2.75, 52, WRONG, right=True); self.on("a2", "less", d=-.4); self.play(FadeIn(r), run_time=.3); self.play(m.to("temp", 0), run_time=.6)
        # ---- by hand
        self.until(T["b1"] - .3); bye(self, .25); m = Three(); il = tag(); D = VGroup(*[label(q, x, TOPY - .32, 110, INK) for q, x in zip("ABC", X3)]).set_z_index(6); tiles = [tile_(w, -5.8 + 2.32 * i, -3.12, 2.15, .74, 40, i == 0) for i, w in enumerate(WORDS6)]; home = [q.get_center() for q in tiles]; [q.shift(RIGHT * 9 + UP * 2.2) for q in tiles]; self.play(m.come(.2), FadeIn(D), FadeIn(il), *[q.animate.shift(LEFT * 2.5) for q in tiles], run_time=.35, rate_func=linear); self.play(LaggedStart(*[q.animate.move_to(h) for q, h in zip(tiles, home)], lag_ratio=.12), run_time=1.6)
        self.on("b1", "first", d=-.1); self.play(tiles[0].animate.move_to(A(0, -1.0)).scale(1.7), run_time=.6); old = self.nums(S6[0])
        for j, w in enumerate((("0", 0), ("0", 1), ("0", 2))): self.on("b1", *w, d=0); self.play(FadeIn(old[j]), run_time=.25)
        P = self.place(FIRST, range(6)); self.on("b1", "goes", d=0); self.play(tiles[0].animate.scale(1 / 1.7).move_to(P[0]), run_time=.6); self.on("b1", "all", d=-.2); self.play(FadeOut(old), LaggedStart(*[tiles[i].animate.move_to(P[i]) for i in range(1, 6)], lag_ratio=.18), run_time=1.3); C1 = VGroup(*[label(n, x, .80, 76, c) for n, x, c in zip("411", X3, (WRONG, INK, INK))]).set_z_index(6)
        self.on("b1", "four", d=-.2); self.play(FadeIn(C1[0]), run_time=.25); self.on("b1", "one", 2, -.3); self.play(FadeIn(C1[1:]), run_time=.25); self.on("b2", "two", d=-.4); f = label("fair share", 2.3, -.95, 34, GOLD).set_z_index(6); self.play(m.to("fair", 1), FadeIn(f), run_time=.4)
        ar = [label(s_, x + 1.1, .86, 56, c).set_z_index(6) for s_, x, c in zip(("−0.1", "+0.1", "+0.1"), X3, (WRONG, WARM, WARM))]; self.on("b2", "tenth", d=-.2); self.play(C1[0].animate.shift(LEFT * .8), FadeIn(ar[0], shift=DOWN * .2), run_time=.35); self.on("b2", "tenth", 1, -.2); self.play(C1[1:].animate.shift(LEFT * .8), *[FadeIn(q, shift=UP * .2) for q in ar[1:]], run_time=.35)
        self.on("b2", "where", d=-.1); self.play(FadeOut(C1), *[q.animate.scale(.72).move_to([x + 1.42, 1.0, 0]) for q, x in zip(ar, X3)], run_time=.25); old = self.nums(S6[0]).set_color(INK); self.play(FadeIn(old), Indicate(tiles[0], 1.2, GOLD), run_time=.8)
        new = self.nums(S6[0] + np.array(EXP["by_hand"]["nudge"])); self.until(T["b3"] + .3); self.play(*[FadeOut(q, target_position=o, scale=.4) for q, o in zip(ar, old)], FadeOut(old), run_time=.3); self.play(FadeIn(new), run_time=.3); Q = self.place(THEN, [2, 3, 4, 0, 5, 1]); self.on("b3", "changes", d=-.1); self.play(tiles[0].animate.move_to(A(X3[1], -1.50)), run_time=.7); self.on("b3", "other", d=-.1); self.play(FadeOut(new), tiles[1].animate.move_to(Q[1]), run_time=.7); self.play(tiles[2].animate.move_to(Q[2]), tiles[3].animate.move_to(Q[3]), run_time=.35); C2 = VGroup(*[label("2", x, .80, 76, GOLD) for x in X3]).set_z_index(6); self.on("b3", "two", d=-.2); self.play(FadeIn(C2), run_time=.3); self.on("b3", "wanted", d=-.1); self.play(Indicate(tiles[2], 1.15, GOLD), Indicate(tiles[3], 1.15, GOLD), run_time=.9)
        # ---- only for choosing
        self.until(T["c1"] - .2); self.play(*[FadeOut(q) for q in tiles], FadeOut(C2), FadeOut(f), m.to("fair", 0), run_time=.25); big = tile_("She", 0, -1.2, 2.6, 1.0, 54, True); n1 = label("0.7 + 0.1", 0, .72, 72, INK).set_z_index(6); self.play(FadeIn(big), FadeIn(n1), run_time=.3); self.on("c1", "door", d=-.3); self.play(m.to("o1", 1), FadeOut(D[1]), run_time=.5); self.on("c1", "pours", d=-.4); self.play(FadeOut(n1), big.animate.move_to(A(-2.9, -1.2)), run_time=.35); self.play(m.to("pour", 1), run_time=.5); n2 = plate("0.7", 1.7, -.7, 96, GOLD); self.on("c1", "own", d=0); self.play(FadeIn(n2), run_time=.3)
        self.on("c1", "then", 1, -.3); bye(self, .25); m = Dial(temp=.85); E2 = VGroup(label("too few words", -4.6, -3.3, 46, "#C9CEDA"), label("too many words", 4.5, -3.3, 46, WRONG)); k = count(lambda: 500 * np.floor(m["rounds"]), 0, 3.3, 52, INK, "count and nudge: {:,.0f} times"); self.play(m.come(.2), FadeIn(E2), run_time=.25); self.add(k); n = self.left("c1", "times", d=.5)
        for i, q in enumerate((-.7, .5, -.33, .2, -.1, 0.)): self.play(m.to("temp", q), m.to("rounds", i + 1.01), run_time=n / 6)
        k.clear_updaters()
        # ---- the shot to remember, second half
        self.until(T["d1"] - .25); bye(self, .2); m = HeatMap(step=297., two=1.); N = named_map(m); il = tag(); self.play(m.come(.2), FadeIn(N), FadeIn(il), run_time=.3); self.on("d1", "switch", d=.1); self.play(m.to("arrows", 1), run_time=.4); self.until(T["d1"] + 1.9); self.play(m.to("step", 316), m.to("two", .55), run_time=1.6, rate_func=linear); self.play(m.to("step", 400), m.to("two", 0), run_time=3.0, rate_func=smooth); self.play(m.to("arrows", 0), m.to("step", 425), run_time=.8, rate_func=linear)
        # ---- measured
        self.until(T["e1"] - .25); bye(self, .2); b = Fair(a=.1); s = src("Wang et al. 2024, a model with a billion weights · 6 × read off Figure 2, 1.04 × from Table 2"); ti = label("load of the busiest expert", 0, 3.3, 46, INK); l1 = label("without balancing", -3.3, -3.25, 40, INK); fs = says("fair share", 0, -1.62, 32, INK).move_to([0, -1.55, 0]); self.play(b.come(.2), FadeIn(s), FadeIn(ti), FadeIn(fs), FadeIn(l1), b.to("a", .35), run_time=.4); self.play(b.to("a", 1), run_time=self.left("e1", "six", d=0), rate_func=smooth); v1 = VGroup(label("about", -3.3, 1.55, 38, "#0E1017"), label("6 ×", -3.3, .7, 76, "#0E1017")); self.play(FadeIn(v1), run_time=.25); self.on("e1", "thermostat", d=-.2); l2 = label("with the thermostat", 3.3, -3.25, 40, INK); self.play(FadeIn(l2), b.to("b", 1), run_time=.5); v2 = label("1.04 ×", 3.3, -1.45, 56, GOLD); self.play(FadeIn(v2), run_time=.25)
        self.on("e1", "labs", d=-.2); u = VGroup(says("still in use in 2026", 1.0, 2.35, 38, SOFT), says("DeepSeek-V4", 1.0, 1.55, 42, INK), says("Kimi K3", 1.0, .85, 42, INK), says("MiniMax-M4", 1.0, .15, 42, INK)); self.play(LaggedStart(*[FadeIn(q) for q in u], lag_ratio=.3), run_time=1.1); self.close(END, .3)
