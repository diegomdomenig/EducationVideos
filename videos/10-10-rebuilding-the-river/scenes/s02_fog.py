"""10.10, scene 2: every floor pours in a drawing, the river goes to fog, and one model's floors pour harder and harder. Strengths read off Fig. 5 of the Attention Residuals report."""
from kit import *

T = dict(a1=0.4, a2=8.0, b1=16.7, b2=29.2, c1=35.9, c2=50.0)
END = 56.5
MUSIC = [(0, .4), (14, .6), (17, .4), (35, .5), (50, .4), (56, .3)]
NAMES = {1: "cup", 2: "key", 3: "fish", 4: "house"}


class Pool(Canvas):
    """The river as a window: the average of the first n drawings. The next drawing falls in from the left. find: the cup, traced in gold."""
    base = dict(n=0., find=0., drop=0., x=0.)
    floor = property(lambda s: int(round(s["n"])))
    def draw(self, g, v, t):
        n, X = v["n"], v["x"]; gravel(g, .4); ys = np.linspace(-4.4, 4.4, 30); water(g, np.column_stack([0 * ys + X, ys]), 3.15, t, 1, 4); f = float(np.clip(n, 0, 1)); z = total(max(n, 1)) * f
        paste(g, shade(.10 + .90 * ripple(z, t, 0, 1.5)), X, 0, 6.0, 6.9, 1, .08, .14); g.rect(X - 3.0, -3.45, X + 3.0, 3.45, C["ink"], 0, 0, .5, C["foam"], .05, .8)
        d = v["drop"]
        if 0 < d < 1:
            k = min(int(np.ceil(max(n, .01))), 60) - 1; e = d * d * (3 - 2 * d); picture(g, PICS[k], -5.35 + e * 5.35, 0, 2.5 - 1.0 * e, t, (1 - ease(.72, 1, d)) * ease(0, .1, d), k)
        if v["find"] > .01: g_cup(g, X, 0, 6.0, 6.9, v["find"])


def outline():
    from scipy.ndimage import binary_erosion
    m = PICS[0] > .5; e = m & ~binary_erosion(m, iterations=3); y, x = np.nonzero(e); return x / Q - .5, .5 - y / Q
OX, OY = outline()
def g_cup(g, x, y, w, h, a): k = OX + .5 < 1.2 * a; [g.disc(x + p * w, y + q * h, .045, C["gold"], 1, .5) for p, q in zip(OX[k][::3], OY[k][::3])]


class Thread(Canvas):
    """The river from floor 1 at the left to floor 60 at the right. The cup's share of it is gold."""
    base = dict(go=0.)
    share = property(lambda s: 1 / max(1, 1 + 59 * s["go"]))
    def draw(self, g, v, t):
        x = np.linspace(-7.3, 7.3, 120); n = 1 + 59 * np.clip((x + 6.6) / 13.2, 0, 1); end = -7.3 + 14.6 * v["go"]; s = x <= end + .13; H = 1.75; gravel(g, .4)
        for i in range(14):
            xi = -5.7 + i * .95
            if xi < end:
                p = smoothline([(xi - .9, 4.3), (xi - .8, 3.3), (xi - .35, 2.3), (xi + .1, 1.2)], 20); k = .10 + .16 * i / 13; water(g, p, k, t, 1, i, 1.2)
        if s.sum() > 2: water(g, np.column_stack([x[s], 0 * x[s] - .55]), H, t, 1, 4); h = H / n[s]; g.poly([*zip(x[s], h - .55), *zip(x[s][::-1], -h[::-1] - .55)], C["gold"], .95, .5)


class Pour(Canvas):
    """How strongly each of 27 floors pours."""
    base = dict(up=0., look=0., far=0.)
    x = staticmethod(lambda i: -6.0 + i * .475); y0, k = -2.75, 5.5 / 12.15
    def draw(self, g, v, t):
        g.line([(-6.4, self.y0), (6.75, self.y0)], C["pale"], .04)
        for i, s in enumerate(BACK["strength"]["ordinary"]):
            u = ease(i * .03, i * .03 + .25, v["up"]); h = s * self.k * u; x = self.x(i)
            if h < .02 and u > 0: h = .02
            tank(g, x, self.y0, .40, h, h, t, 1 - .55 * v["look"] * (i < 26), i, glass=0)
        if v["far"] > .01:
            for i in range(8): p = self.x(26), self.y0 + 5.4; q = self.x(i), self.y0 + .35; beam(g, p, q, v["far"] * (.32 + .10 * np.sin(t * 3 + i)), .05, .3)


