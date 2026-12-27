"""8.1, scene 8: a ring of days that GPT-2 can't put to use, and two models that do use theirs. Engels et al. 2024, Figure 1, Table 1 and Figure 6."""
from kit import *

T = dict(a1=0.4, b1=14.8, c1=28.7, d1=36.2)
END = 46.8
MUSIC = [(0, .5), (12.6, .2), (14.8, .7), (28, .5), (36, .7)]
DAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]; S = {}
AT = np.pi / 2 - 2 * np.pi * np.arange(7) / 7; G = np.random.default_rng(12); PTS = G.normal(0, 1, (7, 170, 2)) * [.075, .11]; _g, _h = G.uniform(0, 2 * np.pi, (7, 170)), G.uniform(0, 1, (7, 170)) ** .5; LOST = np.stack([1.55 * _h * np.cos(_g), .92 * _h * np.sin(_g)], -1); PHASE = G.uniform(0, 7, (7, 170)); LOOSE = np.array([[-4.4, 1.9], [3.6, -.5], [-.6, -2.4], [4.6, 2.2], [-4.9, -1.3], [.3, 2.2], [-.9, .1]])


def ring(m, c, x, y, R, v, names=1., a=1., one=0., size=1.):
    """Seven swarms on a ring. v["f"]: 0 a fog, 1 the ring. one: how far Monday has been moved round, in days."""
    f = v; turn = .02 * np.sin(.5 * m.time)
    if f > .5: ink(c, "#59617A", a * (2 * f - 1) * .8); c.set_line_width(.03); c.new_sub_path(); c.arc(x, y, R, 0, 7); c.stroke()
    for i in range(7):
        g = AT[i] + turn - (2 * np.pi / 7 * one if i == 0 else 0); rr = 1 + (.24 if i == 0 else 0) * np.sin(np.pi * clip(one / 3)); e = np.array([np.cos(g), np.sin(g)]); rot = np.array([[-e[1], e[0]], e]); gold = i == 0; col = GOLD if gold else INK; k = e * R * rr; P = PTS[i] @ rot * [1, 1] * R * 1.15 + k; L = LOST[i] * R; L = L + .07 * R * np.c_[np.sin(.9 * m.time + PHASE[i]), np.cos(.8 * m.time + 2 * PHASE[i])]; P = L + (P - L) * f; glow(c, x + k[0], y + k[1], .85 * R * .55 + .3, col, .55 * a * f)
        ink(c, mix(rgb(col), rgb("#8C95AA"), (1 - f) * .8), .85 * a)
        for p in P: c.new_sub_path(); c.arc(x + p[0], y + p[1], .040 * size, 0, 7); c.close_path()
        c.fill()
        if names > .01: q = e * R + np.array([.30 * np.sign(e[0]) * (i in (3, 4)), (.93 if i == 0 else .90) * (1 if e[1] > 0 else -1)]); q = mix(q, e * (R - 1.5), clip(one * 2.5)) if i == 0 else q; stamp(c, S["d"][i], x + q[0], y + q[1], names * a, size)
SLOTS = [np.arange(7), np.array([3, 5, 0, 6, 2, 4, 1]), np.array([6, 2, 5, 1, 4, 0, 3])]; HIGH = G.uniform(0, 1, (7, 170)) * 7.4; AWAY = np.stack([G.uniform(0, 2 * np.pi, (7, 170)), G.uniform(.25, 1, (7, 170)) ** .5], -1)
def fog(m, c, v):
    """Points stream up the river and turn round its middle. loose: they leave it. days: the names appear. try: arrangements that don't settle."""
    k = v["loose"]; tower(m, c, 0, -3.45, 6.9, 11., n=12, a=1 - k, river=.55, lit=1.)
    for i in range(7):
        ang = AWAY[i, :, 0] + 1.1 * m.time; rad = AWAY[i, :, 1]; x = rad * np.cos(ang) * float(mix(2.8, 6.4, k)); y = (HIGH[i] + 1.5 * m.time) % 7.4 - 3.7; near = .5 + .5 * np.sin(ang); al = np.clip((3.6 - abs(y)) * 2, 0, 1) * (.35 + .55 * near)
        for q, p, w, s in zip(x, y, al, near): c.set_source_rgba(.93, .95, 1., w); c.arc(q, p, .035 + .035 * s, 0, 7); c.fill()
    t = v["try"]; n = int(min(t, 1.999)); f = t - n
    for i in range(7):
        A_, B_ = LOOSE[SLOTS[n][i]], LOOSE[SLOTS[n + 1][i]]; q = mix(A_, B_, f) * (.86 + .14 * k) + .30 * np.array([np.sin(.8 * m.time + 2 * i), np.cos(.7 * m.time + i)]); z = clip(v["days"] * 2.4 - .22 * i)
        if z > .01: w = S["big"][i][1] + .6; glow(c, *q, 1.7, GOLD if i == 0 else "#5A6B96", .4 * z); box(c, *q, w, 1.05, .2, NODE, .95 * z, GOLD if i == 0 else INK, .045); stamp(c, S["big"][i], *q, z)
def whole(m, c, v):
    x = -3.05 * v["side"]; R = 2.5 - .1 * v["side"]; ring(m, c, x, .05 - .1 * v["side"], R, v["f"], v["names"], size=1.1)
    if v["ax"] > .01: z = v["ax"]; arrow(c, (x - R * .8 * z, .05), (x + R * .72 * z, .05), .10, GOLD, z, .38, 1.); arrow(c, (x, .05 - R * .8 * z), (x, .05 + R * .72 * z), .10, GOLD, z, .38, 1.)
    if v["g"] > .01: lamps(c, 3.95, .4, 4.9, v["g"], v["lit"], 8)
