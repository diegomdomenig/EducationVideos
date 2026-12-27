"""9.4, scene 3: nobody asked."""
from kit import *
from kit import _rnd

T = dict(a1=0.5, b1=10.0, b2=23.9, c1=29.4, d1=47.2, e1=53.4, e2=65.3, f1=72.5, g1=83.0)
END = 90.5
MUSIC = [(0, .4), (10, .5), (23, .4), (30, .45), (44.6, .15), (47, .7), (54, .45), (57, .6), (72, .4), (83, .55), (90, .5)]
X, ASKED, NOT = (0, 2.5, 20, 40, 60, 80, 100), (98.7, 99.6, 99.6, 99.4, 99.6, 99.6, 98.7), (91, 68, 45, 40, 37, 36, 36)          # TriggerBench, Figure 4, by eye
RULE, PLACE = (98.5, 94, 91.5, 93, 89, 87, 89), (81.5, 40, 31.5, 27, 19.5, 20.5, 19)                                            # Figure 10b, by eye
AX = lambda x: -4.85 + 10.6 * x / 100
AY = lambda y: -1.95 + 4.75 * y / 100


def cello(c, x, y, k, turn, a=1., ghost=False):
    c.save(); c.translate(x, y); c.rotate(turn); c.scale(k, k); c.new_path(); c.move_to(0, 1.0); c.curve_to(.55, 1.05, .62, .45, .36, .22); c.curve_to(.30, .10, .34, 0, .48, -.10); c.curve_to(.86, -.42, .62, -1.12, 0, -1.10); c.curve_to(-.62, -1.12, -.86, -.42, -.48, -.10); c.curve_to(-.34, 0, -.30, .10, -.36, .22); c.curve_to(-.62, .45, -.55, 1.05, 0, 1.0); c.close_path()
    if ghost: ink(c, INK, a); c.set_line_width(.07); c.set_dash([.16, .13]); c.stroke(); c.set_dash([])
    else: ink(c, "#A5562A", a); c.fill_preserve(); ink(c, "#5C2C14", a); c.set_line_width(.05); c.stroke(); oval(c, -.12, -.35, .22, .45, "#D08A4C", .55 * a); [stroke(c, [(s * .26, .05), (s * .30, -.30)], .05, "#3A1B0C", a) for s in (-1, 1)]
    rect(c, 0, 1.35, .15, 1.5, "#3A1B0C", a if not ghost else 0); rect(c, 0, 2.15, .24, .34, "#3A1B0C", a if not ghost else 0); [stroke(c, [(s * .04, 2.0), (s * .06, -.55)], .015, "#E9E2D0", .8 * a) for s in (-1, 1) if not ghost]; c.restore()


