"""4.2, scene 8: DeepMind's certainty, the 600,000 runs, and the balls that stopped."""
from kit import *

T = dict(a1=0.5, b1=16.7, c1=26.9, d1=40.9, e1=50.1, f1=59.8, g1=69.4)
END = 81.6
MUSIC = [(0, .35), (12.9, 0), (16.5, .4), (37.6, 0), (40.8, .85), (50, .4), (69.3, .7)]
R = np.random.default_rng(4); XR = lambda s: (s - .5) * 100                            # the ruler: one hundredth of slope is one unit
WAYS = (("first way", .488, .502), ("second way", .462, .534), ("third way", .454, .455))


def ruler(c, y, a=1., top=None):
    stroke(c, [(-6.2, y), (6.2, y)], .035, EDGE, a)
    for k in range(-6, 7): stroke(c, [(k, y), (k, y - (.2 if k % 2 == 0 else .1))], .03, SOFT, a); stroke(c, [(k, y), (k, top)], .016, "#394052", a * .8) if top is not None and k % 2 == 0 else None
def span(c, s0, s1, y, h, color, a=1., g=1.):
    x0, x1 = XR(s0), XR(s1); m = (x0 + x1) / 2; x0, x1 = mix(m, x0, g), mix(m, x1, g)
    for q, o in ((.22, .05), (.11, .10)): rect(c, x0 - q, y - h / 2 - q, x1 - x0 + 2 * q, h + 2 * q, color, o * a)
    rect(c, x0, y - h / 2, max(x1 - x0, .045), h, color, a)
def ticks(y, size=24): return VGroup(*[label("%.2f" % s, XR(s), y, size, SOFT) for s in (.44, .46, .48, .50, .52, .54, .56)])


def ways(m, c, v):
    a = v["a"]; ruler(c, -2.35, a, 3.0)
    if v["ln"] > 0:       # their line, which trembles when somebody asks how sure they were
        k = .32 + .045 * v["tr"] * np.sin(5 * m.time); o = a * v["ln"]; e = 5.6 * v["gr"]
        if v["tr"] > 0: ink(c, DM, .13 * o * v["tr"]); [(c.move_to(0, .6), c.line_to(s * 5.6, .6 + s * 5.6 * .365), c.line_to(s * 5.6, .6 + s * 5.6 * .275), c.close_path(), c.fill()) for s in (-1, 1)]
        beam(c, (-5.6, .6 - 5.6 * k), (-5.6 + 2 * e, .6 + (2 * e - 5.6) * k), DM, o, .1)
    for i, (n, s0, s1) in enumerate(WAYS):
        g = ease(0, 1, v["w%d" % i]); y = 2.05 - 1.5 * i
        if g > 0: span(c, s0, s1, y, .5, GOLD if i == 2 else DM, a * g, g)
    if v["ask"] > 0: f = (m.time * .7) % 1; ring(c, XR(.4545), 2.05 - 3.0, .3 + .5 * f, .045, GOLD, a * v["ask"] * (1 - f))


CU, CV = R.uniform(0, 1, 240), R.normal(0, 1, 240); CX0, CX1 = -6.1, 3.6
def cloud(m, c, v):
    """Dots under a line. The line sways as far as this many dots allow: the sway halves when there are four times as many."""
    a, n = v["a"], v["n"]; mid = (CX0 + CX1) / 2; w = .16 * np.sqrt(60 / n); y = lambda x, s: .15 + (.36 + s) * (x - mid); s = w * np.sin(1.9 * m.time)
    for i in range(240):
        o = float(np.clip(n - i, 0, 1))
        if o > 0: x = CX0 + (CX1 - CX0) * CU[i]; disc(c, x, y(x, 0) + .50 * CV[i], .06, DM, .8 * a * o)
    X = 4.15; ink(c, GOLD, .10 * a); c.move_to(X, y(X, w)); c.line_to(mid, y(mid, 0)); c.line_to(X, y(X, -w)); c.close_path(); c.fill(); c.move_to(CX0 - .4, y(CX0 - .4, w)); c.line_to(mid, y(mid, 0)); c.line_to(CX0 - .4, y(CX0 - .4, -w)); c.close_path(); c.fill()
    beam(c, (CX0 - .4, y(CX0 - .4, s)), (X, y(X, s)), GOLD, a, .06)
    if v["was"] > 0: p, q = y(X, -.16), y(X, .16); [stroke(c, [(X + .75, z), (X + 1.15, z)], .03, SOFT, .7 * a * v["was"]) for z in (p, q)]; stroke(c, [(X + .95, p), (X + .95, q)], .03, SOFT, .7 * a * v["was"], [.08, .1])
    if v["br"] > 0: p, q = y(X, -w), y(X, w); [stroke(c, [(X + .22, z), (X + .58, z)], .05, INK, a * v["br"]) for z in (p, q)]; stroke(c, [(X + .4, p), (X + .4, q)], .05, INK, a * v["br"])


