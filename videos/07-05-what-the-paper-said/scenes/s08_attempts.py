"""7.5, scene 8: what could be left out, and what couldn't."""
from kit import *

T = dict(a1=0.5, b1=17.0, c1=27.7, d1=38.4, e1=52.6)
END = 67.8
MUSIC = [(0, .45), (5, .65), (13, .5), (17, .4), (24, .6), (28, .5), (35, .65), (39, .45), (53, .5), (60, .65)]
g_ = np.random.default_rng(3)
def marker(m, c, v):
    """The second model, marking the forks."""
    if v["a"] < .01: return
    judge(c, -5.75, -2.15, 2.3, m.time, 1., v["a"]); T_ = m.tree
    for k, i in enumerate(range(9)):
        f = sm(v["n"] * 9 - k); p = T_.node(i)
        if f < .01: continue
        disc(c, p[0], p[1], .27, BG, .92 * f * v["a"]); (cross if i % 3 == 1 else tick)(c, p[0], p[1], .15, f * v["a"], .075)


ROWS = [(1.6, .9, 2.2, 1.4), (2.4, 1.2, .8, 1.9), (.9, 2.6, 1.7, .9), (1.8, 1.1, 1.5, 1.8), (2.1, 1.7, 1.3, 1.0)]
def steps(m, c, v):
    """An argument without marks for where a step begins, and then a page written for the marker."""
    a, t, z = v["a"], m.time, v["ex"]; box(c, -2.2, .1, 9.0, 6.4, .06, PAPER, a)
    for r, row in enumerate(ROWS):
        y = 2.45 - 1.12 * r; x = -6.2
        for k, w in enumerate(row):
            stroke(c, [(x, y), (x + w - .16, y)], .26, mixed(rgb("#8D8675"), rgb("#B9A35E"), z), a * (1 - z)); x += w + .16
        for k in range(8): X = -6.05 + 1.02 * k; f = sm(z * 14 - (r * 8 + k) * .3); stroke(c, [(X, y), (X + .62, y)], .26, "#B08A2E", a * f)
        if z > .01:
            for k in range(8):
                f = sm(z * 14 - (r * 8 + k) * .3 - 1.2)
                if f > .01 and not (r == 4 and k == 7): coin(c, -5.75 + 1.02 * k, y + .40, .15, a * f)
        if z < .5 and v["cut"] > .01:
            for k in range(2): X = -6.2 + 8.0 * (.5 + .44 * np.sin(.8 * t + 1.9 * r + 2.6 * k)); dashed(c, [(X, y - .36), (X, y + .36)], .065, WRONG, a * v["cut"] * (1 - 2 * z), (.13, .10))
    if z > .9: cross(c, 1.72, -2.03, .30, a * (z - .9) * 10, .13)
    judge(c, 4.75, .3, 4.6, t, .4 + .6 * v["cut"], a)
    if v["cut"] > .01: s = np.sin(1.9 * t); (tick if s > 0 or z > .3 else cross)(c, 4.75, 1.65, .30, a * v["cut"] * min(1, 4 * abs(s) + z), .11)


def fan(c, p, x1, h, n, a, w, seed=0, col=INK, spread=None):
    ys = np.linspace(-h, h, n)
    for k, y in enumerate(ys): u = np.linspace(0, 1, 14); stroke(c, list(zip(p[0] + (x1 - p[0]) * u, p[1] + y * u * u * (3 - 2 * u))), w, col, a)
    return [(x1, p[1] + y) for y in ys]
