"""4.5, scene 1: one chip, and a model that needs fourteen of them."""
from kit import *

T = dict(a1=0.6, b1=10.7, c1=22.2, d1=32.6, e1=38.2)
END = 50.4
MUSIC = [(0, .5), (12, .5), (30, .6), (38, .75), (46, .7), (60, .5)]


def one(m, c, v):          # the chip, then the fourteen it would take
    k = v["row"]; s = mix(v["big"], 1.62, k); chip(c, mix(0, -5.52, k), mix(.15, .95, k), s, a=1, hot=.5 + .15 * np.sin(m.time * 2), lit=.5 + .3 * np.sin(m.time * 1.7))
    if k < .5:
        n = 16; u = .74 * s / n
        for i in range(n):          # the memory's cells
            for j in range(n):
                w = np.sin(m.time * 2.2 - .55 * (i + j) + 2.1 * np.sin(i * 5.3 + j * 3.7)); rect(c, -.37 * s + (i + .14) * u, .15 - .37 * s + (j + .14) * u, .72 * u, .72 * u, HOT, (1 - 2 * k) * (.05 + .16 * max(0, w)) * (1 - .55 * v["gb"]))
    for i in range(1, 14):
        q = float(np.clip(v["n"] - i, 0, 1)); x, y = -5.52 + (i % 7) * 1.84, .95 - (i // 7) * 2.05
        if q > 0: chip(c, x, y + .25 * (1 - q), 1.62, a=.8 * q, hot=.2)


def cells(m, c, v):          # seventy billion weights, one of them, and its sixteen bytes
    f = v["field"]
    if f < 1:
        z = .05 * 60 ** f; c.save(); c.translate(-.5 * z, 2.75 - .5 * z); texture(c, .9 * (1 - ease(.6, 1, f)), z); c.restore(); shade(c, 1 - ease(.05, .4, f), 0, .1, 13, 3.6)
    r = 1.19; q = ease(.55, 1, f); s = mix(3, 1.05, q) * .5; glow(c, 0, 2.75, 1.6, HOT, .3 * q); ink(c, HOT, q); rounded(c, -s, 2.75 - s, 2 * s, 2 * s, .12); c.fill()
    for k, (_, n, col) in enumerate(SLABS):
        on = v["n"] - k; x = X0 + 2.66 * k
        for i in range(n):
            q = float(ease(0, .5, on * 1.5 - i * .5 / n)); px, py = x + (i % 2 - .5) * (r + .08), .38 - (i // 2 - .5) * (r + .08) + .5 * (1 - q) - (0 if n == 4 else (r + .08) / 2)
            if q > .01: ink(c, rgb(col) * .5, q); rounded(c, px - r / 2, py - r / 2, r, r, .1); c.fill_preserve(); ink(c, col, q); c.set_line_width(.045); c.stroke(); [disc(c, px - .36 + .24 * (j % 4), py + .16 - .32 * (j // 4), .07, HOT, q * (.22 + .75 * (np.sin(j * 7.3 + i * 3.1 + k * 5 + np.floor(m.time * 1.4)) > 0))) for j in range(8)]
X0 = -5.32


def tower(m, c, v):          # the load at its true height beside the tank. World: one tank is 1 high
    z = v["zoom"]; y0 = v["y0"]; w = v["w"]; x = v["x"]; up = v["pour"] * 14; f = 0.
    body(c, x, y0 + z / 2, z / .76, ease(1.5, 3.2, z), .3); glass(c, x, y0, w, z, 1, lit=.3)
    for k, h in enumerate(FULL):
        q = min(h, max(0, up - f))
        if q > 0: slab(c, x - w / 2 + .03, y0 + f * z, w - .06, q * z, k, 1, .085 if z > 1 else .06)
        f += h
    pane(c, x, y0, w, z)
    if up > 1:
        g = (.5 + .5 * np.sin(m.time * 4)) * .3 + .7; stroke(c, [(x - w / 2 - .02, y0 + z), (x - w / 2 - .02, y0 + up * z)], .07, WRONG, g); stroke(c, [(x + w / 2 + .02, y0 + z), (x + w / 2 + .02, y0 + up * z)], .07, WRONG, g); stroke(c, [(x - w / 2 - .4, y0 + z), (x + w / 2 + .4, y0 + z)], .05, WRONG, 1)


def rows(m, c, v): hall(c, m.time, 1, eye=v["eye"], near=v["near"], H=v["H"])


class Fit(VoiceScene):
    T, sid = T, "s01_fit"
    def construct(self):
        S = Shot(one, a=1., row=0., big=9.2, n=1., gb=0., q=0.); S.say("80 GB", 0, -.25, 92, INK, "gb", weight="BOLD"); S.say("14 chips, 80 GB each", 0, -3.25, 40, INK, "q"); self.show(S); self.go(S, 2.6, big=5.6)
        self.on("a1", "memory"); self.go(S, .6, gb=1.); self.on("a1", "model", 0, -.4); self.go(S, .35, gb=0.); self.on("a1", "needs", 0, -.4); self.go(S, .8, row=1.); self.go(S, 1.7, n=14., rate=LIN); self.go(S, .4, q=1.); self.on("a1", "in", 0, -.1)
        C = Shot(cells, n=0., field=0.); on = lambda k: (lambda: ease(.3, .9, C["n"] - k))
        for k, (s, n, _) in enumerate(SLABS): s = s.replace(" copy", ": copy"); x = X0 + 2.66 * k; C.say(s.split(": ")[0], x, -1.45, 37, INK, on(k)); ":" in s and C.say(s.split(": ")[1], x, -1.95, 34, SOFT, on(k))
        C.say("70 billion weights", 0, -.15, 64, INK, lambda: 1 - ease(.05, .4, C["field"]), weight="BOLD"); C.say("one weight", 1.0, 2.6, 46, INK, lambda: ease(.85, 1, C["field"]), 1); C.say(lambda: f"{[0, 2, 4, 8, 12, 16][int(np.floor(C['n'] + .3))]} bytes", 0, -3.3, 84, INK, lambda: ease(.4, .8, C["n"]), weight="BOLD")
        self.swap(S, C, .6); self.on("b1", "every", 0, -.3); self.go(C, 1.7, field=1.); self.on("b1", "working"); self.go(C, 1.1, n=1.); self.on("b1", "blame"); self.go(C, .9, n=2.); self.on("c1", "finer"); self.go(C, 1.1, n=3.); self.on("c1", "two"); self.go(C, .8, n=4.); self.go(C, .8, n=5.)
        self.on("d1", "single", 0, .3); W = Shot(tower, zoom=3.6, y0=-2.6, w=3.55, x=0., pour=0., num=0., names=0.); f = 0
        W.say("80 GB", lambda: W["x"] - W["w"] / 2 - .6, lambda: W["y0"] + W["zoom"] / 2 - .1, 34, INK, "names", -1)
        for k, h in enumerate(FULL): W.say(f"{SLABS[k][0].replace(':', ',')}, {round(h * 80)} GB", lambda: W["x"] + W["w"] / 2 + .7, lambda y=f + h / 2: W["y0"] + y * W["zoom"] - .1, 32, INK, "names", 1); f += h
        W.say("1,120 GB", -4.6, 1.4, 72, WRONG, "num", weight="BOLD"); W.say("16 bytes × 70 billion", -4.6, .6, 32, INK, "num"); self.swap(C, W, .6)
        self.go(W, 1.1, pour=1.55 / 14, rate=LIN); self.play(W.to("pour", 1.), W.to("zoom", .5), W.to("y0", -3.55), W.to("w", 2.4), W.to("x", -.55), run_time=1.7); self.go(W, .4, num=1., names=1.)
        self.on("e1", "thousands", 0, -.6); H = Shot(rows, eye=1.7, near=1.5, H=1.9, ti=0.); title(H, "One Model,", "Ten Thousand GPUs", y=2.3, size=84); self.swap(W, H, .8); self.go(H, 5.0, eye=2.7, near=1.1); self.until(self.T["e1"] + 8.4); self.go(H, 1.1, H=-.1); self.go(H, .5, ti=1.); self.finish(END, H)
