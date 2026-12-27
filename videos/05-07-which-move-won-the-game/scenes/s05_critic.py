"""5.7, scene 5: where the values come from. A learned critic; the averages are our run, seed 0."""
from kit import *

T = dict(a1=0.5, b1=7.4, c1=20.4, d1=32.9)
END = 53.0
MUSIC = [(0, .4), (7.3, .6), (20.3, .5), (32.8, .8), (49, .5)]
VIA = [(k + 1, g[2]) for k, g in enumerate(GAMES["games"]) if g[0] == "5x3"]; SEEN = [g for g, _ in VIA]; MEAN = np.cumsum([c for _, c in VIA]) / np.arange(1, len(VIA) + 1)
GX = lambda g: -5.7 + 12.1 * (np.log10(max(g, 5)) - np.log10(5)) / (np.log10(1000) - np.log10(5)); GY = lambda v: -2.45 + 5.0 * v / 27


def forest(m, c, v):
    """A game far too large to count: a tree that branches five ways, five times over. Painted once."""
    if not hasattr(m, "pic"):
        r = np.random.default_rng(1); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, m.W, m.H); k = cairo.Context(s); k.translate(m.W / 2, m.H / 2); k.scale(m.px, -m.px); k.set_line_cap(cairo.LINE_CAP_ROUND); row = [(0., -3.9)]
        for d in range(6):
            n = 5; new = []; y = -3.9 + 1.32 * (d + 1); spread = 13.8 * min(1, (.16, .42, .72, 1, 1.03, 1.06)[d])
            for i, (x, y0) in enumerate(row):
                for j in range(n if d < 5 else 2): q = ((i * (n if d < 5 else 2) + j + .5) / (len(row) * (n if d < 5 else 2)) - .5) * spread + r.normal(0, .02); stroke(k, curve((x, y0), (q, y), 1., 9), .10 / (1 + 1.5 * d), "#E8EBF3", (.9, .8, .6, .35, .13, .06)[d]); new.append((q, y))
            row = new if len(new) < 4000 else new[::2]
        m.pic = s
    c.save(); z = 1 + .10 * v["zo"]; c.scale(z, z); c.identity_matrix(); c.translate(m.W / 2 * (1 - z), m.H * (1 - z)); c.scale(z, z); c.set_source_surface(m.pic, 0, 0); c.paint_with_alpha(v["a"]); c.restore()


def chart(m, c, v):
    a = v["a"]; u = 5 * (200 ** v["u"])
    for val in (0, 9, 18, 27): stroke(c, [(-5.7, GY(val)), (6.4, GY(val))], .02, EDGE, .8 * a)
    dashed(c, (-5.7, GY(9)), (6.4, GY(9)), .05, INK, a)
    pts = []; last = None
    for (g, pay), q in zip(VIA, MEAN):
        if g > u: break
        x = GX(g); f = float(np.clip((np.log10(u) - np.log10(max(g, 5))) * 6, 0, 1))
        if g > 5: stroke(c, [(x, GY(0) - .10), (x, GY(0) - .10 - .20)], .05, COIN if pay else "#5A6273", a)
        if last is not None: pts.append((x, GY(last)))
        pts.append((x, GY(q))); last = q
    if last is not None: pts.append((GX(u), GY(last))); stroke(c, pts, .22, COIN, .16 * a); stroke(c, pts, .085, COIN, a); light(c, *pts[-1], .16, "#FFFBEA", a)


def watch(m, c, v):
    """The critic reads the position and holds up coins. p: its prediction. end: how the game really ended."""
    a = v["a"]; tower(c, -.6, .35, 2.5, m.time, a, 6, COIN); arrow(c, (-4.0, .3), (-2.25, .3), .12, INK, a, .45); arrow(c, (1.0, .3), (2.35, .3), .12, COIN, a, .45); slabs(c, 3.9, -2.35, 2.3, .188, 0, v["p"], COIN, a); stroke(c, [(2.6, -2.39), (5.2, -2.39)], .05, EDGE, a)
    if v["show"] > .01: y = -2.35 + .188 * v["end"]; dashed(c, (2.55, y), (6.5, y), .06, INK, v["show"] * a); s = np.sign(v["end"] - v["p"]); q = -2.35 + .188 * v["p"]; arrow(c, (5.75, q), (5.75, q + (y - q) * .88), .14, COIN if s > 0 else WRONG, v["show"] * a, .5)


