"""3.2, scene 2: the first suspect, noise. Take it away, and the gap stays."""
from kit import *

T = dict(a1=0.5, a2=12.4, b1=19.0, b2=26.8, c1=31.6, c2=36.5)
END = 42.7
MUSIC = [(0, .5), (12, .6), (19, .4), (28, .3), (29.3, .1), (31.5, .65), (38, .45)]
SLOW, BEAT = slow(60), .78; r_ = np.random.default_rng(3); TILT = r_.normal(0, 1, (80, 6))


def mix(t):
    """The ground of this batch of pages: each batch leans its own way."""
    i = int(t / BEAT); f = ease(0, .45, t / BEAT - i); return TILT[i % 80] * f + TILT[(i - 1) % 80] * (1 - f)
def ground(x, y, v, t): a = mix(t); return valley(x, y) + v["shake"] * (.16 * a[0] * x + .34 * np.sin(1.1 * x + 3 * a[1] + .5 * y) * a[2] + .34 * np.sin(.8 * y + 3 * a[3] - .4 * x) * a[4])


def page(c, x, y, h, seed, a=1., odd=False):
    w = h * .74; rect(c, x - w / 2, y - h / 2, w, h, PAPER, a); g = np.random.default_rng(seed)
    if h * 100 < 20: rect(c, x - w * .36, y - h * .30, w * .72, h * .60, "#9A9484", .6 * a); return
    for k in range(7): u = g.uniform(.45, 1) if not odd else g.uniform(.05, 1); rect(c, x - w * .38 + (g.uniform(0, .3) * w if odd else 0), y + h * (.34 - .11 * k), w * .76 * u * (.7 if odd else 1), h * .045, PENCIL if odd else "#7E796C", .85 * a)


def over(m, c, v):
    t = m.time; q, p = along(SLOW, v["ss"]); trail(m, c, v, q, .032, 0, line=v["shake"] < .3); x, y, k, _ = m.at(*p, .15, v); r = max(.17 * k, .12)
    if v["arr"] > .01:
        a = mix(t); th = -np.pi * .42 + v["shake"] * .62 * a[0]; arrow(c, (x, y), (x + 1.7 * np.cos(th + np.pi * .9), y + 1.7 * np.sin(th + np.pi * .9)), .10, INK, v["arr"])
    ball(c, x, y, r)
    if v["few"] > .01:
        i = int(t / BEAT); f = t / BEAT - i; odd = v["shake"] > 1.4
        for j in range(5): u = ease(.05 * j, .05 * j + .25, f) * (1 - ease(.86, 1., f)); page(c, -5.6 + 1.32 * j, 2.55 + .5 * (1 - u), 1.45, i * 7 + j, u * v["few"], odd and j in (1, 3))
    if v["all"] > .01:
        n = v["all"]; g = v["pack"]; X, Y, S = -4.6, 2.3, .22            # every page of the text: first the whole frame, then one tight block
        for i in range(24):
            for j in range(12):
                u = ease(0, .4, n * 1.4 - ((i * 7 + j * 13) % 24) / 24)
                if u > .01: big = (-6.9 + .6 * i, 3.75 - .68 * j); sm = (X - 1.7 + .148 * i, Y + 1.0 - .175 * j); x_, y_ = (big[0] * (1 - g) + sm[0] * g, big[1] * (1 - g) + sm[1] * g + 2 * (1 - u)); page(c, x_, y_, .60 * (1 - g) + .155 * g, i * 12 + j, u)


