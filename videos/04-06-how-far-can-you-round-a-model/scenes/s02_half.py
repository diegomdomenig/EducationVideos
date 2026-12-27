"""4.6, scene 2: sixteen switches, eight, four. And the sixteen settings become the marks of a ruler."""
from kit import *

T = dict(a1=0.5, b1=14.4, c1=29.3)
END = 40.6
MUSIC = [(0, .5), (15, .55), (30, .6), (60, .5)]


def store(m, c, v):          # the chip with its tank at the left; one weight as a strip of switches at the right
    x, y0, w, h = -4.35, -2.35, 3.1, 2.6; body(c, x, y0 + h / 2 - .22, 4.3, 1, .3); glass(c, x, y0, w, h, 1, lit=.4)
    q = v["gb"] / 80 * h; full = min(q, h)
    if q > .01:
        for lo, hi, col, al in ((0, full, WARM, .82), (h, q, WRONG, .8)):
            if hi > lo: g = cairo.LinearGradient(0, y0 + hi, 0, y0 + lo); k = rgb(col); g.add_color_stop_rgba(0, *(k * .9), al); g.add_color_stop_rgba(1, *(k * .5), al); c.set_source(g); c.rectangle(x - w / 2 + .06, y0 + lo, w - .12, hi - lo); c.fill()
        c.save(); c.rectangle(x - w / 2 + .06, y0, w - .12, q); c.clip()
        for i in range(30):
            for j in range(int(q / .1) + 1): (np.sin(i * 12.9 + j * 78.2 + np.floor(m.time * 3 + i * .37)) > .2) and rect(c, x - w / 2 + .08 + i * .096, y0 + j * .1, .06, .06, NIGHT, .35)
        c.restore(); stroke(c, [(x - w / 2, y0 + q), (x + w / 2, y0 + q)], .05, "#FFFFFF", .9)
    pane(c, x, y0, w, h)
    if q > h + .02: stroke(c, [(x - 1.95, y0 + h), (x + 1.95, y0 + h)], .06, WRONG, 1)
    n = v["bits"]; r = np.random.default_rng(int(m.time * 1.3)); val = np.random.default_rng(3 + int(m.time * 1.6)).integers(0, 2, 16)
    for i in range(16):          # two rows of eight
        a = v["sw"] * ease(0, 1, np.clip(n - i, 0, 1)); wd = mix(.92, 1.2, 1 - ease(4, 8, n)); px = 2.67 + (i % 8 - mix(1.5, 3.5, ease(4, 8, n))) * wd; py = mix(1.75, 1.1, ease(16, 8, n)) - (i // 8) * 1.45; a > .01 and switches(c, px, py, [float(val[i])], mix(.86, .66, ease(4, 8, n)), a)
    lx, rx = -.9, 6.25; count = v["marks"]; al = v["comb"]; stroke(c, [(lx, -2.15), (rx, -2.15)], .06, "#C9D1E4", al)
    for cnt, k in ((260, 0), (86, 1), (16, 2)):
        b = al * max(0, 1 - abs(count - k) * 1.6)
        if b > .01: u = np.linspace(-1, 1, cnt); u = np.sign(u) * abs(u) ** 1.9 if k == 0 else u; [stroke(c, [(mix(lx, rx, (q + 1) / 2), -2.15), (mix(lx, rx, (q + 1) / 2), -1.05)], .012 if k == 0 else .022 if k == 1 else .08, WARM, b) for q in u]


XS = np.linspace(-6.3, 6.3, 16); PTS = np.random.default_rng(8).permutation(np.linspace(-6.1, 6.1, 15) + np.random.default_rng(4).uniform(-.33, .33, 15))
def marks(m, c, v):          # each setting of four switches is a mark; weights fall to the nearest
    s = v["stretch"]; X = XS * s; ruler(c, X[0], X[-1], .1, X, 1.35, 1, w=.1)
    for i, x in enumerate(X):
        a = v["set"] * float(np.clip(v["n"] - i, 0, 1)) * (1 if abs(s - 1) < .3 else max(0, 1 - 6 * abs(abs(s - 1) - .3)))
        for b in range(4): switches(c, x, -1.75 - b * .59, [float(i >> (3 - b) & 1)], .32, a)
    for i, p in enumerate(PTS):
        f = float(np.clip(v["fall"] - i * .28, 0, 1)); e = f * f; near = X[np.argmin(abs(X - p * s))]; x = mix(p * s, near, ease(.35, .9, f)); y = mix(2.55 + .7 * np.sin(i * 2.4) + .08 * np.sin(m.time * 2 + i), .1 + .19, e); a = v["pts"]
        if f > .02: stroke(c, [(p * s, y), (x, y)], .03, WRONG, .0)
        light(c, x, y, .19 * min(1, .35 + .65 * s), WARM, a)


class Half(VoiceScene):
    T, sid = T, "s02_half"
    def construct(self):
        S = Shot(store, a=1., gb=0., bits=16., sw=0., marks=0., comb=0., g=0.); S.say(lambda: f"{S['gb']:.0f} GB", -4.35, 2.75, 82, lambda: WRONG if S["gb"] > 80 else INK, "g", weight="BOLD"); S.say("80 GB", -4.35, -3.12, 36, INK)
        S.say(lambda: {16: "16 switches", 8: "8 switches", 4: "4 switches"}[min((16, 8, 4), key=lambda q: abs(q - S["bits"]))], 2.67, 2.95, 62, INK, "sw", weight="BOLD"); S.say(lambda: ["65,536 values", "256 values", "16 values"][int(round(S["marks"]))], 2.67, -3.0, 48, GOLD, "comb", weight="BOLD")
        self.show(S); self.wait(.1); self.until(self.T["a1"] + .7); self.go(S, .8, sw=1.); self.on("a1", "70") if "70" in [clean(w) for w, _ in HEARD["s02_half"]["a1"]] else self.until(self.T["a1"] + 8.4); self.go(S, .4, g=1.); self.go(S, 2.6, gb=140., rate=rate_functions.ease_in_out_sine)
        self.until(self.T["b1"] + .1); self.go(S, 1.2, bits=8., gb=70., comb=1., marks=1.); self.on("b1", "only", 0, -.2); self.go(S, 1.3, bits=4., gb=35.); self.on("b1", "different", 0, -.4); self.go(S, .9, marks=2.)
        self.until(self.T["c1"] - .3); M = Shot(marks, stretch=1., n=0., set=1., fall=0., pts=0.); self.swap(S, M, .6); self.go(M, 1.5, n=16., pts=1., rate=LIN); self.on("c1", "each"); self.go(M, 2.3, fall=5., rate=LIN); self.on("c1", "only", 0, -.2)
        self.go(M, 1.2, stretch=.42); self.go(M, 1.5, stretch=.95); self.finish(END, M)