ORDER = np.random.default_rng(6).permutation(49)
def lamps(c, x, y, s, a, k, n):
    q = s / 7
    for j in range(49):
        X, Y = x + (j % 7 - 3) * q, y + (3 - j // 7) * q; o = clip(k * n - list(ORDER).index(j)); box(c, X, Y, q * .82, q * .82, .10, "#1B2130", a, "#59617A", .03)
        if o > .01: glow(c, X, Y, q * 1.0, GOLD, .5 * o * a); box(c, X, Y, q * .82, q * .82, .10, GOLD, o * a)
def pair(m, c, v):
    for x, k, n in ((-3.55, "p", 31), (3.55, "q", 29)): tower(m, c, x, -3.0, 6.6, 6.3, n=9, river=.5, lit=1.); box(c, x, .3, 5.6, 5.4, .25, "#0B0D14", .80, "#7D88A3", .03); lamps(c, x, .3, 5.0, 1., v[k], n)
BASE, FULL = -2.6, 4.2
def moved(m, c, v):
    ring(m, c, -3.05, -.05, 2.4, 1., 1., one=v["one"], size=1.05); stroke(c, [(1.1, BASE), (6.75, BASE)], .04, EDGE)
    for x, a, b, col in ((2.5, .92, .22, INK), (5.4, .12, .80, GOLD)): column(c, x, BASE, 2.3, FULL * float(mix(a, b, v["ans"])), col)


class Days(VoiceScene):
    T, sid = T, "s08_days"
    def construct(self):
        S["d"] = [sprite(s, 38, GOLD if i == 0 else INK) for i, s in enumerate(DAY)]; S["big"] = [sprite(s, 46, GOLD if i == 0 else INK) for i, s in enumerate(DAY)]; A = Painted(fog, loose=0., days=0., **{"try": 0.}); so = source("Engels et al. 2024"); self.go(FadeIn(A), FadeIn(so), t=.35); self.on("a1", "went", d=-.2); self.play(A.to("days", 1.), run_time=2.0); self.on("a1", "gpt", d=-.2); g = plate("GPT-2 small", 0, -3.2, 50); self.go(FadeIn(g)); self.on("a1", "how", d=-.3); self.play(FadeOut(g), A.to("loose", 1.), run_time=.6); self.play(A.to("try", 1.), run_time=1.15); self.on("a1", "if", d=.2); self.play(A.to("try", 2.), run_time=1.8); self.until(self.T["b1"] - .15)
        # ---- the ring
        B = Painted(whole, f=0., names=0., side=0., ax=0., g=0., lit=0.); tg = tag("redrawn after their Figure 1"); self.swap([A], [B, tg], t=.35); self.play(B.to("f", 1.), run_time=1.0); self.play(B.to("names", 1.), run_time=.4); self.on("b1", "2", d=-.2); self.play(B.to("ax", 1.), run_time=.8); self.on("b1", "but", d=-.1); self.play(B.to("ax", 0.), B.to("side", 1.), run_time=.8)
        self.on("b1", "ask", d=-.2); q = big("Monday + 2 days?", 3.9, 3.3, 48, GOLD); self.play(FadeIn(q), B.to("g", 1.), run_time=.5); self.on("b1", "8", d=-.4); w = big("8 of 49", 3.95, -2.65, 64, GOLD); self.play(B.to("lit", 1.), FadeIn(w), FadeOut(so), run_time=.8); self.on("b1", "always", d=-.3); w2 = big("always Monday: 7", 3.95, -3.42, 46, INK); self.go(FadeIn(w2)); self.until(self.T["c1"] - .05)
        # ---- two larger models
        self.play(B.to("side", 0.), B.to("g", 0.), FadeOut(q), FadeOut(w), FadeOut(w2), run_time=.7); no = plate("no help here", 0, .05, 72, GOLD, GOLD); self.on("c1", "help", d=-.2); self.go(FadeIn(no)); self.on("c1", "2", d=-.15); P = Painted(pair, p=0., q=0.); N = [plate(s, x, 3.42, 46) for s, x in (("Mistral 7B", -3.55), ("Llama 3 8B", 3.55))]; self.swap([B, tg, no], [P, *N], t=.4); self.play(P.to("p", 1.), P.to("q", 1.), run_time=1.1); W = [plate(s, x, -3.0, 58, GOLD, GOLD) for s, x in (("31 of 49", -3.55), ("29 of 49", 3.55))]; self.go(FadeIn(W[0]), FadeIn(W[1])); self.until(self.T["d1"] - .1)
        # ---- Monday is moved
        M = Painted(moved, one=0., ans=0.); q = big("Monday + 2 days?", 3.95, 3.2, 46, GOLD); L = [label(s, x, -3.2, 35, INK, "BOLD") for s, x in (("Wednesday", 2.5), ("Saturday", 5.4))]; tg = tag("illustration of their experiment"); so = source("Engels et al. 2024, Section 5"); self.swap([P, *N, *W], [M, q, *L, tg], t=.4); self.add(so); so.shift(DOWN * .05); self.on("d1", "moved", d=-.1); self.play(M.to("one", 3.), run_time=2.0); self.on("d1", "answer", d=-.1); self.play(M.to("ans", 1.), run_time=1.4)
        self.on("d1", "those", d=-.1); u = plate("they use it", -3.05, .5, 40, GOLD, GOLD); self.go(FadeIn(u)); self.play(M.to("one", 0.), M.to("ans", 0.), run_time=1.3); self.play(M.to("one", 3.), M.to("ans", 1.), run_time=1.6); self.finish(END)
