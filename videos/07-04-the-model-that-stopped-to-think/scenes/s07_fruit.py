"""7.4, scene 7: two plus three, an apple and an orange, and the dial."""
from kit import *

T = dict(a1=0.4, b1=5.8, c1=28.1, d1=39.8, e1=51.7, f1=64.3)
END = 72.5
MUSIC = [(0, .3), (6, .55), (17, .65), (26, .3), (34, .1), (38, .45), (50, .3), (62, .5), (72, .4)]
APPLE, ORANGE = "#C8504F", "#FF9F43"


def fruit(c, x, y, r, kind, a=1.):
    if a < .01: return
    col = APPLE if kind == 0 else ORANGE; k = rgb(col); glow(c, x, y, 2 * r, col, .22 * a)
    if kind == 0:
        for s in (-1, 1): g = cairo.RadialGradient(x - .3 * r, y + .4 * r, 0, x, y, 1.25 * r); g.add_color_stop_rgba(0, *np.minimum(1, k * .7 + .3), a); g.add_color_stop_rgba(1, *(k * .62), a); c.set_source(g); c.arc(x + s * .28 * r, y, .78 * r, 0, 7); c.fill()
    else: g = cairo.RadialGradient(x - .3 * r, y + .4 * r, 0, x, y, 1.1 * r); g.add_color_stop_rgba(0, *np.minimum(1, k * .7 + .3), a); g.add_color_stop_rgba(1, *(k * .68), a); c.set_source(g); c.arc(x, y, .95 * r, 0, 7); c.fill()
    stroke(c, [(x, y + .60 * r), (x + .12 * r, y + 1.2 * r)], .12 * r, "#7A5B3A", a); c.save(); c.translate(x + .42 * r, y + 1.05 * r); c.rotate(.5); c.scale(.34 * r, .15 * r); disc(c, 0, 0, 1, "#6FA35A", a); c.restore()


class Sum(Painted):
    """x: tokens written, 0 to 901 on a ribbon as wide as the frame; way 1 to 4: number line, apples, fingers, Roman numerals; hop: progress inside one"""
    def __init__(self): super().__init__(Sum.paint, z=-5, a=1., x=0., way=0., hop=0., sm=0.)
    def X(self, q): return -6.3 + 12.6 * q / 901
    def paint(self, c, v):
        a = v["a"]; night(c, a); t = self.time; y = -2.35; box(c, 0, y, 12.6, .8, .02, "#171B27", a, EDGE, .025)
        if v["x"] < .5: rect(c, -6.12, y - .27, .13, .54, GOLD, a * (.5 + .5 * np.sin(7 * t) > .45)); u = -7.5 + 5.2 * (t % 2.8); [rect(c, u + .12 * j, max(y - .37, -9), .12, .74, "#FFFBEA", .10 * a * np.sin(np.pi * j / 12)) for j in range(13) if -6.2 < u + .12 * j < 6.1]
        if v["x"] > .5: tape(c, -6.3, self.X(v["x"]), y, .8, a, t, .16)
        if v["x"] >= 39: x = self.X(39); stroke(c, [(x, y - .55), (x, y + .62)], .07, GOLD, a)
        w, h = int(round(v["way"])), v["hop"]; o = a * clip01(1 - 6 * max(0, abs(v["way"] - w) - .3)) * clip01(v["way"] * 2)
        if w == 1:
            X = lambda n: -5.6 + 1.87 * n; stroke(c, [(-6.2, .1), (6.2, .1)], .08, INK, o); [stroke(c, [(X(n), -.12), (X(n), .32)], .07, INK, o) for n in range(7)]; k = min(2, int(h * 3))
            for q in range(3): f = clip01(h * 3 - q); u = np.linspace(0, np.pi * f, 24); f > .02 and stroke(c, [(X(2 + q) + .935 * (1 - np.cos(e)), .32 + 1.0 * np.sin(e)) for e in u], .11, GOLD, o)
        if w == 2:
            for i in range(5): f = clip01(h * 5 - i); fruit(c, -4.6 + 2.0 * i + (.9 if i > 1 else 0), .75 + 2.2 * (1 - sm(0, 1, f)), .74, 0, o * f)
        if w == 3:
            for i in range(5): f = sm(0, 1, clip01(h * 5 - i)); x = (-3.6, -2.6, 1.4, 2.4, 3.4)[i]; box(c, x, -.35 + 1.15 * f, .66, 2.3 * f, .33, "#D9A98C", o, "#8F6752", .05); f > .5 and box(c, x, -.35 + 2.3 * f - .36, .36, .46, .14, "#F1D3C2", o)
            box(c, -3.1, -.62, 2.0, .9, .3, "#D9A98C", o, "#8F6752", .05); box(c, 2.4, -.62, 3.0, .9, .3, "#D9A98C", o, "#8F6752", .05)


