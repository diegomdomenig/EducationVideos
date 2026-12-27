"""10.9, scene 8: the whole wall. The split 48.6 + 55.6 = 104.2 is our own sum (experiments/experts.py). The river is drawn the old way, which the narration says."""
from kit import *

T = dict(a1=0.5, a2=14.4, b1=22.1)
END = 39.9
MUSIC = [(0, .6), (6, .5), (14, .7), (17, 1.), (24, .5), (32, .8), (36, .5)]
PICKED, SHARED = EXP["kimi_k3"]["picked_experts"] / 1e9, EXP["kimi_k3"]["used_by_every_word"] / 1e9; assert f"{PICKED:.1f}" == "48.6" and f"{SHARED:.1f}" == "55.6" and f"{PICKED + SHARED:.1f}" == "104.2"


class Slice(Canvas):
    """The gold slice of scene 1, enlarged and cut in two parts, drawn over the wall. a: how much of the first and second part is there."""
    base = dict(one=0., two=0.); XA, XM, XB = -6.4, -6.4 + 12.8 * 55.6 / 104.2, 6.4
    def draw(self, g, v, t):
        r = np.random.default_rng(2)
        for x0, x1, k, c in ((self.XA, self.XM - .06, v["one"], C["warm"] * .82), (self.XM + .06, self.XB, v["two"], C["gold"])):
            g.rect(x0, -.9, x1, 1.5, C["win"], 1, 0, .08)
            if k > .003: g.rect(x0, -.9, x0 + (x1 - x0) * k, 1.5, c * (.96 + .04 * np.sin(t * 3 + x0)), 1, .6, .08)


class Pours(Canvas):
    """The river, close, with floors to the left and right that all pour into it. n: how many have poured, crowd: how wild it is, lines 1: the old bed is redrawn as a dashed outline."""
    base = dict(n=0., crowd=0., lines=0., lift=0.); SP = 1.25
    def draw(self, g, v, t):
        c = v["crowd"]; w = .55 + 1.9 * min(1, v["n"] / 60) ** .7; keep = 1 - .82 * v["lines"]; y0 = -(v["lift"] % 1.) * self.SP
        for i in range(-1, 9):
            y = -4.4 + y0 + i * self.SP; n = i + int(v["lift"])
            for s in (-1, 1):
                a = float(np.clip((v["n"] - (n if n > 0 else 0)) * 1.5, 0, 1)); xe = s * (2.6 + .0 * n); xo, xi = sorted((s * 7.3, xe)); g.rect(xo, y + .10, xi, y + self.SP - .12, C["floor"], 1, 0, .1, C["edge"], .03); lit = np.random.default_rng(3 * n + s + 40).random((2, 9)); g.tiles(C["win"] + (C["gold"] - C["win"]) * ((lit > .8) * (.8 + .2 * np.sin(t * 3 + n)))[..., None], (xo + .15, y + .5, xi - .15, y + self.SP - .22), .25, 1.)
                q = np.linspace(0, 1, 16); px = xe + (s * w * .3 - xe) * q; py = y + .30 + .9 * q ** 2.2; g.line(list(zip(px, py)), C["blue"], .16, a * keep, .6); z = (np.arange(5) / 5 + t * .9 + n * .3) % 1; g.dots(np.interp(z, q, px), np.interp(z, q, py), C["foam"], a * keep, 3.4, .5)
        if keep > .02:
            g.line([(0, -4.4), (0, 4.4)], C["blue"], w * 2, .92 * keep, .5); r = np.random.default_rng(6); m = int(8 + 46 * min(1, v["n"] / 60)); yy = np.linspace(-4.3, 4.3, 70)
            for k in range(m): u = (r.random() - .5) * 1.8 * w; f, p, am = r.uniform(.8, 2.6), r.random() * 6, (.05 + .26 * c) * r.random(); col = C["foam"] * r.uniform(.45, 1.) + C["blue"] * .1; g.line([(np.clip(u + am * np.sin(f * y + p - t * (3 + 4 * r.random() * 0)), -w * .97, w * .97), y) for y in yy], np.clip(col, 0, 1), r.uniform(.02, .06), .55 * keep, .1)
        if v["lines"] > .01:
            for s in (-1, 1): g.line([(s * w, -4.4), (s * w, 4.4)], C["foam"], .07, v["lines"], .5, dash=[.35, .25])


