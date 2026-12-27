"""11.5, scene 9: system cards, who ran the tests, a knock at a window, and a small house of your own."""
from kit import *
from s08_blanks import asks

T = dict(a1=0.4, b1=12.0, c1=20.3, d1=29.9)
END = 47.8
MUSIC = [(0, .5), (12, .4), (21, .55), (31, .5), (41, .65), (47, .4)]


class Street(Canvas):
    """Two newer, taller houses. glow: light on their papered windows."""
    base = dict(up=0., glow=0.)
    def draw(self, g, v, t):
        sky(g, t); g.rect(-7.2, -4.1, 7.2, -3.4, C["wood"] * .5, 1, 0, 0)
        for s in (-1, 1):
            u = sm(0, 1, v["up"] * 1.3 - .3 * (s > 0)); x = 3.5 * s; h = 6.3 * u; g.rect(x - 2.75, -3.4, x + 2.75, -3.4 + h, C["wall"], 1, .04, 0); [g.line([(x - 2.75, -3.4 + .42 * k), (x + 2.75, -3.4 + .42 * k)], C["seam"], .02, .6) for k in range(15) if .42 * k < h]
            if u > .98: g.poly([(x - 3.0, 2.9), (x, 3.75), (x + 3.0, 2.9)], C["wall"] * 1.12, 1, .05); g.poly([(x, 3.75), (x, 2.9), (x + 3.0, 2.9)], C["seam"], .45)
            for r in range(5):
                for c in range(4):
                    y = -2.35 + 1.12 * r; xx = x - 1.95 + 1.3 * c
                    if y + .4 > -3.4 + h: continue
                    if r == 3 and c in (1, 2): papered(g, xx, y, 1.08, .84, t, 0, 1., 1.); g.rect(xx - .54, y - .42, xx + .54, y + .42, C["gold"], .25 * v["glow"], .9 * v["glow"], .05)
                    else: f = .86 + .14 * math.sin(t * 1.4 + r * 3 + c * 5 + s); g.rect(xx - .5, y - .39, xx + .5, y + .39, C["glow"] * f, 1, .45, .05); g.rect(xx - .3 + .05 * math.sin(t + c), y - .36, xx + .05, y - .36 + .22 + .12 * ((r * 5 + c * 3) % 4), C["wood"] * .6, 1, 0, .02); pane(g, xx, y, 1.08, .84)


class Inside(Canvas):
    """Many testers in the house and two outside it."""
    base = dict(on=0., out=0.)
    def draw(self, g, v, t):
        sky(g, t); g.rect(-7.2, -4.1, 7.2, -3.3, C["wood"] * .5, 1, 0, 0); g0 = g; g = Eye(g, -2.15 * (1 - sm(0, .6, v["out"]))); g.rect(-6.7, -3.3, 2.4, .75, C["room"] * 1.3, 1, .15, .04); g.poly([(-7.0, .75), (-2.15, 1.75), (2.7, .75)], C["wall"], 1, .05); g.rect(-6.7, -3.3, 2.4, .75, C["wall"], 0, 0, .04, C["frame"], .13)
        for k in range(8):
            f = float(np.clip(v["on"] * 9 - k, 0, 1)); r, c = divmod(k, 4); x = -5.5 + 2.23 * c; y = -1.18 - 1.95 * r; g.rect(x - .95, y - .10, x + .95, y, C["wood"] * 1.7, f, 0, .03); person(g, x, y, .62, ("cloth", "teal", "leaf")[k % 3], t + k, (x + .5, y + .1), f, .5); g.rect(x + .30, y, x + .85, y + .48, C["slate"], f, .1, .03); g.rect(x + .35, y + .05, x + .80, y + .43, C["glow"], f, .5, .02)
        g = g0
        for k in range(2): f = float(np.clip(v["out"] * 2.4 - 1.4 * (k + 1) / 2, 0, 1)); x = 4.0 + 1.9 * k + 1.2 * (1 - f); person(g, x, -3.1, 1.0, ("teal", "cloth")[k], t + 3 * k, (x - .75, -1.9), f, -.7, None, 1.35); g.disc(x - .75, -2.15, .2, C["glow"], f, 1.4)


class Knock(Canvas):
    """A referee knocks and the paper comes off. tap: the hand. open_: the table shows."""
    base = dict(tap=0., open_=0.)
    def draw(self, g, v, t):
        g.rect(-7.2, -4.1, 7.2, 4.1, C["wall"] * .85, 1, 0, 0); [g.line([(-7.2, -3.4 + 1.3 * k), (7.2, -3.4 + 1.3 * k)], C["seam"], .03, .7) for k in range(6)]; x0, y0, x1, y1 = -6.3, -2.75, 2.7, 3.0; o = v["open_"]; g.rect(x0, y0, x1, y1, C["glow"] * .92, 1, .4 * o, .05); cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        if o < .99:
            with g.clip(x0, y0, x1, y1): papered(g, cx, cy - 6.5 * o * o, w, h, t, 0, 1., 1., False)
        pane(g, cx, cy, w, h, False); k = max(0, math.sin(v["tap"] * 3 * 2 * math.pi)) * .28; person(g, 5.05, -3.75, 1.45, "teal", t, (2.95 + .35 - k, .35), 1., -.8)


