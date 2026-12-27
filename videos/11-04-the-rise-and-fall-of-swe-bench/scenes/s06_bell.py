"""11.4, scene 6: a lamp can be lit without any repair."""
from kit import *

T = dict(a1=0.4, a2=4.1, b1=12.6, b2=20.1, c1=28.0, c2=37.0)
END = 44.1
MUSIC = [(0, .45), (12, .5), (27, .6), (33, .75), (42, .3)]


class Behind(Towers):
    """Somebody puts the hammer down and walks round to the back. walk: from the front to behind the tower."""
    base = Towers.base | dict(walk=0.)
    def draw(self, g, v, t):
        w = v["walk"]; super().draw(g, v, t); x = -4.6 + 7.4 * sm(0, 1, w); g.line([(-5.9, -3.75), (-4.6, -3.55)], C["wood"] * 1.4, .12); g.rect(-4.75, -3.85, -4.2, -3.35, C["bark"], 1, 0, .08)
        person(g, x, -3.75, 2.5, t, 0, 1., float(0 < w < 1), 0, 0)
        for k in range(9): g.line([(2.9, -3.6 + .75 * k), (3.6, -3.6 + .75 * k)], C["dwood"] * 1.3, .09)
        for q in (2.9, 3.6): g.line([(q, -3.9), (q, 3.2)], C["dwood"] * 1.5, .11)


class Book(Canvas):
    """The project's history as an open book. peek: a model looks at the later pages. torn: they're taken out."""
    base = dict(peek=0., torn=0.)
    def draw(self, g, v, t):
        planks(g, t, 1., 9)
        for s in (-1, 1):
            for k in range(5):
                if s > 0 and v["torn"] > .99 and k > 0: continue
                f = v["torn"] if s > 0 else 0.; d = .06 * (4 - k); up = 8 * max(0, f * 1.6 - .12 * (4 - k)) if s > 0 else 0; g.poly([(s * .06, -2.75 + up), (s * (5.6 + d), -2.45 + up + d * .3), (s * (5.6 + d), 2.45 + up), (s * .06, 2.15 + up)], C["paper"] * (.80 + .05 * k), 1, .03)
        r = np.random.default_rng(4)
        for s in (-1, 1):
            up = 8 * v["torn"] * 1.6 if s > 0 else 0
            for k in range(8):
                y = 1.6 - .52 * k + up; w = r.uniform(3.0, 4.6); x = -5.2 if s < 0 else .5; hot = s > 0 and k in (3, 4)
                if hot: g.rect(x - .1, y - .2, x + 4.7, y + .26, C["gold"], .8 * (.7 + .3 * v["peek"]), .5, .05)
                g.line([(x, y), (x + w, y + .04)], C["ink2"], .085, .7)
        g.line([(0, -2.8), (0, 2.2)], C["dwood"], .16)
        if v["peek"] > .01: orb(g, 6.1 + 3 * (1 - v["peek"]), 2.3, 1.25, t, 1., 1.); g.shade([(5.3, 1.7), (3.2, .3), (.6, .3), (.6, -.9), (4.9, -.9)], 5.5, 1.8, 2, -.4, C["bulb"], .30 * v["peek"] * (1 - v["torn"]), .05)


