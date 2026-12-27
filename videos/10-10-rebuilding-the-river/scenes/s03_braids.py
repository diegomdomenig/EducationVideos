"""10.10, scene 3: the river splits into four channels with a small table at every crossing, and five percent too much per floor becomes a flood. Tables from experiments/mixing.py; the lurch is drawn from Fig. 2 of the mHC paper."""
from kit import *

T = dict(a1=0.4, b1=11.3, c1=22.7, c2=38.4, d1=41.2)
END = 52.8
MUSIC = [(0, .4), (11, .45), (23, .4), (34, .6), (38, .9), (41, .5), (52, .4)]
LUR = json.loads((DATA / "lurch.json").read_text())


class Table(Canvas):
    """The crossing at the left, its table at the right. col: which column is lit."""
    base = dict(a=1., col=-1., lit=0.)
    x0, y1, s = .22, 3.02, 1.62
    def draw(self, g, v, t):
        X = [-6.2, -4.7, -3.2, -1.7]; gravel(g, .35)
        for i in range(4):
            on = 1 if v["lit"] < .01 else 1 - .72 * v["lit"] * (abs(i - v["col"]) > .5)
            for j in range(4): p = smoothline([(X[i], -2.2), (X[i] + (X[j] - X[i]) * .2, -1.1), (X[i] + (X[j] - X[i]) * .8, 1.1), (X[j], 2.2)], 24); water(g, p, max(.03, W4[j, i] * .42), t, on * .95, i * 4 + j, 1.2, .25)
        for i in range(4): ys = np.linspace(-4.3, -2.1, 12); on = 1 - .72 * v["lit"] * (abs(i - v["col"]) > .5) if v["lit"] > .01 else 1; water(g, np.column_stack([0 * ys + X[i], ys]), .42, t, on, i); water(g, np.column_stack([0 * ys + X[i], ys + 6.4]), .42, t, 1, i + 9)
        for i in range(4):
            for j in range(4): x, y = self.x0 + i * self.s, self.y1 - j * self.s; q = v["lit"] * (abs(i - v["col"]) < .5); g.rect(x + .06, y - self.s + .06, x + self.s - .06, y - .06, C["panel"] * (1 - .0 * q), 1, .1, .10, C["gold"] if q > .5 else C["edge"], .05 if q > .5 else .025)


class Flood(Canvas):
    """The old river past one floor (x 1), then with a table that lets five percent too much through, then sixty of them."""
    base = dict(n=0., wide=1., rise=0.)
    times = property(lambda s: 1.05 ** s["n"])
    def draw(self, g, v, t):
        ys = np.linspace(-4.4, 4.4, 40); up = v["rise"]; gravel(g, .4, up * 2.4); f = 1.05 ** (v["n"] + 0 * ys)
        for k in range(int(np.floor(up)) - 2, int(np.floor(up)) + 4): slab(g, -7.3, 7.3, (k - up) * 2.4, .16); g.rect(-6.3, (k - up) * 2.4 + .55, -2.9, (k - up) * 2.4 + 1.85, C["panel"], 1 - ease(0, 3, v["n"] - 1), .1, .12, C["pale"], .035, 1 - ease(0, 3, v["n"] - 1))
        w = .8 * f; water(g, np.column_stack([0 * ys, ys]), np.minimum(w, 9), t, 1, 5, 1 + v["n"] / 30)


class Lurch(Canvas):
    """Loss of the model without the rule, measured against the one with it."""
    base = dict(go=0., tag=0.)
    X = staticmethod(lambda s: -6.6 + s / 50000 * 13.2); Y = staticmethod(lambda q: -1.35 + q * 345)
    def draw(self, g, v, t):
        g.line([(-6.8, self.Y(0)), (6.8, self.Y(0))], C["pale"], .05, 1); s, q = np.array(LUR["step"]), np.array(LUR["gap"]); o = np.argsort(s, kind="stable"); s, q = s[o], q[o]; k = max(2, int(len(s) * v["go"])); g.line(list(zip(self.X(s[:k]), self.Y(q[:k]))), C["red"], .10, 1, .6); g.disc(self.X(s[k - 1]), self.Y(q[k - 1]), .17, C["ink"], 1, .7)


class Three(Canvas):
    """Water that should stand at one, and stands at three thousand. h: how high it laps; n: the multiple on its way to 3,000, which also reddens the edge."""
    base = dict(n=0., h=0.)
    mult = property(lambda s: 3000 ** s["n"])
    def draw(self, g, v, t):
        xs = np.linspace(-7.4, 7.4, 90); n2 = v["n"] ** 2; y = -2.9 + 1.9 * v["h"] + (5.6 - 0.) * n2; lap = .20 + .14 * v["h"]; w = lambda q: lap * np.sin(xs * .9 + t * 2.1 + q) + .11 * np.sin(xs * 2.3 - t * 2.9 + 2 * q) + .25 * lap * np.sin(t * 1.3 + q); gravel(g, .4)
        g.poly([(-7.4, -4.4), *zip(xs, y + .42 + w(1.9)), (7.4, -4.4)], C["mid"] * .45, 1, .1); g.poly([(-7.4, -4.4), *zip(xs, y + .2 + w(.9)), (7.4, -4.4)], C["mid"] * .7, 1, .2); top = y + w(0); g.poly([(-7.4, -4.4), *zip(xs, top), (7.4, -4.4)], C["mid"], 1, .3); r = float(np.clip(v["n"] * 3, 0, 1)); g.line(list(zip(xs, top)), C["foam"] * (1 - r) + C["red"] * r, .09, 1, .6)
        for j in range(16): q = rnd(j + 5, 3); x0 = (q[0] * 16 + t * (.5 + q[1])) % 16 - 8; yy = -4.0 + q[2] * (y + 3.6); g.line([(x0 + a, yy + .05 * np.sin(a * 4 + t * 2 + j)) for a in np.linspace(0, 1.3, 8)], C["foam"] if j % 3 else C["deep"], .035, .45)
        n = 260; g.dots((rnd(3, n) * 15 + t * .8) % 15 - 7.5, -4.2 + rnd(4, n) * (y + 4.0), C["foam"], .4 + .3 * np.sin(t * 3 + 9 * rnd(5, n)), 2.6, .5)


