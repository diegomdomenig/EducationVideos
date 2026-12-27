"""7.11, scene 7: practice after reading, and why beginning with nothing is so hard. The random game and the random letters are ours."""
from kit import *

T = dict(a1=0.5, b1=6.6, c1=21.4, d1=39.2, e1=46.7, f1=59.7)
END = 80.2
MUSIC = [(0, .5), (7, .6), (24, .5), (42, .35), (48, .3), (51, .6), (62, .45), (80, .3)]
def roof(m, c, v):
    """The tower that has read, and the practice on its roof."""
    a, t, g = v["a"], m.time, v["g"]
    if a < .01: return
    for i in range(16): f = (t * .22 + i / 16) % 1; x = -7.6 + 4.1 * f; bars_page(c, x, -2.3 + 2.4 * np.sin(i * 2.4) * (1 - f), .85 * (1.1 - .5 * f), 1.1 * (1.1 - .5 * f), 6, a * min(1, 5 * f, 6 * (1 - f)) * (1 - .8 * g), seed=i)
    tower_at(c, m, -1.9, -3.5, 5.5, a, g)
    if g > .01:
        for i in range(9):       # tries leap from the roof; some reach a coin
            f = (t * .45 + i / 9) % 1; ok = i % 3 == 0; x = -1.9 + 1.0 * f + 7.2 * f ** 1.2; y = 1.95 + 3.4 * f * (1 - f) - (0. if ok else 3.4) * f ** 2 - 1.0 * f * ok - .15 * i * f; (coin(c, x, y, .26, a * g * min(1, 8 * (1 - f)))) if ok else (disc(c, x, y, .11, SOFT, a * g * min(1, 8 * f, 8 * (1 - f))), cross(c, x, y, .16, a * g * sm((f - .7) * 6) * min(1, 8 * (1 - f)), .07))
def master(m, c, v):
    a, t = v["a"], m.time
    if a < .01: return
    if v["b"] > .01: goban(c, slant(0, -.35, 3.0), GAME, v["n"], a * v["b"], print_=1 - .6 * v["g"], gold=v["g"])
    if v["s"] > .01:
        for k, (x, y) in enumerate(spread(60, 12, 1.06, 0, -.55)): f = sm(v["w"] * 60 - k); mini(c, x, y, .90 * (1 + .2 * np.sin(np.pi * f)), "#E6E1D3" if f > .5 else None, a * v["s"], k, True)
    if v["h"] > .01:
        for k, (x, y) in enumerate(spread(100, 20, .665, 0, -.70)): f = sm(v["w2"] * 100 - k); g = (k * 37) % 100 < 89; mini(c, x, y, .58 * (1 + .2 * np.sin(np.pi * f)), (GOLD if g else "#E6E1D3") if f > .5 else None, a * v["h"], k, not g)
def flame(c, x, y, h, t, a):
    for k, (col, s) in enumerate((("#C4501B", 1.), ("#F2A33A", .72), ("#FFF3C4", .42))):
        w = .42 * h * s; H = h * s * (1 + .06 * np.sin(7 * t + k)); d = .16 * w * np.sin(4.3 * t + k); c.move_to(x, y); c.curve_to(x - 1.5 * w, y + .1 * H, x - .75 * w, y + .55 * H, x + d, y + H); c.curve_to(x + .55 * w, y + .62 * H, x + 1.6 * w, y + .12 * H, x, y); ink(c, col, a * (.75 + .2 * k)); c.fill()
def views(m, c, v):
    """Left: a line that gets locked in. Right: a pile of pages that gets something going."""
    a, t = v["a"], m.time
    if a < .01: return
    l, r = v["l"], v["r"]; X = lambda u: -6.5 + 5.9 * u; q = np.linspace(0, 1, 80); wh = -2.4 + 2.55 * (1 - np.exp(-6 * q)); go = -2.6 + 3.45 / (1 + np.exp(-9 * (q - .5))); n = max(2, int(80 * l)); M = [(X(u), y) for u, y in zip(q, wh)][:n]; c.move_to(M[0][0], -2.75); [c.line_to(*p) for p in M]; c.line_to(M[-1][0], -2.75); c.close_path(); whorls(c, HUMAN, .5 * a, .8); stroke(c, [(X(0), -2.75), (X(1), -2.75)], .05, SOFT, a); stroke(c, M, .10, INK, a); G = [(X(u), y) for u, y in zip(q, go)][:n]; stroke(c, G, .24, GOLD, .16 * a); stroke(c, G, .10, GOLD, a); light(c, *G[-1], .14, GOLD, a)
    if v["k"] > .01:             # the lock
        k = v["k"]; x, y = X(.70), -.72; box(c, x, y, 1.35, 1.05, .14, "#C9D0DF", a * k); ink(c, "#C9D0DF", a * k); c.set_line_width(.17); c.new_sub_path(); c.arc(x, y + .52, .42, 0, np.pi); c.stroke(); disc(c, x, y + .08, .15, "#12141C", a * k); stroke(c, [(x, y + .05), (x, y - .24)], .11, "#12141C", a * k)
    if r > .01:
        glow(c, 3.6, -.4, 3.8, "#F2A33A", (.10 + .36 * v["fl"]) * a * r); 
        for i in range(12): c.save(); c.translate(3.6 + 1.5 * np.sin(i * 2.1), -2.65 + .12 * i); c.rotate(.28 * np.sin(i * 1.7)); c.scale(1, .42); bars_page(c, 0, 0, 2.5, 2.4, 6, a * r, seed=i); c.restore()
        v["fl"] > .02 and flame(c, 3.6, -1.55, 2.6 * sm(v["fl"]) ** .6, t, a * r)