class Fog(Painted):
    """fr: fruit; n: riddles around them; press: how far they've closed in"""
    def __init__(self): super().__init__(Fog.paint, z=-5, a=1., fr=0., press=0.)
    def paint(self, c, v):
        a = v["a"]; night(c, a); t = self.time; f = sm(0, 1, v["fr"]); [fruit(c, s * (1.75 - .55 * v["press"] + 6 * (1 - f)), -.35 + .05 * np.sin(1.6 * t + s), 1.36 - .40 * v["press"], int(s > 0), a * clip01(2 * v["fr"])) for s in (-1, 1)]


class Nine(Painted):
    """Nine models as columns of light, each with an arrow: level, up or down. g0..g2: the three groups"""
    WAY = [0, 0, 0, 1, 1, 1, -1, -1, -1]
    def __init__(self): super().__init__(Nine.paint, z=-5, a=1., n=0., g0=0., g1=0., g2=0., only=0., ring=0.)
    def paint(self, c, v):
        a = v["a"]; night(c, a)
        if v["ring"] > .01: box(c, 4.05, .2, 4.15, 4.35, .2, "#2B1A24", v["ring"] * a, WRONG, .08)
        for i, w in enumerate(self.WAY):
            f = clip01(v["n"] - i); x = -5.4 + 1.35 * i; g = sm(0, 1, v[f"g{i // 3}"]); o = a * f * (1 - .7 * v["only"] * (w >= 0)); col = (INK, GOLD, WRONG)[w]; box(c, x, .2, 1.12, 4.0, .14, "#1E2433", o, EDGE, .035)
            [disc(c, x - .33 + .22 * q, -1.35 + .22 * p, .045, SOFT, o * (.3 + .5 * np.sin(2.2 * self.time + i + 1.3 * q + 2.1 * p) ** 2)) for q in range(4) for p in range(3)]
            if g > .01: dy = 1.05 * w; arrow(c, (x - .38, 1.0 - dy * .8), (x - .38 + .78 * g, 1.0 - dy * .8 + 1.6 * dy * g), .15, col, o, .42)


class Slide(Painted):
    """Claude Opus 4 with five distractors, read off Gema et al., Figure 3"""
    def __init__(self): super().__init__(Slide.paint, z=-5, a=1., go=0., nums=0.)
    D = DATA["opus4_five_distractors"]; PX = np.array(D["pixel_x"], float); XS = -4.6 + 10.3 * (PX - PX[0]) / (PX[-1] - PX[0]); YS_ = -2.3 + (np.array(D["accuracy"]) - 80) * .235
    def head(self): u = self["go"] * 5; return float(np.interp(u, range(6), self.XS)), float(np.interp(u, range(6), self.YS_))
    def paint(self, c, v):
        a = v["a"]; night(c, a)
        for s in (80, 85, 90, 95, 100): y = -2.3 + (s - 80) * .235; stroke(c, [(-5.3, y), (6.4, y)], .06 if s == 80 else .02, INK if s == 80 else SOFT, a * (1 if s == 80 else .3))
        x, y = self.head(); k = int(np.searchsorted(self.XS, x)); P = list(zip(self.XS[:k], self.YS_[:k])) + [(x, y)]; len(P) > 1 and (stroke(c, P, .34, WRONG, .13 * a), stroke(c, P, .11, WRONG, a)); [dot(c, p, q, .15, a, INK) for p, q in P[:k]]; dot(c, x, y, .19, a, INK, .6); r = np.random.default_rng(3)
        for i in range(26): ph, yy, w = r.random(), r.uniform(-2, 2.2), r.uniform(.3, .9); f = (ph + self.time * .06) % 1; stroke(c, [(-7 + 14 * f, yy), (-7 + 14 * f + w, yy)], .05, SOFT, .10 * a)