_r = np.random.default_rng(12); STONES = []
for _ in range(400):
    cx, cy = (_r.integers(2, 17, 2) if not STONES or _r.random() < .25 else np.array(STONES[_r.integers(max(0, len(STONES) - 12), len(STONES))][:2]) + _r.integers(-2, 3, 2))
    if 1 <= cx <= 17 and 1 <= cy <= 17 and (int(cx), int(cy)) not in [s[:2] for s in STONES]: STONES.append((int(cx), int(cy), len(STONES) % 2))
    if len(STONES) == 90: break
def board(m, c, v):
    a = v["a"]; X, Y, S = -3.35, .05, 6.9; g = S / 20
    rect(c, X - S / 2, Y - S / 2, S, S, "#A88A4E", a)
    for i in range(19): q = (i - 9) * g; stroke(c, [(X - 9 * g, Y + q), (X + 9 * g, Y + q)], .018, "#3A2E14", a); stroke(c, [(X + q, Y - 9 * g), (X + q, Y + 9 * g)], .018, "#3A2E14", a)
    for k, (i, j, w) in enumerate(STONES):
        f = float(np.clip(v["n"] - k, 0, 1))
        if f > .01: x, y = X + (i - 9) * g, Y + (j - 9) * g; disc(c, x + .02, y - .03, g * .47, "#2A210E", .6 * f * a); disc(c, x, y, g * .46, "#F2F0EA" if w else "#15171E", f * a); disc(c, x - .05, y + .05, g * .16, "#FFFFFF", (.5 if w else .16) * f * a)