def first(m, c, v):
    a, t = v["a"], m.time
    if a > .01: goban(c, slant(0, .05 - .25 * v["won"], 3.25), RANDOM, v["n"], a, gold=v["won"]); coin(c, 0, 1.6 + 1.6 * (1 - sm(v["won"])) + .08 * np.sin(2 * t), 1.0, a * min(1, 2 * v["won"]))
RND = ["".join(np.random.default_rng(k).choice(list("qwzxkjvbpgfhmrtyeaoiuslndc  =+"), 27)) for k in range(33)]
SCR = [[q for q in outline(label(r.strip(), 0, 0, 24, INK))] for r in RND]
def wrong(m, c, v):
    """Sixteen attempts, two columns; all of them random letters. u: the round."""
    a, u = v["a"], v["u"]
    if a < .01: return
    for rd in (0, 1):
        ty = 8.2 * (sm(u) - rd)
        if abs(ty) > 7.9: continue
        for k in range(16):
            x, y = -3.45 + 6.9 * (k // 8), 2.10 - .69 * (k % 8) + ty; f = float(np.clip(v[f"w{rd}"] * 20 - k, 0, 1)); g = float(np.clip(v[f"x{rd}"] * 18 - k, 0, 1))
            if y > 2.72: continue
            box(c, x, y, 6.6, .60, .08, "#1A1E2A", a, EDGE, .025); c.save(); c.translate(x - .45, y); [(trace(c, q), ink(c, "#8792AB", a), c.fill()) for q in SCR[k + 16 * rd][:int(26 * f)]]; c.restore()
            if g > .01: cross(c, x + 2.95, y, .17, a * g, .09)
AX = [(-3.0, 2.0), (0., 2.0), (3.0, 2.0)]
def minimo(m, c, v):
    """A small network of random numbers sets itself problems from three axioms. z: it is an island in the dark."""
    a, t, z = v["a"], m.time, sm(v["far"])
    if a < .01: return
    if z > .01:
        g = np.random.default_rng(3)
        for k in range(150): X, Y = g.uniform(-7.2, 7.2), g.uniform(-4.2, 4.2); s = g.uniform(.28, .62); (np.hypot(X, Y * 1.3) > 2.3) and box(c, X, Y, s * 1.5, s, .08, "#1E2331", a * z, "#39435C", .03)
    k = 1 - .74 * z; c.save(); c.scale(k, k)
    if z > .01: glow(c, 0, 0, 7.5, GOLD, .40 * a * z); box(c, 0, 0, 13.2, 7.2, .6, "#1A1E2A", a * z, GOLD, .12)
    n = v["net"]
    if n > .01:
        g = np.random.default_rng(1); L = [[(-2.4 + 1.6 * l + v["nx"], (i - (h - 1) / 2) * .95) for i in range(h)] for l, h in enumerate((5, 6, 6, 4))]
        for l in range(3): [stroke(c, [p, q], .03 + .03 * abs(np.sin(3 * i + 7 * j + (t * 3 if v["lr"] > .5 else 0))), SOFT, .45 * a * n) for i, p in enumerate(L[l]) for j, q in enumerate(L[l + 1])]
        for l in L: [disc(c, *p, .22, mixed(rgb("#59617A"), rgb(GOLD), .8 * v["lr"] * (.5 + .5 * np.sin(3 * t + p[1] * 4 + p[0]))), a * n) for p in l]
    if v["ax"] > .01:
        ox = 2.6; P = [[(ox + (i - 1) * 2.6, 2.55) for i in range(3)]]
        for d in range(1, 6): h = 3 + (d % 2); P.append([(ox + (i - (h - 1) / 2) * 1.95 + .2 * np.sin(5 * i + d), 2.55 - .95 * d) for i in range(h)])
        G = v["gr"] * 5
        for d in range(1, 6):
            f = float(np.clip(G - d + 1, 0, 1))
            if f < .01: break
            for i, q in enumerate(P[d]):
                for o in {i % len(P[d - 1]), (i + 1) % len(P[d - 1])}: p = P[d - 1][o]; stroke(c, [p, tuple(mixed(p, q, f))], .06, GOLD, .7 * a)
                if f > .9: light(c, *q, .17, INK, a)
        [box(c, x, y, 1.05, .62, .12, "#C99A35", a * float(np.clip(v["ax"] * 3 - i, 0, 1)), GOLD, .05) for i, (x, y) in enumerate(P[0])]
    c.restore()


class Third(Story):
    T, sid = T, "s07_third"
    def construct(self):
        R = Painted(roof, a=0., g=0.); self.add(R); self.play(R.to("a", 1.), run_time=.5); self.on("a1", "one", d=-.2); r1 = label("R1", 3.7, 2.75, 96, INK, "BOLD"); self.go(FadeIn(r1)); self.on("a1", "read", d=-.2); r2 = slab(["first it read"], 3.6, -1.2, 48); self.go(FadeIn(r2)); self.on("a1", "went", d=-.2); r3 = slab(["then it practised"], 3.6, -2.55, 48, color=GOLD, weight="BOLD"); self.play(R.to("g", 1.), FadeIn(r3), run_time=.6); src = small("the tower: our picture", -6.75, -3.74); self.go(FadeIn(src), t=.3)
        # ---- AlphaGo Master
        self.w("b1", -.1); M = Painted(master, a=0., b=1., n=0., g=0., s=0., w=0., h=0., w2=0.); self.add(M); s2 = source("Silver et al. 2017, p. 12"); self.play(R.to("a", 0.), *[FadeOut(q) for q in (r1, r2, r3, src)], M.to("a", 1.), FadeIn(s2), run_time=.6); self.remove(R); self.play(M.to("n", 12.), run_time=self.left("b1", "alphago", d=-.2), rate_func=linear); nm = label("AlphaGo Master", 0, 3.1, 64, INK, "BOLD"); self.play(FadeIn(nm), M.to("n", 16.), run_time=.4, rate_func=linear); self.play(M.to("n", 40.), run_time=self.left("b1", "practiced", d=-.2), rate_func=linear); self.play(M.to("g", 1.), nm.animate.set_color(GOLD), M.to("n", 46.), run_time=.6); self.on("b1", "60", d=-.4)
        sc = label("60 : 0", 0, 2.85, 96, INK, "BOLD"); self.play(M.to("b", 0.), M.to("s", 1.), FadeOut(nm), run_time=.4); self.play(M.to("w", 1.), run_time=1.2, rate_func=linear); self.go(FadeIn(sc)); self.on("b1", "larger", d=-.3); lz = label("against a larger AlphaGo Zero", 0, 3.25, 48, GOLD, "BOLD"); self.play(M.to("s", 0.), M.to("h", 1.), FadeOut(sc), FadeIn(lz), run_time=.4); self.play(M.to("w2", 1.), run_time=1.5, rate_func=linear); s9 = VGroup(label("89", -1.5, 1.85, 88, GOLD, "BOLD"), label(":", 0, 1.9, 88, INK, "BOLD"), label("11", 1.4, 1.85, 88, INK, "BOLD")); self.on("b1", "89", d=-.2); self.go(FadeIn(s9))
        # ---- what each side makes of it
        self.w("c1", .1); V_ = Painted(views, a=0., l=.02, k=0., r=0., fl=0.); self.add(V_); h1 = label("Rich Sutton", -3.55, 3.2, 52, GOLD, "BOLD"); s3 = source("Sutton with Dwarkesh Patel, 2025; Patel, 4 Oct 2025"); il = tag(); self.play(M.to("a", 0.), FadeOut(lz), FadeOut(s9), FadeOut(s2), V_.to("a", 1.), FadeIn(h1), FadeIn(s3), FadeIn(il), run_time=.5); self.remove(M); self.play(V_.to("l", .12), V_.to("r", 1.), run_time=.7, rate_func=linear); self.play(V_.to("l", .5), run_time=self.left("c1", "practice", d=-.2), rate_func=linear); w1 = slab(["“in practice, it has always", "turned out to be bad”"], -3.55, 2.15, 38); self.play(V_.to("l", .7), FadeIn(w1), run_time=.4, rate_func=linear); self.play(V_.to("l", 1.), run_time=1.3); self.on("c1", "locked", d=-.3); self.play(V_.to("k", 1.), run_time=.3)
        self.on("c1", "patel", d=-.3); h2 = label("Dwarkesh Patel", 3.6, 3.2, 52, INK, "BOLD"); self.play(FadeIn(h2), V_.to("fl", .25), run_time=.5); self.on("c1", "fossil", d=-.2); w2 = slab(["human text", "as fossil fuel"], 3.6, 2.15, 38); self.play(FadeIn(w2), V_.to("fl", .5), run_time=.4); self.on("c1", "gets", d=-.3); self.play(V_.to("fl", 1.), run_time=.8)
        # ---- the very first game
        self.w("d1", .1); F = Painted(first, a=0., n=0., won=0.); self.add(F); self.play(V_.to("a", 0.), *[FadeOut(q) for q in (h1, h2, w1, w2, s3)], F.to("a", 1.), run_time=.5); self.remove(V_); hd = label("the very first game", 0, 3.35, 48, INK, "BOLD"); self.on("d1", "very", d=-.2); self.play(FadeIn(hd), F.to("n", 16.), run_time=.5, rate_func=linear); self.play(F.to("n", 88.), run_time=self.rest("e1", -.1), rate_func=linear)
        self.play(F.to("won", 1.), F.to("n", 90.), FadeOut(hd), run_time=.5); ww = plate("somebody wins", 0, -3.3, 56, GOLD); self.go(FadeIn(ww)); self.on("e1", "hard", d=-.5); X_ = Painted(wrong, a=0., u=0., w0=0., x0=0., w1=0., x1=0.); self.add(X_); hp = label("a hard maths problem", 0, 3.15, 58, INK, "BOLD"); pr = lines_(["Find every whole number n > 1", "for which n² divides 2ⁿ + 1"], 0, .55, 57, 1.1); s8 = source("International Mathematical Olympiad 1990, Problem 3"); self.play(F.to("a", 0.), FadeOut(ww), FadeIn(hp), FadeIn(s8), FadeIn(pr), run_time=.5); self.remove(F); self.on("e1", "type", d=-.6); self.play(FadeOut(pr), X_.to("a", 1.), run_time=.4); self.play(X_.to("w0", 1.), run_time=self.left("e1", "wrong", d=-.4), rate_func=linear); self.play(X_.to("x0", 1.), run_time=1.0, rate_func=linear); r16 = label("0 of 16", 0, -3.5, 40, WRONG, "BOLD"); self.go(FadeIn(r16), t=.3)
        self.on("e1", "next", d=-.1); X_.set(w1=1.); self.play(X_.to("u", 1.), FadeOut(r16), run_time=.5); self.play(X_.to("x1", 1.), run_time=.8, rate_func=linear); r32 = label("0 of 32", 0, -3.5, 40, WRONG, "BOLD"); self.go(FadeIn(r32), t=.3)
        # ---- axioms
        self.w("f1", .3); N = Painted(minimo, a=0., net=0., nx=0., lr=0., ax=0., gr=0., far=0.); self.add(N); s4 = source("Poesia et al. 2024, arXiv:2407.00695"); self.play(X_.to("a", 0.), FadeOut(hp), FadeOut(r32), FadeOut(il), FadeOut(s8), N.to("a", 1.), FadeIn(s4), run_time=.5); self.remove(X_); qe = label("begin with easier problems?", 0, .1, 66, INK, "BOLD"); self.go(FadeIn(qe), t=.3); self.on("f1", "took", d=-.4); self.play(FadeOut(qe), N.to("net", 1.), run_time=.4); hn = label("random numbers", 0, 3.2, 54, INK, "BOLD"); self.on("f1", "random", d=-.3); self.go(FadeIn(hn)); self.on("f1", "axioms", d=-.8); self.play(N.to("nx", -4.0), hn.animate.scale(.8).move_to([-4.0, 3.25, 0]), run_time=.5); ha = label("a few axioms", 2.6, 3.25, 44, GOLD, "BOLD"); self.play(N.to("ax", 1.), FadeIn(ha), run_time=.5)
        self.on("f1", "set", d=-.1); N.set(lr=1.); hs = plate("its own problems", 2.6, -2.98, 44, GOLD); self.play(N.to("gr", .5), FadeOut(hn), FadeIn(hs), run_time=1.0, rate_func=linear); self.play(N.to("gr", 1.), run_time=1.8, rate_func=linear); self.on("f1", "tiny", d=-.4); self.play(FadeOut(ha), FadeOut(hs), N.to("far", 1.), run_time=1.4); lw = plate("logic and whole numbers", 0, -1.45, 40, GOLD); self.go(FadeIn(lw), t=.3); self.on("f1", "else", d=-.3); le = plate("everything else we ask of a language model", 0, 2.75, 42); self.go(FadeIn(le)); self.on("f1", "havent", d=-.2); ln = plate("nobody yet, that I've found", 0, -2.75, 48); self.go(FadeIn(ln)); self.finish(END)
