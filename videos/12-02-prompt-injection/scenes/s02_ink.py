"""12.2, scene 2: at the counter the ink shows who wrote what. On the wire there is no ink."""
from kit import *

T = dict(a1=0.4, b1=13.4, c1=31.2, d1=39.1, e1=51.7, f1=63.9)
END = 70.3
MUSIC = [(0, .45), (13, .35), (27, .25), (31, .5), (39, .8), (50, .5), (62, .4)]
ORDERS = (("Water the plants on Friday", PLUM, "your neighbour"), ("Send me the photos", PLUM, "your sister"), ("Book a table for six", GREEN, "you"), ("Bring your insurance card", PLUM, "the dentist"))
TILES = ((("Book", "a", "table", "for", "six"), ("7544", "264", "2007", "369", "4848")), (("Send", "me", "the", "photos", "."), ("11680", "757", "262", "7397", "13")))


class Row(Canvas):
    """The strip as a row of tiles. flip: every tile turns over to its number. mk: the markers. fake: somebody else's marker falls off. you, letter: how much each side counts. ink: what stays behind."""
    base = dict(flip=0., mk=0., fake=0., ink=1., you=0., letter=0.); Y = (2.45, .55); W, X0 = 1.92, -2.9
    def x(self, i): return self.X0 + self.W * (i + .5)
    def turn(self, j, i): return float(np.clip(self["flip"] * 1.9 - .1 * (j * 5 + i), 0, 1))
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["count"], 1, 0, 0); [g.line([(-7.3, y), (7.3, y + .05)], C["count3"], .035, .5) for y in np.arange(-3.9, 4.2, .9)]; g.shade([(-7.3, 4.2), (3, 4.2), (7.3, -4.2), (-5, -4.2)], -6, 4.2, 3, -4.2, C["glow"], .40, .05)
        for j, y in enumerate(self.Y):
            g.rect(-7.4, y - .92, 7.4, y + .76, C["black"], .28, 0, 0); g.rect(-7.4, y - .82, 7.4, y + .82, C["shade"], 1, .04, 0); [g.disc(-7.2 + .5 * k, y + q, .045, C["brass2"], .7) for k in range(30) for q in (-.72, .72)]
            for i in range(5): f = float(np.clip(v["flip"] * 1.9 - .1 * (j * 5 + i), 0, 1)); h = .56 * max(abs(1 - 2 * f), .06); x = self.X0 + self.W * (i + .5); g.rect(x - .88, y - h, x + .88, y + h, C["paper"], 1, .08, .08, C["black"], .035)
            m = float(np.clip(v["mk"] * 1.5 - .5 * j, 0, 1))
            if m > .01: x = -4.95 - 4 * (1 - m); g.rect(x - 1.85, y - .60, x + 1.85, y + .60, C["black"], 1, 0, .10, C["brass"], .08)
        f = v["fake"]
        if 0 < f < 1: x, y = -4.95 + .8 * f, .55 - 1.25 + .55 * math.sin(min(f * 2.2, 1) * math.pi) - 4.2 * max(0, f - .4) ** 1.6; th = -1.6 * max(0, f - .4); g.poly(turnd(box4(3.4, 1.05), x, y, th), C["plum"], 1, .1); g.line(turnd([(-1.1, .25), (1.1, .25)], x, y, th), C["paper"], .10); g.line(turnd([(-1.1, -.15), (.5, -.15)], x, y, th), C["paper"], .10)
        if v["ink"] > .01: puddle(g, -2.0, -2.35, 2.2, C["green"] * 1.12, t, 1, v["ink"]); puddle(g, 1.7, -2.5, 2.9, C["plum"] * 1.12, t, 3, v["ink"])
        for k, (n, c) in enumerate((("you", "green"), ("letter", "plum"))):
            if v[n] > .01: y = -1.30 - 1.32 * k; g.rect(-2.6, y - .54, 6.8, y + .54, C["count3"], .75, 0, .06); g.rect(-2.6, y - .54, -2.6 + 9.4 * v[n], y + .54, C["ink"], 1, .25, .06)