# a figure like DeepMind's: budgets in columns, sizes upwards, the colour is the surprise
FX = np.repeat(np.linspace(-5.3, 4.9, 8), 30) + R.normal(0, .045, 240); FJ = np.tile(np.arange(30), 8); FY = -2.2 + .165 * FJ + R.normal(0, .02, 240); FB = np.repeat(np.linspace(-1.35, 1.75, 8), 30); FC = np.clip(np.abs(FY - FB) / 3.4 + .55 - .07 * np.repeat(np.arange(8), 30), 0, 1)
RAMP = [rgb(k) for k in ("#FFF3C9", "#F6B25A", "#D9694A", "#8C3F63", "#4A2C5E")]
def warm(t): t = float(np.clip(t, 0, .999)) * 4; i = int(t); return RAMP[i] * (1 - t + i) + RAMP[i + 1] * (t - i)
FK = [warm(t) for t in FC]
def figure(m, c, v):
    a = v["a"]; b = (-5.9, -2.6, 5.5, 3.0); stroke(c, [(b[0], b[3]), (b[0], b[1]), (b[2], b[1])], .035, EDGE, a); sx = mix(-6.2, 5.7, v["scan"])
    for i in range(240):
        on = FX[i] < sx; disc(c, FX[i], FY[i], .072, FK[i], a * (1. if on else .8)); ring(c, FX[i], FY[i], .098, .022, INK, a * .85) if on else None
    if .001 < v["scan"] < .999: rect(c, sx - .02, b[1], .04, b[3] - b[1], INK, a); g = cairo.LinearGradient(sx - 1.2, 0, sx, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, 1, 1, 1, .16 * a); c.set_source(g); c.rectangle(sx - 1.2, b[1], 1.2, b[3] - b[1]); c.fill()
    if v["fit"] > 0: x1 = mix(-5.7, 5.3, v["fit"]); f = lambda x: -1.35 + 3.1 * (x + 5.3) / 10.2; beam(c, (-5.7, f(-5.7)), (x1, f(x1)), GOLD, a, .07)


def widths(m, c, v):
    a = v["a"]; ruler(c, -1.9, a, 2.7); span(c, .4895, .5357, 1.35, .6, GOLD, a, ease(0, 1, v["e"])) if v["e"] > 0 else None; span(c, .454, .455, -.45, .6, DM, a * v["d"])
    if v["ask"] > 0: f = (m.time * .7) % 1; ring(c, XR(.4545), -.45, .32 + .5 * f, .045, INK, a * v["ask"] * (1 - f))


BR = (45 + 185 * R.random((600, 1000)) ** 2).astype(np.uint8); FIELD = np.zeros((600, 1000, 4), np.uint8); FIELD[..., 0] = (BR * .86).astype(np.uint8); FIELD[..., 1] = (BR * .84).astype(np.uint8); FIELD[..., 2] = (BR * .83).astype(np.uint8); FIELD[..., 3] = 255; FSURF = cairo.ImageSurface.create_for_data(np.ascontiguousarray(FIELD), cairo.FORMAT_RGB24, 1000, 600)
def field(m, c, v):
    """600,000 points, 1,000 across and 600 down. The lit square is 20 by 20, so 400."""
    a, W, H = v["a"], 11.0, 6.6; x0, y1 = -5.5, 2.85; c.save(); c.rectangle(x0, y1 - H, W * v["p"], H); c.clip(); c.translate(x0, y1); c.scale(W / 1000, -H / 600); c.set_source_surface(FSURF, 0, 0); c.get_source().set_filter(cairo.FILTER_NEAREST); c.paint_with_alpha(a * mix(1, .55, v["lit"])); c.restore()
    if v["lit"] > 0: s = 20 * W / 1000; glow(c, -2.2, -.4, .9, GOLD, .8 * a * v["lit"]); rect(c, -2.2 - s / 2, -.4 - s / 2, s, s, GOLD, a * v["lit"]); ring(c, -2.2, -.4, mix(1.6, .42, v["lit"]), .05, INK, a * v["lit"])