class Noise(VoiceScene):
    T, sid = T, "s02_noise"
    def construct(self):
        L = Land(ground, over, ss=6., shake=0., arr=0., few=0., all=0., pack=0., camy=-4.6, camh=8.6, hor=5.6, lens=6.4); self.add(L); ill = tag(); self.play(FadeIn(ill), L.to("arr", 1.), L.to("shake", .55), run_time=.6)
        self.on("a1", "noise"); w = plate("noise?", 4.6, 2.6, 44); self.play(FadeIn(w, scale=.9), run_time=.3); self.on("a1", "small"); lb = plate("a small batch of pages", -2.95, 1.35, 28); self.play(L.to("few", 1.), FadeIn(lb), run_time=.5); self.on("a1", "different"); self.play(L.to("shake", 1.), run_time=1.); self.play(L.to("camy", -4.2), run_time=self.left("a2", "wildly", 0, -.1), rate_func=linear)
        self.play(L.to("shake", 2.4), run_time=.5); self.on("a2", "adam"); self.play(L.to("shake", 1.), run_time=.8); self.until(self.T["b1"] - .1)
        # ---- all of the text before every step
        self.play(FadeOut(w), FadeOut(lb), L.to("few", 0.), run_time=.5); self.on("b1", "entire", d=-.5); self.play(L.to("all", 1.), run_time=1.5, rate_func=linear); la = plate("the entire training text, before every step", -2.9, .72, 28); self.play(L.to("pack", 1.), L.to("shake", 0.), run_time=1.2); self.play(FadeIn(la), run_time=.3)
        self.play(L.to("ss", 20.), run_time=self.left("b2", None, 0, -.3), rate_func=linear)
        S, Q = np.array(CURVES["ptb_sgd"] + [[3199, 4.25]]), np.array(CURVES["ptb_adam"]); C = Chart(0, 3200, .3, 11, (0, 1000, 2000, 3000), (1, 3, 10), "steps, each one after reading the whole text", "surprise (training loss)", log=True); dark = veil(.94); src = source("after Kunstner et al. 2023, Figure 11: Penn Treebank")
        self.play(FadeIn(dark), FadeIn(C.axes), FadeOut(la), FadeOut(ill), FadeIn(src), L.to("all", 0.), run_time=.45); x = C.at(1700, 1)[0]; hi, lo = C.at(0, 7)[1], C.at(0, 2.4)[1]; gap = ValueTracker(0.)
        def brace(): s = .10 * np.sin(5 * L.time) + .06 * np.sin(8.3 * L.time); return VGroup(Line(A(x, lo + s), A(x, hi - s), color=GOLD, stroke_width=6), *[Line(A(x - .28, q), A(x + .28, q), color=GOLD, stroke_width=6) for q in (lo + s, hi - s)])
        B = always_redraw(brace); q = label("the gap?", x + 1.45, (hi + lo) / 2 - .1, 38, GOLD, "BOLD"); self.play(FadeIn(B), FadeIn(q), run_time=.35)
        a, b = C.curve(*S.T, PLAIN, 9), C.curve(*Q.T, INK, 4); self.until(self.T["c1"] - .1); self.play(FadeOut(B), FadeOut(q), run_time=.25); self.play(Create(a), Create(b), run_time=2.0, rate_func=linear)
        y1, y0 = C.at(0, 4.6)[1], C.at(0, .75)[1]; xb = C.at(2650, 1)[0]; K = VGroup(Line(A(xb, y0), A(xb, y1), color=GOLD, stroke_width=6), *[Line(A(xb - .25, q), A(xb + .25, q), color=GOLD, stroke_width=6) for q in (y0, y1)]); la, lb = label("plain", C.at(2950, 1)[0], C.at(0, 4.25)[1] + .28, 34, PLAIN, "BOLD"), label("Adam", C.at(330, 1)[0], C.at(0, .62)[1] - .2, 34, INK, "BOLD"); self.play(GrowFromCenter(K), FadeIn(la), FadeIn(lb), run_time=.5); self.on("c1", "wider"); self.play(K.animate(rate_func=there_and_back).stretch(1.06, 1), run_time=.7)
        self.until(self.T["c2"] - .1); self.play(*[FadeOut(m) for m in self.mobjects if m not in (L,) and not isinstance(m, ValueTracker)], FadeIn(ill), L.to("all", 0.), run_time=.6); self.play(L.to("camy", -7.), L.to("camh", 11.), L.to("hor", 6.), L.to("lens", 7.), L.to("arr", 0.), L.to("ss", 40.), run_time=max(1, END - .5 - self.renderer.time)); self.finish(END)
