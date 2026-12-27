"""6.2, scene 3: how far a model has moved, in bricks, and a price on it."""
from kit import *

T = dict(a1=0.5, b1=13.0, c1=29.7, d1=44.4)
END = 52.3
MUSIC = [(0, .4), (10, .5), (14, .2), (28, .4), (40, .6), (48, .5)]
TILES = ["56", "56", "“great!”", "56", "“great!”"]; WX, WL, WR = -6.2, 7.5, 4.9


def tile(f): return mixed(-3.9, 1.0, f), 1.2 + 1.1 * np.sin(np.pi * min(1, f * 1.2)) * (1 - f)
def guess(m, c, v):
    """The bag is the new model, the player is the starting model, and their answers pay bricks into one long wall. pages: human writing on its way to the player. cord: the leash between them."""
    a, t = v["a"], m.time; h = 1.5; y0 = -2.75
    for k in range(9):
        f = v["pages"] * 2.1 - k * .135
        if 0 < f < 1: s = 1.25 - .8 * ease(.7, 1, f); x, y = mixed(-8.2, 4.7, f), mixed(.2 + .9 * np.sin(2.4 * k), .7, f); o = a * min(1, 5 * (1 - f)); box(c, x, y, 1.7 * s, 2.1 * s, .05, PAPER, o); [stroke(c, [(x - .62 * s, y + (.72 - .28 * i) * s), (x + (.62 if i < 5 else .1) * s, y + (.72 - .28 * i) * s)], .07 * s, "#8D8675", o) for i in range(6)]
    if v["cord"] > .01: cord(c, (-3.0, .9), (3.75, .5), 1.1 * (1 - v["taut"]) + .03, a * v["cord"], .17, t, .05 * v["taut"] * v["cord"])
    sack(c, -4.75 - 4 * (1 - v["bag"]), .95, 1.24, a * v["bag"]); person(c, 5.15, -.25, 2.05, a=a)
    for j, q in enumerate((.60, .35, .05)): rect(c, 2.0 + .58 * j, -.25, .46, 4.0 * q, INK, a * v["guess"]); stroke(c, [(1.85, -.25), (3.75, -.25)], .04, EDGE, a * v["guess"])
    n = v["n"]
    if n > 0: stone(c, WX, y0, WL * min(1, n / 5), h, a); hatch(c, WX + WL, y0, WR * v["red"], h, a)
    for i in range(5):          # tiles travel from the bag to the player, one after another
        f = n - i
        if 0 < f < 1: x, y = tile(f); box(c, x, y, 2.9, 1.5, .18, "#C79F62", a * min(1, 6 * f, 6 * (1 - f)), "#F0D9A8", .05)


def double(m, c, v):
    a = v["a"]; x = -4.3; h0 = 1.15; h = h0 * 2 ** v["d"]; stroke(c, [(-6.4, -2.5), (-2.2, -2.5)], .04, EDGE, a); bar(c, x, -2.5, 2.0, h, INK, a); outline(c, x, -2.5, 2.0, h0, a); bricks(c, .1, -2.5, max(0, v["b"]), 2.1, 1.15, a); s = v["s"]
    if s > .01: dial(c, 4.7, 1.05, 1.15, mixed(.55, 1., v["r"]), s * a)
    if v["l"] > .01: cord(c, (x + 1.1, -2.5 + h0), (x + 1.0, -2.5 + h), .12, v["l"] * a, .09, m.time, .02)


def posts(m, c, v):
    a = v["a"]; g = v["go"]; y1, y2 = .55, -3.25; H = 1.75
    x = -5.2 + 9.0 * g; lag = -5.2 + 9.0 * np.floor(g * 4 + 1e-6) / 4; [disc(c, -5.2 + 2.25 * k, y1 + .02, .13, SOFT, .7 * a) for k in range(5)]; stroke(c, [(-6.6, y1), (6.6, y1)], .06, EDGE, a); post(c, lag - .3, y1, H, a); cord(c, (lag - .3, y1 + H), (x + 1.3, y1 + 1.15), .35, a, .16); light(c, x + 1.3, y1 + 1.15, .38, INK, a)
    o = a * v["low"]; z = min(v["go2"], 1); x2 = -2.6 + 6.6 * z; stroke(c, [(-6.6, y2), (6.6, y2)], .06, EDGE, o); [outline(c, -6.1 + .86 * j, y2, .5, 2.9 * q, o) for j, q in enumerate((.60, .35, .12))]; post(c, -3.4, y2, H, o, ROPE); cord(c, (-3.4, y2 + H), (x2 + 1.3, y2 + 1.35), .75 * (1 - z), o, .20, m.time, .04 * z); light(c, x2 + 1.3, y2 + 1.35, .38, INK, o)


