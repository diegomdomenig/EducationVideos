"""10.9, scene 2: one enormous room becomes eight, with a router in front. One lamp in six awake: 2.6. Scores: illustration."""
from kit import *

T = dict(a1=0.5, a2=14.5, b1=23.2, c1=34.4, d1=43.5)
END = 50.6
MUSIC = [(0, .5), (10, .6), (14, .4), (24, .7), (33, .5), (42, .6), (49, .4)]


class Big(Canvas):
    """The room beside its river. open: the doors. cut: 0 one room, 1 eight rooms. shut: the eight doors close. pair: two of them open."""
    base = dict(open=0., cut=0., shut=0., pair=0.); BOX = (-5.3, -3.05, 6.9, 3.25)
    def draw(self, g, v, t):
        x0, y0, x1, y1 = self.BOX; river(g, -6.35, -4.3, 4.3, .42, t); lit = changing(t, 13, 32); c = v["cut"]
        if c < .01:
            room(g, self.BOX, 32, 13, lit, v["open"], 1., t); b = np.argwhere(lit > .7)
            q = (np.arange(10) / 10 + t * .5) % 1; g.dots(-6.15 + .85 * q, .1 + .5 * np.sin(np.arange(10) * 2.2), C["foam"], v["open"], 3.4, .8); return
        w = (x1 - x0) / 8; gap = .11 * c; two = [(2, 5), (0, 6), (3, 7), (1, 4)]; u = t / 1.7; k = int(u); f = np.clip(np.sin((u - k) * np.pi) * 2.2, 0, 1)
        for j in range(8): o = max(1 - v["shut"], v["pair"] * f * (j in two[k % 4])); room(g, (x0 + j * w + gap, y0, x0 + (j + 1) * w - gap, y1), 4, 13, lit[:, 4 * j:4 * j + 4], o, 1., t, v["pair"] * f * (j in two[k % 4]))


class Fetch(Canvas):
    """Every lamp's weights come through the narrow door, and most lamps stay dark. go: started."""
    def draw(self, g, v, t):
        D = -4.05; blocks(g, -6.95, -3.75, 1.75, 7.5, 16, 1., t, cols=2)
        for a, b in ((-4.4, -.62), (.62, 4.4)): g.rect(D - .2, a, D + .2, b, C["slate"] * .8, 1, 0, .02, C["edge"], .02)
        for s in (-1, 1): g.rect(D - .25, s * .62 - .07, D + .25, s * .62 + .07, C["gold"], 1, .7, .02)
        nx, ny = 8, 6; lit = np.zeros((ny, nx)); ask = np.zeros((ny, nx)); r = np.random.default_rng(12); order_ = r.permutation(nx * ny); hot = r.random(nx * ny) < 1 / 6; x0, y0, x1, y1 = -2.9, -3.75, 6.95, 3.75; p = (x1 - x0 - .16) / nx, (y1 - y0 - .16) / ny; go = []
        for k in range(int(t / .12) + 1):
            age = t - k * .12
            if age > 9: continue
            m = order_[k % (nx * ny)]; i, j = m // nx, m % nx; u = age / 1.4
            if u < 1: go.append((u, i, j))
            else: ask[i, j] = max(ask[i, j], np.exp(-(age - 1.4) / .5)); lit[i, j] = max(lit[i, j], hot[m] * np.clip(2.6 - (age - 1.4) / 3, 0, 1))
        room(g, (x0, y0, x1, y1), nx, ny, np.maximum(lit, .30 * ask), 1., 1., t)
        for u, i, j in go:
            tx, ty = x0 + .08 + (j + .5) * p[0], y1 - .08 - (i + .5) * p[1]; sy = -3.2 + 6.4 * ((i * 7 + j * 3) % 11) / 10
            if u < .42: q = u / .42; x, y = -5.1 + (D + 5.1) * q, sy * (1 - ease(0, 1, q))
            else: q = (u - .42) / .58; x, y = D + (tx - D) * q, ty * ease(0, 1, q)
            g.rect(x - .28, y - .19, x + .28, y + .19, C["grey"], 1, .3, .05)


