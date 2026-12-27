"""7.2, scene 7: somebody who can tell. A calculator, tests for programs, a grader that checks every step, and a search that finds the grader's mistakes."""
from kit import *

T = dict(a1=0.5, b1=10.5, c1=25.1, d1=38.8, d2=48.8, e1=56.5, f1=66.9, f2=78.4)
END = 83.0
MUSIC = [(0, .4), (12, .5), (27, .4), (42, .5), (58, .5), (70, .3), (82, .1), (87, .4)]
def check(m, c, v):
    """Slips run through the calculator from the right. The ninth is right."""
    a = v["a"]
    if a < .01: return
    hit = 9; s = v["go"]; lamp = sm(0, .25, s - hit)
    for j in range(16):
        u = s - j; x = 0 + (0 - u) * 2.6 if u < 0 else -u * 2.6
        if u > 0 and j == hit: x = 0
        if j > hit and u > -1: continue
        if j > hit: x += 1.2
        if abs(x) < 8.5: slip(c, x, -2.35, 1.95, 1.05, "" if j != hit else "", lamp if j == hit else 0., j == hit, a * (.35 if u > .4 and j != hit else 1.), .06 * np.sin(j * 2.))
    rect(c, -7.2, -3.12, 14.4, .10, "#39405A", a); f = s % 1; calculator(c, 0, .95, 4.9, lamp, a, (1 - lamp) * (s < hit) * float(np.exp(-((min(f, 1 - f)) / .16) ** 2)) * (s > .5))
ORDER_ = np.random.default_rng(12).permutation(100)
def bug(c, x, y, s, col, a):
    for k in (-1, 0, 1):
        for d in (-1, 1): stroke(c, [(x + d * .12 * s, y + .16 * s * k), (x + d * .36 * s, y + .22 * s * k + .06 * s)], .05 * s, col, a)
    c.save(); c.translate(x, y); c.scale(.20 * s, .32 * s); ink(c, col, a); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore(); disc(c, x, y + .36 * s, .13 * s, col, a); stroke(c, [(x, y - .28 * s), (x, y + .24 * s)], .03 * s, BG, a)