def moves(m, c, v):
    a, t = v["a"], m.time; d = 1 - .75 * v["cap"]; p = (-6.5, .1)
    e = fan(c, p, -1.4, 2.75 * v["ch"], 35, a * d * .85 * min(1, 4 * v["ch"]), .032); [disc(c, *q, .055, INK, a * d * v["ch"]) for q in e]; light(c, *p, .15, INK, a * d)
    p = (.4, .1); f = v["tk"]
    if f > .01:
        fan(c, p, 6.6, 2.95 * f, 420, a * (.50 * (1 - v["cap"]) + .045 * v["cap"]), .014, col="#DCE4F4"); light(c, *p, .15, INK, a)
        if v["cap"] < .95:
            for k in range(60): q = (t * .5 + k * .618) % 1; y = 2.95 * np.sin(k * 7.3) * f; u = q; disc(c, .4 + 6.2 * u, .1 + y * u * u * (3 - 2 * u), .03, INK, a * f * (1 - v["cap"]) * np.sin(np.pi * q))
    if v["cap"] > .01:
        o = a * v["cap"]; ends = fan(c, p, 3.3, 1.9, 5, o, .06); gx, gy = 6.45, 2.72; glow(c, gx, gy, .8, "#E9BE52", (.6 + .2 * np.sin(3 * t)) * o); disc(c, gx, gy, .15, GOLD, o); E2 = [fan(c, q, 6.3, .30, 3, o, .045) for q in ends]
        for E_ in E2: [disc(c, *q, .075, INK, o) for q in E_]
        if v["go"] > .01:         # the search runs to an end and back, again and again
            z = (t * .55) % 2; n = int(t * .55 // 2) % 5; z = z if z < 1 else 2 - z; q0, q1, q2 = p, ends[n], E2[n][n % 3]
            u = z * 2; pt = mixed(q0, q1, u) if u < 1 else mixed(q1, q2, u - 1); s = u if u < 1 else u - 1; A_, B_ = (q0, q1) if u < 1 else (q1, q2); pt = (A_[0] + (B_[0] - A_[0]) * s, A_[1] + (B_[1] - A_[1]) * s * s * (3 - 2 * s)); light(c, *pt, .13, GOLD, a * v["go"])
            for E_ in E2:
                for q in E_: cross(c, q[0] + .0, q[1], .10, o * v["go"], .05)


def shelf(m, c, v):
    """Three things that could be taken away, and two scores."""
    a, t = v["a"], m.time; z = 1 - v["up"]             # z 1: alone and tall. 0: small, above the bars
    for k in range(3):
        x, y = (k - 1) * (4.45 + .17 * z), 1.65 - .95 * z; off = v[f"o{k}"]; o = a * (1 - .72 * off); box(c, x, y, 4.1 + .32 * z, 2.9 + 2.5 * z, .12, "#1B2030", a, SOFT if off < .5 else EDGE, .04)
        if k == 0:
            sx, sy = 1 + .15 * z, 1 + .95 * z
            for q in (-1.2, 0, 1.2):
                stroke(c, [(x, y - .85 * sy), (x + q * sx, y + .1 * sy)], .08 + .04 * z, INK, o); [stroke(c, [(x + q * sx, y + .1 * sy), (x + (q + r) * sx, y + 1.0 * sy)], .05 + .03 * z, INK, o) for r in (-.34, 0, .34)]; [disc(c, x + (q + r) * sx, y + 1.0 * sy, .07 + .04 * z, INK, o) for r in (-.34, 0, .34)]
        if k == 1: judge(c, x, y + .1 * (1 - z), 2.1 + 2.3 * z, t, 1 - off, o)
        if k == 2:
            for q in range(16): xx, yy = mixed((x - 1.4 + .4 * (q % 8), y + .52 - .95 * (q // 8)), (x - 1.47 + .98 * (q % 4), y + 1.83 - 1.22 * (q // 4)), z); bars_page(c, xx, yy, .32 + .44 * z, .72 + .32 * z, 5, o, "#FFF0B0" if q in (1, 6, 11, 12) else "#C9C4B8", seed=q)
    for k, (s, col) in enumerate(((79.8, INK), (77.5, INK))):
        f = sm(v["ki"] * 1.6 - .5 * k); w = 7.4 * s / 100 * f
        if f > .01: box(c, -2.2 + w / 2, -1.45 - 1.05 * k, w, .68, .06, "#8792AB" if k == 0 else "#D3DBEA", a)


def small_(m, c, v):
    """A small model whose answers grow and only go round, a later one that did improve, and the big closed box."""
    a, t = v["a"], m.time; o = a * (1 - v["big"]); x, y = mixed((0, .0), (-3.6, .25), v["la"]); g = mixed(mixed(1.75, 1.12, v["gr"]), 1., v["la"])
    if o > .01:
        crate(c, x, y, .62 * g, o, t); n = int(20 + 56 * v["gr"])
        for k in range(n):
            th = -.9 * t + k * 2 * np.pi / 19; r = (1.55 + .30 * (k // 19) * 1.05) * g; q = (x + r * 1.18 * np.cos(th), y + r * np.sin(th)); c.save(); c.translate(*q); c.rotate(th + np.pi / 2); cw = [.34, .22, .42, .28][k % 4]; rect(c, -cw / 2 * g, -.055 * g, cw * g, .11 * g, [PAPER, "#B9C0D0", PAPER, WRONG][k % 4], o * .9); c.restore()
        if v["la"] > .01:
            for k, (s, f) in enumerate(((7.9, 1.), (22.3, sm(v["la"] * 2 - 1)))): h = 4.2 * s / 25 * f * v["la"]; box(c, 2.6 + 2.2 * k, -2.0 + h / 2, 1.2, h, .05, "#8792AB" if k == 0 else GOLD, o)
            stroke(c, [(1.6, -2.0), (6.0, -2.0)], .05, SOFT, o * v["la"])
    if v["big"] > .01: crate(c, -.2, -.35, 1.9, a * v["big"], t, 1.)


class Attempts(Story):
    T, sid = T, "s08_attempts"
    def construct(self):
        t0 = Tree(grow=0.); self.add(t0); o1 = label("what's behind o1?", 0, 3.15, 50, INK, "BOLD"); self.play(t0.to("grow", .5), FadeIn(o1), run_time=.5); self.on("a1", "many", d=-.2); self.play(t0.to("grow", 2.), run_time=2.6, rate_func=linear)
        for k in range(8): t0.shoot(t0.time + .3 + .85 * k, .9, [2, 14, 21, 9, 25, 5, 17, 11][k])
        self.on("a1", "second", d=-.4); K = Painted(marker, z=-2, a=0., n=0.); K.tree = t0; self.add(K); self.play(K.to("a", 1.), run_time=.4); self.play(K.to("n", 1.), run_time=1.6, rate_func=linear)
        self.on("a1", "15", d=-.6); P = VGroup(sheet(10.4, 3.5).move_to([0, .35, 0]), typed(["page 15"], -4.6, 1.42, 30, 1, "#4B4A4C"), typed(["Unsuccessful Attempts"], -4.6, .05, 59, 1, PENCIL, "BOLD"), Line([-4.6, -.45, 0], [4.6, -.45, 0], color="#8D8675", stroke_width=3)).set_z_index(9); src = source("arXiv:2501.12948, first version, page 15"); self.play(FadeIn(P[0]), FadeIn(P[1]), t0.to("a", .3), K.to("a", .3), FadeOut(o1), FadeIn(src), run_time=.5); self.on("a1", "unsuccessful", d=-.2); h = highlight(P[2], "#F2D36B", .85).set_z_index(9); P[2].set_z_index(11); self.play(FadeIn(P[2]), FadeIn(P[3]), swipe(h), run_time=.8)
        # ---- marking the steps
        self.w("b1", -.1); S = Painted(steps, a=0., cut=0., ex=0.); self.add(S); tg = tag(); self.play(*[FadeOut(q) for q in (t0, K, P, h)], S.to("a", 1.), FadeIn(tg), run_time=.5); self.remove(t0, K); self.on("b1", "know", d=-.3); q1 = label("where does a step begin?", 0, 0, 34, INK, "BOLD"); q1 = plate("where does a step begin?", -2.2, -.0, 38); self.play(S.to("cut", 1.), run_time=.5); self.go(FadeIn(q1)); self.on("b1", "once", d=-.2); self.go(FadeOut(q1)); self.play(S.to("ex", 1.), run_time=2.7, rate_func=linear)
        # ---- too many branches
        self.w("c1", -.1); B = Painted(moves, a=0., ch=0., tk=0., cap=0., go=0.); self.add(B); self.play(S.to("a", 0.), B.to("a", 1.), run_time=.45); self.remove(S); n1 = label("chess: a few dozen moves", -3.9, -3.2, 32, INK, "BOLD"); self.on("c1", "chess", d=-.2); self.play(B.to("ch", 1.), FadeIn(n1), run_time=.9); n2 = label("text: thousands of tokens", 3.5, -3.2, 32, INK, "BOLD"); self.on("c1", "model", d=-.2); self.play(B.to("tk", 1.), FadeIn(n2), run_time=1.2)
        self.on("c1", "limit", d=-.3); n3 = label("a limit on the branches", 3.5, -3.2, 32, GOLD, "BOLD"); self.play(B.to("cap", 1.), FadeOut(n2), FadeIn(n3), n1.animate.set_opacity(.4), run_time=.7); self.on("c1", "stuck", d=-.9); self.play(B.to("go", 1.), run_time=.4)
        # ---- what could go
        self.w("d1", -.1); H = Painted(shelf, a=0., o0=0., o1=0., o2=0., ki=0., up=0.); self.add(H); nm = VGroup(label("search tree", -4.62, -2.75, 42, INK, "BOLD"), label("marks for steps", 0, -2.75, 42, INK, "BOLD"), label("GRPO", 4.62, -2.75, 42, INK, "BOLD")); self.play(*[FadeOut(q) for q in (B, n1, n3, tg, src)], run_time=.3); self.remove(B); self.play(H.to("a", 1.), FadeIn(nm), run_time=.4); self.on("d1", "without", d=-.4); self.play(H.to("o0", 1.), H.to("o1", 1.), nm[0].animate.set_opacity(.35), nm[1].animate.set_opacity(.35), run_time=.6); self.on("d1", "without", 1, -.1); self.play(H.to("o2", 1.), nm[2].animate.set_opacity(.35), run_time=.6)
        s3 = source("AIME 2024; arXiv:2501.12948 and arXiv:2501.12599"); bn = VGroup(label("DeepSeek-R1", -4.4, -1.58, 34, INK, "BOLD"), label("Kimi k1.5", -4.05, -2.63, 34, INK, "BOLD")); [q.shift(RIGHT * (-2.5 - q.get_right()[0])) for q in bn]; bv = VGroup(label("79.8%", 4.75, -1.60, 38, INK, "BOLD"), label("77.5%", 4.6, -2.65, 38, INK, "BOLD")); self.on("d1", "same", d=-.3); self.play(H.to("up", 1.), *[q.animate.scale(36 / 42, about_point=np.array([4.62 * (k - 1), -2.75, 0])).shift([-.17 * (k - 1), 2.30, 0]) for k, q in enumerate(nm)], run_time=.7); self.on("d1", "kimi", d=-.4); self.play(H.to("ki", 1.), FadeIn(bn), FadeIn(s3), run_time=1.2); self.go(FadeIn(bv))
        # ---- what couldn't
        self.w("e1", -.1); Z = Painted(small_, a=0., gr=0., la=0., big=0.); self.add(Z); s4 = source("Nature, supplement: early trials with small models"); sl = label("small models", 0, 3.2, 56, INK, "BOLD"); self.play(*[FadeOut(q) for q in (H, nm, bn, bv, s3)], run_time=.3); self.remove(H); self.play(Z.to("a", 1.), FadeIn(s4), run_time=.4); self.on("e1", "small", d=-.3); self.go(FadeIn(sl)); self.on("e1", "longer", d=-.5); rc = label("longer, but round in circles", 0, -3.36, 42, WRONG, "BOLD"); self.play(Z.to("gr", 1.), run_time=1.5); self.go(FadeIn(rc))
        self.on("e1", "later", d=-.3); bb = VGroup(label("7.9%", 2.6, -.42, 38, INK, "BOLD"), label("22.3%", 4.8, 2.0, 38, GOLD, "BOLD"), label("trained on", 2.6, -2.5, 26, SOFT), label("examples", 2.6, -2.88, 26, SOFT), label("practice", 4.8, -2.5, 26, SOFT), label("on maths", 4.8, -2.88, 26, SOFT)); ml = label("a later 7-billion maths model", 3.65, 3.15, 30, INK, "BOLD"); self.play(Z.to("la", 1.), sl.animate.move_to([-3.6, 3.27, 0]).scale(.67), rc.animate.move_to([-3.6, -3.1, 0]).scale(.68), FadeIn(ml), run_time=.9); self.go(FadeIn(bb)); self.on("e1", "size", d=-.1)
        self.on("e1", "matters", d=-.3); v3 = label("V3", -.2, -.75, 130, INK, "BOLD").set_z_index(5); st = label("where you start from", 0, 3.0, 54, GOLD, "BOLD"); self.play(*[FadeOut(q) for q in (sl, rc, bb, ml, s4)], Z.to("a", 0.), run_time=.3); Z.set(big=1.); self.play(Z.to("a", 1.), FadeIn(v3), FadeIn(st), run_time=.45); self.finish(END)
