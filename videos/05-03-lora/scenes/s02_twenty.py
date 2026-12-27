"""5.3, scene 2: a hundred numbers from twenty, and a second pair that repairs one cell."""
from kit import *

T = dict(a1=0.5, a2=7.7, b1=15.3, c1=23.6, d1=32.0, d2=41.3, d3=49.9)
END = 56.5
MUSIC = [(0, .4), (15, .5), (20, .1), (24, .65), (32, .4), (41, .6), (50, .8)]
ONE = np.arange(1, 11.)


def main(m, c, v):
    col, row = ONE.copy(), ONE.copy(); col[6] = v["c6"]; row[5] = v["r5"]; col[3] = v["c4"]; k = np.full((10, 10), v["cells"])
    if v["wave"] < 2.4: i, j = np.meshgrid(np.arange(10), np.arange(10), indexing="ij"); k = np.maximum(k, np.clip((v["wave"] * 10 - (i + j) / 2) / 1.2, 0, 1))
    z = v["zoom"]; c.save(); c.translate(0, 0); c.scale(z, z); c.translate(v["px"], 0); board(c, col, row, cells=k, edge=v["edge"], hot=(int(v["hi"]), int(v["hj"]), v["hot"]))
    X = lambda j: .35 + (j - 4.5) * 1.12; Y = lambda i: -.3 + (4.5 - i) * .62
    if v["rowlit"] > .01: rounded(c, X(0) - .58, Y(6) - .31, 11.2 + .04, .62, .1); ink(c, HOT, v["rowlit"]); c.set_line_width(.06); c.stroke()
    if v["lit4"] > .01: rounded(c, X(0) - .58, Y(3) - .31, 11.24, .62, .1); ink(c, HOT, v["lit4"]); c.set_line_width(.06); c.stroke()
    if v["collit"] > .01: rounded(c, X(5) - .56, Y(9) - .32, 1.12, 6.24, .1); ink(c, HOT, v["collit"]); c.set_line_width(.06); c.stroke()
    if v["want"] > .01:
        w = v["want"]; rounded(c, X(5) - .55, Y(3) - .3, 1.1, .6, .07); ink(c, "#0E1017", w); c.fill_preserve(); ink(c, WRONG if v["bad"] > .5 else HOT, w); c.set_line_width(.08); c.stroke(); num(c, "60", X(5), Y(3) - .17, .34, HOT, w); glow(c, X(5), Y(3), 1.2, HOT, .3 * w)
    c.restore(); shade(c, v["cush"], .3, -.3, 13, 5.5)


def mini(c, x, y, s, M, mark=None, a=1., p=None, q=None, e=1., H=4.9):
    n = 10; d = s / n; g = H / n
    for i in range(n):
        for j in range(n):
            val = M[i, j]; X, Y = x - s / 2 + (j + .5) * d, y + H / 2 - (i + .5) * g; rect(c, X - d * .45, Y - g * .45, d * .9, g * .9, "#1B202D", a); rect(c, X - d * .45, Y - g * .45, d * .9, g * .9, GOLD if val >= 0 else "#EDF1FA", a * min(1, .85 * abs(val) ** .7))
    for v, f in ((p, lambda i: (x - s / 2 - .33, y + H / 2 - (i + .5) * g)), (q, lambda i: (x - s / 2 + (i + .5) * d, y + H / 2 + .33))):
        if v is None: continue
        for i in range(n): X, Y = f(i); rect(c, X - d * .42, Y - d * .42, d * .84, d * .84, "#3A3218", a * e); rect(c, X - d * .42, Y - d * .42, d * .84, d * .84, GOLD if v[i] >= 0 else "#EDF1FA", a * e * min(1, abs(v[i])));  ink(c, GOLD, a * e); c.set_line_width(.022); c.rectangle(X - d * .42, Y - d * .42, d * .84, d * .84); c.stroke()
    if mark: i, j, s2, k = mark; X, Y = x - s / 2 + (j + .5) * d, y + H / 2 - (i + .5) * g; glow(c, X, Y, .8, HOT, .5 * k * a); rounded(c, X - .52, Y - .34, 1.04, .68, .1); ink(c, "#0E1017", k * a); c.fill_preserve(); ink(c, HOT, k * a); c.set_line_width(.05); c.stroke(); num(c, s2, X, Y - .2, .4, HOT, k * a)


BASE = np.outer(ONE, ONE) / 100; E3, E5 = np.eye(10)[3], np.eye(10)[5]
def repair(m, c, v):
    s = 3.45; y = .1
    mini(c, -4.55, y, s, BASE, (3, 5, "24", 1.), v["one"], ONE / 10, ONE / 10); mini(c, .15, y, s, np.outer(E3, E5) * .5, (3, 5, "36", 1.), v["two"], E3, E5, v["two"]); f = BASE.copy(); f[3, 5] = .24 + .36 * v["sum"]; mini(c, 4.85, y, s, f, (3, 5, "60", v["sum"]), v["sum"])


