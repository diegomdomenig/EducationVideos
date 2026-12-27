"""4.7, scene 7: no new title in the hall. The same facts in ten versions, and a quiz."""
from kit import *

T = dict(a1=0.4, b1=9.4, c1=35.8, d1=41.8)
END = 57.2
MUSIC = [(0, .5), (9, .55), (30, .7), (34, .1), (37, .75), (45, .5), (56, .6), (62, .3)]
FIN = [tuple(np.random.default_rng(70 + k).permutation(9)[:3]) for k in range(11)]           # in which of nine fields each version has its three facts
FIELD = lambda j: (.22 + .28 * (j % 3), .74 - .25 * (j // 3))


def fact(c, k, x, y, r, a=1.):
    if k == 0: disc(c, x, y, r * 1.35, LEAF, a); disc(c, x, y, r, "#C98A12", a)
    elif k == 1: shape(c, [(x - r * 1.1, y - r * .9), (x + r * 1.1, y - r * .9), (x, y + r * 1.15)], "#C98A12", LEAF, a, r * .3)
    else: rect(c, x - r * 1.2, y - r * 1.2, 2.4 * r, 2.4 * r, LEAF, a); rect(c, x - r * .9, y - r * .9, 1.8 * r, 1.8 * r, "#C98A12", a)


def sheet(c, x, y, w, h, ver, a=1., to=0., paper=None, facts=True):
    """One version of the article. x, y: lower left corner. to = 1: its facts stand where version 0 has them."""
    rect(c, x + .04, y - .05, w, h, "#000000", .35 * a); page(c, x, y, w, h, 500 + 13 * ver, a, 9, paper or LEAF, "#6A6B72")
    if facts:
        for k in range(3): p, q = FIELD(FIN[ver][k]), FIELD(FIN[0][k]); fact(c, k, x + w * mix(p[0], q[0], to), y + h * mix(p[1], q[1], to), .075 * w, a)


TINT = ("#EFE9DB", "#E3E4E8", "#EAE3D2", "#E5EADF", "#EDE0DC", "#DFE5EA", "#EFE9DB", "#E8E2EC", "#E6E6D6", "#EDE6E0", "#E2E8E4")
def readers(m, c, v):
    for i, X in enumerate((-4.45, 0., 4.45)):
        o = v[f"m{i}"]
        if o < .01: continue
        mini(c, X, 1.55, 2.0, o, .25 + .6 * (v[f"n{i}"] % 1 > .02) , i + 1); n = v[f"n{i}"]
        for k in range(int(np.ceil(n - 1e-6))):
            f = clip01(n - k); ver = (0, 1, 1 + k)[i]; e = 1 - (1 - f) ** 2; x, y = X - 1.55 + .11 * k, -2.75 + .085 * k; sheet(c, x + (1 - e) * .5, y + (1 - e) * 1.1, 2.1, 2.75, ver, min(1, f * 3) * o, 0., TINT[ver])
        if v["ask"] > .01: rect(c, X - 1.75, -2.95, 3.6, 3.95, BG, .72 * v["ask"])


def article(m, c, v): sheet(c, -1.8, -3.35, 3.6, 4.7, 0)


def quiz(m, c, v):
    for k, (x, b) in enumerate(((-4.45, 23.76), (0, 27.39), (4.45, 28.94))): h = b * .135 * v[f"b{k}"]; rect(c, x - 1.0, -2.2, 2.0, h, INK, 1.); h > .05 and rect(c, x - 1.0, -2.2 + h - .05, 2.0, .05, "#FFFFFF")
    stroke(c, [(-6.3, -2.22), (6.3, -2.22)], .03, "#7C8496"); l = lambda b: -2.2 + b * .135
    for k, (x0, x1, b0) in enumerate(((-3.3, 1.35, 23.76), (1.15, 5.8, 27.39))):
        o = v[f"s{k}"]
        if o > .01: dashes(c, (x0, l(b0)), (x1, l(b0)), .035, GOLD, o); rect(c, (0, 4.45)[k] - 1.0, l(b0), 2.0, ((27.39, 28.94)[k] - b0) * .135 * o, GOLD, 1.)


def versions(m, c, v):
    g = v["go"]; e = g * g * (3 - 2 * g)
    for k in range(10):
        i, j = divmod(k, 5); w = mix(2.05, 4.1, e); h = mix(2.75, 5.5, e); o = clip01(v["in"] * 1.8 - k * .08); x, y = mix(-6.35 + 2.65 * j, -2.05 - .0 * k, e), mix((.45, -2.75)[i], -2.55, e)
        sheet(c, x, y, w, h, k + 1, o * mix(1, .30 if k else 1, e), e, TINT[k + 1] if e < .5 else LEAF, facts=e < .6)
    if e >= .6: [fact(c, k, -2.05 + 4.1 * FIELD(FIN[0][k])[0], -2.55 + 5.5 * FIELD(FIN[0][k])[1], .31 * v["pulse"], 1.) for k in range(3)]


def threads(m, c, v):
    hall(c, 9, 1., 1., 1.); fx, fy, fw, fh = far(); r = np.random.default_rng(6)
    for i in range(26):
        q = clip01(v["t"] * 1.7 - i / 37)
        if q <= 0: continue
        s_ = int(r.integers(0, N)); X, Y = spot(s_, -4.5, -3.55, 9., 3.2); t = KEEP[9][s_]; back = np.flatnonzero(REPL[0] == t); Z = spot(int(back[0]), fx, fy, fw, fh); u = np.linspace(0, q, 24); bow = .5 * np.sin(np.pi * u) * (1 if i % 2 else -1); stroke(c, list(zip(mix(X, Z[0], u) + bow, mix(Y + .15, Z[1] + .1, u))), .035, GOLD, .85); disc(c, X + .03, Y + .17, .08, GOLD); q > .98 and disc(c, Z[0], Z[1] + .1, .07, GOLD)


class Ways(S):
    T, sid = T, "s07_ways"
    def construct(self):
        P = Painted(threads, a=0., t=0.); self.add(P); toy = tag("our toy"); self.play(P.to("a", 1), FadeIn(toy), run_time=.4); self.on("a1", "isnt", d=-.2); self.play(P.to("t", 1, rate_func=linear), run_time=1.7); self.on("a1", "so", d=-.2); K = Painted(tank, live=True, a=0., **TANK); self.add(K); self.play(P.to("a", 0), FadeOut(toy), K.to("a", 1), run_time=.45); self.remove(P); lv = -3.35 + 100 * .046; up = Arrow(A(0, lv + .15), A(0, lv + 1.45), color=GOLD, stroke_width=10, buff=0).set_z_index(12); qq = label("?", .75, lv + .55, 80, GOLD, "BOLD"); self.play(GrowArrow(up), FadeIn(qq), run_time=.5)
        # ---- three readers
        self.until(self.T["b1"] - .05); self.play(K.to("a", 0), FadeOut(up), FadeOut(qq), run_time=.35); self.remove(K); R = Painted(readers, **{f"m{i}": 0. for i in range(3)}, **{f"n{i}": 0. for i in range(3)}, ask=0.); self.add(R); s = src("Kimi Team 2025, Table 1"); ill = tag("pages: illustration"); hd = label("the same encyclopedia articles, three ways", 0, 0, 40, INK); hd.move_to([0, 3.2, 0]); AR = Painted(article, a=0.); self.add(AR); self.play(AR.to("a", 1), FadeIn(hd, shift=UP * .15), FadeIn(s), FadeIn(ill), run_time=.45); self.on("b1", "kimi", d=-.2); km = label("a test by the makers of Kimi K2", 0, 2.15, 32, SOFT); self.play(FadeIn(km), run_time=.3)
        nm = [label(a, x, -3.28, 28, INK) for a, x in (("same page, 10 times", -4.45), ("new version, 10 times", 0), ("10 versions, once each", 4.45))]
        self.on("b1", "1", d=-.35); self.play(FadeOut(hd), FadeOut(km), AR.to("a", 0), R.to("m0", 1), run_time=.4); self.on("b1", "same", 1, d=-.2); self.play(R.to("n0", 10, rate_func=linear), run_time=self.left("b1", "times", 1, d=.2)); self.play(FadeIn(nm[0]), run_time=.25)
        self.on("b1", "second", d=-.2); self.play(R.to("m1", 1), run_time=.35); self.on("b1", "into", d=-.4); self.play(R.to("n1", 1), run_time=.6); self.on("b1", "same", 2, d=-.2); fa = plate("same facts", 0, 1.15, 24, GOLD); self.play(FadeIn(fa), run_time=.3); self.on("b1", "read", 2, d=-.1); self.play(R.to("n1", 10, rate_func=linear), run_time=self.left("b1", "times", 2, d=.2)); self.play(FadeIn(nm[1]), run_time=.25)
        self.on("b1", "third", d=-.35); self.play(R.to("m2", 1), run_time=.3); self.play(R.to("n2", 10, rate_func=linear), run_time=self.left("b1", "each", d=.1)); self.play(FadeIn(nm[2]), run_time=.25); self.on("b1", "quiz", d=-.3); qs = [label("?", x, -1.7, 130, GOLD, "BOLD") for x in (-4.45, 0, 4.45)]; self.play(R.to("ask", 1), FadeOut(fa), run_time=.4); self.play(LaggedStart(*[FadeIn(q, scale=1.3) for q in qs], lag_ratio=.3), run_time=.9); self.on("b1", "expect", d=0); self.play(*[pop(q, 1.12, 1.) for q in qs])
        # ---- the result
        self.until(self.T["c1"] - .35); B = Painted(quiz, a=0., b0=0., b1=0., b2=0., s0=0., s1=0.); self.add(B); ti = label("quiz questions answered correctly", 0, 3.35, 32, SOFT); self.play(R.to("a", 0), B.to("a", 1), *[FadeOut(q) for q in qs], FadeOut(ill), FadeIn(ti), *[n.animate.shift(UP * .52) for n in nm], run_time=.35); self.remove(R); val = [label(f"{b}%", x, -2.2 + b * .135 + .22, 48, INK, "BOLD") for b, x in ((24, -4.45), (27, 0), (29, 4.45))]
        for k, w in enumerate(("24", "27", "29")): self.on("c1", w, d=-.35); self.play(B.to(f"b{k}", 1), run_time=.45); self.play(FadeIn(val[k]), run_time=.2)
        fine = tag("the makers’ own test, early version of K2, one result each"); self.play(FadeIn(fine), run_time=.3)
        # ---- why?
        self.until(self.T["d1"] - .05); V_ = Painted(versions, a=1., go=0., pulse=1., **{"in": 0.}); self.add(V_); ill2 = tag("illustration"); self.play(B.to("a", 0), V_.to("in", 1), *[FadeOut(x) for x in (ti, *val, *nm, fine)], FadeIn(ill2), run_time=.8); self.on("d1", "why", d=-.6); wy = plate("our reading, not the paper’s", 0, 3.55, 28, INK); self.on("d1", "part", d=-.1); self.play(FadeIn(wy), run_time=.3); self.on("d1", "10", d=-.2); self.play(V_.to("go", 1, rate_func=linear), run_time=1.5); self.on("d1", "facts", 1, d=-.1); l1 = plate("the words differ", -4.55, .4, 26, SOFT); l2 = plate("the facts are the same", 4.55, .4, 26, GOLD); self.play(FadeIn(l1), FadeIn(l2), run_time=.3); self.on("d1", "sticks", d=-.4); self.play(V_.to("pulse", 1.35, rate_func=there_and_back), run_time=.8)
        self.on("d1", "but", d=-.15); B.set(a=0.); self.add(B); [n.set_opacity(1) for n in nm]; self.play(V_.to("a", 0), *[FadeOut(x) for x in (wy, l1, l2, ill2)], B.to("a", 1), *[FadeIn(x) for x in (ti, *val, *nm, fine)], run_time=.4); self.remove(V_); self.on("d1", "already", d=-.3); p1 = plate("+3.63", -2.2, 1.55, 38, GOLD); self.play(B.to("s0", 1), FadeIn(p1), run_time=.5); self.on("d1", "how", d=-.2); p2 = plate("+1.55", 2.25, 2.0, 38, GOLD); self.play(B.to("s1", 1), FadeIn(p2), run_time=.5); self.close(END)
