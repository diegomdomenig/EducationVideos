"""4.5, scene 3: one chip in charge, and its one wire."""
from kit import *
from PIL import Image

T = dict(a1=0.5, b1=9.0, c1=21.2, d1=35.9, e1=41.2)
END = 54.7
MUSIC = [(0, .5), (9, .5), (32, .35), (36, .7), (44, .5), (56, .6), (70, .5)]
HUB = (-4.3, .55); OTHERS = [(2.75, 2.55), (2.75, .0), (2.75, -2.55)]; JOIN = (-.2, 0.); PORT = (-2.55, 0.)
PART = np.cumsum(START, 0)          # the totals after each list that arrives


def road(j, f):
    P = [np.array(q, float) for q in (OTHERS[j], (1.3, OTHERS[j][1]), JOIN, PORT, (HUB[0], -2.55))]; d = np.r_[0, np.cumsum([np.hypot(*(b - a)) for a, b in zip(P, P[1:])])]; s = f * d[-1]; return tuple(np.interp(s, d, [p[i] for p in P]) for i in (0, 1))
def spot(j, v): return road(j, float(ease(0, 1, v["inn"] - j))) if v["out"] <= 0 else road(j, 1 - float(ease(0, 1, v["out"] - j)))
def flying(j, v): f, g = v["inn"] - j, v["out"] - j; return 1. if (f < .97 and v["out"] <= 0) or g > .03 else 0.


def star(m, c, v):
    for j, (x, y) in enumerate(OTHERS): stroke(c, [(x + 1.2, y), (1.3, y), JOIN], .09, "#59617A"); 
    stroke(c, [JOIN, PORT], .09, "#59617A"); busy = 0 < v["inn"] < 3 or 0 < v["out"] < 3
    for i in range(14 if busy else 0):
        f = (i / 14 + m.time * .5) % 1; f = f if v["out"] <= 0 else 1 - f; disc(c, mix(JOIN[0], PORT[0], f), 0, .05, HOT, .9)
    chip(c, *HUB, 3.3, COPY, hot=.35 + .4 * busy); [chip(c, x + 2.35, y, 1.95, COPY, hot=.1, cell=.05) for x, y in OTHERS]
    for p in range(4): tray(c, HUB[0] + (p - 1.5) * .78, -2.55, .7, .84, p, 1, float(v["inn"] >= 3) if v["out"] <= 0 else 1.)
    for j in range(3):
        X, Y = spot(j, v); o = flying(j, v)
        for p in range(4): tray(c, X + (p - 1.5) * .52, Y, .47, .58, p, o, float(v["out"] > 0), .6 * float(0 < v["inn"] - j < 1 or v["out"] > 0))


R0 = np.random.default_rng(2); DOTS = R0.uniform(0, 1, (520, 3))
def door(m, c, v):          # 67 to 1, drawn to scale
    H = 5.36; y0 = -1.75; k = v["open"]; h = H * k; g = cairo.LinearGradient(-7.2, 0, 7.2, 0); [g.add_color_stop_rgba(p, *rgb("#59617A"), o) for p, o in ((0, .5), (.5, .22), (1, .5))]; c.set_source(g); c.rectangle(-7.2, y0, 14.4, h); c.fill(); c.save(); c.rectangle(-7.2, y0, 14.4, h); c.clip()
    for a, b, s in DOTS: x = (a * 15 + m.time * (3 + 1.6 * s)) % 15 - 7.5; y = y0 + b * H; stroke(c, [(x, y), (x + .28 + .2 * s, y)], .035 + .03 * s, "#D5DAE6", .35 + .5 * s)
    c.restore(); [stroke(c, [(-7.2, y), (7.2, y)], .06, "#C9D1E4") for y in (y0, y0 + h)]
    if k > .5: shade(c, .9, 0, y0 + H / 2, 11, 2.4)
    w = v["wire"]
    if w > .01:
        stroke(c, [(-7.2, -2.72), (-7.2 + 14.4 * w, -2.72)], .3, HOT, .10); stroke(c, [(-7.2, -2.72), (-7.2 + 14.4 * w, -2.72)], .08, HOT, 1); [disc(c, x, -2.72, .06, "#FFFFFF", 1) for x in ((np.arange(9) / 9 + m.time * .12) % 1 * 14.4 - 7.2) if x < -7.2 + 14.4 * w]