class Mine(Canvas):
    """A blank sheet folds itself into one small house. fold, light."""
    base = dict(fold=0., light=0.)
    def draw(self, g, v, t):
        sky(g, t); g.rect(-7.2, -4.1, 7.2, -2.6, C["wood"] * .5, 1, 0, 0); f = v["fold"]; w = 5.4 - 1.7 * f; h = 2.8 + .9 * f; y = -2.6; g.rect(-w, y, w, y + h * 1.0, C["paper"] * (.82 + .1 * (1 - f)), 1, .12, .02); r = sm(.4, 1, f)
        if r > .01: g.poly([(-w - .45 * r, y + h), (0, y + h + 2.0 * r), (w + .45 * r, y + h)], C["paper"] * .95, 1, .1); g.poly([(0, y + h + 2.0 * r), (0, y + h), (w + .45 * r, y + h)], C["wall"], .6 * r); [g.line([(-w * q, y), (-w * q, y + h)], C["wall"], .025, .7 * r) for q in (-.5, .5)]
        L = v["light"]
        if f > .9: g.rect(-1.5, y + .65, 1.5, y + 3.0, mixc(C["room"], C["glow"], L), 1, .30 * L, .05); L > .5 and person(g, 0, y + .67, .92, "teal", t, (.85, y + 1.3), L); pane(g, 0, y + 1.825, 3.0, 2.35, False)


class Night(Canvas):
    def draw(self, g, v, t): sky(g, t)


class KnockScene(Sc):
    sid, T = "s09", T
    def construct(self):
        m = House(cy=-.75, z=1.12, pencil=4.); L = six(m); Q = [asks(m, k) for k in range(4)]; self.add(m, *L, *Q); self.play(*[FadeOut(q) for q in Q], run_time=.3); self.play(*m.cam(0, 0, 1), m.to("pencil", 0), m.to("card", 1), run_time=1.5); w = note(["system card: 60 of 100 pages"], 0, 3.12, 42); self.on("a1", "system", d=-.3); self.play(FadeIn(w), run_time=.3)
        self.on("a1", "openai", d=-.3); s = Street(up=.35); self.show(s, t=.25); n = VGroup(plate("OpenAI", -3.5, -3.42, 32, INK), plate("Anthropic", 3.5, -3.42, 32, INK)); self.play(s.to("up", 1), FadeIn(n), run_time=1.0); self.on("a1", "paper", d=-.3) if any(clean(x) == "paper" for x, _ in HEARD["s09"]["a1"]) else self.on("a1", "papered", d=-.3); self.play(s.to("glow", 1), run_time=.6); self.on("a1", "ask", d=-.1); w = plate("Who ran the tests?", 0, -.35, 64, GOLD, GOLD); self.play(FadeIn(w), run_time=.35)
        self.until(T["b1"] - .3); m = Inside(on=.3); c = mid("System card, Claude Opus 5.6 and Sonnet 5.6, page 14 · illustration").shift(DOWN * .32); self.show(m, c, t=.25); self.play(m.to("on", 1), run_time=1.8, rate_func=linear); w = note(["“Most evaluations …", "were run in-house at Anthropic.”"], 0, 2.72, 40); self.on("b1", "most", d=-.2); self.play(FadeIn(w), run_time=.4); self.on("b1", "outside", d=-.5); self.play(m.to("out", 1), run_time=1.2)
        self.until(T["c1"] - .3); k = Knock(); w = label("cost", -1.8, -.20, 100, "#2A2622", "BOLD").set_z_index(7); self.show(k, w, t=.25); self.on("c1", "knocks", d=-.4); self.play(k.to("tap", 1), run_time=1.2, rate_func=linear); self.on("c1", "referee", d=-.2); n = plate("a referee", 4.9, 3.0, 34, INK); self.play(FadeIn(n), run_time=.3); k.set(tap=0.); self.play(k.to("tap", .67), run_time=.9, rate_func=linear)
        self.on("c1", "lab", d=-.2); self.play(FadeOut(w), k.to("open_", 1), run_time=.7); rows = (("R1-Zero", "$202,000"), ("examples", "$10,000"), ("R1", "$82,000"), ("in all", "$294,000")); q = VGroup(*[VGroup(says(a, -5.85, 1.95 - 1.28 * i, 44, "#2A2622"), says(b, 2.3, 1.95 - 1.28 * i, 48, "#2A2622", right=True)) for i, (a, b) in enumerate(rows)]).set_z_index(7); c = src("DeepSeek-R1, Nature 2025 · without the base model"); self.play(FadeIn(q), FadeIn(c), run_time=.4)
        self.until(T["d1"] - .3); m = House(names=1., left=0., right=0.); L = six(m); self.show(m, *L, t=.25); self.on("d1", "go", d=-.2); self.play(*m.cam(0, -2.80, 1.80), run_time=1.5); self.on("d1", "ask", d=-.1); self.play(m.to("brush", 1.4), run_time=1.15, rate_func=linear)
        self.until(T["d1"] + 5.2); i = Mine(); self.show(i, t=.25); self.play(i.to("fold", 1), run_time=1.6); self.on("d1", "test", d=-.2); self.play(i.to("light", 1), run_time=.6); self.until(T["d1"] + 13.9); self.show(Night()); endcard(self, "Testing Your Own", END)
