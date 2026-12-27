"""4.4, scene 6: more words at once make the box deeper. One 768 x 768 square of GPT-2; the box is drawn to scale. Counts: experiments/roofline.py."""
from kit import *

T = dict(a1=0.4, a2=8.3, b1=17.6, c1=33.1)
END = 43.6
MUSIC = [(0, .4), (9, .5), (18, .5), (26, .8), (33, .6), (42, .4)]
F = Roof(x0=.9, y0=-2.35, x1=6.6, y1=2.75)
per = lambda w: 768 * w / (768 + 2 * w)          # operations per byte


class Slab(Canvas):
    """w words go through one square together."""
    base = dict(w=1., ring=1., ghost=0., heavy=0., weights=0., flow=1., stream=1.)
    def draw(self, g, v, t):
        w = v["w"]; F.draw(g, 1., 1., .8, .9, .7, t, w=.07); F.ring(g, per(w), v["ring"], r=.14)
        if v["ghost"] > 0: x, y = F.X(1000.), F.Y(989.); g.line([(x, F.b[1]), (x, y - 1.0)], C["pale"], .03, .8 * v["ghost"], 0, False, (.10, .12)); g.disc(x, y, .14, NIGHT, v["ghost"]); g.disc(x, y, .14, C["pale"], v["ghost"], .4, .04)
        k = min(2.95 / 768, 7.2 / w); face = 768 * k; deep = max(w * k, .02); cell = max(face / 26, .085); n = max(4, int(face / cell)); nx = max(1, int(round(deep / cell))); yaw = 1.02 - .32 * ease(20, 1000, w) + .06 * np.sin(t * .5) * (1 + v["stream"])
        if v["stream"] > 0: p = (np.arange(16) / 16 + t * .22) % 1; g.line([(-6.4, .75), (.3, .75)], C["blue"], .06, .8 * v["stream"], .5); g.dots(-6.4 + 6.7 * p, np.full(16, .75), C["foam"], v["stream"], 5., 1.)
        block(g, (n, nx, n), (face, deep, face), (-3.0, .75), yaw, .36, 1., (1., .55 + .45 * v["heavy"], .55 + .45 * v["heavy"]), .10 if w > 50 else .04, 1., -1., t, edge=.4, gain=1.1, cap=.6, wave=.8 * v["flow"])


class Crowd(Canvas):
    """Many people's words go up together through one square of weights."""
    def draw(self, g, v, t):
        r = np.random.default_rng(17); n = 46; order_ = r.permutation(n); s = np.linspace(0, 1, 60); pulse = (t * .42) % 1; hit = np.exp(-((pulse - .55) / .07) ** 2)
        plane = lambda u, w: ((u - .5) * (9.4 + 2.2 * w) , .15 + 1.55 * (w - .5)); q = [plane(0, 0), plane(1, 0), plane(1, 1), plane(0, 1)]; under = [];
        for k in range(n):
            xb = -6.6 + 13.2 * (k + .5) / n + r.uniform(-.1, .1); u = (order_[k] + .5) / n; dw = r.uniform(.15, .85); xm, ym = plane(.06 + .88 * u, dw); g.disc(xb, -3.12 + .16 * (k % 2), .085, C["pale"], 1., .2); y = np.linspace(-2.85, ym, 60); x = xb + (xm - xb) * ease(.05, .95, s); g.line(list(zip(x, y)), C["blue"], .05, .85, .35); under.append((xm, ym)); p = pulse / .55
            if p < 1: g.dots(np.interp(np.clip(p - np.arange(5) * .02, 0, 1), s, x), np.interp(np.clip(p - np.arange(5) * .02, 0, 1), s, y), C["foam"], 1 - .18 * np.arange(5), 4., 1.)
        g.poly(q, C["pale"], .16 + .30 * hit, .5 * hit)
        for m in range(25): a, b = plane(m / 24, 0), plane(m / 24, 1); g.line([a, b], C["warm"], .014, .35 + .6 * hit, .4 * hit)
        for m in range(9): a, b = plane(0, m / 8), plane(1, m / 8); g.line([a, b], C["warm"], .014, .35 + .6 * hit, .4 * hit)
        g.line(q, C["warm"], .04, .8, .5 + hit, True)
        for xm, ym in under:
            g.line([(xm, ym), (xm, 4.2)], C["blue"], .05, .85, .35); g.disc(xm, ym, .06, C["foam"], .6 + .4 * hit, .8 * hit); p = (pulse - .55) / .45
            if p > 0: y = ym + (4.2 - ym) * p - np.arange(5) * .07; g.dots(np.full(5, xm), np.maximum(y, ym), C["foam"], 1 - .18 * np.arange(5), 4., 1.)


