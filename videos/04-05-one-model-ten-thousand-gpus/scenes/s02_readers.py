"""4.5, scene 2: four chips, four copies, four different lists."""
from kit import *

T = dict(a1=0.4, a2=7.2, b1=14.1, c1=24.1, d1=34.0)
END = 41.8
MUSIC = [(0, .5), (14, .55), (30, .45), (40, .6), (60, .5)]
X4 = [-5.1, -1.7, 1.7, 5.1]; W0 = np.array([.62, .44, .74, .52]); L = np.array(START); STEP = .05


def squeeze(m, c, v):
    k = v["k"]; x = v["x"]; chip(c, x, -.75, 4.4, [f * k + g * (1 - k) for f, g in zip(FULL, COPY)], hot=.4)
    if v["pile"] > .01: n = v["pile"] * 95; pages(c, 2.9, -3.0, n, 3.0, 1, .085, on=(m.time * 7) % 80)


def home(q, p, v): t = v["table"]; return mix(X4[q] + (p - 1.5) * .72, -1.35 + p * 1.06, t), mix(-2.55, 2.55 - q * 1.03, t)


def four(m, c, v):
    a = 1 - v["table"]
    for q, x in enumerate(X4):
        on = float(np.clip(v["n"] - q, 0, 1)) * a
        if on < .01: continue
        y = -.05 + .3 * (1 - on); chip(c, x, y, 2.7, COPY if v["bars"] < .99 else (), on, hot=.25 + .5 * v["read"] * (1 - v["read"]) * 4, cell=.06)
        if v["bars"] > .01:
            b = v["bars"]; tw, th = .74 * 2.7, .76 * 2.7; x0, y0 = x - tw / 2, y - .38 * 2.7; c.save(); c.rectangle(x0, y0, tw, th); c.clip(); rect(c, x0, y0, tw, th, "#1A1E2A", .96 * b * on); c.restore(); pane(c, x, y0, tw, th, on)
            h = W0 - STEP * (v["own"] * L[q] + v["avg"] * L.mean(0))
            for p in range(4): X = x + (p - 1.5) * .44; tray(c, X, y0 + .1 + (th - .2) * h[p] / 2, .36, (th - .2) * h[p], p, b * on); stroke(c, [(X - .2, y0 + .1 + (th - .2) * W0[p]), (X + .2, y0 + .1 + (th - .2) * W0[p])], .025, HOT, .8 * b * on * min(1, 4 * (v["own"] + v["avg"])))
        n = 7; d = float(ease(q * .15, .5 + q * .15, v["deal"])); r = v["read"] * n
        if d > .01: [rect(c, mix(0, x, d) - .8 + .04 * np.sin(k * 2 + q), mix(4.4, 1.75 + .14 * k, d), 1.6, .10, "#FFFFFF" if int(r) == n - 1 - k and 0 < v["read"] < 1 else PAPER, d * a * (.35 if r > n - k else 1)) for k in range(n)]
        for i in range(3):
            f = (m.time * .8 + i / 3) % 1
            if 0 < v["read"] < 1: arrow(c, (x + (i - 1) * .6, -1.42 - .55 * f), (x + (i - 1) * .6, -1.72 - .55 * f), .05, INK, np.sin(np.pi * f))
    for q in range(4):
        for p in range(4): X, Y = home(q, p, v); tray(c, X, Y, mix(.64, .86, v["table"]), mix(.78, .86, v["table"]), p, v["lists"])
    t = v["q"]
    if t > .01:
        stroke(c, [(-1.95, -1.17), (2.45, -1.17)], .05, INK, t)
        for p in range(4): X = -1.35 + p * 1.06; g = .5 + .5 * np.sin(m.time * 3 - p * .7); glow(c, X, -1.85, .95, GOLD, (.12 + .16 * g) * t); ink(c, GOLD, t); c.set_line_width(.05); rounded(c, X - .43, -2.28, .86, .86, .09); c.stroke()


class Readers(VoiceScene):
    T, sid = T, "s02_readers"
    def construct(self):
        S = Shot(squeeze, a=1., k=1., x=0., pile=0., hm=0., yr=0.); S.say("let's pretend", 4.6, .3, 44, INK, "hm"); S.say("one chip", -5.75, 2.75, 40, INK, "yr"); self.show(S)
        self.on("a1", "pretend"); self.go(S, 1.3, k=0.); self.go(S, .4, hm=1.); self.on("a1", "second"); self.go(S, .7, hm=0., x=-2.9, yr=1.); self.go(S, 3.4, pile=1., rate=rate_functions.ease_in_quad)
        Q = Shot(four, n=0., deal=0., bars=0., read=0., lists=0., own=0., avg=0., table=0., q=0.)
        for q in range(4):
            Q.say("ABCD"[q], lambda q=q: mix(X4[q], -2.6, Q["table"]), lambda q=q: mix(-3.62, 2.42 - q * 1.03, Q["table"]), 32, SOFT, "lists")
            for p in range(4): Q.say(str(START[q][p]), lambda q=q, p=p: home(q, p, Q.now_())[0], lambda q=q, p=p: home(q, p, Q.now_())[1] - .13, 36, INK, "lists", weight="BOLD")
        for p in range(4): Q.say("?", -1.35 + p * 1.06, -2.0, 42, GOLD, "q", weight="BOLD")
        Q.say("totals", -2.35, -1.98, 32, INK, "q", -1); Q.say("÷ 4 = average", 2.85, -1.98, 32, SOFT, "q", 1); Q.say("four different models", 0, 3.2, 40, WRONG, lambda: ease(.5, 1, Q["own"]) ); Q.say("still one model", 0, 3.2, 40, INK, lambda: ease(.5, 1, Q["avg"]) * (1 - Q["table"])); Q.tag(on="lists")
        self.on("a2", "every", 0, -.35); self.swap(S, Q, .5); self.go(Q, 1.3, n=4.); self.on("a2", "deal"); self.go(Q, 1.5, deal=1.)
        self.on("b1", "only", 0, -.3); self.go(Q, .8, bars=1.); self.on("b1", "reads"); self.go(Q, self.left("b1", "different", 0, 0), read=1., rate=LIN); self.on("b1", "four", 2, -.1); self.go(Q, .7, lists=1.)
        self.on("c1", "step"); self.go(Q, .3, deal=0.); self.go(Q, 1.1, own=1.); self.on("c1", "what", 0, .1); self.go(Q, .8, own=0.); self.on("c1", "average"); self.go(Q, 1.2, avg=1.)
        self.until(self.T["d1"] - .1); self.go(Q, 1.2, table=1.); self.on("d1", "total"); self.go(Q, .7, q=1.); self.finish(END, Q)


Shot.now_ = lambda self: {k: t.get_value() for k, t in self.v.items()}
