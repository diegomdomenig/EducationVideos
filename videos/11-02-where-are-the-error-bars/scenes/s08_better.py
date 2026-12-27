"""11.2, scene 8: so, is A better? And an arena without an answer key."""
from kit import *

T = dict(a1=0.4, b1=11.2, c1=16.4)
END = 30.4
MUSIC = [(0.0, 0.5), (11.0, 0.4), (16.0, 0.6), (26.5, 0.5), (29.5, 0.2)]


class Bare(Canvas):
    base = dict(up=0.)
    def draw(self, g, v, t):
        g.line([(-6.75, -3.35), (-.15, -3.35)], C["edge"], .06)
        for x, p, hue in ((-5.0, 80, C["a"]), (-1.8, 77, C["b"])): g.rect(x - 1.45, -3.3, x + 1.45, -3.3 + p * .073 * v["up"], hue, 1, .2 + .05 * np.sin(t * 2 + x), .08)


class Choice(Canvas):
    """Two answers and a vote. n: how many pairs have been judged behind them."""
    base = dict(pick=0., many=0.)
    def draw(self, g, v, t):
        def card(cx, cy, s, seed, on, a=1.):
            r = np.random.default_rng(seed); g.rect(cx - 2.8 * s, cy - 2.45 * s, cx + 2.8 * s, cy + 2.45 * s, C["panel"] * 1.15, a, .02, .16 * s, mixc(C["edge"], C["gold"], on), .035 + .05 * on, a)
            for q in range(8): w = (r.uniform(3.6, 4.7) if q % 4 != 3 else 2.2) * s; y = cy + (1.75 - q * .5) * s; f = 1 if s < .5 else float(np.clip((t % 100) * 6 - q, 0, 1)); g.line([(cx - 2.3 * s, y), (cx - 2.3 * s + w * f, y)], C["pale"], .13 * s, .75 * a, .05)
            if on > .01 and s > .5: g.disc(cx, cy - 2.45 * s, .52 * on, C["gold"], a, .9); g.line([(cx - .24, cy - 2.45 * s), (cx - .05, cy - 2.45 * s - .2), (cx + .27, cy - 2.45 * s + .22)], C["dark"], .10, on)
        z = v["many"]
        if z < .5: k = 1 - 2 * z; [card(x * (1 - .55 * z), .35, 1 - .75 * z, sd, v["pick"] * on, k) for x, sd, on in ((-3.4, 1, 0), (3.4, 2, 1))]
        if z > .5:
            for i in range(24):
                X, Y = -5.7 + (i % 6) * 2.28, 2.13 - (i // 6) * 1.42; f = float(np.clip((2 * z - 1) * 24 - i * .9, 0, 1)); w = int(np.random.default_rng(i + int(t * 1.2 + i * .3)).integers(0, 2)); [card(X + s * .48, Y, .155, i * 2 + s + 5, 1. * (w == (s > 0)), f) for s in (-1, 1)]


class BetterScene(Sc):
    sid, T = "s08", T
    def construct(self):
        m = Sheets(); tg = tag(); L = VGroup(label("A  80%", -3.55, -2.95, 58, AT), label("B  77%", 3.55, -2.95, 58, BT)); self.play(m.come(.3), FadeIn(L), FadeIn(tg), run_time=.3); self.on("a1", "bet", d=-.2); s = stamp("1 in 20", 0, .85, 100, GOLD, 5); self.play(m.to("bright", .45), slam(s)); self.on("a1", "only", d=-.3); self.play(FadeOut(s), run_time=.25)
        P = [("same", 0, "the same exam", 2.35), ("disagreed", 0, "about 50 questions split them", .85), ("only", 1, "A was the only one tried", -.65)]
        for w, n, s, y in P: self.on("a1", w, n, d=-.25); self.play(FadeIn(plate(s, 0, y, 50, INK, GOLD), shift=UP * .12), run_time=.3)
        self.until(T["b1"] - .35); bye(self); b = Bare(); self.play(b.come(.2), b.to("up", 1), run_time=.6); n = VGroup(label("80%", -5.0, 2.8, 62, AT), label("77%", -1.8, 2.58, 62, BT)); self.play(FadeIn(n), run_time=.2); F = [VGroup(DashedVMobject(RoundedRectangle(width=6.4, height=1.8, corner_radius=.15, stroke_color=GOLD, stroke_width=4).move_to([3.6, y, 0]), num_dashes=44, dashed_ratio=.6), label(s, 3.6, y - .15, 42, GOLD)) for s, y in (("how many questions?", 2.3), ("how many split them?", 0), ("how many were tried?", -2.3))]
        self.on("b1", "none", d=-.3)
        for f in F: self.play(FadeIn(f), run_time=.3)
        self.on("b1", "know", d=-.3); self.play(*[bump(f[1], 1.05) for f in F], run_time=.7)
        # ---- no key
        self.until(T["c1"] - .35); bye(self); m = Sheets(); k = plate("answer key", 0, .85, 84, INK, INK); self.play(m.come(.25), run_time=.25); self.on("c1", "somebody", d=-.2); self.play(FadeIn(k), run_time=.3); self.on("c1", "no", d=-.3); self.play(FadeOut(k, shift=UP * 1.2), m.to("soft", 1), run_time=.8); self.on("c1", "only", d=-.4); bye(self, .2); h = Choice(); self.play(h.come(.2), run_time=.2); self.on("c1", "likes", d=-.1); self.play(h.to("pick", 1), run_time=.4); self.on("c1", "how", d=-.2); self.play(h.to("many", 1), run_time=1.3); self.until(T["c1"] + 10.4); bye(self); n = VGroup(label("Next", 0, 1.0, 34, SAND), label("Let Them Fight", 0, -.35, 84, INK)); self.play(FadeIn(n), run_time=.4); self.until(END - .4); self.play(FadeOut(n), run_time=.35); self.until(END)