N = 10000; G = np.arange(N) * np.pi * (3 - 5 ** .5); RR = .42 + 3.15 * np.sqrt((np.arange(N) + .5) / N); PX, PY = RR * np.cos(G), RR * np.sin(G); PICK = R0.choice(np.arange(600, N), 520, replace=False); PH = R0.uniform(0, 1, 520)
def crowd(m, c, v):
    x, y = -3.35, 0.
    if not hasattr(m, "sky"):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, m.W, m.H); q = cairo.Context(s); q.translate(m.W / 2, m.H / 2); q.scale(m.H / 8, -m.H / 8)
        for i in range(0, N, 4): stroke(q, [(x + PX[i], y + PY[i]), (x, y)], .006, "#8A92A8", .07)
        for i in range(N): disc(q, x + PX[i], y + PY[i], .0135, "#AEB6C8", .9)
        m.sky = s
    c.save(); c.identity_matrix(); c.set_source_surface(m.sky, 0, 0); c.paint(); c.restore(); back = v["back"]
    for i, p in zip(PICK, PH): f = (p + m.time * .22) % 1; f = f if back > .5 else 1 - f; u = f ** 1.6; disc(c, x + PX[i] * u, y + PY[i] * u, .026, HOT, .9 * np.sin(np.pi * min(1, .1 + f)))
    glow(c, x, y, 1.6, HOT, .6 + .15 * np.sin(m.time * 6)); body(c, x, y, .7, 1, .8)
    for k, (z, on) in enumerate(((.55, v["h"]), (-1.75, v["h2"]))):
        if on > 0: rect(c, .95, z - .55, 5.6, .16, "#2A3040"); bar(c, .95, z - .47, 5.6 * on, .16, HOT)


