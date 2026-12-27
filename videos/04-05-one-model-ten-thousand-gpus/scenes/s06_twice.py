"""4.5, scene 6: twice the chips."""
from kit import *

T = dict(a1=0.4, b1=9.3, c1=22.2, d1=32.4)
END = 39.4
MUSIC = [(0, .5), (10, .55), (30, .65), (38, .5), (60, .5)]
U = 10. / 66; X0 = -4.85; Y = [1.95, -.25, -2.45]; CALC = [60, 30, 6]


LAY = [([.35, -1.45, -2.5], 2.0), ([1.75, -1.45, -2.5], 1.55), ([2.2, -.2, -2.55], 1.1)]          # the bars share the height: one, two, three of them
def lay(n):
    k = int(np.clip(np.floor(n), 1, 2)); f = float(ease(0, .35, n - k)) if n > 1 else 0.; p, q = LAY[k - 1], LAY[min(2, k)]
    return [mix(u, w, f) for u, w in zip(p[0], q[0])], mix(p[1], q[1], f)


def strips(m, c, v):
    ys, h = lay(v["n"])
    for k in range(3):
        on = float(np.clip(v["n"] - k, 0, 1))
        if on < .01: continue
        prev = CALC[max(0, k - 1)]; w = mix(prev, CALC[k], float(ease(.3, 1, on))) * U if k else 60 * U * float(ease(0, 1, on)); y = ys[k]; send = 6 * U * (float(ease(.7, 1, on)) if k == 0 else 1); q = float(ease(.1, .4, on)) if k else 1; bar(c, X0, y, w, h, "#D5DAE6", q); bar(c, X0 + w + .05, y, send, h, "#C4965C", q); g = v["hot"]; g > 0 and k and glow(c, X0 + w + 3 * U, y, 1.8, "#C4965C", .4 * g)
        N = [20, 40, 200][k]; s = .15 if k < 2 else .034; [rect(c, X0 + i * (.255 if k < 2 else .051), y + h / 2 + .13, s, .15, "#8A92A8", q) for i in range(N if k else int(np.ceil(N * min(1, 3 * on))))]          # the chips, as a row of small tiles


def gx(n): return -5.2 + 10.1 * (n - 1) / 9
def gy(s): return -2.75 + 5.7 * (s - 1) / 9
speed = lambda n: 66 / (60 / n + 6)
def chart(m, c, v):
    [stroke(c, [(gx(1), gy(s)), (gx(10), gy(s))], .015, "#3A4052", .8) for s in range(1, 11, 1)]; stroke(c, [(gx(1), gy(1)), (gx(10.2), gy(1))], .04, "#8A92A8"); stroke(c, [(gx(1), gy(1)), (gx(1), gy(10.2))], .04, "#8A92A8")
    q = 1 + 9 * v["ideal"]; n = int(1 + 24 * v["ideal"]); [stroke(c, [(gx(a), gy(a)), (gx(a + .2), gy(a + .2))], .04, SOFT, .9) for a in np.arange(1, q - .2, .37)]
    q = 1 + 9 * v["real"]; P = np.linspace(1, q, 80); [stroke(c, [(gx(a), gy(speed(a))) for a in P], w, INK, o) for w, o in ((.2, .15), (.07, 1))]; glow(c, gx(q), gy(speed(q)), .6, HOT, .6); disc(c, gx(q), gy(speed(q)), .13, "#FFFFFF")
    if v["gap"] > .01: stroke(c, [(gx(10), gy(5.7)), (gx(10), mix(gy(5.7), gy(9.8), v["gap"]))], .05, WRONG, 1)


def more(m, c, v):          # pages per step, and what a step gains from them
    k = v["k"]; pages(c, -4.2, -2.6, 3 + 57 * k, 2.6, 1, .092, on=(m.time * 14) % 60); f = lambda u: 1 - np.exp(-3.4 * u); P = np.linspace(0, max(.01, k), 80); X = lambda u: -1.1 + 7.0 * u; Yy = lambda u: -2.6 + 5.0 * f(u); stroke(c, [(X(0), -2.6), (6.3, -2.6)], .04, "#8A92A8"); stroke(c, [(X(0), -2.6), (X(0), 3.0)], .04, "#8A92A8"); [stroke(c, [(X(u), Yy(u)) for u in P], w, INK, o) for w, o in ((.2, .15), (.07, 1))]; disc(c, X(k), Yy(k), .13, "#FFFFFF"); glow(c, X(k), Yy(k), .6, HOT, .6)