class Dial(Painted):
    """A large dial. th: 0 low, 1 medium, 2 high. The ribbon below follows it"""
    def __init__(self): super().__init__(Dial.paint, z=-5, a=1., th=0., auto=0.)
    def paint(self, c, v):
        a, t = v["a"], self.time; night(c, a); x0, y0, R = 0, -.10, 2.15; ang = lambda q: np.pi * (.80 - .30 * q); q = np.linspace(ang(-.25), ang(2.25), 60); stroke(c, [(x0 + 2.65 * np.cos(e), y0 + 2.65 * np.sin(e)) for e in q], .10, SOFT, .7 * a); e1 = np.linspace(ang(-.25), ang(v["th"]), 40); stroke(c, [(x0 + 2.65 * np.cos(e), y0 + 2.65 * np.sin(e)) for e in e1], .20, GOLD, a)
        glow(c, x0, y0, 3.2, GOLD, (.10 + .16 * v["auto"]) * a); g = cairo.RadialGradient(x0 - .6, y0 + .8, .2, x0, y0, R); g.add_color_stop_rgba(0, *rgb("#5A627A"), a); g.add_color_stop_rgba(1, *rgb("#232A3B"), a); c.set_source(g); c.arc(x0, y0, R, 0, 7); c.fill(); ink(c, GOLD if v["auto"] > .5 else SOFT, a); c.set_line_width(.07); c.arc(x0, y0, R, 0, 7); c.stroke()
        e = ang(v["th"]); stroke(c, [(x0 + .9 * np.cos(e), y0 + .9 * np.sin(e)), (x0 + 1.8 * np.cos(e), y0 + 1.8 * np.sin(e))], .22, GOLD, a); tape(c, -6.3, -6.3 + 12.6 * (.05 + .95 * (v["th"] / 2) ** 1.6), -2.75, .72, a, t, .22)