def cup(m, c, v):          # sixteen first pairs of a knock-out, up and down again
    n = 32; xs = -6.55 + 13.1 * (np.arange(n) + .5) / n; y = lambda r: -2.45 + r * .98; lv = xs; up, dn = v["up"], v["down"]; dark = v["dark"]; path = [xs]
    for r in range(5):
        nx = lv.reshape(-1, 2).mean(1); f = float(np.clip(up - r, 0, 1)); g = float(np.clip(dn - (4 - r), 0, 1)); a = (.62 + .38 * f * (1 - .75 * float(up > r + 1.2 and dn <= 0))) * (1 - .8 * dark * (r > 0))
        for i, X in enumerate(lv): stroke(c, [(X, y(r)), (X, y(r + 1)), (nx[i // 2], y(r + 1))], .085, "#C9D1E4", min(1, a))
        for i, X in enumerate(lv):
            for z in (f, 1 - g if 0 < g < 1 else 0):
                if 0 < z < 1: t = min(1, z * 1.3); disc(c, *( (X, mix(y(r), y(r + 1), t)) if z < .77 else (mix(X, nx[i // 2], (z - .77) / .23), y(r + 1))), .10, HOT); glow(c, X if z < .77 else mix(X, nx[i // 2], (z - .77) / .23), mix(y(r), y(r + 1), t), .35, HOT, .5)
        lv = nx
    body(c, lv[0], y(5) + .1, .5, 1, float(up > 4.9))
    for i, X in enumerate(xs): idle = dark * (i % 2); body(c, X, y(0) - .25, .36, 1 - .75 * idle, 1.6 * (1 - idle))
    if v["ring"] > .01:
        k = int(v["ring"] * (n - 1)); stroke(c, [(xs[0], y(0) - .62), (xs[k], y(0) - .62)], .09, HOT, .9); stroke(c, [(xs[0], y(0) - .62), (xs[k], y(0) - .62)], .3, HOT, .15); [disc(c, x, y(0) - .62, .08, "#FFFFFF") for x in ((np.arange(16) / 16 + m.time * .1) % 1 * 13 - 6.5) if x < xs[k]]


class Wire(VoiceScene):
    T, sid = T, "s03_wire"
    def construct(self):
        S = Shot(star, a=1., inn=0., out=0.); v = lambda: {k: t.get_value() for k, t in S.v.items()}
        S.say("in charge", HUB[0], 2.75, 34, INK)
        for p in range(4):
            S.say(lambda p=p: str(PART[int(min(3, np.floor(S["inn"] + 1e-6)))][p]), HUB[0] + (p - 1.5) * .78, -2.69, 38, INK, weight="BOLD")
            for j in range(3): S.say(lambda j=j, p=p: str(START[j + 1][p] if S["out"] <= 0 else TOTAL[p]), lambda j=j, p=p: spot(j, v())[0] + (p - 1.5) * .52, lambda j=j: spot(j, v())[1] - .1, 27, INK, lambda j=j: flying(j, v()), weight="BOLD", z=24)
        S.tag(); self.show(S); self.on("a1", "sends", 0, -.4); self.go(S, self.left("a1", "back", 0, -.9), inn=3., rate=LIN); self.go(S, 1.9, out=3., rate=LIN)
        D = Shot(door, open=0., wire=0.); D.say("the door to its own memory", 0, 1.1, 44, INK, lambda: ease(.6, 1, D["open"])); D.say("3,350 GB a second", 0, .35, 36, SOFT, lambda: ease(.6, 1, D["open"])); D.say("the wire to another machine: 50 GB a second", 0, -3.35, 36, INK, lambda: ease(.4, .8, D["wire"])); D.cite("NVIDIA, H100 · Llama Team 2024, p. 9"); D.tag("drawn to scale", on="wire")
        self.until(self.T["b1"] - .15); self.swap(S, D, .6); self.go(D, 1., open=1.); self.on("b1", "wire"); self.go(D, 1.2, wire=1.)
        C = Shot(crowd, h=0., h2=0., back=0., q=0., ti=0., t2=0.); C.say("10,000 chips", 3.75, 3.0, 40, INK); C.say("one list: 140 GB", 3.75, 2.35, 34, SOFT); C.say("?", 3.75, .35, 120, GOLD, "q", weight="BOLD")
        clock = lambda k: f"{int(C[k] * 467) // 60} h {int(C[k] * 467) % 60:02d} min"; C.say(lambda: clock("h"), 3.75, .75, 60, INK, "ti", weight="BOLD"); C.say("to collect", 3.75, -.55, 32, SOFT, "ti"); C.say(lambda: clock("h2"), 3.75, -1.55, 60, INK, "t2", weight="BOLD"); C.say("to send the totals back", 3.75, -2.85, 32, SOFT, "t2")
        self.until(self.T["c1"] - .1); self.swap(D, C, .7); self.on("c1", "how"); self.go(C, .6, q=1.); self.until(self.T["d1"] - 1.0); self.play(C.to("q", 0.), C.to("ti", 1.), run_time=.3); self.go(C, 1.6, h=1.); self.on("d1", "totals"); self.go(C, .3, t2=1., back=1.); self.go(C, 1.6, h2=1.)
        K = Shot(cup, up=0., down=0., dark=0., ring=0., tt=0., n=0.); K.say("10,000 chips in pairs: 14 rounds in, 14 rounds out", 0, 3.3, 42, INK, "n"); K.say("78 seconds", -5.2, 2.25, 40, INK, "tt", weight="BOLD"); K.say("nothing left to send", 4.75, 2.25, 34, SOFT, "dark"); K.tag("sketch with 32 chips")
        self.until(self.T["e1"] - .1); self.swap(C, K, .6); self.go(K, .3, n=1.); self.go(K, 2.0, up=5., rate=LIN); self.go(K, 1.5, down=5., rate=LIN); self.on("e1", "little", 0, -.3); self.go(K, .4, tt=1.); self.on("e1", "after", 0, -.2); self.play(K.to("up", 0.), K.to("down", 0.), run_time=.3); self.go(K, .9, up=1.); self.on("e1", "half"); self.go(K, .8, dark=1.)
        self.on("e1", "could", 1); self.play(K.to("dark", 0.), K.to("tt", 0.), K.to("ring", 1.), run_time=1.6); self.finish(END, K)