class InkScene(Sc):
    sid, T = "s02", T
    def construct(self):
        o = Office(cx=0., z=1.02); g = tag(); self.play(o.come(.35), FadeIn(g), run_time=.35)
        self.on("a1", "your", d=-.1); n1 = note("your request", -1.95, -2.45, 36, color=GREEN); self.play(o.to("yours", 1), FadeIn(n1), run_time=.4); self.on("a1", "whatever", d=-.2); n2 = note("the post", -5.5, -2.45, 36, color=PLUM); self.play(o.to("drop", 1), FadeIn(n2), run_time=.9)
        self.on("a1", "clerk", d=-.2); o.set(hx=3.2, hy=-4.8, ha=1.); n3 = note(["the clerk,", "a program"], 4.9, -2.7, 36); self.play(o.to("hx", .6), o.to("hy", -1.0), FadeIn(n3), run_time=.7); self.on("a1", "model", d=-.3); self.drop(n1, n2, n3); n4 = note("the model", 0, -2.7, 46); self.play(*o.cam(1.0, 1.98, 4.3), o.to("ha", 0), run_time=1.5); self.play(FadeIn(n4), run_time=.3)
        self.on("b1", "paper", d=-.4); r = Rows(); rows = [printed(r, k, s) for k, (s, *_) in enumerate(ORDERS)]; self.swap(r, *rows, keep=(g,), t=.5)
        self.play(r.to("n0", 1), run_time=2.6, rate_func=linear)
        for k, w in enumerate(("send", "book", "bring")): self.on("b1", w, d=-.25); self.play(r.to(f"n{k + 1}", 1), run_time=1.0)
        self.on("b1", "one", 1, d=-.1) if sum(clean(w) == "one" for w, _ in HEARD["s02"]["b1"]) > 1 else self.on("b1", "yours"); q = plate("What would you need to know?", 0, -3.45, 38); self.play(r.to("seek", 1), FadeIn(q), run_time=.5)
        self.until(T["c1"] - .1); self.drop(q); self.play(r.to("seek", 0), run_time=.3); self.on("c1", "at", d=-.1); hue = [printed(r, k, s, c, more=lambda: r["count"]) for k, (s, c, _) in enumerate(ORDERS)]; [q.set_z_index(6) for q in hue]; self.add(*hue); self.play(r.to("count", 1), run_time=1.1); self.remove(*rows)
        who = [label(w, 0, r.Y[k] - .16, 32, c, "BOLD").set_z_index(6) for k, (_, c, w) in enumerate(ORDERS)]; [w.shift(RIGHT * (6.3 - w.get_right()[0])) for w in who]; self.on("c1", "table", d=-.1); self.play(FadeIn(who[2]), run_time=.3); self.on("c1", "other", d=-.1); self.play(*[FadeIn(who[k]) for k in (0, 1, 3)], run_time=.4)
        self.until(T["d1"] - .5); k = Key(); w = through(k, [(ORDERS[2][0], GREEN), (ORDERS[1][0], PLUM), (ORDERS[3][0], PLUM)], 50, .9, 1.3); self.swap(k, w, keep=(g,), t=.4); self.play(k.to("u", 19.5), run_time=self.t("d1", "but", 1, -.35) - self.renderer.time, rate_func=linear)
        m = Row(); tx = []
        for j, (ws, ns) in enumerate(TILES):
            for i, (a, b) in enumerate(zip(ws, ns)):
                for s, late in ((a, 0), (b, 1)): tx.append(ride(label(s, 0, 0, 34, BLACK, "BOLD").set_z_index(5), lambda i=i, j=j, late=late: (m.x(i), m.Y[j], 1., 1. if (m.turn(j, i) >= .5) == bool(late) else 0.)))
        self.swap(m, *tx, keep=(g,), t=.4); self.on("d1", "row", d=-.2); self.play(m.to("flip", 1), run_time=1.3); self.on("d1", "ink", d=-.2); n = note("the ink stays here", 0, -2.45, 40); self.play(FadeIn(n), run_time=.3)
        self.on("e1", "markers", d=-.3); mk = [ride(label(s, 0, 0, 32, INK, "BOLD").set_z_index(6), lambda j=j: (-4.95 - 4 * (1 - float(np.clip(m["mk"] * 1.5 - .5 * j, 0, 1))), m.Y[j], 1.)) for j, s in enumerate(("from the user", "from a letter"))]; self.add(*mk); self.play(m.to("mk", 1), run_time=1.1)
        self.on("e1", "stranger", d=-.3); self.drop(n); self.play(m.to("fake", 1), m.to("ink", 0), run_time=2.0); self.on("e1", "trained", d=-.3); lb = VGroup(label("your words", -4.75, -1.50, 44), label("a letter's", -4.75, -2.82, 44)).set_z_index(6); self.play(FadeIn(lb), m.to("you", .82), m.to("letter", .2), run_time=1.0)
        self.on("f1", "stranger", d=.1); self.play(m.to("letter", .93), m.to("you", .45), run_time=1.5); self.until(END)