# a hundred fits, each with eight tenths of the runs
SETS = [R.permutation(120) < 96 for _ in range(100)]; QX = R.uniform(-1, 1, 120); QY = R.normal(0, .72, 120); SL = np.array([np.polyfit(QX[s], QY[s], 1)[0] for s in SETS]); SL = (SL - SL.mean()) / SL.std()
def again(m, c, v):
    a = v["a"]; k = int(np.clip(v["k"], 0, 9)); s = SETS[k]; x = 5.2 * QX; b = SL[k] * .055 + .32
    for i in range(120): disc(c, x[i], 1.0 + .32 * x[i] + .8 * QY[i], .07 if s[i] else .055, DM if s[i] else "#3C4354", a * (.95 if s[i] else .8))
    beam(c, (-5.7, 1.0 - 5.7 * b), (5.7, 1.0 + 5.7 * b), GOLD, a, .06); stroke(c, [(-6.2, -2.6), (6.2, -2.6)], .035, EDGE, a); n = v["n"]
    for i in range(100):
        g = float(np.clip(n - i, 0, 1))
        if g > 0: X = 1.55 * SL[i]; stroke(c, [(X, -2.55 + .5 * (1 - g)), (X, -1.95 + .5 * (1 - g))], .05, GOLD, a * g * .75)
    if v["br"] > 0: L = 1.55 * 2.4 * v["br"]; arrow(c, (0, -3.0), (-L, -3.0), .05, INK, a, .22); arrow(c, (0, -3.0), (L, -3.0), .05, INK, a, .22)


# the balls: across is the slope each fit gives, the height is how badly the formula fits
VC = XR(.5126); hill = lambda x: -.95 + 3.0 * np.abs((x - VC) / 5.75) ** 3; B0 = XR(.4545) + R.uniform(-.05, .05, 100); B1 = VC + 1.8 * np.clip(R.normal(0, 1, 100), -2.1, 2.1); STACK = np.arange(100)
def roll(m, c, v):
    a = v["a"]; xs = np.linspace(-6.3, 6.2, 160); ink(c, "#1D2130", a); c.move_to(-6.3, -1.45); [c.line_to(x, hill(x)) for x in xs]; c.line_to(6.2, -1.45); c.close_path(); c.fill(); stroke(c, [(x, hill(x)) for x in xs], .06, SOFT, a); ruler(c, -2.75, a)
    if v["demo"] > 0 and v["da"] > 0: x = mix(B0[0], VC, v["demo"]); [gdot(c, mix(B0[0], VC, max(0, v["demo"] - .04 * j)), hill(mix(B0[0], VC, max(0, v["demo"] - .04 * j))) + .2, .17, INK, a * v["da"] * (1 - .17 * j)) for j in range(5)]
    if v["in"] > 0:
        for i in range(100):
            p = float(np.clip(v["go"] * 1.35 - .35 * i / 100, 0, 1)); p = p * p * (3 - 2 * p); x = mix(B0[i] + .16 * v["tw"], B1[i], p); row, col = i // 10, i % 10; h0 = .13 + .115 * row; h1 = .11 + .16 * (i % 7) * np.exp(-((B1[i] - VC) / 1.6) ** 2)
            disc(c, x + (col - 4.5) * .035 * (1 - p), hill(x) + mix(h0, h1, p), .085, GOLD, a * v["in"] * .9); ring(c, x + (col - 4.5) * .035 * (1 - p), hill(x) + mix(h0, h1, p), .085, .014, BG, a * v["in"])
    if v["stop"] > 0: span(c, .454, .455, -2.3, .4, GOLD, a * v["stop"])
    if v["ok"] > 0: span(c, .5126 - .018, .5126 + .018, -1.75, .2, GOLD, a * v["ok"], v["ok"])
    if v["two"] > 0: span(c, .488, .502, -2.08, .2, DM, a * v["two"], v["two"]); span(c, .462, .534, -2.41, .2, DM, a * v["two"], v["two"])