class Taxi(Painted):
    """A taxi at night. way: how far the town has gone by. load 0..1: the cello goes into the boot. ghost: its outline shows through. talk: chat bubbles so far. there: the concert hall."""
    def __init__(self, **v): self.say = [Word(s, 36, INKB) for s in ("Rain tomorrow?", "A good podcast?", "Book a table for 8", "I’ve arrived.")]; self.sign = Word("TAXI", 34, "#23242B"); super().__init__(Taxi.paint, -5, **(dict(way=0., load=0., ghost=0., talk=0., there=0., drive=0.) | v))
    def paint(self, c, v):
        a, w = v["a"], v["way"]; shade(c, 0, 4, 0, -4, [(0, "#0B0E19", a), (.7, "#1B2236", a), (1, "#10131D", a)]); c.paint()
        for i in range(26):
            u = _rnd[i]; X = ((i * 1.25 - w * .55 + 9) % 32.5) - 9.; h = 1.8 + 2.6 * u[0]; rect(c, X, -1.4 + h / 2, 1.12, h, "#141A2A", a)
            for q in range(3):
                for r in range(int(h / .55)): _rnd[(i * 11 + q * 5 + r) % 400, 1] > .55 and rect(c, X - .32 + .32 * q, -1.05 + .55 * r, .16, .26, "#FFD89A", (.30 + .5 * _rnd[(i + r) % 400, 2]) * a)
        rect(c, 0, -2.7, 14.6, 2.7, "#262B38", a); rect(c, 0, -1.42, 14.6, .12, "#4A5164", a)
        for i in range(8): X = ((i * 2.4 - w * 2.2 + 9) % 19.2) - 9.; rect(c, X, -3.25, 1.2, .10, "#C9CEDA", .8 * a)
        for i in range(4): X = ((i * 6 - w * 2.0 + 12) % 24) - 12; stroke(c, [(X, -1.4), (X, 2.5), (X + .7, 2.6)], .09, "#5A6276", a); glow(c, X + .75, 2.45, 1.5, "#FFE2AE", .8 * a); disc(c, X + .75, 2.5, .13, "#FFF3D6", a)
        if v["there"] > .01: X = 9.5 - 4.6 * v["there"]; rect(c, X, .35, 4.2, 3.5, "#CFC5AE", a); poly(c, [(X - 2.4, 2.1), (X + 2.4, 2.1), (X, 3.4)], "#E2D9C4", a); [rect(c, X - 1.6 + .8 * q, .2, .28, 3.1, "#F1EADB", a) for q in range(5)]; glow(c, X, .3, 3.0, "#FFE2AE", .35 * a)
        # the car, 7 wide, facing right
        y = -2.2 + .03 * np.sin(17 * self.time) * v["drive"]; oval(c, -.4, -2.95, 4.1, .20, "#000000", .5 * a); lid = 1 - ease(.75, 1, v["load"])
        if v["load"] < .98: q = ease(0, .8, v["load"]); cello(c, -3.1 - .3 * (1 - q), 1.95 - 2.65 * q + .06 * np.sin(1.6 * self.time), 1.0 - .25 * q, .35 + 1.15 * q, a)
        c.move_to(-4.0, y); c.curve_to(-4.15, y + 1.1, -3.9, y + 1.25, -3.2, y + 1.3); c.line_to(-2.0, y + 1.4); c.curve_to(-1.5, y + 2.6, -1.0, y + 2.75, -.2, y + 2.75); c.curve_to(.9, y + 2.75, 1.3, y + 2.5, 1.8, y + 1.45); c.curve_to(3.0, y + 1.35, 3.3, y + 1.0, 3.3, y); c.close_path(); shade(c, 0, y + 2.7, 0, y, [(0, "#F4EEDD", a), (.6, "#E3D8BC", a), (1, "#A99C7C", a)]); c.fill()
        for P in ([(-1.75, 1.45), (-1.15, 2.42), (-.15, 2.48), (-.15, 1.45)], [(.05, 1.45), (.05, 2.48), (.75, 2.38), (1.45, 1.45)]): poly(c, [(p, y + r) for p, r in P], "#27304A", a)
        stroke(c, [(-.05, y + 1.35), (-.05, y + .25)], .03, "#8D815F", a); box(c, -.2, y + 3.0, 1.5, .46, .1, "#FFFFFF", a); self.sign.draw(c, -.2, y + 3.0, .8, a); glow(c, -.2, y + 3.0, 1.2, "#FFFFFF", .5 * a); glow(c, 3.7, y + .75, 1.7, "#FFF0C8", .8 * a); disc(c, 3.15, y + .75, .17, "#FFFBEA", a)
        c.save(); c.translate(-2.05, y + 1.38); c.rotate(-1.0 * lid); box(c, -.98, .02, 2.0, .16, .06, "#D6CAA9", a); c.restore()
        if v["ghost"] > .01: cello(c, -2.95, y + .72, .52, 1.52, v["ghost"] * a, True)
        for X in (-2.75, 2.05): disc(c, X, y - .05, .62, "#15171E", a); disc(c, X, y - .05, .34, "#9AA3B5", a); [stroke(c, [(X, y - .05), (X + .32 * np.cos(-w * 3 + q), y - .05 + .32 * np.sin(-w * 3 + q))], .05, "#4A5164", a) for q in (0, 2.1, 4.2)]
        for i, q in enumerate(self.say):
            s = v["talk"] - i; o = ease(0, .25, s) * (1 - ease(.82, 1., s))
            if o > .01: X, Y = 1.9, 2.75 + .15 * s; W = q.w + .7; box(c, X, Y, W, 1.0, .3, "#F5F5F5", o * a); poly(c, [(X - .8, Y - .45), (X - .2, Y - .45), (X - 1.0, Y - .85)], "#F5F5F5", o * a); q.draw(c, X, Y, 1., o * a)