class Critic(VoiceScene):
    T, sid = T, "s05_critic"
    def construct(self):
        t = Tree(gold=1.); L = t.labels(); V = value_plates(t); self.play(FadeIn(t), FadeIn(L[0]), FadeIn(L[2]), FadeIn(V), run_time=.4); self.on("a1", "most", d=-.3); W = Painted(forest, a=0., zo=0.); self.add(W); self.play(t.to("a", 0.), FadeOut(L[0]), FadeOut(L[2]), FadeOut(V), W.to("a", 1.), W.to("zo", .4), run_time=.8); self.remove(t); il = tag(); self.play(FadeIn(il), run_time=.2)
        self.on("a1", "where", d=-.4); q = plate("values ?", 0, .9, 100, COIN); self.play(FadeIn(q, scale=.9), W.to("zo", 1.), run_time=.8)
        # ---- our own averages
        self.until(self.T["b1"] - .1); t = Tree(gold=1., a=0.); L = t.labels(); self.add(t); self.play(W.to("a", 0.), FadeOut(q), FadeOut(il), t.to("a", 1.), *[FadeIn(m) for m in L], run_time=.5); self.remove(W); [t.shoot(t.time + .22 * k, 1.0, [n for n, s in enumerate(MOVES) if s.replace("−", "-").replace("×", "x") == g[0]][0] * 3 + "+-x".index(g[1].translate(str.maketrans("", "", "0123456789")))) for k, g in enumerate(GAMES["games"][:16])]
        self.on("b1", "comes", d=-.1); box = SurroundingRectangle(L[1][2], color=COIN, stroke_width=8, corner_radius=.15, buff=.12).set_z_index(9); self.go(Create(box), t=.4)
        self.on("b1", "note", d=-.2); C = Painted(chart, live=False, a=0., u=0.); ax = VGroup(*[label(str(k), -6.2, GY(k) - .13, 36, INK if k == 9 else SOFT) for k in (0, 9, 18, 27)], *[label(s, x, -3.22, 34, SOFT) for s, x in (("games", -6.05), ("10", GX(10)), ("100", GX(100)), ("1,000", 6.15))]); hd = label("average after 5 × 3", -2.9, 3.0, 46, COIN, "BOLD"); hd.shift(RIGHT * (-5.7 - hd.get_left()[0])); tr = label("counted: 9", 5.2, GY(9) - 1.05, 40, INK); self.add(C); self.play(t.to("a", 0.), *[FadeOut(m) for m in (*L, box)], C.to("a", 1.), FadeIn(ax), FadeIn(hd), run_time=.5); self.remove(t); own = source("our run, seed 0"); self.go(FadeIn(own), t=.2)
        self.play(C.to("u", 1.), run_time=max(1., self.t("b1", "settles", d=.5) - self.renderer.time), rate_func=linear); self.go(FadeIn(tr), t=.3); self.on("b1", "particular", d=-.2); pl = plate("for the guessing player", 3.85, 3.15, 38, INK); self.go(FadeIn(pl), t=.3)
        # ---- a network that predicts them
        self.until(self.T["c1"] - .1); N = Painted(watch, a=0., p=9., end=27., show=0.); self.add(N); pos = VGroup(big(15, -5.45, .95, 1.2), big(7, -5.45, -.4, 1.2)); self.play(C.to("a", 0.), *[FadeOut(m) for m in (ax, hd, tr, own, pl)], N.to("a", 1.), FadeIn(pos), run_time=.5); self.remove(C); pr = label("predicts", 3.8, -3.05, 40, COIN, "BOLD"); self.on("c1", "predicts", d=-.2); self.go(FadeIn(pr), t=.3)
        self.on("c1", "better", d=-.3); e = label("won: 27", 5.35, 2.98, 44, INK, "BOLD"); self.play(N.to("show", 1.), FadeIn(e), run_time=.35); self.on("c1", "up", d=-.2); self.play(N.to("p", 11.), run_time=.5); self.on("c1", "worse", d=-.4); e2 = label("lost: 0", 6.05, -3.05, 38, WRONG, "BOLD"); self.play(N.to("show", 0.), FadeOut(e), run_time=.15); N.set(end=0.); self.play(N.to("show", 1.), FadeIn(e2), run_time=.3); self.on("c1", "down", d=-.2); self.play(N.to("p", 9.), run_time=.5)
        self.on("c1", "critic", d=-.3); cr = label("critic", -.6, -3.2, 78, COIN, "BOLD"); self.play(FadeIn(cr, scale=.8), N.to("show", 0.), FadeOut(e2), run_time=.35)
        # ---- AlphaGo Zero
        self.until(self.T["d1"] - .1); B = Painted(board, live=False, a=0., n=0.); self.add(B); self.play(N.to("a", 0.), *[FadeOut(m) for m in (pos, pr, cr)], B.to("a", 1.), run_time=.45); self.remove(N); il = tag("game: illustration"); s = source("Silver et al. 2017, Nature"); end = self.t("d1", "nil", d=-.2) if any(clean(w) == "nil" for w, _ in HEARD[self.sid]["d1"]) else self.t("d1", "beat") - .5
        who = label("who will win?", 3.55, 2.6, 62, COIN, "BOLD"); self.play(FadeIn(il), FadeIn(s), FadeIn(who), B.to("n", 6.), run_time=1.2, rate_func=linear); self.play(B.to("n", 26.), run_time=self.left("d1", "alpha", d=-.2), rate_func=linear); nm = VGroup(label("AlphaGo Zero", 3.55, 1.2, 66, INK, "BOLD"), label("2017", 3.55, .45, 46, SOFT)); self.play(FadeIn(nm), B.to("n", 30.), run_time=.5, rate_func=linear)
        self.play(B.to("n", 58.), run_time=self.left("d1", "suggested", d=-.2), rate_func=linear); ab = VGroup(label("one network:", 3.55, -.75, 46, SOFT), label("which move?", 3.55, -1.5, 56, INK, "BOLD"), label("who will win?", 3.55, -2.25, 56, COIN, "BOLD")); self.play(FadeOut(who), FadeIn(ab), B.to("n", 62.), run_time=.4, rate_func=linear); self.play(B.to("n", 90.), run_time=self.left("d1", "100", d=-.3), rate_func=linear)
        res = VGroup(label("100 : 0", 3.55, -1.9, 130, COIN, "BOLD")); self.play(FadeOut(ab), FadeIn(res, scale=.8), run_time=.4); self.finish(END)
