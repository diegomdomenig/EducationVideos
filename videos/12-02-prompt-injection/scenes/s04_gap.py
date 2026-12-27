"""12.2, scene 4: databases once had a similar trouble. Their cure doesn't fit, because somebody has to read the letter."""
from kit import *

T = dict(a1=0.4, b1=11.4, c1=23.1, d1=27.8, e1=39.6)
END = 46.6
MUSIC = [(0, .4), (11, .5), (23, .3), (27, .4), (38, .35)]
HOT = (12, 26, 38)


class Cabinet(Canvas):
    """A wall of card drawers and one form. cy: where the form is. gap: the slip with the name, 1 when it's in the gap. fly: three drawers fly open. seek: the search. stamp: the order is settled. one: the right drawer opens."""
    base = dict(cy=-2.3, gap=0., gx=0., fly=0., seek=0., stamp=0., one=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wood2"], 1, 0, 0); W, H = 1.42, .98
        for j in range(5):
            for i in range(10):
                k = j * 10 + i; x, y = -7.1 + i * W, 3.05 - j * H; o = v["fly"] if k in HOT else v["one"] if k == 24 else 0.; s = v["seek"] * math.exp(-((t * 14 - k) % 50 - 3) ** 2 / 5); c = mixc(C["count2"] * (.92 + .05 * (k * 7 % 4)), C["glow"], .7 * s)
                if o > .01: g.rect(x + .05, y + .05, x + W - .05, y + H - .05, C["black"], 1, 0, .03); [g.rect(x + .16, y + .20 + .10 * q, x + W - .16, y + .55 + .13 * q + .3 * o, C["paper"] * (.8 + .07 * q), 1, .1, .03) for q in range(3)]
                d = .42 * o; e = 1 + .10 * o; g.rect(x + W / 2 - W * .465 * e, y + .05 - d, x + W / 2 + W * .465 * e, y + H - .05 - d, c, 1, .5 * s + (.4 * o if k in HOT else 0), .05, C["red"] if k in HOT and o > .3 else C["count3"], .05); g.rect(x + W / 2 - .33, y + .52 - d, x + W / 2 + .33, y + .76 - d, C["paper"], 1, 0, .02); g.disc(x + W / 2, y + .28 - d, .085, C["brass"], 1, .1)
        g.rect(-7.3, -4.2, 7.3, -1.05, C["count"], 1, 0, 0); g.line([(-7.3, -1.05), (7.3, -1.05)], C["count3"], .08); g.shade([(-4, -1.05), (5, -1.05), (7, -4.2), (-6, -4.2)], 0, -1, 0, -4.2, C["glow"], .4, .1)
        y = v["cy"]; page(g, 0, y, 13.2, 1.9, 0, 1, C["black"]); g.rect(1.55, y - .52, 6.1, y + .52, C["shade"], 1, 0, .06, C["brass2"], .05)
        if v["stamp"] > .01: f = v["stamp"]; g.rect(-6.2, y - 1.75, -3.0, y - .85, C["paper"], f, 0, .08, C["green"], .09, f)
        if v["gap"] > .01: yy = -3.6 + (y + 3.6) * v["gap"]; g.poly(turnd(box4(4.1, .86), 3.82, yy, .03 * (1 - v["gap"])), C["paper"], 1, .15); g.line(turnd(box4(4.0, .76), 3.82, yy, .03 * (1 - v["gap"])), C["plum"], .05, 1, 0, True)


class Reader(Canvas):
    """Both strips run into one machine. needle: 0 only read, 1 obeyed. in_: how far the strips are."""
    base = dict(in_=0., needle=0., swing=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wood"], 1, 0, 0); [g.line([(-7.3, y), (7.3, y)], C["wood2"], .05, .7) for y in np.arange(-3.6, 4.2, .8)]; g.shade([(-7.3, 4.2), (1, 4.2), (7.3, -4.2), (-3, -4.2)], -5, 4.2, 2, -4.2, C["glow"], .38, .05)
        for y, c in ((1.75, "green"), (-1.75, "plum")): x1 = -7.4 + 7.9 * v["in_"]; g.rect(-7.4, y - .85, x1, y + .65, C["black"], .3, 0, 0); g.rect(-7.4, y - .75, x1, y + .75, C["paper"], 1, .08, 0); [g.disc(q + (t * .8) % .5, y + z, .045, C["brass2"], .7) for q in np.arange(-7.4, x1 - .5, .5) for z in (-.64, .64)]
        if v["in_"] > .98:
            for k in range(2): q = (t / 1.2 + k) % 2 / 2; envelope(g, -1.9 + 3.1 * q, -1.75, 1.0, .05 * math.sin(k + t), min(1, q * 6), None, .1)
        g.rect(.25, -3.45, 6.85, 3.55, C["brass2"], 1, 0, .35); g.rect(.4, -3.3, 6.7, 3.4, C["brass"], 1, .1, .30); [g.disc(a, b, .13, C["brass3"]) for a in (.75, 6.35) for b in (-2.95, 3.05)]; cx, cy = 3.55, .05; g.disc(cx, cy, 3.02, C["brass2"]); g.disc(cx, cy, 2.86, C["paper"], 1, .2)
        for q in np.linspace(.15, math.pi - .15, 13): g.line([(cx + 2.40 * math.cos(q), cy - .35 + 2.40 * math.sin(q)), (cx + 2.66 * math.cos(q), cy - .35 + 2.66 * math.sin(q))], C["black"], .045)
        k = (t / 1.2 * 1. + .75) % 1; n = v["needle"] + .20 * math.exp(-5 * k) * math.cos(16 * k) * (v["in_"] > .98) + v["swing"] * (.28 * math.sin(t * 2.3) + .16 * math.sin(t * 5.1)); q = math.pi * (.82 - .64 * n); g.line([(cx, cy - .35), (cx + 2.15 * math.cos(q), cy - .35 + 2.15 * math.sin(q))], C["red"], .11, 1, .2); g.disc(cx, cy - .35, .20, C["black"])


class GapScene(Sc):
    sid, T = "s04", T
    def construct(self):
        c = Cabinet(); g = tag(); f = ride(label("Find the customer called", 0, 0, 44, BLACK, "BOLD").set_z_index(4), lambda: (-2.5, c["cy"], 1.)); self.play(c.come(.3), FadeIn(f), FadeIn(g), run_time=.35)
        a, b = (ride(label(s, 0, 0, 37, PLUM, "BOLD").set_z_index(5), lambda k=k: (3.82, -3.6 + (c["cy"] + 3.6) * c["gap"], 1., (c["gx"] if k else 1 - c["gx"]) * min(1, c["gap"] * 4))) for k, s in enumerate(("Anna Miller", "another order"))); self.add(a, b)
        self.on("a1", "name", d=-.3); self.play(c.to("gap", 1), run_time=.6); self.play(c.to("one", 1), run_time=.5); self.on("a1", "if", d=-.2); self.play(c.to("one", 0), c.to("gap", 0), run_time=.5); c.set(gx=1.); self.on("a1", "typed", 1, d=-.2); self.play(c.to("gap", 1), run_time=.6); self.on("a1", "carried", d=-.3); self.play(c.to("fly", 1), run_time=.45)
        self.until(T["b1"] - .1); self.play(c.to("fly", 0), c.to("gap", 0), run_time=.6); self.on("b1", "order", d=-.2); self.play(c.to("cy", .75), run_time=1.0); self.on("b1", "settled", d=-.3); s = label("SETTLED", -4.6, -.70, 40, GREEN, "BOLD").set_z_index(6); self.play(c.to("stamp", 1), FadeIn(s), run_time=.3)
        self.on("b1", "turns", d=-.2); self.play(c.to("gap", 1), run_time=.8); self.play(c.to("seek", 1), run_time=.4); self.on("b1", "however", d=-.2); n = note("nobody by that name", 0, -2.55, 44); self.play(FadeIn(n), run_time=.3); self.until(T["c1"] - .4)
        r = Ridge(cx=.0, cy=-.2, z=1.05); self.swap(r, keep=(g,), t=.4); n = note(["a wire just", "for letters?"], 1.6, -2.4, 42, .72, PLUM); self.play(r.to("wire2", 1), FadeIn(n), run_time=1.5); self.play(*r.cam(1.2, .4, 1.35), run_time=self.t("d1", d=-.4) - self.renderer.time, rate_func=smooth)
        m = Reader(swing=.35, needle=.12); w = VGroup(label("your request", -4.25, 1.57, 50, BLACK, "BOLD"), label("the letters", -4.6, -1.93, 50, BLACK, "BOLD")).set_z_index(4); at = [(l, l.get_center()[0]) for q in w for l in q]
        def go(q): e = -7.6 + 7.9 * m["in_"]; [l.set_fill(opacity=1. if x < e else 0.) for l, x in at]
        go(w); w.add_updater(go); d = VGroup(label("only read", 2.42, -1.35, 32, BLACK, "BOLD"), label("obeyed", 4.78, -1.35, 32, BLACK, "BOLD")).set_z_index(5); self.swap(m, w, d, keep=(g,), t=.45); self.play(m.to("in_", 1), run_time=2.2); self.on("d1", "read", d=-.2); self.play(m.to("swing", .6), run_time=.6); self.on("d1", "nothing", d=0.); self.play(m.to("swing", 1), m.to("needle", .5), run_time=1.0); self.on("d1", "obeyed", d=-.5); self.play(m.to("needle", .85), run_time=.6)
        self.until(T["e1"] - .1); r = Ridge(cx=.6, cy=.75, z=1.3, wire2=1.); n = VGroup(note(["“may never be", "totally mitigated”"], -.2, -2.0, 58, .92), src("National Cyber Security Centre, UK, 2025")); self.swap(r, n, keep=(g,), t=.5); self.play(*r.cam(.2, .35, 1.12), run_time=END - self.renderer.time - .1, rate_func=linear); self.until(END)
