"""7.11, scene 2: four stories, and the shape they share. The small pairs of lines are ours; only the large race is measured."""
from kit import *

T = dict(a1=0.5, b1=17.1, c1=34.1)
END = 42.1
MUSIC = [(0, .5), (17, .6), (32, .4), (34, .55), (41, .35)]
SPOTS = [(-3.45, 1.95), (3.45, 1.95), (-3.45, -1.62), (3.45, -1.62)]; PWD, PHT = 6.3, 3.35
def icon(c, k, x, y, s, a, t):
    if k == 0:                   # a corner of a chessboard with a king
        for i in range(4):
            for j in range(4): rect(c, x + (i - 2) * s * .25, y + (j - 2) * s * .25, s * .25, s * .25, "#C9C4B8" if (i + j) % 2 else "#59617A", a)
        king(c, x, y - .02 * s, s * .62, "#F5F5F5", a)
    if k == 1: goban(c, flat(x, y + .05, s * .42), GAME, 14 + 5 * t, a)
    if k == 2: q = np.linspace(-.5, .5, 70); [stroke(c, [(x + u * s * .92, y - z), (x + u * s * .92, y + z)], .030 * s, INK, a) for u in q[::2] for z in [s * (.05 + .40 * abs(np.sin(9 * u + 2.2 * t) * np.cos(23 * u - 1.3 * t)) * np.exp(-3.5 * u * u))]]
    if k == 3:                   # a picture made of large pixels: a hill, a moon
        n = 12
        for i in range(n):
            for j in range(n):
                u, w = (i + .5) / n, (j + .5) / n; sky = np.array([.20, .25, .38]) + .10 * w; col = sky if w > .30 + .22 * np.sin(3 * u + .4) + .08 * np.sin(9 * u) else np.array([.44, .47, .56]) - .15 * u
                if np.hypot(u - .72, w - .76) < .13: col = rgb("#F3E9C8")
                rect(c, x + (u - .5 - .5 / n) * s, y + (w - .5 - .5 / n) * s, s / n * 1.01, s / n * 1.01, col * (.94 + .06 * np.sin(3 * t + i + j)), a)
def four(m, c, v):
    a, t, g = v["a"], m.time, sm(v["merge"])
    if a < .01: return
    for k, (x, y) in enumerate(SPOTS):
        f = sm(v[f"p{k}"]); al = a * f * (1 - g ** 3)
        if al < .01: continue
        x, y = x * (1 - g), y * (1 - g) - .02 * g; W, H = PWD + (12.3 - PWD) * g, PHT + (6.05 - PHT) * g; box(c, x, y, W, H, .14, "#1A1E2A", al * (1 - g), EDGE, .03); icon(c, k, x - W * .30, y + .42, 2.10 * (.7 + .3 * f), al * (1 - g) ** 4, t)
        X0, X1, Y0, Y1 = x - W * (.06 + .44 * g), x + W * (.46 + .04 * g), y - H * (.36 + .14 * g), y + H * (.36 + .14 * g); q = np.linspace(0, 1, 50); wh = .66 * (1 - np.exp(-9 * q)); go = .92 / (1 + np.exp(-11 * (q - .46))) - .006
        if v["w"] < .02: stroke(c, [(X0, Y0), (X1, Y0)], .03, SOFT, al); continue
        n = max(2, int(50 * v["w"])); M = [(X0 + (X1 - X0) * u, Y0 + (Y1 - Y0) * z) for u, z in zip(q, wh)][:n]; c.move_to(M[0][0], Y0); [c.line_to(*p) for p in M]; c.line_to(M[-1][0], Y0); c.close_path(); whorls(c, HUMAN, .45 * al, .5); stroke(c, [(X0, Y0), (X1, Y0)], .03, SOFT, al); stroke(c, M, .08, INK, al)
        n = int(50 * v["g"])
        if n > 1: G = [(X0 + (X1 - X0) * u, Y0 + (Y1 - Y0) * z) for u, z in zip(q, go)][:n]; stroke(c, G, .20, GOLD, .16 * al); stroke(c, G, .08, GOLD, al); light(c, *G[-1], .09, GOLD, al)
def race(m, c, v):
    B = near(v["span"], v["h"]); axes(c, B, v["a"]); hills(c, B, v["h"], v["a"], m.time, gold=v["gold"], wide=1.15)
    x, y = B.x(5.0), B.y(white_at(5.0))
    if v["man"] > .01: person3(c, x, y + .05, .95 * sm(v["man"]), v["man"])
    if v["idea"] > .01: s = sm(v["idea"]); glow(c, 3.4, .35, 4.2, GOLD, .22 * s); finger(c, 3.4, .55 + .06 * np.sin(1.4 * m.time), 4.3 * s, "#FFF3C4", s, .05 * np.sin(.9 * m.time)); q = FULL.y(white_at(5)) + .6; [disc(c, x + .75 + .55 * k, y + .75 + .02 * k, .06 + .04 * k, "#FFF3C4", s) for k in range(3)]
