"""12.5, scene 6: a small network that reads digits, taught by outputs that mean nothing."""
from kit import *
from s05_lanterns import Half

T = dict(a1=0.6, b1=12.9, c1=21.6)
END = 29.2
MUSIC = [(0, .35), (12.5, .5), (21, .4), (28.5, .35)]
SPECK = np.random.default_rng(8).random((40, 14, 14)) ** 1.5; X0, DX = -3.35, .69
SHOW = ["7", "3", "4", "0", "8", "2"]


class Nets(Room):
    """Outputs in a row: ten for the digits, five without a meaning. who: 0 the twin, 1 the stranger. top, low: how strongly the two networks answer."""
    room = dict(win=(-20, 0, 1), shelf=False, desk=None); who = 0; PIC = None
    base = Room.base | dict(copy=0., cloth=1., pull=0., digit=0., top=1., low=0., pick=0., right=1.)
    def row(self, g, y, t, seed, k, a, digits, hit, good, cloth, pull):
        g.rect(X0 - .45, y - .75, X0 + 14.85 * DX, y + 1.85, C["oakk"], .55, 0, .12)
        for j in range(15):
            x = X0 + j * DX + (.18 if j > 9 else 0); g.rect(x - .28, y, x + .28, y + 1.7, C["oakk"], .55, 0, .04)
            if j > 9: h = .2 + .75 * abs(math.sin(k * 1.7 + j * 2.3)) * (1 if not seed else 1) ; bar(g, x, y, .52, h * a * 1.5, 1); g.line([(x - .16, y - .38), (x + .16, y - .38)], C["pale"], .07, .7)
            else:
                h = .06
                if digits: h = .06 + .95 * digits * (j == hit) + .10 * abs(math.sin(j * 3 + k)) * digits
                bar(g, x, y, .52, 1.6 * h, 1, None if good or j != hit or digits < .5 else C["red"]); num(g, j, x, y - .38, .44, C["paper"])
        if cloth > .01:
            dx, dy = 9.5 * pull, 1.4 * math.sin(math.pi * min(1, pull * 1.4)); n = 57; xs = np.linspace(X0 - .55, X0 + 9.6 * DX, n); fold = lambda k: math.sin(k * .92 + .35 * math.sin(k * .31) + .25 * math.sin(t * 1.1 + k * .2)); up = [(x + dx, y + 1.95 + dy + .035 * fold(k)) for k, x in enumerate(xs)]; dn = [(x + dx * .8 + .05 * fold(k + 1), y - .70 + dy * .5 + .09 * fold(k + .8)) for k, x in enumerate(xs)]
            for k in range(n - 1): lit = .74 + .30 * fold(k + .5) + .10 * math.cos(k * .92); g.poly([up[k], (up[k + 1][0] + .02, up[k + 1][1]), (dn[k + 1][0] + .02, dn[k + 1][1]), dn[k]], np.clip(rgb("#A878A8") * lit, 0, 1), cloth)
            q = up + dn[::-1]; g.shade(q, x, dn[0][1], x, dn[0][1] + 1.3, C["spined"], .38 * cloth, 0); g.shade(q, x, up[0][1], x, up[0][1] - .35, C["spined"], .30 * cloth, 0); g.line(up, C["brass"], .07, cloth)
    def inside(self, g, v, t):
        dg = v["digit"]; k = int(t * 2.2) if dg < .5 else int(v["pick"] + .01); ch = SHOW[k % 6] if dg > .5 else None; n = int(ch) if ch else 0; bad = self.who and v["right"] < .5 or self.who and k % 6 in (1, 4); hit = (n + 5) % 10 if bad else n
        self.row(g, .75, t, 0, k, 1., dg * v["top"], n, True, v["cloth"], v["pull"]); self.row(g, -2.45, t, 1, k, v["copy"], dg * v["low"], hit, not bad, v["cloth"], v["pull"])
        if v["copy"] > .01 and dg < .5 and v["pull"] < .01:
            for j in range(10, 15): x = X0 + j * DX + .18; g.line([(x, -.05), (x, -.55)], C["ink"], .05, v["copy"], 0, dash=(.1, .1)); u = (t * 1.2 + j * .3) % 1; g.disc(x, -.05 - .5 * u, .09, C["ink"], v["copy"])
        hog(g, -5.45, .75, .92, t, .4, mood=.5); (hog(g, -5.45, -3.25, .92, t, .4, mood=.5) if not self.who else mole(g, -5.45, -3.25, .95, t, .4))
        x, y, s = -4.72, -.15, .62; g.rect(x - s - .08, y - s - .08, x + s + .08, y + s + .08, C["ink"], 1, 0, .05)
        if dg < .5: z = SPECK[k % 40]; g.tiles(np.repeat(z[..., None], 3, 2) * .85 + .08, (x - s, y - s, x + s, y + s), 0.)
        else: g.rect(x - s, y - s, x + s, y + s, C["inkd"], 1, 0, 0); num(g, ch, x, y, .95, C["ink"], .13)


class Far(Nets): who = 1


class SnowScene(Sc):
    sid, T = "s06", T
    def construct(self):
        self.add(Half(half=1., step=1., rim=1., far=1.)); m = Nets(cloth=0., digit=1., top=1., low=0., z=1.35, cy=1.15, cx=-.9); c = src("Cloud et al., Nature 2026"); i = tag(); self.show(m, c, i)
        for k in (1, 2): self.until(T["a1"] + .75 * k + .6); m.set(pick=float(k))
        self.on("a1", "digits", d=-.4); p = plate("ten outputs for the digits", -.2, -2.3, 38); self.pop(p); m.set(pick=3.); self.on("a1", "researchers"); self.drop(p); self.play(*m.cam(1.4, 1.2, 1.35), run_time=.7); p = plate("extra outputs that mean nothing", 1.8, -2.3, 38); self.on("a1", "extra", d=-.2); self.pop(p)
        self.on("a1", "trained", d=-.7); self.play(FadeOut(p), m.to("cloth", 1), *m.cam(0, 0, 1), run_time=.8); self.on("a1", "copy", d=-.1); m.set(digit=0.); n = plate("pictures of random speckle", -3.35, 3.4, 34); self.play(m.to("copy", 1), FadeIn(n), run_time=1.0)
        self.on("b1", "but", d=-.1); self.play(m.to("pull", 1), FadeOut(n), run_time=1.1); m.set(cloth=0., digit=1., pick=0.); self.play(m.to("low", 1), run_time=.4)
        for k in range(1, 6): self.until(T["b1"] + 4.5 + .8 * k); m.set(pick=float(k))
        self.until(T["c1"] - .3); m = Far(cloth=0., digit=1., copy=1., low=1., right=0.); c = src("Cloud et al., Nature 2026, Extended Data Figure 2"); i = tag(); self.show(m, c, i); self.until(T["c1"] + .5); m.set(pick=1.)
        self.on("c1", "unless"); m.set(digit=0.); p = plate("first: imitate the teacher's very beginning", 0, 3.4, 36); self.pop(p, t=.25); self.on("c1", "even", d=-.1); self.drop(p, t=.2); m.set(digit=1., right=1., pick=2.)
        for k in range(1, 5): self.until(T["c1"] + 4.8 + .55 * k); m.set(pick=float(2 + k))
        self.hold(END, c, i)
