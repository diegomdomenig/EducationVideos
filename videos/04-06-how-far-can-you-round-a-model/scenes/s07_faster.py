"""4.6, scene 7: the arithmetic stays, the carrying shrinks."""
from kit import *

T = dict(a1=0.5, b1=5.9, c1=18.5, d1=28.9)
END = 37.3
MUSIC = [(0, .55), (20, .55), (45, .5)]


def strips(m, c, v):
    r = np.random.default_rng(int(m.time * 1.5)); b = r.integers(0, 2, 16)
    for i in range(16): switches(c, -6.0 + .8 * i, 1.75, [float(b[i])], .62, 1)
    for i in range(4): switches(c, (-6.0 + .8 * i), -1.35, [float(b[i])], .62, v["four"])


def door(m, c, v):          # the pantry at the left, a narrow door, the arithmetic at the right. thin: the size of a weight
    t = m.time; n = v["thin"]
    for i in range(12):
        for j in range(16): rect(c, -7.2 + i * .30, -3.1 + j * .39, .24, .30, WARM, .30 + .25 * np.sin(i * 7.7 + j * 3.1) ** 2)
    for y0, h in ((-4, 3.45), (.55, 3.6)): rect(c, -3.35, y0, .55, h, "#454C5E"); stroke(c, [(-2.8, y0), (-2.8, y0 + h)], .03, "#C9D1E4", .8)
    s = mix(.74, .185, n); per = mix(1., 4., n); lanes = 1 if n < .5 else 4
    for k in range(26):
        u = (t * .115 + k / 26) % 1; x = -3.7 + u * 5.3; 
        for q in range(4):
            y = (q - 1.5) * .235 * n; a = 1 if q == 0 else n; g = ((t * .115 + k / 26) * 26) ; rounded(c, x - .085, y - mix(.36, .09, n), .17, mix(.72, .18, n), .04); ink(c, WARM, a * min(1, 8 * u, 8 * (1 - u))); c.fill()
    busy = mix(.10, .38, n); f = int(t * 7)
    for i in range(16):
        for j in range(18):
            on = ((i * 131 + j * 71 + (f + i * j) // 3 * 37) % 100) / 100 < busy; rect(c, 1.95 + i * .315, -2.95 + j * .325, .25, .26, HOT if on else "#59617A", 1 if on else .55)


TA = 2.3; TB = .71
def lanes(m, c, v):          # slowed ten times: five chips in turn, 230 ms a word; one chip, 71 ms
    up = -1.45 * (1 - v["two"]); t = max(0, m.time - .7); u = (t / TA) % 1
    for i in range(5): on = np.exp(-((u * 5 - i - .5) / .45) ** 2); body(c, -5.75 + i * 1.74, 2.3 + up, 1.52, 1, 1.1 * on); on > .3 and light(c, -5.75 + i * 1.74, 2.3 + up, .27, WARM, on)
    w = (t / TB) % 1; body(c, -5.75, -1.4, 1.6, v["two"], .6 + .5 * np.sin(w * np.pi)); light(c, -5.75, -1.4, .27, WARM, v["two"])
    for y, T_, a in ((.72 + up, TA, 1), (-2.95, TB, v["two"])):
        for k in range(int(t / T_)): x = -6.6 + k * .94; rounded(c, x, y - .30, .78, .60, .13); ink(c, "#C9D1E4", .9 * a); c.fill()


def ratio(m, c, v):
    bar(c, -6.3, 1.2, 2.36 * 5.33 * v["b0"], 1.1, WARM); bar(c, -6.3, -1.6, 2.36 * 3.24 * v["b1"], 1.1, GOLD); 
    if v["un"] > .01:
        for x in np.arange(-6.3 + 2.36 * 3.24 + .15, -6.3 + 2.36 * 3.24 + (5.33 - 3.24) * 2.36 * v["un"], .3): stroke(c, [(x, -2.12), (x + .22, -1.08)], .05, WRONG, .85)


class Faster(VoiceScene):
    T, sid = T, "s07_faster"
    def heard(self, line, *options, n=0, d=-.15):
        have = [clean(w) for w, _ in HEARD[self.sid][line]]; w = next(o for o in options if o in have); self.on(line, w, n, d)
    def construct(self):
        S = Shot(strips, a=1., four=0., q=0.); S.say("4 × as fast?", 2.3, -1.75, 100, GOLD, "q", weight="BOLD"); S.say("16 switches", 0, .55, 40, SOFT); S.say("4 switches", -4.8, -2.55, 40, SOFT, "four"); self.show(S); self.wait(.1); self.heard("a1", "quarter", d=-.3); self.go(S, .6, four=1.); self.heard("a1", "run", d=-.2); self.go(S, .5, q=1.)
        self.until(self.T["b1"] - .2); D_ = Shot(door, thin=0., n1=0.); D_.say("same multiplications", 4.45, 3.25, 34, INK, "n1"); D_.say("pantry", -5.5, 3.25, 40, INK); D_.tag(); self.swap(S, D_, .5); self.heard("b1", "many", d=-.3); self.go(D_, .4, n1=1.); self.heard("b1", "carrying", d=-.6); self.go(D_, 1.6, thin=1.); self.heard("b1", "waiting", d=-.9); self.go(D_, 1.1, thin=0.); self.heard("b1", "smaller", "help", d=-.4); self.go(D_, 1.0, thin=1.)
        self.until(self.T["c1"] - .2); L = Shot(lanes, two=0.); L.say("230 ms", 4.8, lambda: 2.5 - 1.45 * (1 - L["two"]), 82, INK, weight="BOLD"); L.say("a word", 4.8, lambda: 1.65 - 1.45 * (1 - L["two"]), 48, SOFT); L.say("71 ms", 4.8, -1.15, 82, GOLD, "two", weight="BOLD"); L.say("a word", 4.8, -2.0, 48, SOFT, "two"); L.say("one chip, 8 marks", -4.4, -1.4, 52, INK, "two", 1); L.cite("Frantar et al. 2022, Table 6 · slowed ten times"); self.swap(D_, L, .5); self.heard("c1", "eight", "8", d=-.5); self.go(L, .6, two=1.)
        self.until(self.T["d1"] - .15); R_ = Shot(ratio, b0=0., b1=0., un=0.); R_.say("weights: 5.3 times smaller", -6.3, 2.15, 48, INK, None, 1); R_.say("speed: 3.2 times faster", -6.3, -.7, 48, GOLD, "b1", 1); R_.say("unpacking", 4.4, -3.0, 44, WRONG, "un"); self.swap(L, R_, .4); self.go(R_, .9, b0=1.); self.heard("d1", "ran", "it", d=-.1); self.go(R_, .9, b1=1.); self.heard("d1", "unpacking", d=-.2); self.go(R_, .9, un=1.); self.finish(END, R_)
