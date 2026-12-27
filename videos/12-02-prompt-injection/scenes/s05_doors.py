"""12.2, scene 5: a hundred little doors, each of them safe ninety-nine times in a hundred."""
from kit import *

T = dict(a1=0.4, b1=14.9, c1=24.9, d1=30.8)
END = 36.7
MUSIC = [(0, .4), (11, .55), (15, .35), (25, .6), (33, .4)]


class Doors(Canvas):
    """side: the wall makes room for the bar. n: how many doors have been counted. fly: letters keep trying. open_: one door opens. gold: the rest of the bar."""
    base = dict(side=0., n=0., fly=0., open_=0., gold=0., learn=0.)
    def safe(self): return .99 ** self["n"]
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wall"], 1, 0, 0); g.shade([(-7.3, 4.2), (7.3, 4.2), (7.3, -4.2), (-7.3, -4.2)], -7, 4, 6, -4, C["glow"], .4, 0); s = v["side"]; w = 13.6 - 4.9 * s; x0, y0, h = -6.8, -3.25, 7.0; boxes(g, x0, y0, w, h, 10, 10, t, (57,) if v["open_"] > .01 else (), v["open_"], v["n"] if v["n"] > 0 and v["gold"] < .5 else None)
        if v["fly"] > .01:
            for k in range(8): u = (t * .85 + k * .125); d = int(u) * 8 + k; i, j = (d * 7 + 3) % 10, (d * 3 + 1) % 10; j = min(j, 9); hit = math.exp(-((u % 1 - .52) / .07) ** 2); X, Y = x0 + i * w / 10, y0 + h - (j + 1) * h / 10; g.rect(X + .05, Y + .04, X + w / 10 - .05, Y + h / 10 - .04, C["hot"], .75 * hit, .8 * hit, .05); try_letter(g, x0 + w * (.2 + .6 * ((d * 5) % 7) / 7), -5.2, x0 + (i + .5) * w / 10, y0 + h - (j + .5) * h / 10, u % 1, 1.15)
        if v["learn"] > .01: u = t * .55; k = int(u) % 3; try_letter(g, 2.5, -5.2, x0 + 7.5 * w / 10, y0 + h - 5.5 * h / 10, u % 1, 1.5)
        if s > .5:
            f = sm(.5, 1, s); p = .99 ** v["n"]; g.rect(2.35, -3.35, 6.95, 3.85, C["wood2"], f, 0, .10); g.rect(2.6, -3.15, 3.95, 3.65, C["count3"], f, 0, .04); g.rect(2.6, -3.15 + 6.8 * p, 3.95, 3.65, C["gold"], v["gold"] * f, .5, .04); g.rect(2.6, -3.15, 3.95, -3.15 + 6.8 * p, C["ink"], f, .3, .04)


def drawn(seed=0):
    """A hundred walls of a hundred doors, each open with chance 0.01. The first seed that gives 63 walls with an open door."""
    while True:
        a = np.random.default_rng(seed).random((100, 10, 10)) < .01
        if a.any((1, 2)).sum() == 63: return a
        seed += 1
WALLS = drawn()


class Walls(Canvas):
    """A hundred walls at once. on: how many have been tried."""
    base = dict(on=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wood2"], 1, 0, 0); W, H = 1.42, .70
        for k in range(100):
            i, j = k % 10, k // 10; x, y = -7.05 + i * W, 3.25 - j * H; hit = WALLS[k].any() and v["on"] * 100 > k; col = np.where((WALLS[k] & (v["on"] * 100 > k))[..., None], C["hot"], C["brass"] * (.95 if hit else .50) * (1 + .05 * math.sin(t + k))); hit and g.rect(x - .02, y - .02, x + W - .06, y + H - .04, C["glow"], 1, .3, .04); g.tiles(col.astype(np.float32), (x + .04, y + .03, x + W - .12, y + H - .09), .2)
            if hit: jy, ix = np.argwhere(WALLS[k])[0]; g.disc(x + .04 + (ix + .5) * (W - .16) / 10, y + H - .09 - (jy + .5) * (H - .12) / 10, .10, C["hot"], 1, 1.3)


class DoorsScene(Sc):
    sid, T = "s05", T
    def construct(self):
        d = Doors(fly=1.); g = tag(); self.play(d.come(.3), FadeIn(g), run_time=.35); self.on("a1", "one", 0, d=-.2); n = note("1 try in 100 gets through", 0, 2.35, 46); self.play(FadeIn(n), run_time=.35); self.on("a1", "tries", d=-.3); n2 = note("100 tries", 0, .85, 46); self.play(FadeIn(n2), run_time=.35); self.on("a1", "how", d=-.2); q = note("How likely is at least one success?", 0, -.75, 46); self.play(FadeIn(q), run_time=.35)
        self.until(T["b1"] - .35); self.drop(n, n2, q); self.play(d.to("fly", 0), d.to("side", 1), run_time=.6); p = count(lambda: 100 * d.safe(), 5.42, .1, 64, INK, "{:.0f}%"); u = label("no door open", 5.42, -.62, 30, INK); self.play(FadeIn(p), FadeIn(u), run_time=.25); self.on("b1", "99", d=-.1); self.play(d.to("n", 1), run_time=.4)
        self.on("b1", "agent", d=-.2); a = note(["the agent from 9.2:", "99 steps in 100 right"], -2.45, 1.1, 40, .72); self.play(FadeIn(a), run_time=.35); self.on("b1", "right", d=-.1); self.play(d.to("n", 100), run_time=1.9); b = note(["37 runs in 100", "without a slip"], -2.45, -1.1, 40, .72); self.play(FadeIn(b), run_time=.35)
        self.on("c1", "here", d=-.2); self.drop(a, b); self.play(d.to("open_", 1), run_time=.6); self.on("c1", "thats", d=-.1); e = label("63%", 5.42, 2.55, 64, GOLD); e2 = label("one or more", 5.42, 1.85, 30, GOLD); self.play(d.to("gold", 1), FadeIn(e), FadeIn(e2), run_time=.5)
        self.until(T["d1"] - .3); w = Walls(); n = note("63 of 100 walls have an open door", 1.2, -3.4, 34); self.swap(w, n, keep=(g,), t=.4); self.play(w.to("on", 1), run_time=.9); self.on("d1", "somebody", d=.15); d = Doors(learn=1.); self.swap(d, keep=(g,), t=.35); n = note("each failure teaches the next try", 0, 2.4, 42); self.play(FadeIn(n), run_time=.3); self.until(END)