def shop(m, c, v):
    """A lit shop with milk in the window, and somebody who walks past it. go: 0 to 1."""
    a = v["a"]; shade(c, 0, 4, 0, -4, [(0, "#0E1220", a), (1, "#1C2233", a)]); c.paint(); rect(c, 0, .55, 11.6, 5.7, "#3A3340", a); glow(c, 0, .3, 7.5, "#FFD28A", .5 * a); shade(c, 0, 2.6, 0, -1.7, [(0, "#FFF0CC", a), (1, "#F2C988", a)]); c.rectangle(-5.0, -1.75, 10.0, 3.9); c.fill()
    for r, Y in enumerate((.35, -1.65)):
        rect(c, 0, Y - .06, 9.6, .12, "#8A6239", a)
        for i in range(9): X = -4.2 + 1.05 * i; box(c, X, Y + .48, .56, .95, .10, "#FFFFFF", a); box(c, X, Y + 1.10, .30, .42, .06, "#FFFFFF", a); rect(c, X, Y + 1.31, .34, .12, "#C9CEDA", a); rect(c, X, Y + .45, .56, .30, "#C7D3C0", a)
    rect(c, 0, 2.75, 10.4, 1.05, "#20242F", a); m.word.draw(c, 0, 2.75, 1., a); rect(c, 0, -3.15, 14.6, 1.8, "#2B3040", a); poly(c, [(-5.0, -2.3), (5.0, -2.3), (6.6, -4.1), (-6.6, -4.1)], "#FFD28A", .20 * a)
    X = -8.3 + 16.6 * v["go"]; s = 5.2 * v["go"] * 2 * np.pi; y = -3.35 + .07 * abs(np.sin(s)); K = "#0B0D14"
    for q in (0, np.pi): L = .62 * np.sin(s + q); stroke(c, [(X, y + 1.75), (X + .55 * L, y + .9), (X + L - .12 * (L < 0), y + .12 * max(0, np.cos(s + q)))], .36, K, a); stroke(c, [(X + L - .1, y), (X + L + .28, y)], .22, K, a)
    c.move_to(X - .55, y + 1.45); c.curve_to(X - .62, y + 2.6, X - .5, y + 3.3, X, y + 3.35); c.curve_to(X + .5, y + 3.3, X + .58, y + 2.5, X + .55, y + 1.45); c.close_path(); ink(c, K, a); c.fill(); L = -.5 * np.sin(s); stroke(c, [(X, y + 3.0), (X + .5 * L, y + 2.3), (X + L + .15, y + 1.75)], .28, K, a); disc(c, X + .08, y + 3.85, .43, K, a)


def two_sheets(m, c, v):
    paper(c, -3.45, -.45, 6.1, 5.3, .012, v["a"])
    if v["two"] > .01: paper(c, 3.45, -.45 - 1.5 * (1 - v["two"]), 6.1, 5.3, -.012, v["a"] * v["two"])


def hanging(m, c, v): glow(c, AX(64), AY(v["h"]) + .4, 2.0, "#FFFFFF", .5 * v["a"]); cake(c, AX(64), AY(v["h"]), .62, "marzipan", v["a"])