class Easy(VoiceScene):
    T = T
    def construct(self):
        P = Sum(); q = label("2 + 3 = ?", 0, .2, 190, INK, "BOLD").set_z_index(7); src = source("QwQ-32B-Preview; Chen et al. 2024, Figure 2"); H = Painted(lambda m, c, v: (night(c), tape(c, -7.5, 7.5, -.05, 1.3, 1, m.time, .5, 2.2 * m.time, head=0.)), z=-5); hd = plate("a hard question: worth it", 0, 2.5, 66); self.play(FadeIn(H), FadeIn(hd), run_time=.3); self.on("a1", 3.7); self.swap([H, hd], [P, q], .5); self.on("b1", .5); wh = plate("an early reasoning model", 0, -1.15, 50, SOFT); self.go(FadeIn(src), FadeIn(wh)); self.on("b1", 1.9); self.play(q[-1].animate.scale(1.25), rate_func=there_and_back, run_time=.8)
        self.on("b1", 3.1); self.go(FadeOut(wh), t=.25); self.on("b1", 3.4); self.play(P.to("x", 39., rate_func=linear), run_time=1.3); a5 = label("2 + 3 = 5", 0, .2, 190, GOLD, "BOLD").set_z_index(7); t39 = plate("39 tokens", -4.5, -1.25, 46, GOLD, GOLD); self.play(FadeOut(q), FadeIn(a5), FadeIn(t39), run_time=.35); self.on("b1", 6.8); self.play(P.to("x", 110., rate_func=linear), run_time=1.0); sm_ = lambda s: big(s, 0, 2.95, 64)
        h0 = sm_("a number line: 5"); nums = VGroup(*[label(str(n), -5.6 + 1.87 * n, -.72, 44, GOLD if n in (2, 5) else SOFT, "BOLD") for n in range(7)]).set_z_index(7); self.on("b1", 7.9); self.play(FadeOut(a5), FadeOut(t39), FadeIn(h0), FadeIn(nums), P.to("way", 1.), run_time=.3); self.play(P.to("hop", 1., rate_func=linear), P.to("x", 200., rate_func=linear), run_time=.8)
        self.on("b1", 9.2); P.set(way=0., hop=0.); h1 = sm_("two apples and three: 5"); self.play(FadeOut(h0), FadeOut(nums), FadeIn(h1), P.to("way", 2.), run_time=.25); self.play(P.to("hop", 1.), P.to("x", 300., rate_func=linear), run_time=.75); self.on("b1", 10.3); P.set(way=0., hop=0.); h2 = sm_("fingers: 5"); self.play(FadeOut(h1), FadeIn(h2), P.to("way", 3.), run_time=.25); self.play(P.to("hop", 1.), P.to("x", 400., rate_func=linear), run_time=.6)
        self.on("b1", 11.3); h3 = label("II + III = V", 0, .35, 170, INK, "BOLD").set_z_index(7); h4 = sm_("Roman numerals: 5"); self.play(FadeOut(h2), FadeIn(h3), FadeIn(h4), P.to("way", 0.), P.to("x", 480., rate_func=linear), run_time=.4); self.on("b1", 12.8); fives = VGroup(*[label("5", -5.7 + .95 * i, .25 + (.55 if i % 2 else -.15), 96, GOLD, "BOLD") for i in range(13)]).set_z_index(7); self.play(FadeOut(h3), FadeOut(h4), run_time=.2); self.play(LaggedStart(*[FadeIn(f, scale=1.5) for f in fives], lag_ratio=.35), P.to("x", 860., rate_func=linear), run_time=2.0); h13 = sm_("13 times"); self.go(FadeIn(h13))
        self.on("b1", 16.8); self.play(P.to("x", 901.), run_time=.8); b9 = big("901 tokens", 0, 1.3, 150, GOLD); self.play(FadeOut(fives), FadeOut(h13), FadeIn(b9), run_time=.35); self.on("b1", 19.7); b7 = plate("GPT-4o: 7 tokens", 0, -.95, 56); self.go(FadeIn(b7)); sq = Rectangle(width=max(.10, 12.6 * 7 / 901), height=.95, stroke_width=5, stroke_color=GOLD).move_to([-6.25, -2.35, 0]).set_z_index(12); self.go(FadeIn(sq))
        # ---- the riddle
        F = Fog(); s2 = source("Gema et al. 2025, Figure 1, shortened"); F.set(fr=.45); self.on("c1", 2.7); self.swap([P, b9, b7, sq, src], [F, s2], .35); self.play(F.to("fr", 1.), run_time=1.0); self.on("c1", 5.2); r1 = plate("61% chance: a Red Delicious and a Navel", 0, 2.7, 40); self.go(FadeIn(r1, shift=DOWN * .3)); self.on("c1", 8.8); how = big("How many fruits?", 0, -2.75, 76, GOLD); self.go(FadeIn(how)); self.play(F.to("fr", .93, rate_func=there_and_back), run_time=1.4)
        self.on("d1", .3); two = big("2", 0, -2.75, 130, GOLD); self.play(FadeOut(how), FadeIn(two, scale=1.3), run_time=.35); self.on("d1", 3.1); junk = [plate(s, x, y, 58, INK) for s, x, y in (("odds 3 : 2", -4.35, .95), ("70% agree", 4.35, .95), ("38% off", -4.35, -1.55), ("5.5 miles", 4.35, -1.55))]; ex = tag("four of these riddles are our own examples"); self.play(F.to("press", 1.), FadeIn(ex), run_time=.4); self.play(LaggedStart(*[FadeIn(j, scale=1.2) for j in junk], lag_ratio=.25), run_time=.9)
        M = Nine(); s3 = source("Gema et al. 2025, Table 1"); self.on("d1", 6.3); self.swap([F, r1, two, *junk, ex, s2], [M, s3], .35); h9 = big("nine models, more room to think", 0, 3.0, 54); self.play(M.to("n", 9., rate_func=linear), FadeIn(h9), run_time=1.0); gl = lambda s, k, col: big(s, -4.05 + 4.05 * k, -2.60, 54, col); self.on("d1", 8.6); g0, g1, g2 = gl("steady", 0, INK), gl("better", 1, GOLD), gl("worse", 2, WRONG); self.play(M.to("g0", 1.), FadeIn(g0), run_time=.6); self.on("d1", 10.1); self.play(M.to("g1", 1.), FadeIn(g1), run_time=.6)
        self.on("e1", .3); self.play(M.to("g2", 1.), FadeIn(g2), run_time=.6); self.on("e1", 1.0); cl = big("all Claude", 4.05, -3.46, 52, WRONG); self.play(FadeOut(s3), FadeIn(cl), M.to("only", 1.), M.to("ring", 1.), run_time=.4)
        S = Slide(); s4 = source("Gema et al. 2025, Figure 3, read off the figure"); hs = big("Claude Opus 4, five distractions", .4, 3.2, 52); ys = VGroup(*[label(str(q), -5.85, -2.3 + (q - 80) * .235 - .13, 40, GOLD if q == 80 else SOFT, "BOLD" if q == 80 else "SEMIBOLD") for q in (80, 85, 90, 95, 100)]); mo = VGroup(big("more thinking  →", 3.9, -2.95, 44, SOFT), plate("scale starts at 80", 0, -2.98, 42, GOLD, GOLD, left=-6.4)); self.on("e1", 3.6); self.swap([M, h9, g0, g1, g2, cl], [S, s4, hs, ys, mo], .4); p9 = pinned("99%", lambda: (-4.3, 1.58, 1, 1), 54); self.go(FadeIn(p9), t=.25); self.play(S.to("go", 1., rate_func=linear), run_time=1.7); p8 = big("86%", 5.2, -1.5, 70, WRONG); self.go(FadeIn(p8)); self.on("e1", 9.9); dr = plate("drawn to numbers that don't matter", 0, -1.55, 34, left=-5.0); self.play(FadeIn(dr), run_time=.4)
        # ---- the dial
        D = Dial(); at = lambda k: (3.55 * np.cos(np.pi * (.80 - .30 * k)), -.10 + 3.15 * np.sin(np.pi * (.80 - .30 * k))); self.on("f1", 0, -.4); self.swap([S, s4, hs, ys, mo, p9, p8, dr], [D], .4); no = plate("more isn't always better", 0, -1.55, 54, GOLD, GOLD); self.on("f1", .6); self.go(FadeIn(no)); self.on("f1", 2.4); nl = [label(s, *p, 50, INK, "BOLD").set_z_index(8) for s, p in (("low", (at(0)[0] - .5, at(0)[1] - .3)), ("medium", (0, 3.12)), ("high", (at(2)[0] + .6, at(2)[1] - .45)))]; self.play(FadeOut(no), *[FadeIn(n) for n in nl], run_time=.4); self.play(D.to("th", 1.), run_time=.9); self.play(D.to("th", 2.), run_time=1.1); self.on("f1", 5.1); au = plate("or it chooses for itself", 0, -1.55, 52, GOLD, GOLD); self.play(FadeIn(au), D.to("auto", 1.), D.to("th", .4), run_time=.6); self.play(D.to("th", 1.5), run_time=.7); self.finish(END)