class Price(VoiceScene):
    T, sid = T, "s03_price"
    def construct(self):
        B = Bars(sure=1.); nm, num = B.names(), B.numbers(); self.play(FadeIn(B), FadeIn(nm), FadeIn(num), run_time=.3); self.play(B.to("sure", 0.), run_time=1.0); st = label("where it started", 1.5, 2.65, 58, INK, "BOLD"); self.play(B.to("old", 1.), FadeIn(st), run_time=.5)
        # ---- the two models as figures: a player who has read a lot, and a bag of new answers
        self.on("a1", "learned", d=-.25); G = Painted(guess, a=0., n=0., red=0., guess=0., bag=0., pages=0., cord=0., taut=0.); self.add(G); la = VGroup(label("the new model", -4.5, 3.2, 46, INK, "BOLD"), label("the starting model", 3.8, 3.2, 46, INK, "BOLD")); self.play(*[FadeOut(m) for m in (B, nm, num, st)], G.to("a", 1.), FadeIn(la[1]), run_time=.45); self.remove(B); self.play(G.to("pages", 1.), run_time=self.left("a1", "would", d=.1), rate_func=linear)
        self.play(G.to("bag", 1.), FadeIn(la[0]), run_time=.55); e = VGroup(); x = -6.45
        for k in range(4): q = typed(["easily" + ("," if k < 3 else "")], x, -2.65, 68, 0, WRONG, "BOLD")[0]; e.add(q); x = q.get_right()[0] + .36
        e.move_to([0, e.get_center()[1], 0])
        for k in range(4): self.on("a1", "easily", k, d=-.15); self.go(FadeIn(e[k]), t=.2)
        cr = Line(e.get_left() + LEFT * .15, e.get_right() + RIGHT * .15, color=WRONG, stroke_width=14); self.go(Create(cr), t=.35); self.on("a1", "expensive", d=-.6); self.play(G.to("cord", 1.), run_time=.4); self.on("a1", "move", d=-.1); self.play(G.to("taut", 1.), FadeOut(e), FadeOut(cr), run_time=.45)
        # ---- the guessing game of 1.1
        self.until(self.T["b1"] - .05); self.play(G.to("cord", 0.), run_time=.35)
        TL = VGroup(*[inside(s, lambda i=i: tile(float(np.clip(G["n"] - i, 0, 1))), lambda i=i: float(0 < G["n"] - i < 1) * min(1, 6 * (G["n"] - i), 6 * (1 - G["n"] + i)), 46, "#2B1F10") for i, s in enumerate(TILES)]).set_z_index(4); self.add(TL); self.play(G.to("n", .5), run_time=1.1, rate_func=linear); self.play(G.to("n", 2.6), run_time=self.left("b1", "starting", d=-.2), rate_func=linear); self.play(G.to("guess", 1.), G.to("n", 3.2), run_time=.8, rate_func=linear); self.play(G.to("n", 5.), run_time=self.left("b1", "pays", d=-.1), rate_func=linear); self.remove(TL)
        l1 = label("if nothing had changed", WX + WL / 2, -3.45, 44, SOFT, "BOLD"); self.on("b1", "few", d=-.2); self.play(G.to("red", 1.), run_time=.8); self.on("b1", "would", d=-.2); self.go(FadeIn(l1), t=.35); self.on("b1", "red", d=-.2); l2 = label("KL divergence", WX + WL + WR / 2, -3.45, 46, WRONG, "BOLD"); self.play(FadeIn(l2), run_time=.35); self.play(G.to("red", 1.08), run_time=.4); self.play(G.to("red", 1.), run_time=.4)
        self.on("b1", "wrong", d=-.3); w = label("wrong", WX + WL + .95, -1.02, 46, WRONG, "BOLD"); self.go(FadeIn(w), t=.2); wx = Line(w.get_left() + LEFT * .1, w.get_right() + RIGHT * .1, color=INK, stroke_width=8); self.go(Create(wx), t=.25); self.on("b1", "different", d=-.2); df = label("different", WX + WL + 3.65, -1.02, 46, INK, "BOLD"); self.go(FadeIn(df), t=.25)
        # ---- one brick for every doubling
        self.until(self.T["c1"] - .15); D = Painted(double, a=0., d=0., b=0., s=0., r=0., l=0.); self.add(D); self.play(*[FadeOut(m) for m in (G, la, l1, l2, w, wx, df)], D.to("a", 1.), run_time=.45); self.remove(G); old = label("before", -4.3, -3.12, 40, SOFT); self.go(FadeIn(old), t=.3)
        self.on("c1", "twice", d=-.2); x2 = label("× 2", -4.3, 1.0, 64, INK, "BOLD"); self.play(D.to("d", 1.), run_time=.6); self.go(FadeIn(x2), t=.25); self.on("c1", "brick", d=-.35); rt = VGroup(label("twice as often", 4.2, 1.5, 44, INK, "BOLD"), label("1 brick", 4.2, .75, 48, GOLD, "BOLD")); self.play(FadeIn(rt[0]), run_time=.25); b1 = label("1 brick", .1, -3.12, 44, GOLD, "BOLD"); self.play(D.to("b", 1.), FadeIn(b1), FadeIn(rt[1]), run_time=.4)
        self.on("c1", "four", d=-.1); x4 = label("× 4", -4.3, 2.55, 64, INK, "BOLD"); self.play(D.to("d", 2.), FadeOut(x2), run_time=.6); self.go(FadeIn(x4), t=.25); self.on("c1", "two", d=-.3); b2 = label("2 bricks", .1, -3.12, 44, GOLD, "BOLD"); r4 = VGroup(label("four times as often", 4.2, -1.1, 40, INK, "BOLD"), label("2 bricks", 4.2, -1.85, 48, GOLD, "BOLD")); self.play(D.to("b", 2.), FadeOut(b1), FadeIn(b2), FadeIn(r4), run_time=.4)
        self.on("c1", "price", d=-.25); pr = label("the price", 4.7, 2.85, 48, GOLD, "BOLD"); self.play(FadeOut(rt), FadeOut(r4), run_time=.25); self.play(D.to("s", 1.), FadeIn(pr), run_time=.35); self.on("c1", "take", d=-.2); f = label("points − price", 4.35, -2.4, 50, INK, "BOLD"); self.go(FadeIn(f), t=.35); self.play(D.to("r", 1.), run_time=.8)
        self.on("c1", "leash", d=-.3); le = label("the leash", -1.55, .85, 44, ROPE, "BOLD"); self.play(D.to("l", 1.), FadeIn(le), run_time=.4); self.on("c1", "beta", d=-.2); be = label("β", 4.7, -1.2, 70, GOLD, "BOLD"); self.go(FadeIn(be, scale=1.4), t=.35)
        # ---- two posts
        self.until(self.T["d1"] - .15); K = Painted(posts, a=0., go=0., go2=0., low=0.); self.add(K); self.play(*[FadeOut(m) for m in (D, old, x4, b2, pr, f, le, be)], K.to("a", 1.), run_time=.4); self.remove(D); t1 = label("PPO: the last round", 0, 3.05, 58, INK, "BOLD"); t1.shift(RIGHT * (-6.6 - t1.get_left()[0])); self.play(FadeIn(t1), K.to("go", .5), run_time=1.1, rate_func=linear)
        s1 = label("samples go stale", 4.3, 3.05, 44, SOFT); self.play(K.to("go", 1.), run_time=self.left("d1", "samples", d=-.2), rate_func=linear); self.go(FadeIn(s1), t=.3); self.on("d1", "leash", d=-.2); t2 = label("the leash: the start", 0, -.75, 58, ROPE, "BOLD"); t2.shift(RIGHT * (-6.6 - t2.get_left()[0])); self.play(K.to("low", 1.), FadeIn(t2), run_time=.4)
        self.play(K.to("go2", 1.), run_time=self.left("d1", "start", d=.2)); self.on("d1", "judge", d=-.2); s2 = label("the judge may err", 4.15, -.75, 44, SOFT); self.go(FadeIn(s2), t=.35); self.finish(END)
