"""13.4, scene 8: two camps. Pictures as tokens, written one after the other, and pictures that drift into place. The dial hangs on both sides."""
from kit import *

T = dict(a1=0.5, b1=10.8, c1=24.5)
END = 36.6
MUSIC = [(0, .4), (6, .6), (10.7, .45), (24.5, .5), (31, .65), (36, .4)]
NUMS = np.random.default_rng(12).integers(100, 999, 64)


def tokens(g, x, y, h, n, img, a=1.):
    """A picture laid down in eight by eight tiles, row by row. n: how many lie there; the next one still shows its code number."""
    r = h / 2; k = h / 8; b = .06 * h + .04; [g.rect(x - r - b - .02 * i + .05 * h, y - r - b - .055 * h - .03 * i, x + r + b + .05 * h, y + r + b - .06 * h, C["ink2"], .11 * a, 0, .1) for i in range(4)]; g.rect(x - r - b, y - r - b, x + r + b, y + r + b, C["wood"], a, 0, .10); g.rect(x - r - b, y + r + b * .45, x + r + b, y + r + b, C["woodl"], .75 * a, 0, .1); g.rect(x - r, y - r, x + r, y + r, C["sandd"] * .92, a, 0, .02)
    im = img.reshape(8, 5, 8, 5, 3).swapaxes(1, 2)
    for i in range(64):
        f = clip1(n - i)
        if f <= 0: break
        X, Y = x - r + (i % 8) * k, y + r - (i // 8 + 1) * k; up = .5 * (1 - f); s = 1 + .25 * (1 - f)
        if n - i < 3.0 and i >= n - 3: g.rect(X + .02, Y + .02 + up, X + k * s - .02, Y + k * s - .02 + up, C["paper"], a * min(1, 3 * f), 0, .04); printed(g, str(NUMS[i]), X + k / 2, Y + k / 2 + up, .40 * k * 1.55, None, a)
        else: g.tiles(im[i // 8, i % 8], (X + .015, Y + .015, X + k - .015, Y + k - .015), 0, a)


class Camps(Shore):
    """The beach is divided by driftwood. n: tiles on the left; u: the trip on the right; s: both rings."""
    base = Shore.base | dict(n=0., u=0., s=1., post=1., blow=1., sx=3.6)
    def over(self, g, v, t):
        L = [(-.12 + .10 * math.sin(y * 2.1), y) for y in np.linspace(-4.3, 1.75, 20)]; g.line([(p + .12, q - .05) for p, q in L], C["ink2"], .34, .35); g.line(L, C["woodd"], .32); g.line([(p - .04, q) for p, q in L], C["wood"], .20); g.line([(p - .09, q) for p, q in L], C["woodl"], .05)
        tokens(g, -4.72, -.45, 3.8, v["n"], LIGHT40); tray(g, 2.55, -.45, 3.9, flight(1, FOX40, v["u"])); post(g, -1.95, -3.2, 4.9, v["s"], 1, t, .7); post(g, 5.65, -3.2, 4.9, v["s"], 1, t, .7)


class Cards(Shore):
    """A lighthouse that grows tile by tile, beside the cards."""
    base = Shore.base | dict(n=0., blow=.7)
    def over(self, g, v, t): tokens(g, -3.75, .15, 5.0, v["n"], LIGHT40)


STRIP = [Word(s, 40) for s in ("A", "fox", "looks", "out", "to", "sea")]
class Both(Shore):
    """One frame round a strip of words and a tray. n: words written; u: the picture's trip."""
    base = Shore.base | dict(n=0., u=0., frame=0., blow=1.)
    def over(self, g, v, t):
        f = v["frame"]; f > .01 and (g.rect(-6.45, -3.05, 6.45, 3.55, C["ink2"], .30 * f, 0, .25), g.rect(-6.45, -3.05, 6.45, 3.55, C["ink2"], 0, 0, .25, C["brass"], .12, f))
        for k, w in enumerate(STRIP):
            a = sm(0, .5, v["n"] - k); x, y = -5.22 + 2.04 * (k % 3), 1.05 - 1.80 * (k // 3) + .4 * (1 - a)
            if a > .01: g.rect(x - .96 + .06, y - .78 - .08, x + .96 + .06, y + .78 - .08, C["ink2"], .3 * a, 0, .1); g.rect(x - .96, y - .78, x + .96, y + .78, C["paper"], a, 0, .1); w.draw(g, x, y, min(1.5, 1.60 / w.w), None, a)
        tray(g, 3.1, .15, 4.9, flight(2, FOX40, v["u"]))


class CampsScene(Sc):
    sid, T = "s08", T
    def construct(self):
        m = Camps(n=33., u=.0); i = tag(); self.show(m, i, t=.3); self.play(m.to("n", 37, rate_func=linear), run_time=self.left("a1", "1", d=-.2)); p = plate("tokens", -4.72, 3.2, 40); self.play(FadeIn(p), m.to("n", 43, rate_func=linear), run_time=1.5); self.play(m.to("n", 55, rate_func=linear), run_time=self.left("a1", "ask", d=-.4)); self.play(m.to("s", 3), m.to("n", 60), run_time=.9)
        self.until(T["b1"] - .3); m = Cards(n=25.); s = src("BAAI, 2025 · OpenAI, 2025 · VentureBeat, 2026"); i = tag(); self.show(m, i, s); self.on("b1", "emu", d=-.3); a = note(["Emu3.5", "Beijing, 2025"], 3.0, 2.45, 38); self.play(FadeIn(a), m.to("n", 30, rate_func=linear), run_time=.9); self.play(m.to("n", 34, rate_func=linear), run_time=self.left("b1", "chat", d=-.2)); b = note(["ChatGPT’s images", "2025: piece by piece"], 3.0, .40, 38); self.play(FadeIn(b), m.to("n", 38, rate_func=linear), run_time=.9); self.play(m.to("n", 50, rate_func=linear), run_time=self.left("b1", "april", d=-.2)); c = note(["a later version", "April 2026: not confirmed"], 3.0, -1.65, 38); self.play(FadeIn(c), m.to("n", 56, rate_func=linear), run_time=.9); self.play(m.to("n", 67, rate_func=linear), run_time=.6)
        self.until(T["c1"] - .3); m = Camps(n=67., u=0., s=3.); i = tag(); self.show(m, i); self.on("c1", "other", d=0.); p = plate("a wind", 2.55, 3.2, 40); self.play(FadeIn(p), m.to("u", 1, rate_func=linear), run_time=2.6); self.on("c1", "tencents", d=-.35); m = Both(); i = tag(); s = src("Tencent, 2025: HunyuanImage 3.0"); self.show(m, i, s); self.play(m.to("n", 2, rate_func=linear), run_time=self.left("c1", "both", d=-.1)); self.go(m, .5, frame=1.); self.on("c1", "writes", d=-.3); self.play(m.to("n", 6, rate_func=linear), run_time=1.9); self.play(m.to("u", 1, rate_func=linear), run_time=1.6); self.hold(END)