class Floors(Canvas):
    """One floor's rooms, and more floors with rooms of their own above and below. more: 0 one floor, 1 five."""
    base = dict(more=0.)
    def draw(self, g, v, t):
        m = v["more"]; hh = 2.9 - 1.62 * m; river(g, 0, -4.3, 4.3, .34, t)
        for f in range(-2, 3):
            a = 1. if f == 0 else m
            if a < .02: continue
            y = f * (hh + .28); k = int(t / 1.1 + f * .37); u = t / 1.1 + f * .37 - k; two = np.random.default_rng(40 + 7 * k + f).permutation(8)[:2]
            for j in range(8): x = (-6.05 + j * 1.55) if j < 4 else (1.4 + (j - 4) * 1.55); o = float(np.clip(np.sin(u * np.pi) * 2, 0, 1)) * (j in two); room(g, (x - .70, y - hh / 2, x + .70, y + hh / 2), 4, max(3, int(hh / .36)), awake(k * 9 + j + 50 * f, max(3, int(hh / .36)), 4, .35), o, a, t, o)


class RoomsScene(Sc):
    sid, T = "s02", T
    def construct(self):
        b = Big(); l = plate("the MLP", .8, 2.55, 40, INK); self.play(b.come(.2), run_time=.3); self.play(b.to("open", .16), run_time=1.6); self.on("a1", "mlps", d=-.2); self.play(FadeIn(l), run_time=.3); self.on("a1", "opened", d=-.2); self.play(FadeOut(l), b.to("open", 1), run_time=1.); self.on("a1", "one", 1, -.2); q = plate("1 in 6 awake", .8, .1, 64, GOLD); self.play(FadeIn(q), run_time=.3)
        self.until(T["a2"] - .3); bye(self); f = Fetch(start=1.4); self.play(f.come(.25), run_time=.3); self.on("a2", "asking", d=-.2); q = plate("ask every lamp", 2.0, 3.1, 60, INK); self.play(FadeIn(q), run_time=.3); self.on("a2", "narrow", d=-.2); n = plate("the narrow door", -4.05, -2.9, 52, GOLD); self.play(FadeIn(n), run_time=.3)
        self.until(T["b1"] - .3); bye(self); b = Big(open=1.); self.play(b.come(.25), run_time=.3); self.on("b1", "enormous", d=0); self.on("b1", "build", d=-.2); self.play(b.to("cut", 1), run_time=1.); self.on("b1", "front", d=-.6); self.play(b.to("shut", 1), run_time=.7); self.on("b1", "each", d=-.2); self.play(b.to("pair", 1), run_time=.4)
        self.until(T["c1"] - .3); bye(self); m = Router(); r = plate("the router", 0, -3.05, 38, INK); self.play(m.come(.25), FadeIn(r), run_time=.35); self.on("c1", "scores", d=-.2); self.play(FadeOut(r), m.to("up", .5), run_time=1.); self.on("c1", "best", d=-.2); self.play(m.to("up", 1), run_time=.8); self.on("c1", "strongly", d=0); self.play(m.to("n", 1), run_time=.6); self.until(T["d1"] - .3)
        bye(self); e = Floors(); self.play(e.come(.25), run_time=.3); self.on("d1", "experts", d=-.15); a = plate("8 experts", 0, 2.6, 56, GOLD); self.play(FadeIn(a), run_time=.3); self.on("d1", "mixture", d=-.2); c = plate("a mixture of experts", 0, -2.6, 56, INK); self.play(FadeIn(c), run_time=.3); self.on("d1", "single", d=.4); self.play(FadeOut(VGroup(a, c)), run_time=.2); self.play(e.to("more", 1), run_time=.9); self.close(END, .3)