R = np.random.default_rng(21); COL = [R.uniform(-1, 1, 10) for _ in range(4)]; ROW2 = [R.uniform(-1, 1, 10) for _ in range(4)]
def richer(m, c, v):
    M = sum(np.clip(v["n"] - k, 0, 1) * np.outer(COL[k], ROW2[k]) for k in range(4)); s = 5.6; x, y = 1.1, -.75; d = s / 10; W = 10.
    for i in range(10):
        for j in range(10): X, Y = x - W / 2 + (j + .5) * W / 10, y + s / 2 - (i + .5) * d; val = M[i, j]; rect(c, X - .48, Y - d * .46, .96, d * .92, "#1B202D"); rect(c, X - .48, Y - d * .46, .96, d * .92, GOLD if val >= 0 else "#EDF1FA", min(1, .95 * abs(val) ** .7))
    for k in range(4):
        a = np.clip(v["n"] - k, 0, 1); o = .32 + .34 * k + (1 - a) * 1.2
        for i in range(10):
            for X, Y, ww, hh, val in ((x - W / 2 - o, y + s / 2 - (i + .5) * d, .27, d * .9, COL[k][i]), (x - W / 2 + (i + .5) * W / 10, y + s / 2 + o, .92, .27, ROW2[k][i])): rect(c, X - ww / 2, Y - hh / 2, ww, hh, "#3A3218", a); rect(c, X - ww / 2, Y - hh / 2, ww, hh, GOLD if val >= 0 else "#EDF1FA", a * abs(val))


class Twenty(VoiceScene):
    T, sid = T, "s02_twenty"
    texts = [(["1 pair", "2 pairs", "3 pairs", "4 pairs"], 48, GOLD, "BOLD")]
    def construct(self):
        S = Shot(main, a=1., cells=0., wave=0., edge=1., c6=7., r5=6., c4=4., lit4=0., hot=0., hi=2., hj=5., rowlit=0., collit=0., want=0., bad=0., cush=0., q=0., tw=0., zoom=1., px=0.); self.show(S); self.go(S, 2.4, wave=1.6); S.set(cells=1., wave=3.)
        for i, j in ((2, 5), (6, 7), (8, 3)): S.set(hi=i, hj=j); self.go(S, .35, hot=1.); self.wait(.55); self.go(S, .25, hot=0.)
        self.at("a2", 3.9); self.go(S, .3, rowlit=1.); self.at("a2", 4.6); self.go(S, 1.2, c6=-2.); self.at("a2", 7.2); self.go(S, .3, rowlit=0.)
        S.say("How many numbers?", .3, -.5, 78, INK, "q", weight="BOLD", z=25); self.add(S.texts[-1]); self.at("b1", 3.4); self.go(S, .6, cush=1., q=1.); self.at("b1", 6.1); self.go(S, .5, q=0., cush=0.); self.go(S, 1.3, cells=0., rate=LIN)
        S.set(wave=0.); S.say("10 + 10 = 20", .3, -.55, 110, GOLD, "tw", weight="BOLD", z=25); self.add(S.texts[-1]); self.at("c1", .1); self.go(S, .4, tw=1.); self.at("c1", 1.9); self.go(S, .3, tw=0.); self.at("c1", 4.0); S.set(hi=1, hj=2); self.go(S, .5, hot=1.); self.wait(.3); S.set(hi=1, hj=2); self.go(S, 1.8, wave=1.6); S.set(cells=1., wave=3.); self.go(S, .3, hot=0.)
        self.at("d1", 1.9); self.go(S, .5, want=1.); self.at("d1", 4.2); self.at("d1", 5.0); self.go(S, .4, lit4=1.); self.go(S, 1.5, c4=10., rate=there_and_back); self.at("d1", 7.0); self.go(S, .3, lit4=0., collit=1.); self.go(S, 1.2, r5=15., rate=there_and_back); self.go(S, .2, collit=0.)
        P = Shot(repair, one=0., two=0., sum=0.); P.say("+", -2.44, -.15, 64, INK, "two", weight="BOLD"); P.say("=", 2.5, -.15, 78, INK, "sum", weight="BOLD"); P.say("first pair", -4.55, -3.15, 38, SOFT, "one"); P.say("second pair", .15, -3.15, 38, GOLD, "two"); P.say("what we wanted", 4.85, -3.15, 38, INK, "sum")
        self.at("d2", -.3); self.show(P); self.play(S.to("a", 0.), P.to("a", 1.), P.to("one", 1.), run_time=.6); self.drop(S); self.at("d2", 1.2); self.go(P, .8, two=1.); self.at("d2", 3.8); self.go(P, .8, sum=1.)
        Q = Shot(richer, n=1.); Q.say(lambda: f"{int(np.floor(Q['n'] + .5))} pair{'s' if Q['n'] > 1.5 else ''}", -6.75, 3.1, 48, GOLD, edge=1, weight="BOLD"); Q.tag(); self.at("d3", -.3); self.swap(P, Q, .6); self.at("d3", 1.5); self.go(Q, 4.6, n=4., rate=LIN); self.finish(END, Q)