class WallScene(Sc):
    sid, T = "s08", T
    def construct(self):
        f = Facade(far=0., head=24., word=1.); s = src("Kimi K3, Table 1 · open rooms: illustration"); self.play(f.come(.2), FadeIn(s), f.to("head", 27), run_time=.4, rate_func=linear); self.play(f.to("head", 38), run_time=self.left("a1", "part", d=-.5), rate_func=linear); self.play(f.to("far", 1), f.to("head", 92), run_time=self.left("a1", "4", d=-.3) if self.t("a1", "part") < 3 else 1., rate_func=smooth)
        self.on("a1", "shared", d=-.5); bye(self, .25); b = Slice(); s = src("Kimi K3, Table 1; the split is our own sum"); h = label("104.2 billion weights for one word", 0, 2.45, 52, INK); self.play(b.come(.2), FadeIn(h), FadeIn(s), run_time=.3); self.play(b.to("one", 1), run_time=.6); x1, x2 = (b.XA + b.XM) / 2, (b.XM + b.XB) / 2; n1 = label("55.6", x1, -.05, 100, "#0E1017"); l1 = VGroup(label("shared by every word", x1, -1.65, 46, INK), label("attention, …", x1, -2.4, 38, SOFT)); self.play(FadeIn(n1), FadeIn(l1), run_time=.3)
        self.on("a1", "rest", d=-.2); self.play(b.to("two", 1), run_time=.6); n2 = label("48.6", x2, -.05, 100, "#0E1017"); l2 = VGroup(label("its own rooms", x2, -1.65, 46, GOLD), label("16 on each floor", x2, -2.4, 38, SOFT)); self.play(FadeIn(n2), FadeIn(l2), run_time=.3)
        self.on("a1", "picked", d=-.2); bye(self, .25); f = Facade(far=0., head=24., word=1.); s = src("Kimi K3 · open rooms: illustration"); self.play(f.come(.2), FadeIn(s), f.to("head", 26), run_time=.35, rate_func=linear); self.play(f.to("head", 40), run_time=self.left("a1", "every", 1, -.5), rate_func=linear)
        self.until(T["a2"] - .1); self.play(f.to("far", 1), f.to("head", 92), run_time=.8, rate_func=smooth)
        self.play(f.to("many", 600), run_time=self.left("a2", "lights", d=.9), rate_func=rate_functions.ease_in_cubic)
        # ---- the river
        self.on("b1", "drawn", d=-.35); bye(self, .3); m = Pours(); self.play(m.come(.25), run_time=.3); self.on("b1", "everything", d=-.3); k = count(lambda: min(92, m["n"]), 0, 2.45, 84, INK, "{:.0f}"); u = plate("floors, one river", 0, 1.7, 38, INK); bk = RoundedRectangle(width=3.0, height=1.0, corner_radius=.12, stroke_width=0, fill_color="#0E1017", fill_opacity=.86).move_to([0, 2.73, 0]).set_z_index(5); self.play(FadeIn(bk), FadeIn(u), run_time=.2); self.add(k); self.play(m.to("n", 92), m.to("lift", 46), m.to("crowd", .4), run_time=self.left("b1", "same", d=.2), rate_func=smooth); k.clear_updaters()
        self.on("b1", "how", d=-.1); self.play(FadeOut(VGroup(bk, k, u)), run_time=.2); q = plate("How crowded can a river get?", 0, 0, 66, INK); self.play(FadeIn(q), m.to("crowd", 1), m.to("lift", 47.2), run_time=.8, rate_func=linear); self.on("b1", "makers", d=-.2); self.play(FadeOut(q), m.to("lift", 48), run_time=.5, rate_func=linear); self.on("b1", "rebuilt", d=-.3); q = plate("2026: rebuilt", 0, 0, 84, GOLD); self.play(m.to("lines", 1), FadeIn(q), run_time=.6)
        self.until(END - 3.6); self.swap(t=.3); endcard(self, "Rebuilding the River", END)