class Sure(Clocked):
    T = T
    def construct(self):
        # ---- three ranges
        W = Painted(ways, a=1., w0=0., w1=0., w2=0., ask=0., ln=1., gr=.05, tr=0.); tk = ticks(-2.88); ax = label("slope of DeepMind's line", 0, -3.35, 26, SOFT); src = source("Hoffmann et al. 2022, Table 2"); h = label("0.50", -1.2, 3.25, 44, DM, "BOLD"); self.add(W); self.play(*[FadeIn(x) for x in (W, tk, ax, h, src)], run_time=.3); self.go(W.to("gr", 1.), t=1.2); hl = label("how sure?", .85, 3.25, 32); self.at("a1", 2.4); self.go(FadeIn(hl), W.to("tr", 1.), t=.4)
        nm = [label(w[0], (3.0, 5.15, -3.1)[i], 1.95 - 1.5 * i, 30, GOLD if i == 2 else DM) for i, w in enumerate(WAYS)]; self.at("a1", 3.95); self.go(W.to("ln", 0.), t=.35)
        for i in range(3): self.go(W.to("w%d" % i, 1. if i < 2 else .001), FadeIn(nm[i]), t=.5)
        rg = [label("0.488 to 0.502", 0, 2.45, 25, SOFT), label("0.462 to 0.534", -.2, .95, 25, SOFT)]; self.at("a1", 6.5); self.go(*[FadeIn(x) for x in rg], t=.4); self.at("a1", 8.6); self.go(W.to("w2", 1.), t=.6); r3 = VGroup(label("0.454", -5.8, -1.75, 34, GOLD, "BOLD"), label("to 0.455", -3.85, -1.75, 34, GOLD, "BOLD")); self.at("a1", 9.5); self.go(FadeIn(r3[0]), t=.3); self.at("a1", 11.7); self.go(FadeIn(r3[1]), t=.3); self.at("a1", 12.7); self.go(W.to("ask", 1.), t=.4)
        # ---- four times the dots, half the wobble
        self.at("b1", -.2); C = Painted(cloud, a=1., n=60., br=0., was=0.); il = tag(); self.play(*[FadeOut(x) for x in (W, tk, ax, h, hl, src, *nm, *rg, r3)], FadeIn(C), FadeIn(il), run_time=.45); self.remove(W); q = label("Epoch AI, 2024", -4.4, 3.1, 32); self.at("b1", .9); self.go(FadeIn(q), t=.4); self.at("b1", 3.6); self.go(C.to("br", 1.), t=.4)
        self.at("b1", 5.6); f = label("4 times the dots", -3.6, 2.35, 40, DM, "BOLD"); self.go(C.to("n", 240.), C.to("was", 1.), t=1.9); self.go(FadeIn(f), t=.3); g = label("half the wobble", 2.6, -2.5, 40, GOLD, "BOLD"); self.at("b1", 8.4); self.go(FadeIn(g), t=.35)
        # ---- the recovered runs
        self.at("c1", -.25); F = Painted(figure, a=1., scan=0., fit=0.); n2 = label("240 runs, read from the colours", 0, 3.3, 36); bx = label("budget", 0, -3.1, 26, SOFT); by = label("size", -6.35, 2.75, 26, SOFT); i2 = tag("illustration of the figure"); s4 = source("Besiroglu et al. 2024"); self.play(*[FadeOut(x) for x in (C, q, f, g, il)], *[FadeIn(x) for x in (F, bx, by, i2, s4)], run_time=.4); self.remove(C); self.at("c1", .5); self.go(FadeIn(n2), t=.4); self.go(F.to("scan", 1., rate_func=linear), t=2.7); self.at("c1", 4.0); self.go(F.to("fit", 1.), t=.9)
        self.at("c1", 5.1); V = Painted(widths, a=1., e=0., d=0., ask=0.); tk = ticks(-2.43); ax = label("slope", 0, -2.95, 26, SOFT); self.play(*[FadeOut(x) for x in (F, n2, bx, by, i2)], *[FadeIn(x) for x in (V, tk, ax)], run_time=.4); self.remove(F); w1 = label("Epoch, 240 runs", XR(.5126), 1.95, 32, GOLD); w2 = label("DeepMind, third way", -1.95, -.55, 32, DM); self.go(V.to("e", 1.), V.to("d", 1.), FadeIn(w1), FadeIn(w2), t=.7); t5 = label("50 times as wide", 3.6, -.55, 40, INK, "BOLD"); self.at("c1", 6.8); self.go(FadeIn(t5, scale=1.15), t=.35); wq = label("how many runs for this?", -1.95, -1.4, 34); self.at("c1", 8.5); self.go(FadeIn(wq), V.to("ask", 1.), t=.4)
        # ---- six hundred thousand
        self.at("d1", -.2); E = Painted(field, a=1., p=0., lit=0.); e = VGroup(label("50 × 50", -4.0, 3.15, 44, INK, "BOLD"), label("× 240", -1.75, 3.15, 44, INK, "BOLD"), label("= 600,000 runs", 2.3, 3.15, 44, GOLD, "BOLD")); self.play(*[FadeOut(x) for x in (V, tk, ax, w1, w2, t5, wq)], FadeIn(E), run_time=.35); self.remove(V); [x.set_opacity(0) for x in e[:2]]; self.add(e[0], e[1]); self.play(E.to("p", 1., rate_func=linear, run_time=4.0), Succession(Wait(.35), e[0].animate(run_time=.3).set_opacity(1), Wait(1.0), e[1].animate(run_time=.3).set_opacity(1))); self.at("d1", 4.4); self.go(FadeIn(e[2], scale=1.15), t=.35); k = plate("DeepMind: a little over 400", 1.75, -.4, 34); self.at("d1", 6.4); self.go(E.to("lit", 1.), t=.8); self.go(FadeIn(k), t=.35)
        # ---- repeats
        self.at("e1", -.2); G = Painted(again, a=1., k=0., n=0., br=0.); il = tag(); ex = typed(["the same fit, 100 times,", "each with other runs"], -6.2, 3.15, 34, .55); self.play(*[FadeOut(x) for x in (E, e, k)], FadeIn(G), FadeIn(il), FadeOut(s4), run_time=.4); self.remove(E); self.at("e1", 3.0); self.go(FadeIn(ex), t=.4); self.play(G.to("k", 8.99, rate_func=linear), G.to("n", 100., rate_func=lambda t: t ** 1.6), run_time=4.4); sc = label("how far do they scatter?", 0, -3.55, 30); self.go(G.to("br", 1.), FadeIn(sc), t=.5)
        # ---- balls
        self.at("f1", -.2); H = Painted(roll, a=1., demo=0., da=1., tw=0., go=0., stop=0., ok=0., two=0., **{"in": 0.}); tk = ticks(-3.28, 22); s5 = source("Besiroglu et al. 2024, pp. 4 and 5"); self.play(*[FadeOut(x) for x in (G, ex, sc)], *[FadeIn(x) for x in (H, tk, s5)], run_time=.4); self.remove(G); o = label("one fit", -2.2, 1.9, 34); self.go(FadeIn(o), t=.3); self.at("f1", 1.1); self.go(H.to("demo", 1., rate_func=rate_functions.ease_in_out_sine), t=1.7); self.go(H.to("da", 0.), H.to("in", 1.), FadeOut(o), t=.35); st = label("stopped at the start", -.9, 1.9, 40, RED, "BOLD"); self.at("f1", 3.6); self.go(H.to("tw", 1.), t=.5); self.go(FadeIn(st), t=.3); ag = label("“they all agree”", -2.75, -2.42, 30, GOLD); self.at("f1", 6.5); self.go(H.to("stop", 1.), FadeIn(ag), t=.45)
        cf = label("confirmed by one of the authors", 1.6, 3.1, 30); self.at("g1", .3); self.go(FadeIn(cf), FadeOut(ag), t=.4); self.at("g1", 2.1); self.go(FadeOut(st), FadeOut(cf), H.to("stop", 0.), t=.3); self.go(H.to("go", 1., rate_func=linear), t=2.0); z = label("0.51", VC, 1.0, 66, GOLD, "BOLD"); self.go(FadeIn(z, scale=1.2), H.to("ok", 1.), t=.4); nn = VGroup(label("third way", 5.0, -1.83, 24, GOLD), label("first", 1.0, -2.16, 24, DM), label("second", 4.35, -2.49, 24, DM)); self.go(FadeIn(nn[0]), t=.25); self.at("g1", 6.0); self.go(H.to("two", 1.), FadeIn(nn[1]), FadeIn(nn[2]), t=.6); self.finish(END)
