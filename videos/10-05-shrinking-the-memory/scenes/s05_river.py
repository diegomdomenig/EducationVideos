"""10.5, scene 5: the notes are twice as long as the river they came from. 8,192 and 4,096 numbers: Llama 3.1 8B, config.json."""
from kit import *

T = dict(a1=0.4, b1=8.7, c1=18.1, d1=29.8, e1=39.3)
END = 44.8
MUSIC = [(0, .4), (9, .5), (15.6, .15), (19, .7), (30, .5), (42, .5)]


class Lists(Canvas):
    """wide: how wide 8,192 numbers are on screen. river: how far the river has come (1 = all 4,096). flow: from the river through a table into the cards. fade: the cards go.
    big: the notes alone, large. scan: a light runs along both at the same speed and has to stop where the river ends. mid: the river alone, in the middle."""
    base = dict(wide=70., river=0., gold=0., flow=0., fade=1., big=1., scan=0., mid=0.); X = -6.5
    def draw(self, g, v, t):
        x, w = self.X, v["wide"]; band(g, x, x + w, mix(1.0, -1.75, v["big"]), mix(2.95, 2.3, v["big"]), 32, v["fade"], t, v["gold"], x + w / 2); m = v["mid"]; stream(g, mix(x, -6.2, m), mix(x + w / 2 * v["river"], 6.2, m), mix(-2.75, -1.2, m), mix(-.75, 1.2, m), 1., t); q = v["scan"]; a = min(1., q * 20, (1 - q) * 20)
        if a > .01:
            for lo, hi, u, k in ((1.0, 2.95, q, 1.), (-2.75, -.75, min(q, .5), 1. if q < .5 else .45 + .55 * abs(np.sin((q - .5) * 28)))): X = x + w * u; g.rect(max(x, X - .9), lo, X, hi, C["warm"], .16 * a * k, .2, 0); g.rect(X - .06, lo - .14, X + .06, hi + .14, C["warm"], a * k, .9, .05)
        if v["flow"] > .01:
            a = v["flow"]; table(g, x + .02, -.42, x + w - .02, .68, a, t, .25 + .2 * np.sin(t * 3), 5, 64); p = (np.arange(90) * .618 + t * .5) % 1; k = np.arange(90) / 90; g.dots(x + w * (k * .5 * (1 - p) + k * p), -.75 + 1.75 * p, mix(C["foam"], C["tealhi"], .5), a * np.sin(np.pi * p), 3.4, .8)


class Copies(Canvas):
    """The river, copied on 32 floors, and one card made again from it."""
    base = dict(n=1., make=0.)
    def draw(self, g, v, t):
        n = v["n"]; h = 6.1 / 32
        for k in range(int(np.ceil(n))):
            f = clip(n - k); y = -3.0 + k * h; stream(g, -6.5, 1.2, y + .02, y + h - .03, f, t + k * .4, 90, None, .25)
        m = v["make"]
        if m > .01:
            y = -3.0 + 16.5 * h; a = clip(m * 3); ask(g, (3.0, 2.6), (3.0, 1.0), .11, a, .8); g.line([(1.25, y), (2.1, y)], C["foam"], .09, a, .9); table(g, 2.15, -.85, 3.85, .85, a, t, clip(m * 2 - .5), 8, 8); q = clip(m * 2 - 1); g.line([(3.9, y), (4.75, y)], C["ink"], .07, q, .6); plank(g, 5.6, y, 1.5, 3.0, q, t, 3, .4, 10)


class RiverScene(Sc):
    sid, T = "s05", T
    def construct(self):
        L = Lists(); self.play(L.come(.3), run_time=.3); t0 = label("the notes on one word, on one floor", 0, 3.3, 40, INK); self.play(FadeIn(t0), run_time=.3); self.on("a1", "end", d=-.2); self.play(L.to("wide", 13.), run_time=2.4); self.on("a1", "8", d=-.2); a = label("8,192 numbers", 0, -2.75, 54, TEALTEXT); self.play(FadeIn(a), run_time=.35)
        self.on("b1", "heres", d=-.1); self.play(L.to("big", 0), a.animate.shift(UP * 3.0), run_time=.8); self.play(L.to("river", 1), run_time=1.2); r0 = says("the river of that word", -6.5, -3.4, 42, INK); self.play(FadeIn(r0), run_time=.3); self.on("b1", "4", d=-.2); b = label("4,096 numbers", 3.4, -2.0, 60, INK); self.play(FadeIn(b), run_time=.35); self.on("b1", "do", d=0)
        while self.renderer.time < T["c1"] - .6: L.set(scan=.001); self.play(L.to("scan", 1), run_time=min(3.0, T["c1"] + .9 - self.renderer.time), rate_func=linear)
        L.set(scan=0.)
        self.on("c1", "twice", d=-.2); self.play(L.to("gold", 1), run_time=.5); z = label("twice as long", 3.25, .25, 54, GOLD); self.play(a.animate.set_x(-3.3), FadeIn(z), run_time=.4); self.on("c1", "sending", d=-.35); self.play(FadeOut(a), FadeOut(z), FadeOut(t0), L.to("gold", 0), run_time=.25); u = label("a table that never changes", 0, 3.3, 40, INK); self.play(L.to("flow", 1), FadeIn(u), run_time=.4)
        # ---- keep the river
        self.on("d1", "throw", d=-.1); self.play(FadeOut(u), FadeOut(b), FadeOut(r0), L.to("flow", 0), L.to("fade", 0), run_time=.4); r0 = label("the river of that word", 0, -2.2, 46, INK); self.play(L.to("mid", 1), FadeIn(r0), run_time=.7); self.on("d1", "keep", d=-.2); bye(self); c = Copies(n=3.); self.play(c.come(.3), run_time=.3); h = label("one on each of 32 floors", -2.65, 3.35, 36, INK); self.play(c.to("n", 32), FadeIn(h), run_time=1.6); self.on("d1", "whenever", d=0); self.play(c.to("make", 1), run_time=2.2); q = label("its own card again", 4.85, -2.35, 34, GOLD); self.on("d1", "number", d=-.2); self.play(FadeIn(q), run_time=.3)
        self.until(T["e1"] - .3); bye(self); s = Shelf(gb=GB["river"], n=1., blue=1.); m = SHELF_L(); l = label("copies of the river: 31 GB for a book", 1.4, -2.98, 38, "#8FB8FF"); self.play(s.come(.3), FadeIn(m), FadeIn(l), run_time=.35); self.play(s.to("n", 2), run_time=.8); f = plate("2 readers", 1.32, .05, 62, GOLD); self.play(FadeIn(f), run_time=.3); self.on("e1", "nothing", d=-.1); o = label("nothing lost", 0, 3.05, 42, INK); self.play(FadeIn(o), run_time=.35); self.close(END, .3)
