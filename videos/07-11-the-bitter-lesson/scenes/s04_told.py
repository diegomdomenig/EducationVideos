"""7.11, scene 4: shown or only told? Deep Blue was both a search and 8,000 hand-made features; AlphaZero had only the rules."""
from kit import *

T = dict(a1=0.5, b1=11.2, c1=32.7, d1=48.3)
END = 60.6
MUSIC = [(0, .4), (11, .6), (22, .5), (32, .65), (47, .5), (58, .6)]
def page(m, c, v):
    if v["a"] > .01: essay(c, -3.9, 0, 7.3, v["a"], m.time, {r + i: v["hot"] for r in (4, 9, 14, 20) for i in range(4)}, v["beam"] if v["beam"] < 1 else None)
FEAT = 8000
def blue(m, c, v):
    """The tree, and the wall of 8,000 features behind its leaves. split: both side by side."""
    a, t, s = v["a"], m.time, sm(v["split"])
    if a < .01: return
    if v["f"] > .01:
        f = v["f"]; x0, x1 = -6.9 + 7.2 * s, 6.9; nx = 125 if s < .5 else 80; ny = FEAT // nx; st = (x1 - x0) / nx; h = min(st * ny, 7.4 if s < .5 else 5.2); sy = h / ny; y0 = -h / 2 - .45 * s; k = int(FEAT * f)
        for i in range(k): c.rectangle(x0 + (i % nx) * st, y0 + h - (i // nx + 1) * sy, st * .84, sy * .84)
        whorls(c, "#FFFFFF", .85 * a, 1.05 - .1 * s, dx=.05 * t)
        for i in range(k): c.rectangle(x0 + (i % nx) * st, y0 + h - (i // nx + 1) * sy, st * .84, sy * .84)
        ink(c, "#6E7A96", .30 * a); c.fill()
    if v["tr"] > .01: fork(c, -3.55 * s, 3.75 - 1.4 * s, 6.6 - 1.4 * s, v["d"], 13.2 - 6.9 * s, a * v["tr"], t)
def rook(c, x, y, s, color, a): P = [(-.26, -.5), (.26, -.5), (.18, -.3), (.18, .18), (.28, .24), (.28, .46), (.12, .46), (.12, .36), (-.12, .36), (-.12, .46), (-.28, .46), (-.28, .24), (-.18, .18), (-.18, -.3)]; [(poly_(c, [(x + (u + o) * s, y + (w - o) * s) for u, w in P], col, a)) for o, col in ((.03, "#12141C"), (0, color))]
def pawn(c, x, y, s, color, a):
    for o, col in ((.03, "#12141C"), (0, color)): poly_(c, [(x + (u + o) * s, y + (w - o) * s) for u, w in ((-.26, -.5), (.26, -.5), (.10, -.2), (.08, .1), (-.08, .1), (-.10, -.2))], col, a); disc(c, x + o * s, y + (.17 - o) * s, .16 * s, col, a)
def poly_(c, pts, col, a=1.): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); ink(c, col, a); c.fill()
MEN = [(4, 0, king, 1), (0, 0, rook, 1), (5, 0, rook, 1), (0, 1, pawn, 1), (1, 1, pawn, 1), (3, 3, pawn, 1), (5, 1, pawn, 1), (6, 1, pawn, 1), (4, 7, king, 0), (0, 7, rook, 0), (7, 7, rook, 0), (0, 6, pawn, 0), (2, 5, pawn, 0), (3, 4, pawn, 0), (5, 6, pawn, 0), (6, 6, pawn, 0), (7, 6, pawn, 0)]
WALK = [(3, 3, 3, 3), (5, 0, 5, 4), (0, 0, 3, 0), (6, 1, 6, 3), (5, 1, 5, 2), (4, 0, 6, 0)]
def chess(m, c, v):
    a, t = v["a"], m.time
    if a > .01:
        X, Y, S = -3.25, -.05, .86; glow(c, X, Y, 5.2, GOLD, .16 * a); box(c, X, Y, 8 * S + .4, 8 * S + .4, .08, "#3A2E14", a)
        for i in range(8):
            for j in range(8): rect(c, X + (i - 4) * S, Y + (j - 4) * S, S, S, "#C9B98F" if (i + j) % 2 else "#7C6737", a)
        for i, j, fn, w in MEN:
            k = next((q for q, z in enumerate(WALK) if z[:2] == (i, j) and w), None); f = sm(v["mv"] - k) if k else 0.; i2, j2 = (i + (WALK[k][2] - i) * f, j + (WALK[k][3] - j) * f) if k else (i, j); fn(c, X + (i2 - 3.5) * S, Y + (j2 - 3.5) * S, S * .92, GOLD if w else "#262C3B", a)
    if v["w"] > .01:
        for k, (x, y) in enumerate(spread(100, 10, .535, 3.75, -.12)):
            f = sm(v["n"] * 100 - k); box(c, x, y, .45, .45, .05, mixed(rgb("#2B3142"), rgb(GOLD if k < 28 else "#8792AB"), f), v["w"])
def moved(m, c, v):
    """The fingerprint leaves the chess piece and settles on the plan of the network, then on the data."""
    a, t = v["a"], m.time
    if a < .01: return
    X = (-4.6, 0., 4.6)
    for k, x in enumerate(X): box(c, x, .1, 4.1, 4.9, .16, "#1A1E2A", a, GOLD if abs(v["p"] - k) < .3 else EDGE, .045)
    king(c, X[0], .1, 3.6, "#C9D0DF", a)
    L = [[(X[1] + (l - 1.5) * 1.05, .1 + (i - (n - 1) / 2) * .92) for i in range(n)] for l, n in enumerate((4, 5, 5, 3))]
    for l in range(3): [stroke(c, [p, q], .022, SOFT, .45 * a) for p in L[l] for q in L[l + 1]]
    for l, r in enumerate(L): [disc(c, *p, .17, mixed(rgb("#8792AB"), rgb(INK), .5 + .5 * np.sin(2.5 * t - l)), a) for p in r]
    for i in range(6): bars_page(c, X[2] + .13 * (i - 2.5), .1 + .12 * (2.5 - i), 2.6, 3.4, 9, a, seed=i)
    p = v["p"]; k = min(int(p), 1); f = sm(p - k); x = X[k] + (X[k + 1] - X[k]) * f; y = .1 + .7 * 4 * f * (1 - f); glow(c, x, y, 2.3, GOLD, .30 * a); finger(c, x, y, 3.0, "#12141C", .35 * a); finger(c, x + .04, y + .05, 3.0, "#FFE9A0", a)


class Told(Story):
    T, sid = T, "s04_told"
    def construct(self):
        P = Painted(page, a=0., hot=0., beam=0.); self.add(P); q = label("shown, or told?", 3.0, 2.55, 66, INK, "BOLD"); self.play(P.to("a", 1.), FadeIn(q), run_time=.4); self.play(P.to("beam", 1.), run_time=self.left("a1", "no", d=-.4), rate_func=linear)
        r = [label(s, 3.0, y, 60, col, "BOLD") for s, y, col in (("tables: 0", .95, SOFT), ("experiments: 0", -.35, SOFT), ("stories: 4", -1.65, GOLD))]; self.on("a1", "table", d=-.3); self.go(FadeIn(r[0]), t=.3); self.on("a1", "experiment", d=-.3); self.go(FadeIn(r[1]), t=.3); self.on("a1", "four", d=-.3); self.play(FadeIn(r[2]), P.to("hot", 1.), run_time=.4); self.on("a1", "picked", d=-.2); r3 = label("picked by the author", 3.0, -2.85, 46, INK); self.go(FadeIn(r3))
        # ---- Deep Blue
        self.w("b1", .2); B = Painted(blue, a=0., tr=1., d=1., f=0., split=0.); self.add(B); self.play(P.to("a", 0.), *[FadeOut(z) for z in (q, *r, r3)], B.to("a", 1.), run_time=.5); self.remove(P); src = source("Campbell, Hoane & Hsu 2002"); nm = slab(["Deep Blue, 1997"], -4.25, 3.05, 43, weight="BOLD"); self.play(FadeIn(src), FadeIn(nm), B.to("d", 2.), run_time=.6, rate_func=linear); self.play(B.to("d", 5.), run_time=self.left("b1", "massive", d=0.), rate_func=linear)
        n = slab(["126 million positions a second"], 0, -2.55, 54, color=GOLD, weight="BOLD"); self.play(B.to("d", 5.6), run_time=.5, rate_func=linear); self.on("b1", "million", d=-.3); self.go(FadeIn(n)); self.play(B.to("d", 6.), run_time=.8)
        self.on("b1", "looked", d=-.1); self.play(FadeOut(n), FadeOut(nm), B.to("tr", 0.), B.to("f", .05), run_time=.4); n8 = slab(["about 8,000 features"], 0, 2.45, 62, color=GOLD, weight="BOLD"); self.play(B.to("f", 1.), FadeIn(n8), run_time=1.0, rate_func=linear); E3 = [slab([s], x, -.2, 46) for s, x in (("king safety", -4.3), ("pins", 0.), ("passed pawns", 4.2))]
        self.on("b1", "king", d=-.3); [self.play(FadeIn(e, scale=.9), run_time=.3) for e in E3]; self.on("b1", "made", d=-.2); h = slab(["mostly made or tuned by hand"], 0, -2.55, 54, weight="BOLD"); self.go(FadeIn(h)); self.on("b1", "so", d=-.1); B2 = Painted(blue, a=0., tr=1., d=5., f=1., split=1.); self.add(B2); self.play(B.to("a", 0.), *[FadeOut(z) for z in (n8, h, *E3)], B2.to("a", 1.), run_time=.6); self.remove(B)
        w1, w2, w3 = slab(["search?"], -3.55, 3.1, 60, weight="BOLD"), slab(["knowledge?"], 3.6, 3.1, 60, weight="BOLD"), None; self.on("b1", "which", d=-.2); self.play(FadeIn(w1), FadeIn(w2), run_time=.4)
        # ---- AlphaZero
        self.w("c1", .3); C = Painted(chess, a=0., mv=0., w=0., n=0.); self.add(C); s2 = source("Silver et al. 2017, arXiv:1712.01815, Table 1"); self.play(B2.to("a", 0.), FadeOut(w1), FadeOut(w2), FadeOut(src), C.to("a", 1.), FadeIn(s2), run_time=.6); self.remove(B2); yr = label("2017", 3.75, .1, 130, SOFT, "BOLD"); self.go(FadeIn(yr)); az = VGroup(label("AlphaZero", 3.7, 1.5, 76, GOLD, "BOLD")); self.on("c1", "called", d=-.1); self.play(FadeIn(az), yr.animate.scale(.45).move_to([3.7, .5, 0]), C.to("mv", 1.), run_time=.4); ru = slab(["only the rules"], 3.55, -.85, 52); self.on("c1", "rules", d=-.4); self.play(FadeIn(ru), C.to("mv", 2.), run_time=.6); self.play(C.to("mv", 3.6), run_time=self.left("c1", "played", d=-.2))
        hd = label("100 games of chess", 3.8, 2.95, 40, INK, "BOLD"); self.out(az, ru, yr, t=.25); self.play(C.to("w", 1.), FadeIn(hd), C.to("mv", 4.), run_time=.5); self.play(C.to("n", 1.), C.to("mv", 6.), run_time=self.left("c1", "lose", d=-.3), rate_func=linear); rs = VGroup(*[label(s, x, -3.42, 33, col, "BOLD") for s, x, col in (("28 won", 1.70, GOLD), ("72 drawn", 3.9, INK), ("0 lost", 6.0, WRONG))]); self.play(FadeOut(s2), FadeIn(rs), run_time=.4)
        # ---- where the ingenuity went
        self.w("d1", .1); M = Painted(moved, a=0., p=0.); self.add(M); s4 = source("Brooks 2019, A Better Lesson"); lb = [label(s, x, -2.95, 33, INK, "BOLD") for s, x in (("rules by hand", -4.6), ("the network's design", 0.), ("the right data", 4.6))]; hq = label("it has only moved", 0, 3.0, 54, INK, "BOLD"); self.play(C.to("a", 0.), C.to("w", 0.), FadeOut(rs), FadeOut(hd), M.to("a", 1.), FadeIn(lb[0]), FadeIn(s4), run_time=.5); self.remove(C)
        self.on("d1", "moved", d=-.4); self.go(FadeIn(hq)); self.on("d1", "into", d=-.1); self.play(M.to("p", 1.), run_time=.9, rate_func=linear); self.go(FadeIn(lb[1]), t=.3); self.on("d1", "into", 1, d=-.1); self.play(M.to("p", 2.), FadeIn(lb[2]), run_time=.8, rate_func=linear); self.finish(END)