class BraidsScene(S):
    sid, T = "s03", T
    def construct(self):
        c = Braid(); self.play(c.come(.25), run_time=.25); self.play(c.to("climb", .55, rate_func=linear), run_time=self.left("a1", "split", d=-.1)); self.play(c.to("split", 1), c.to("climb", 1.0, rate_func=linear), run_time=1.2); self.on("a1", "learns", d=-.3); self.play(c.to("use", 1), c.to("climb", 1.35, rate_func=linear), run_time=1.0); self.play(c.to("climb", 2.0, rate_func=linear), run_time=self.left("a1", "swap", d=-.1)); self.play(c.to("use", .25), c.to("climb", 2.5, rate_func=linear), run_time=1.3)
        self.on("b1", "bytedance", d=-.1); n = plate("ByteDance, 2024", 0, .65, 52); self.show(n, t=.2); self.play(c.to("climb", 3.1, rate_func=linear), run_time=self.left("b1", "hyper-connections", d=-.1)); n2 = plate("hyper-connections", 0, -.75, 62, GOLD); self.show(n2, t=.2); self.play(c.to("climb", 4.1, rate_func=linear), run_time=self.left("b1", "but", d=-.1))
        self.on("b1", "each", d=-.3); tb = Table(); self.swap(tb); nums = VGroup(*[label(f"{W4[j, i]:.2f}", tb.x0 + (i + .5) * tb.s, tb.y1 - (j + .5) * tb.s - .16, 48, INK) for j in range(4) for i in range(4)]); self.on("b1", "table", d=-.2); self.show(nums, src("one of sixty random tables from our script"), label("from channel", tb.x0 + 2 * tb.s, 3.3, 40, PALE), t=.3); self.on("b1", "how", d=-.1); tb.set(col=0.); self.play(tb.to("lit", 1), run_time=.25); self.until(self.t("b1", "goes", d=-.35)); self.play(tb.to("col", 1), run_time=.2); self.play(tb.to("col", 2), run_time=.4); self.play(tb.to("col", 3), run_time=.4)
        self.until(T["c1"] - .3); f = Flood(); self.swap(f); self.play(f.to("rise", 1.7, rate_func=linear), run_time=self.left("c1", "exactly", d=-.1)); x = plate("× 1", 3.4, .0, 130); self.show(x, t=.2); self.play(f.to("rise", 2.3, rate_func=linear), run_time=self.left("c1", "five", d=-.1)); self.off(x, t=.15); x = plate("× 1.05", 3.9, 0, 130, GOLD); self.show(x, t=.2); self.play(f.to("rise", 3.0, rate_func=linear), f.to("n", 1), run_time=self.left("c1", "but", d=-.1)); self.off(x, t=.15); q = plate("sixty floors: × ?", 0, 2.6, 84); self.on("c1", "how", d=-.1); self.show(q, t=.25); self.play(f.to("rise", 4.6, rate_func=linear), run_time=3.0)
        self.off(q, t=.2); nn = ticker(lambda: f.times, [(i / 10, f"× {i / 10:.1f}") for i in range(10, 188)], lambda x: bare(x, 0, .4, 190)); fl = ticker(lambda: f["n"] + .01, whole(0, 60, "floor {}"), lambda x: plate(x, 0, -2.3, 60)); self.show(nn, fl, t=.15); self.play(f.to("n", 60, rate_func=linear), f.to("rise", 14, rate_func=linear), run_time=self.left("c2", "nineteen", d=.25))
        self.until(T["d1"] - .3); w = Three(); self.swap(w); d = label("DeepSeek, 27 billion weights", 0, 2.9, 60, INK); self.show(d, plate("Xie et al. 2025, mHC, Figs. 2 and 3", 4.75, -3.55, 18, SOFT), t=.25); self.play(w.to("h", 1, rate_func=linear), run_time=self.left("d1", "should", d=-.1)); o = plate("should be × 1", 0, .9, 120); self.show(o, t=.2); self.on("d1", "worst", d=-.2); self.off(o, t=.2); n = ticker(lambda: w.mult, [(q, f"× {q:,}") for q in (*range(1, 10), *range(10, 100, 10), *range(100, 1000, 100), 1000, 1500, 2000, 2500, 3000)], lambda x: bare(x, 0, .2, 190)); self.show(n, t=.15); self.play(w.to("n", 1), run_time=self.left("d1", "thousand", d=.1))
        self.on("d1", "training", d=-.35); l = Lurch(); self.swap(l); ti = says("extra error without a cure", -4.6, 2.95, 58); self.show(ti, says("training steps", 2.7, -2.15, 46, PALE), src("Xie et al. 2025, mHC, Fig. 2"), t=.2); self.play(l.to("go", 1, rate_func=linear), run_time=max(1., END - .55 - self.renderer.time)); self.close(END, .3)