class CompanyScene(Sc):
    sid, T = "s06", T
    def construct(self):
        m = Slab(); ticks = VGroup(*[label(s, F.X(v), F.b[1] - .42, 26, SOFT) for v, s in ((1, "1"), (10, "10"), (100, "100"), (1000, "1,000"))], label("operations for each byte", 3.75, F.b[1] - .92, 28, INK), label("295", F.X(F.ridge) - .05, F.Y(989) + .26, 32, SOFT)); X = -3.0; wl = label("one 768 × 768 square of weights", X, 3.35, 27, SOFT); n = count(lambda: m["w"], X, -2.42, 46, INK, "words: {:,.0f}"); self.play(m.come(.4), FadeIn(ticks), FadeIn(wl), FadeIn(n), run_time=.4); s = tag("ring: calculated, not timed"); self.play(FadeIn(s), run_time=.3)
        rv = VGroup(); val = redraw(lambda: label(f"{per(m['w']):,.1f}" if per(m["w"]) < 100 else f"{per(m['w']):,.0f}", F.X(per(m["w"])) + .76, F.Y(F.top(per(m["w"]))) - .5, 40, GOLD).set_z_index(6)); self.play(FadeIn(val), run_time=.3)
        def grow(a, b, t): self.play(UpdateFromAlphaFunc(m.v["w"], lambda q, z: q.set_value(a * (b / a) ** z)), run_time=t, rate_func=smooth)
        self.on("a1", "deep", d=-.9); th = Arrow(A(-1.2, -1.0), A(-2.1, -.4), buff=0, stroke_width=6, color=GOLD, tip_length=.24); tl = label("one word deep", -.55, -1.38, 26, GOLD); self.play(GrowArrow(th), FadeIn(tl), run_time=.45)
        self.on("a2", "13", d=-.3); W = VGroup(); x = 0
        for w in "She poured water from the bottle into the cup until the cup was".split(): t = label(w, 0, -3.28, 21, INK); bx = RoundedRectangle(width=t.width + .24, height=.46, corner_radius=.1, stroke_color=INK, stroke_width=2, fill_color=PANEL, fill_opacity=1).move_to([t.get_center()[0], -3.20, 0]); q = VGroup(bx, t); q.shift(RIGHT * (x - q.get_left()[0])); x = q.get_right()[0] + .09; W.add(q)
        W.move_to([0, W.get_center()[1], 0]); self.play(FadeOut(th), FadeOut(tl), FadeOut(ticks[4]), LaggedStart(*[FadeIn(q, shift=UP * .15) for q in W], lag_ratio=.07), run_time=1.0); self.on("a2", "together", d=-.2); self.play(m.to("stream", 0), run_time=.25); grow(1., 13., self.left("a2", "machine", d=0))
        self.until(T["b1"]); self.play(FadeOut(W, run_time=.25), FadeIn(ticks[4]), m.to("ghost", 1), run_time=.5); gq = label("1,000 ?", F.X(1000.) - .05, F.Y(989) + .26, 32, INK); self.on("b1", "expect", d=0); self.play(FadeIn(gq), FadeOut(ticks[5]), run_time=.3); self.on("b1", "but", d=-.1); grow(13., 1024., 2.2)
        self.on("b1", "more", d=-.6); lb = VGroup(label("weights: 590 thousand numbers", X, -2.98, 25, PALE), label("words: 786 thousand in, 786 thousand out", X, -3.38, 25, GOLD)); self.play(FadeIn(lb), m.to("heavy", 1), run_time=.5); self.on("b1", "279", d=-.2); self.play(m.to("ghost", 0), FadeOut(gq), FadeIn(ticks[5]), run_time=.4); self.on("b1", "eight", d=-.5); self.play(FadeOut(lb), run_time=.2); grow(1024., 8192., self.left("b1", "past", d=.2))
        n.clear_updaters(); val.clear_updaters(); self.until(T["c1"] + 1.4); c = Crowd(); self.swap(c, t=.5); self.on("c1", "many", d=-.2); p1 = label("many people's words", 0, -3.62, 27, INK); self.play(FadeIn(p1), run_time=.35); self.on("c1", "weights", d=-.3); p2 = plate("weights: fetched once", 0, .15, 32, GOLD); self.play(FadeIn(p2), run_time=.35); self.close(END)