def bugs(m, c, v):
    a = v["a"]
    if a < .01: return
    n = v["n"]
    for i in range(100):
        k = int(ORDER_[i]); X, Y = -6.0 + (i % 20) * .632, 2.55 - (i // 20) * 1.0; f = sm(0, 1, n - k); first = k < 16
        if f < .99: bug(c, X + .03 * np.sin(5 * m.time + i), Y + .03 * np.sin(4 * m.time + 2 * i), .95, WRONG, a * (1 - f))
        if f > .01: tick(c, X, Y, .20 * f, a * f, .085, INK if first else GOLD)
LINES = ["9 × 14 = 126", "126 − 17 = 119", "119 × 3 = 357", "The answer is 357."]
def marks(m, c, v):
    a = v["a"]
    if a < .01: return
    y = [2.35, .92, -.51, -1.94]
    if 0 < v["s"] < 4: yy = float(np.interp(v["s"], [0, 1, 2, 3, 4], [y[0], *[q for q in y]])); rect(c, -6.3, yy - .55, 8.6, 1.1, "#FFE680", .30 * a)
    if v["s"] > 1.6: rect(c, -6.35, -2.85, 8.7, 2.85 + .28, "#14161E", .62 * a * sm(1.6, 2.2, v["s"]))
    if v["s"] > .9: tick(c, 1.45, y[0] + .05, .34, a * sm(.9, 1.1, v["s"]), .12, "#4B8A3E")
    if v["s"] > 1.6: stroke(c, [(.95, y[1] - .3), (1.6, y[1] + .4)], .13, WRONG, a * sm(1.6, 1.8, v["s"])); stroke(c, [(.95, y[1] + .4), (1.6, y[1] - .3)], .13, WRONG, a * sm(1.6, 1.8, v["s"]))
def school(m, c, v):
    """Marked pages stream into the grader."""
    a = v["a"]
    if a < .01: return
    for j in range(26):
        u = (m.time * .33 + j / 26) % 1.; x = -8.2 + 9.6 * u; y = 1.6 * np.sin(j * 2.4) * (1 - u) ** .7 + .2; s = 1 - .55 * u; box(c, x, y, 1.35 * s, 1.75 * s, .06, PAPER, a * min(1, (1 - u) * 7)); wrong = j % 4
        for q in range(4): col = "#9A9484" if q < wrong or wrong == 0 else (WRONG if q == wrong else "#5B584F"); rect(c, x - .5 * s, y + (.52 - .36 * q) * s, 1.0 * s, .13 * s, col, a * min(1, (1 - u) * 7))
    judge(c, 3.4, -.25, 5.3, m.time, 1., a)
def two(m, c, v):
    a = v["a"]
    if a < .01: return
    for x, p, g, col in ((-1.2, .696, v["g1"], INK), (3.7, .782, v["g2"], GOLD)): box(c, x, -.15, 3.2, 5.2, .1, "#1D2230", a, EDGE, .03); bar(c, x, -2.75, 3.0, 5.2 * p * g, col, a)
    r = np.random.default_rng(4)
    for j in range(150): y = j / 150; slip(c, -5.2 + r.normal(0, .6) * (1.1 - y), -2.65 + 3.6 * y ** 1.25, .75, .42, "", a=a * float(np.clip(v["h"] * 160 - j, 0, 1)), rot=r.uniform(-.4, .4))
AX = Axes(-5.2, 5.6, -2.6, 2.5, 0, 4, 0, .6); LV, LG = logged("vote"), logged("grader")
def worse(m, c, v):
    if v["a"] < .01: return
    AX.frame(c, v["a"], (.2, .4, .6), range(5)); line(c, AX, *LV, v["u"], INK, .13, v["a"]); line(c, AX, *LG, v["w"], WRONG, .13, v["a"])
def plant(depth=5, wide=9, keep=3):
    """A search tree: from every step the best three go on. (x, y, parent, kept) per level."""
    r = np.random.default_rng(21); L = [[(0., -3.3, 0, True)]]
    for d in range(1, depth + 1):
        ps = [i for i, n in enumerate(L[-1]) if n[3]]; n = wide if d > 1 else 5; xs = np.linspace(-5.9, 5.9, n) + r.uniform(-.25, .25, n); s = r.random(n); best = set(np.argsort(-s)[:keep].tolist()); own = sorted(ps, key=lambda i: L[-1][i][0]); L.append([(xs[i], -3.3 + 1.36 * d - .05, own[i * len(own) // n], i in best) for i in range(n)])
    return L
TREE = plant()
def tree(m, c, v):
    a, g = v["a"], v["g"]
    if a < .01: return
    for d in range(1, 6):
        up = sm(0, .5, g - (d - 1)); cut = sm(.55, .9, g - (d - 1))
        if up < .01: continue
        for x, y, p, ok in TREE[d]:
            X, Y = TREE[d - 1][p][:2]; f = np.linspace(0, up, 20); e = f * f * (3 - 2 * f); al = a * (1 if ok else 1 - .80 * cut); stroke(c, list(zip(X + (x - X) * e, Y + (y - Y) * f)), .10 if ok else .06, INK if ok else "#9AA3B8", al); ex, ey = X + (x - X) * e[-1], Y + (y - Y) * up; ok and glow(c, ex, ey, .55, GOLD, .75 * cut * a); disc(c, ex, ey, .15, mixed(rgb(INK), rgb(GOLD), cut) if ok else INK, al); (not ok) and cross(c, ex, ey, .16, cut * a * .9, .06)
        s = g - (d - 1)
        if .4 < s < .95: w = sm(.4, .95, s) * 15 - 7.5; yy = TREE[d][0][1]; gr = cairo.RadialGradient(w, yy, 0, w, yy, 1.5); k = rgb(GOLD); gr.add_color_stop_rgba(0, *k, .5 * a); gr.add_color_stop_rgba(1, *k, 0); c.set_source(gr); c.arc(w, yy, 1.5, 0, 7); c.fill()
    disc(c, 0, -3.3, .2, INK, a)
SE = load("search"); AS = Axes(-5.2, 5.6, -2.6, 2.6, 0, 8, 10, 40)
def snell(m, c, v):
    if v["a"] < .01: return
    AS.frame(c, v["a"], (20, 30, 40), (0, 2, 4, 6, 8)); F, Q = zip(*SE["finished"][:9]), zip(*SE["search"]); line(c, AS, *map(list, F), v["f"], INK, .13, v["a"]); line(c, AS, *map(list, Q), v["s"], GOLD if v["s"] < 5.6 else WRONG, .13, v["a"])
RK = np.random.default_rng(17); RED = [False if q in (3, 6, 7) or q > 9 else True for q in range(14)]
def fooled(m, c, v):
    a = v["a"]
    if a < .01: return
    judge(c, -4.4, .1, 5.8, m.time, 1., a)
    for j in range(14):
        k = sm(0, 1, v["sort"] * 1.5 - .5 * j / 14); mix_ = (j * 5 + 3) % 14; y = mixed(3.2 - .49 * mix_, 3.2 - .49 * j, k); x = 3.0 + .5 * np.sin(np.pi * k) * (1 if j % 2 else -1); w = 4.6 - .22 * mixed(5, j, k); slip(c, x, y, w, .42, "", v["turn"], not RED[j], a, 0., v["turn"] * (j == 0) * .6)
    if v["turn"] > .01: glow(c, 3.0, 3.2, 3., WRONG, .45 * v["turn"] * a); slip(c, 3.0, 3.2, 4.6, .46, "", 1., False, a * v["turn"])
    arrow(c, (-2.3, 1.2), (.35, 3.1), .10, GOLD, a * v["turn"], .4)


class Grader(VoiceScene):
    T, sid = T, "s07_grader"
    def construct(self):
        C = Painted(check, z=0, a=0., go=0.); self.add(C); self.play(C.to("a", 1.), C.to("go", .3, rate_func=linear), run_time=.4); self.play(C.to("go", 7.4, rate_func=linear), run_time=self.left("a1", "because", d=0.)); self.play(C.to("go", 9.0, rate_func=linear), run_time=1.0); self.play(C.to("go", 9.4, rate_func=linear), run_time=.4); o = label("one is enough", 4.5, 2.6, 50, GOLD, "BOLD"); self.go(FadeIn(o), t=.4); self.on("b1", d=-.1)
        B = Painted(bugs, z=0, a=0., n=0.); self.add(B); self.play(FadeOut(C), FadeOut(o), B.to("a", 1.), run_time=.5); self.remove(C); self.on("b1", "same", d=-.2); s1 = source("Brown et al. 2024, Section 2.1"); self.go(FadeIn(s1), t=.3); self.on("b1", "1", d=-.2); self.play(B.to("n", 16., rate_func=linear), run_time=1.2); self.on("b1", "16", d=-.1); a = label("1 try: 16%", -4.0, -3.15, 66, INK, "BOLD"); self.go(FadeIn(a), t=.3); self.on("b1", "250", d=-.1); self.play(B.to("n", 56., rate_func=linear), run_time=self.left("b1", "56", d=-.1)); b = label("250 tries: 56%", 2.0, -3.15, 66, GOLD, "BOLD"); self.go(FadeIn(b, scale=1.05), t=.3); self.on("c1", d=-.25)
        P = VGroup(sheet(8.8, 6.2).move_to([-1.95, .05, 0]), VGroup(*[label(s, 0, y - .22, 62, PENCIL, "SEMIBOLD") for s, y in zip(LINES, (2.35, .92, -.51, -1.94))])).set_z_index(1); [l.shift(RIGHT * (-5.9 - l.get_left()[0])) for l in P[1]]; tg = tag(); self.play(FadeOut(B), FadeOut(a), FadeOut(b), FadeOut(s1), FadeIn(P), FadeIn(tg), run_time=.5); self.remove(B); no = label("no test", 4.75, .9, 72, REDDISH, "BOLD"); self.on("c1", "test", d=-.2); self.go(FadeIn(no), t=.3); M = Painted(marks, z=4, a=1., s=0.); self.add(M); self.on("c1", "in", d=-.1); self.play(M.to("s", 2.2, rate_func=linear), FadeOut(no), run_time=2.4)
        gr = label("a grader", 4.75, .9, 72, GOLD, "BOLD"); self.on("c1", "greater", d=-.3); self.go(FadeIn(gr), t=.3); self.on("c1", "people", d=-.3); G = Painted(school, z=0, a=0.); self.add(G); s2 = source("Lightman et al. 2023"); self.play(FadeOut(P), FadeOut(M), FadeOut(gr), FadeOut(tg), G.to("a", 1.), FadeIn(s2), run_time=.5); self.remove(M); self.on("c1", "800", d=-.2); e = label("800,000 steps, marked by people", -.4, 3.15, 50, INK, "BOLD"); self.go(FadeIn(e), t=.4); self.on("d1", d=-.2)
        D = Painted(two, z=0, a=0., g1=0., g2=0., h=0.); self.add(D); s3 = source("Lightman et al. 2023, Figure 3"); self.play(FadeOut(G), FadeOut(e), FadeOut(s2), FadeIn(s3), D.to("a", 1.), run_time=.5); self.remove(G); self.play(D.to("h", 1., rate_func=linear), run_time=1.3); hp = VGroup(label("1,860", -5.1, 2.35, 62, INK, "BOLD"), label("tries each", -5.1, 1.62, 40, SOFT)); self.go(FadeIn(hp), t=.3); self.on("d1", "vote", d=-.2); v1 = label("the vote", -1.2, 2.85, 56, INK, "BOLD"); self.play(FadeIn(v1), D.to("g1", 1.), run_time=.8); self.on("d1", "70", d=-.2); p1 = label("70%", -1.2, .12, 84, PENCIL, "BOLD").set_z_index(6); self.go(FadeIn(p1), t=.3); self.on("d1", "greater", d=-.2); v2 = label("the grader", 3.7, 2.85, 56, GOLD, "BOLD"); self.play(FadeIn(v2), D.to("g2", 1.), run_time=.9); self.on("d1", "78", d=-.2); p2 = label("78%", 3.7, .52, 84, PENCIL, "BOLD").set_z_index(6); self.go(FadeIn(p2), t=.3); self.on("d2", d=-.1)
        W = Painted(worse, z=0, a=0., u=0., w=0.); self.add(W); s4 = source("Brown et al. 2024, read off Figure 7"); tk = VGroup(*[label(s, AX.at(k, 0)[0], -3.17, 38, SOFT) for k, s in enumerate(("1", "10", "100", "1,000", "10,000"))], *[label(s, -6.0, AX.at(0, q)[1] - .13, 38, SOFT) for s, q in (("20%", .2), ("40%", .4), ("60%", .6))]); hd = label("the 128 questions from before", .2, 3.1, 54, INK, "BOLD"); self.play(*[FadeOut(m) for m in (D, hp, v1, v2, p1, p2, s3)], W.to("a", 1.), FadeIn(tk), FadeIn(s4), run_time=.5); self.remove(D); self.play(FadeIn(hd), W.to("u", 4.), run_time=1.6); vt = label("the vote", 3.6, AX.at(0, .415)[1] + .28, 50, INK, "BOLD"); self.go(FadeIn(vt), t=.3); self.on("d2", "ready", d=-.2); rg = label("a ready-made grader", 2.4, AX.at(0, .30)[1] - .75, 50, REDDISH, "BOLD"); self.play(W.to("w", 4.), FadeIn(rg), run_time=1.6); self.on("e1", d=-.15)
        R = Painted(tree, z=0, a=0., g=0.); self.add(R); self.play(*[FadeOut(m) for m in (W, tk, hd, s4, vt, rg)], R.to("a", 1.), R.to("g", .3, rate_func=linear), FadeIn(tg), run_time=.5); self.remove(W); self.play(R.to("g", 5., rate_func=linear), run_time=self.left("e1", "thats", d=.3)); ts = plate("tree search", -4.75, -2.8, 48, GOLD, GOLD); self.on("e1", "tree", d=-.2); self.go(FadeIn(ts), t=.3); self.on("f1", d=-.2)
        N = Painted(snell, z=0, a=0., f=0., s=0.); self.add(N); s5 = source("Snell et al. 2024, Figure 3"); t2 = VGroup(*[label(s, AS.at(k, 10)[0], -3.17, 38, SOFT) for k, s in zip((0, 2, 4, 6, 8), ("1", "4", "16", "64", "256"))], *[label(s, -6.0, AS.at(0, q)[1] - .13, 38, SOFT) for s, q in (("20%", 20), ("30%", 30), ("40%", 40))], label("tries", AS.at(7, 10)[0], -3.17, 40, INK, "BOLD")); self.play(FadeOut(R), FadeOut(ts), FadeOut(tg), N.to("a", 1.), FadeIn(t2), FadeIn(s5), run_time=.5); self.remove(R); yl = label("problems solved", -3.35, 3.1, 44, INK, "BOLD"); self.go(FadeIn(yl), t=.3); self.on("f1", "beat", d=-.3); lt = label("tree search", -3.3, 1.72, 50, GOLD, "BOLD"); lf = label("grading finished answers", 3.0, -1.0, 44, INK, "BOLD"); self.play(N.to("s", 4.), N.to("f", 4.), FadeIn(lt), FadeIn(lf), run_time=2.2); self.on("f1", "harder", d=-.1); self.play(N.to("s", 6.), N.to("f", 6.), Succession(Wait(1.55), lt.animate(run_time=.3).set_color(REDDISH)), run_time=2.1); self.on("f1", "often", d=-.4); self.play(N.to("s", 8.), N.to("f", 8.), run_time=1.5); self.on("f2", d=-.1)
        X = Painted(fooled, z=0, a=0., sort=0., turn=0.); self.add(X); self.play(*[FadeOut(m) for m in (N, t2, s5, yl, lt, lf)], X.to("a", 1.), FadeIn(tg), run_time=.45); self.remove(N); self.play(X.to("sort", 1., rate_func=linear), run_time=self.left("f2", "find", d=0.)); self.play(X.to("turn", 1.), run_time=.5); self.finish(END)