class FogScene(S):
    sid, T = "s02", T
    def construct(self):
        c = Pool(); ill = tag("illustration, an average"); h = label("floor", 5.2, 1.95, 44, SOFT); self.play(c.come(.25), FadeIn(ill), run_time=.3); self.on("a1", "every", d=-.1); n = ticker(lambda: c.floor, whole(0, 60), lambda x: label(x, 5.2, -.5, 150, INK)); nm = None; self.show(h, n, t=.25)
        def pour(k, w=None, t=.8): c.set(n=k - 1, drop=0.); self.play(c.to("drop", 1, rate_func=linear), c.to("n", k, rate_func=lambda a: ease(.6, 1, a)), run_time=t); c.set(drop=0.)
        self.on("a1", "one", d=-.3); pour(1, t=.95); self.on("a1", "cup", 1, -.2); nm = label("cup", -5.2, -.2, 64, INK); self.show(nm, t=.2)
        for k, w in ((2, "key"), (3, "fish"), (4, "house")): self.on("a2", w, d=-.75); self.play(*([FadeOut(nm)] if nm else [Wait(.1)]), run_time=.1); nm = None; pour(k, t=.55)
        self.on("a2", "hard", d=-.1); self.play(c.to("n", 9), run_time=.6); self.on("a2", "sixty", d=-.7); self.play(c.to("n", 60), run_time=1.7)
        self.on("b1", "single", d=-.9); self.swap(); c = Pool(n=60., x=3.6); sv = label("7", -3.7, -1.3, 330, INK); self.play(c.come(.3), FadeIn(sv), run_time=.3); self.on("b1", "gone", d=-.1); nx = label("3 + 4 ?", -3.7, -3.0, 60, SOFT); self.show(nx, t=.25); self.on("b1", "thousands", d=-.1); self.off(nx, t=.15); l = plate("thousands of numbers", 3.6, -2.9, 36); self.show(l, t=.25); self.play(sv.animate.set_opacity(.3), run_time=.3); self.on("b1", "pick", d=-.2); self.play(c.to("find", 1, rate_func=linear), run_time=1.1)
        self.until(T["b2"] - .3); th = Thread(go=.03); self.swap(th, t=.4); ill = tag("illustration"); p = ticker(lambda: 100 * th.share + .5, whole(1, 100, "cup: {}%"), lambda x: plate(x, 4.5, -3.15, 60, GOLD)); self.show(p, ill, t=.2); self.play(th.to("go", 1, rate_func=linear), run_time=self.left("b2", "harder", d=1.2))
        self.on("c1", "moonshot", d=-.1); mo = plate("Moonshot, maker of Kimi", -3.0, -3.2, 42); self.show(mo, t=.25); self.on("c1", "here", d=-.45); s = Pour(); self.swap(s); ti = says("How strongly each floor pours", -6.5, 3.0, 58); self.show(ti, src("Kimi Team 2026, Attention Residuals, Fig. 5"), t=.25); xl = VGroup(*[label(f"{i + 1}", s.x(i), -3.3, 42, PALE) for i in (0, 13, 26)]); self.show(xl, says("floor", -5.5, -3.3, 42, PALE), t=.2); self.play(s.to("up", 1.1, rate_func=linear), run_time=self.left("c1", "pour")); self.on("c1", "top", d=-.1); b = plate("12.15", 4.1, 1.75, 84); self.show(b, t=.2); self.on("c1", "middle", d=-.25); m = plate("1.07", s.x(13), -1.3, 78); self.show(m, t=.2)
        self.on("c2", "time", d=-.1); self.off(m, t=.2); self.play(s.to("look", 1), s.to("far", 1), run_time=.8); self.on("c2", "early", d=-.1); e = label("the early notes?", -3.35, .5, 64, GOLD); self.show(e, t=.25); self.close(END, .3)