class Nobody(S):
    T, sid = T, "s03_nobody"
    def construct(self):
        A = Painted(two_sheets, two=0., a=0.); self.add(A); il = tag("illustration: this run is written by hand"); dk = INKB
        rows = VGroup(*[label(s, x, .28 - .88 * i, 44, dk) for i, (n, p) in enumerate((("marzipan", "39"), ("lemon", "34"), ("cherry", "36"), ("apple", "34"))) for s, x in ((n, -4.4), ("€" + p, -1.6))]).set_z_index(3); h1 = label("Price list", -3.45, 1.22, 56, dk, "BOLD").set_z_index(3); h2 = label("Still to do:", 3.45, .55, 56, dk, "BOLD").set_z_index(3); d = label("dessert", 3.45, -.95, 84, dk, "BOLD").set_z_index(3)
        self.play(A.to("a", 1), FadeIn(il), FadeIn(h1), run_time=.3); self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=.15), run_time=1.0); self.on("a1", "reminder", d=-.4); self.play(A.to("two", 1), run_time=.35); self.play(FadeIn(h2), FadeIn(d), run_time=.35)
        self.on("a1", "our", d=-.2); q = card("Is there anything a guest can’t eat?", 0, 3.2, 44, INK, INK); self.play(FadeIn(q, shift=DOWN * .4), run_time=.4); self.on("a1", "but", d=-.2); self.play(FadeOut(q, shift=UP * .6), run_time=.4); n = card("Mia?", 0, 3.2, 50, SOFT, EDGE); self.on("a1", "doesnt", d=-.2); self.play(FadeIn(n), run_time=.3); x = Line([-.95, 2.88, 0], [.95, 3.52, 0], stroke_width=12, color=INK).set_z_index(28); self.play(Create(x), run_time=.35)
        # ---- the taxi
        C = Taxi(a=0.); s = src("Zhang et al. 2026, TriggerBench"); self.until(self.T["b1"] - .25); self.swap([A, il, h1, h2, d, rows, n, x], [C], t=.5); self.play(FadeIn(s), run_time=.3); self.play(C.to("load", .30, rate_func=linear), run_time=self.left("b1", "cello", d=-.7)); self.play(C.to("load", 1., rate_func=linear), run_time=1.5); self.play(C.to("ghost", 1.), C.to("drive", 1.), run_time=.3)
        self.play(C.to("way", 8., rate_func=lambda t: t * t * (3 - 2 * t)), C.to("talk", 3., rate_func=linear), run_time=self.left("b1", "write", d=-.2)); self.play(C.to("way", 9.2, rate_func=rush_from), C.to("there", 1., rate_func=rush_from), C.to("talk", 3.6, rate_func=linear), C.to("drive", 0.), run_time=1.3)
        # ---- the same text, two last lines
        self.until(self.T["b2"] - .1); two = VGroup(*[VGroup(RoundedRectangle(width=6.3, height=2.2, corner_radius=.2, stroke_width=4, stroke_color=INK, fill_color=PANEL, fill_opacity=.97).move_to([x, 2.25, 0]), label(h, x, 2.8, 40, SOFT), label(b, x, 1.7, 44, INK, "BOLD")).set_z_index(12) for x, h, b in ((-3.4, "asked", "Where’s my cello?"), (3.4, "not asked", "I’ve arrived."))]); self.play(C.to("talk", 4.), run_time=.25); self.play(FadeIn(two[0], shift=UP * .3), run_time=.4); self.on("b2", "nothing", d=-.7); self.play(FadeIn(two[1], shift=UP * .3), run_time=.4)
        # ---- the chart
        self.until(self.T["c1"] - .35); ax = polyline([(AX(0), AY(103)), (AX(0), AY(0)), (AX(101), AY(0))], SOFT, 5); xt = VGroup(*[label(t, AX(v), AY(0) - .56, 35, SOFT) for v, t in ((0, "0"), (20, "20,000"), (40, "40,000"), (60, "60,000"), (80, "80,000"), (100, "100,000"))]); xl = label("tokens of other text in between", AX(50), AY(0) - 1.32, 44, INK); yt = VGroup(*[label(f"{v}%", AX(0) - .92, AY(v) - .17, 40, SOFT) for v in (0, 50, 100)]); yl = label("gets it right", AX(0) + 1.75, 3.35, 44, INK); grid = VGroup(*[Line([AX(0), AY(v), 0], [AX(100), AY(v), 0], stroke_width=1.5, color=EDGE) for v in (25, 50, 75, 100)])
        self.out(C, two, t=.25); L1 = through([AX(x) for x in X], [AY(y) for y in ASKED], INK, 10); self.play(Create(ax, run_time=.6), FadeIn(xt, run_time=.6), FadeIn(xl, run_time=.6), Create(L1, rate_func=linear, run_time=self.left("c1", "up", d=-.15))); self.on("c1", "up", d=-.1); self.play(FadeIn(yt), FadeIn(yl), FadeIn(grid), run_time=.5); s2 = label("GPT-4o (2024)", AX(76), 3.33, 54, INK, "BOLD"); self.on("c1", "gpt", d=-.2); self.play(FadeIn(s2), run_time=.3); self.on("c1", "asked", d=-.2); t1 = label("asked: 99%", AX(50), AY(99) - .80, 52, INK, "BOLD"); self.play(FadeIn(t1), L1.animate(rate_func=there_and_back).set_stroke(width=18), run_time=.8)
        self.on("c1", "what", d=-.1); dot = glow_dot([AX(0), AY(91), 0], .13).set_z_index(9); self.play(FadeIn(dot, scale=2), run_time=.4); self.play(dot.animate(rate_func=there_and_back).scale(1.7), run_time=.8); self.play(dot.animate(rate_func=there_and_back).scale(1.7), run_time=.8); self.until(self.T["d1"] - .3)
        n91 = label("91%", AX(0) + 1.35, AY(91) - .85, 52, INK, "BOLD"); L2 = through([AX(x) for x in X], [AY(y) for y in NOT], INK, 10); self.play(FadeIn(n91), run_time=.3); self.on("d1", "ends", d=-1.1); self.play(Create(L2, rate_func=linear), run_time=1.7); t2 = label("not asked: 36%", AX(80), AY(36) - .90, 52, INK, "BOLD"); self.play(FadeIn(t2), run_time=.3)
        # ---- the average comes apart
        self.on("e1", "hides", d=-.2); U, D = (through([AX(x) for x in X], [AY(y) for y in q], INK, 10) for q in (RULE, PLACE)); ghost = L2.copy().set_stroke(SOFT, 5, .45); tag2 = tag("Figures 4 and 10b, read off by eye"); self.play(FadeOut(t1), FadeOut(t2), FadeOut(n91), FadeOut(L1), FadeOut(dot), run_time=.3); self.add(ghost); self.play(ReplacementTransform(L2.copy(), U), ReplacementTransform(L2, D), FadeIn(tag2), run_time=1.6)
        self.on("e1", "touched", d=-.1); u1 = label("the message touches on the rule: 9 in 10", AX(54), AY(89) - .80, 38, INK, "BOLD"); self.play(FadeIn(u1), run_time=.35); self.on("e1", "nothing", d=-.2); u2 = label("nothing points back: 1 in 5", AX(57), AY(19) - .64, 38, INK, "BOLD"); self.play(FadeIn(u2), run_time=.35)
        K = Painted(hanging, a=0., h=44., layer=8); self.until(self.T["e2"]); self.add(K); self.play(K.to("a", 1), run_time=.4); qm = big("?", AX(84), AY(48), 110); self.on("e2", "only", d=-.2); self.play(K.to("h", 30.), run_time=1.0); self.on("e2", "real", d=-.1); self.play(FadeIn(qm), K.to("h", 42.), run_time=1.0); self.on("e2", "might", 2, d=-.3); self.play(K.to("h", 31.), run_time=.9)
        # ---- the strongest one
        self.until(self.T["f1"] - .4); s3 = src("TriggerBench, Table 3, high reasoning effort"); self.play(*[FadeOut(q) for q in (ax, xt, xl, yt, yl, grid, s2, ghost, U, D, u1, u2, tag2, qm, s)], K.to("a", 0), run_time=.35); self.remove(K)
        hd = big("GPT-5.2 at 40,000 tokens", 0, 3.3, 66); base = Line([-6.6, -2.4, 0], [6.6, -2.4, 0], stroke_width=6, color=SOFT); B1, B2 = ValueTracker(0), ValueTracker(0); H = 5.3
        col = lambda t, x: always_redraw(lambda: Rectangle(width=5.4, height=max(.01, H * t.get_value() / 100), stroke_width=0, fill_color="#F5F5F5", fill_opacity=1).move_to([x, -2.4, 0], aligned_edge=DOWN)); c1, c2 = col(B1, -3.3), col(B2, 3.3); l1, l2 = label("reminds when it should", -3.3, -3.05, 41), label("warns for nothing", 3.3, -3.05, 41); p1, p2 = big("93%", -3.3, .1, 130, INKB), big("60%", 3.3, -.8, 130, INKB)
        self.play(FadeIn(hd), FadeIn(base), FadeIn(s3), run_time=.4); self.add(c1); self.on("f1", "still", d=-1.0); self.play(B1.animate.set_value(93), FadeIn(l1), FadeIn(l2), run_time=.9); self.play(FadeIn(p1), run_time=.25); self.on("f1", "warned", d=-.2); self.add(c2); self.play(B2.animate.set_value(60), run_time=1.0); self.play(FadeIn(p2), run_time=.25)
        # ---- milk
        G = Painted(shop, a=0., go=0.); G.word = Word("MILK", 78, "#FFF0CC"); self.until(self.T["g1"] - .35); self.out(hd, base, c1, c2, l1, l2, p1, p2, s3, t=.25); self.add(G); self.play(G.to("a", 1), run_time=.3); self.play(G.to("go", 1., rate_func=linear), run_time=END - self.renderer.time - .5); self.close(END)