def page(m, c, v):
    a = v["a"]
    if a > .01: essay(c, 0, 0, 7.3, a, m.time, {r + i: v[f"h{k}"] for k, r in enumerate((4, 9, 14, 20)) for i in range(4)}, v["beam"] if v["beam"] < 1 else None)


class Stories(Story):
    T, sid = T, "s02_stories"
    def construct(self):
        P = Painted(page, a=0., h0=0., h1=0., h2=0., h3=0., beam=0.); self.add(P); self.play(P.to("a", 1.), run_time=.4); t1 = slab(["13 March 2019"], -4.75, 1.2, 40); t2 = slab(["1,100 words"], 4.75, 1.2, 40); self.go(FadeIn(t1)); self.play(P.to("beam", 1.), run_time=self.left("a1", "1100", d=-.2), rate_func=linear); self.go(FadeIn(t2)); self.on("a1", "four", d=-.3); self.play(*[P.to(f"h{k}", 1.) for k in range(4)], run_time=.7, rate_func=lambda t: t)
        F = Painted(four, z=2, a=1., merge=0., w=0., g=0., p0=0., p1=0., p2=0., p3=0.); self.add(F); N = [label(s, SPOTS[k][0] - PWD * .30, SPOTS[k][1] - 1.24, 48, INK, "BOLD").set_z_index(6) for k, s in enumerate(("chess", "Go", "speech", "vision"))]; il = tag(); self.on("a1", "chess", d=-.35); self.play(P.to("a", 0.), FadeOut(t1), FadeOut(t2), F.to("p0", 1.), FadeIn(N[0]), FadeIn(il), run_time=.4); self.remove(P)
        for k in (1, 2, 3): self.play(F.to(f"p{k}", 1.), FadeIn(N[k]), run_time=.35)
        self.on("a1", "build", d=-.3); kn = label("what people knew", 0, -.21, 40, INK, "BOLD").set_z_index(8); self.play(F.to("w", 1.), run_time=1.6); self.on("a1", "beaten", d=-.2); self.play(F.to("g", 1.), run_time=2.6, rate_func=linear)
        # ---- all four are this one
        self.w("b1", .3); A_ = Painted(race, z=-6, a=0., h=72., span=72., gold=1., man=0., idea=0.); self.add(A_); src = corner(); ax = near_days(A_); self.play(*[FadeOut(z) for z in N], FadeOut(il), run_time=.25); self.play(F.to("merge", .8), run_time=.75); self.play(F.to("merge", 1.), F.to("a", 0.), A_.to("a", 1.), run_time=.4); self.remove(F); self.play(FadeIn(src), FadeIn(ax), run_time=.3)
        self.on("b1", "always", d=-.2); q1 = slab(["“always helps", "in the short term”"], -2.35, .2, 42); ar = Painted(lambda m, c, v: (arrow(c, (-4.4, .55), (-5.55, 1.05), .12, INK, v["p"], .4), arrow(c, (3.0, .85), (3.0, 1.95), .12, INK, v["q"], .4)), live=False, z=19, p=0., q=0.); self.add(ar); self.play(FadeIn(q1), ar.to("p", 1.), A_.to("gold", .25), run_time=.4)
        self.on("b1", "long", d=-.4); q2 = slab(["“in the long run", "it plateaus”"], 3.0, .1, 42); self.play(FadeIn(q2), ar.to("q", 1.), run_time=.4); self.on("b1", "his", 1, d=-.1); self.play(FadeOut(q1), FadeOut(q2), ar.to("p", 0.), ar.to("q", 0.), A_.to("gold", 1.), run_time=.4)
        d1, d2 = slab(["his axis:", "decades of research"], -3.0, -.6, 36), slab(["ours:", "three days of training"], 3.2, -.6, 36); self.go(FadeIn(d1), t=.35); self.on("b1", "ours", d=-.2); self.go(FadeIn(d2), t=.35); self.on("b1", "shape", d=-.2); self.play(FadeOut(d1), FadeOut(d2), A_.to("h", .6), run_time=.5); self.play(A_.to("h", 72.), run_time=1.3)
        # ---- and you are standing here
        self.w("c1", .3); self.play(A_.to("h", 5.), A_.to("span", 11.), run_time=1.0); self.play(A_.to("man", 1.), run_time=.4); self.on("c1", "winning", d=-.4); w = plate("winning, so far", 3.3, .2, 64); self.go(FadeIn(w)); self.on("c1", "own", d=-.4); id_ = label("your own best idea", 3.35, -2.6, 50, GOLD, "BOLD"); self.play(A_.to("idea", 1.), FadeOut(w), FadeIn(id_), run_time=.5); self.finish(END)