def double(m, c, v): n = np.exp(v["ln"]); hoop(c, 0, 0, 3.2, n, m.time, 1., 1.15)


class Twice(VoiceScene):
    T, sid = T, "s06_twice"
    def construct(self):
        S = Shot(strips, n=0., hot=0., t1=0., t2=0., t3=0.); on = lambda k, a=.7: (lambda: ease(k + a, k + 1, S["n"])); first = lambda k: (lambda: ease(k, k + .2, S["n"]))
        Yk = lambda k, d=0., e=0.: (lambda: lay(S["n"])[0][k] + e * lay(S["n"])[1] / 2 + d)
        for k, s in enumerate(("1,000", "2,000", "10,000")): S.say(s, X0 - .22, Yk(k), 36, INK, first(k), -1, weight="BOLD"); S.say("chips", X0 - .22, Yk(k, -.48), 30, SOFT, first(k), -1); S.say(f"{CALC[k] + 6} s", X0 + (CALC[k] + 6) * U + .25, Yk(k, -.17), 50, INK, on(k), 1, weight="BOLD")
        for k in (0, 1): S.say(f"calculate, {CALC[k]} s", X0 + CALC[k] / 2 * U, Yk(k, -.16), 46, "#1A1E2A", on(k), z=26); S.say("send, 6 s", X0 + (CALC[k] + 3) * U, Yk(k, -.5, -1), 38, "#D9AE78", on(k))
        S.say("6 s", X0 + 3 * U, Yk(2, -.13), 36, "#1A1E2A", on(2), z=26); S.say("6 s", X0 + 9 * U + .05, Yk(2, -.13), 36, "#1A1E2A", on(2), z=26)
        S.say("1.8× as fast", X0 + 36 * U + 2.1, Yk(1, -.17), 50, INK, "t2", 1); S.tag(); D = Shot(double, a=0., ln=np.log(16), sp=0.); D.say(lambda: f"{int(round(np.exp(D['ln'])))} chips", 0, .25, 52, INK, weight="BOLD"); D.say("twice the speed?", 0, -.55, 40, GOLD, "sp"); self.show(D); self.go(D, .4, a=1.); self.go(D, .7, ln=np.log(32), rate=LIN); self.on("a1", "twice", 1); self.go(D, .4, sp=1.); self.on("a1", "thousand", 0, -.3); S.set(n=.14); self.swap(D, S, .5); self.go(S, .8, n=.3); self.on("a1", "minute", 0, -.3); self.go(S, 1.8, n=1.)
        self.on("b1", "2000", 0, -.3); self.go(S, 1.9, n=2.); self.on("b1", "sending"); self.go(S, .5, hot=1.); self.on("b1", "66", 0, 0); self.go(S, .6, hot=0.); self.on("b1", "1", 0, -.2); self.go(S, .5, t2=1.); self.on("c1", "10", 0, .2); self.go(S, 1.9, n=3.)
        C = Shot(chart, ideal=0., real=0., gap=0.); C.say("faster by", gx(1) + .2, 3.35, 28, SOFT, edge=1); [C.say(f"{s}×", gx(1) - .2, gy(s) - .1, 26, SOFT, edge=-1) for s in (1, 5, 10)]; [C.say(f"{s:,}", gx(s / 1000), gy(1) - .5, 26, SOFT) for s in (1000, 5000, 10000)]; C.say("chips", gx(7.5), gy(1) - .5, 28, SOFT); C.say("twice the chips, twice the speed", gx(5.1), gy(8.4), 28, SOFT, lambda: ease(.8, 1, C["ideal"])); C.say("5.5×", gx(10) + .3, gy(5.5) - .15, 42, INK, lambda: ease(.95, 1, C["real"]), 1, weight="BOLD"); C.tag()
        self.on("c1", "thats", 0, -.3); self.swap(S, C, .6); self.go(C, .6, ideal=1.); self.go(C, 1.3, real=1.); self.on("c1", "waiting", 0, -.2); self.go(C, .7, gap=1.)
        M = Shot(more, k=0.); M.say("what one step gains", -.8, 3.2, 30, INK, edge=1); M.say("pages read before each step", 2.6, -3.15, 30, SOFT); M.tag(); self.until(self.T["d1"] - .1); self.swap(C, M, .6); self.go(M, self.left("d1", "less", 1, .1), k=1.); self.finish(END, M)