FIVE = np.array([1187, 3342, 5071, 6660, 8819])
class TenThousand(Canvas):
    """10,000 runs. go: five of them light up."""
    base = dict(go=0.)
    def draw(self, g, v, t):
        planks(g, t, .75, 3); r = np.random.default_rng(1).random((80, 125)); col = C["off"] * (1.5 + .25 * r[..., None] + .12 * np.sin(t * 2 + r[..., None] * 40)); g.tiles(col, (-6.9, -3.35, 6.9, 3.85), .42, 1.)
        for k, i in enumerate(FIVE):
            f = float(np.clip(v["go"] * 5 - k, 0, 1)); x, y = -6.9 + (i % 125 + .5) * 13.8 / 125, 3.85 - (i // 125 + .5) * 7.2 / 80
            if f > 0: g.disc(x, y, .16 + .02 * math.sin(t * 4 + k), C["bulb"], f, 1.4); g.disc(x, y, .08, C["hot"], f); g.disc(x, y, .16 + .7 * (1 - f), C["gold"], f, .5, .05)


class Trick(Towers):
    """The bell wired from behind, while the machine in the middle stays broken."""
    def draw(self, g, v, t):
        super().draw(g, v, t); j = .03 * math.sin(t * 34)
        for x, y, r, n, c in ((-1.4, -1.3, 1.45, 14, "brass"), (.95, -2.1, .95, 9, "wood"), (2.75, -.95, 1.25, 12, "amber")): gear(g, x, y, r, n, j + x, C[c] * .85)
        beetle(g, .25, -1.2, 1.7, t)


class OneLamp(Canvas):
    """Three wires run to one lamp. a, b, c: which of them has switched it on."""
    base = dict(a=0., b=0., c=0.)
    def draw(self, g, v, t):
        planks(g, t, 1., 5); on_ = max(v["a"], v["b"], v["c"])
        for k, q in enumerate("abc"):
            y = 2.2 - 2.35 * k; s = np.linspace(0, 1, 40); e = s * s * (3 - 2 * s); pts = list(zip(-1.2 + 3.6 * s, y + (-.75 - y) * e)); g.line(pts, C["bark"], .20); g.line(pts, mixc(C["wood"], C["gold"], v[q]), .09, 1, .9 * v[q])
        lampbulb(g, 4.1, .1, 1.75, on_)


class Bell(Sc):
    sid, T = "s06", T
    def construct(self):
        m = Behind(l=20., xl=.6, right=0.); self.play(m.start(), run_time=.35); c = card(["no skill,", "no memory"], -4.4, 2.2, 56); self.on("a1", "neither", d=-.4); self.play(FadeIn(c), m.to("walk", 1), run_time=1.9)
        self.until(T["a2"] - .2); m = Book(); self.show(m); L = card("before the bug report", -2.95, 3.1, 42); R = card("later", 1.9, 3.1, 42); self.play(FadeIn(L), run_time=.3); self.on("a2", "agents", d=-.2); self.play(m.to("peek", 1), run_time=.7); self.on("a2", "later", d=-.2); self.play(FadeIn(R), run_time=.3); self.on("a2", "repair", d=-.4); c = card("the repair", 2.8, -1.9, 56, fill="#FFE680"); self.play(FadeIn(c), run_time=.3)
        # ---- how often?
        self.until(T["b1"] - .3); m = TenThousand(); q = source("SWE-bench, issue 465, September 2025 \u00b7 a first search"); c0 = card("10,000 runs", 0, .3, 64); self.show(m, q, c0); self.on("b1", "5", d=-.2); self.play(FadeOut(c0), m.to("go", 1), run_time=.6); c = card("5 of 10,000 runs", 0, .3, 64); self.play(FadeIn(c), run_time=.25)
        self.on("b1", "week", d=-.4); m = Book(peek=1.); L = card("before the bug report", -2.95, 3.1, 42); self.show(m, L); self.on("b1", "hole", d=-1.4); self.play(m.to("torn", 1), run_time=1.2); 
        self.until(T["b2"] - .2); m = Towers(l=81., right=0., xl=-3.6, night=.55); p = card(["one model, tested", "on an older copy"], 2.9, 2.4, 44); q = source("IQuest-Coder-V1, corrected by its makers, January 2026"); self.show(m, p, q); n = score(m, "l", 1.8, 90); self.add(n); self.on("b2", "again", d=-.3); p2 = card(["tested again:", "81 \u2192 76"], 2.9, -.4, 52); self.play(FadeIn(p2), run_time=.3); self.on("b2", "fell", d=-.1); self.play(m.to("l", 76), run_time=1.5)
        # ---- straight to the bell
        self.until(T["c1"] - .3); m = Trick(l=0., cloth=1., right=0.); q = source("Wang et al., UC Berkeley, April 2026 \u00b7 a demonstration"); self.show(m, q); self.play(m.to("wire", 1), run_time=1.6, rate_func=linear); self.on("c1", "nothing", d=-.4); c = card("0 bugs repaired", 1.5, 2.6, 50); self.play(FadeIn(c), run_time=.3); self.on("c1", "100", d=-.9); n = score(m, "l", 1.8, 80); self.add(n); self.play(m.to("l", 100), run_time=.9); self.play(m.to("ring", 1), run_time=.3); self.until(T["c2"] + 2.2)
        m2 = OneLamp(); L = VGroup(card("a repair", -3.7, 2.2, 58), card("a memory", -3.7, -.15, 58), card("a wire to the bell", -3.7, -2.5, 50)); self.show(m2, L); self.play(m2.to("a", 1), run_time=.4)
        self.wait(.45); self.play(m2.to("a", 0), m2.to("b", 1), run_time=.4); self.wait(.4); self.play(m2.to("b", 0), m2.to("c", 1), run_time=.4); self.close(END, .3)
