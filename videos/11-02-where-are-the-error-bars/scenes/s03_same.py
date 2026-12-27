"""11.2, scene 3: both models took the same exam. Tie the answers, and the range of the gap pulls in; drop the ones that agree, and it stays."""
from kit import *

T = dict(a1=0.4, b1=11.0, c1=20.7, d1=33.8, e1=39.7, f1=45.6)
END = 58.3
MUSIC = [(0.0, 0.4), (8.5, 0.1), (10.4, 0.6), (19.5, 0.4), (24.0, 0.8), (29.9, 0.1), (32.8, 0.5), (47.0, 0.2), (48.5, 0.8), (60.0, 0.4)]
SCORE = [(int(A_OK.sum()) + int((~A_OK[EASY]).sum())) / 5, (int(B_OK.sum()) + int((~B_OK[EASY]).sum())) / 5]


class Lock(Canvas):
    """Two boats in a lock. The water lifts both. The tops of the masts are the scores."""
    base = dict(level=1., up=0., gap=0.)
    def top(self, k): u = self["up"]; return (80, 77)[k] + (SCORE[k] - (80, 77)[k]) * u
    def y(self, p): return -1.55 + (p - 74) * .37
    def draw(self, g, v, t):
        ya, yb = self.y(self.top(0)), self.y(self.top(1)); w = ya - 3.05; bed = -4.1; full = [(-7.2, -4.1), (7.2, -4.1), (7.2, 4.1), (-7.2, 4.1)]
        # ---- dusk: plum above, embers along the horizon, a sun half gone behind the hills
        g.poly(full, rgb("#B4553A")); g.shade(full, 0, -1.6, 0, 1.2, rgb("#5B2A48"), 0, 1); g.shade(full, 0, .6, 0, 4.1, rgb("#1D1430"), 0, 1); g.disc(.2, -1.25, 1.9, rgb("#FF9A4A"), .16); g.disc(.2, -1.25, 1.35, rgb("#FFB25E"), .25); g.disc(.2, -1.25, .85, rgb("#FFD08A"), 1)
        r = np.random.default_rng(4); g.dots(r.uniform(-6.1, 6.1, 46), r.uniform(1.9, 3.95, 46), C["cream"], (.35 + .3 * np.sin(t * 1.3 + np.arange(46) * 2.1)) * r.random(46), 2.6, .3)
        for q in range(4): y = .75 + .55 * q; x = (-5 + 3.7 * q + t * (.05 + .02 * q)) % 15 - 7.5; g.poly([(x + 1.9 * np.cos(z), y + .10 * np.sin(z)) for z in np.linspace(0, 6.28, 24)], rgb("#D9784F"), .20, .05)
        x = np.linspace(-7.2, 7.2, 60); g.poly(list(zip(x, -1.25 + .28 * np.sin(x * .55 + 1) + .14 * np.sin(x * 1.3))) + [(7.2, -4.1), (-7.2, -4.1)], rgb("#4A2238"))
        for s in (-1, 1):
            lo, hi = sorted((s * 6.3, s * 7.3)); g.rect(lo, -4.3, hi, 3.6, C["stone"], 1, 0, .05, rgb("#8A6350"), .05)
            for n, q in enumerate(np.arange(-3.7, 3.5, .55)): g.line([(s * 6.34, q), (s * 7.1, q)], rgb("#2B1F22"), .045, .9); g.line([(s * (6.55 if n % 2 else 6.85), q), (s * (6.55 if n % 2 else 6.85), min(q + .55, 3.6))], rgb("#2B1F22"), .045, .9)
        x = np.linspace(-6.25, 6.25, 70); sf = w + .05 * np.sin(x * 2.2 + t * 2.1) + .03 * np.sin(x * 5 - t * 3); wood = rgb("#6E3B22")
        for bx, top, hue in ((-2.9, ya, C["a"]), (2.9, yb, C["b"])):
            b = w + .05 * np.sin(bx * 2.2 + t * 2.1); g.line([(bx, b), (bx, top)], rgb("#E8C79A"), .11, 1, .2); g.poly([(bx + .1, top - .22), (bx + 1.75, b + .72), (bx + .1, b + .72)], hue, 1, .35); g.poly([(bx + .1, top - .22), (bx + .75, b + .72), (bx + .1, b + .72)], C["cream"], .18); g.poly([(bx - .1, top - .6), (bx - 1.25, b + .72), (bx - .1, b + .72)], hue * .78, 1, .2)
            g.poly([(bx - 1.95, b + .55), (bx + 2.05, b + .55), (bx + 1.4, b - .4), (bx - 1.4, b - .4)], wood, 1, .1); g.line([(bx - 1.88, b + .47), (bx + 1.98, b + .47)], hue, .13, 1, .2); g.disc(bx, top, .15, hue, 1, 1.)
        deep = list(zip(x, sf)) + [(6.25, bed), (-6.25, bed)]; g.poly(deep, rgb("#8A4440"), .93, .06); g.shade(deep, 0, w, 0, w - 2.6, rgb("#2B1734"), 0, .92); g.line(list(zip(x, sf)), rgb("#FFC08A"), .07, 1, .4)
        for k in range(34):          # what the sun and the two sails leave on the water
            cx, hue, wide = ((.2, rgb("#FFC27A"), .75), (-2.7, C["a"], 1.2), (3.1, C["b"], 1.2))[k % 3]; d = .12 + 1.9 * ((k * .618) % 1); yy = w - d; q = cx + .22 * np.sin(t * 1.4 + k * 1.9); l = wide * (.35 + .5 * ((k * .37) % 1)) * (1 + .15 * np.sin(t * 2 + k)); yy > bed and g.line([(q - l / 2, yy), (q + l / 2, yy)], hue, .05, .55 * (1 - d / 2.3), .15)
        if v["gap"] > .01:
            a = v["gap"]; g.line([(-2.75, ya), (.55, ya)], C["a"], .06, a, .2, dash=[.14, .12]); g.line([(.0, yb), (2.8, yb)], C["b"], .06, a, .2, dash=[.14, .12]); g.line([(.28, yb), (.28, ya)], C["gold"], .12, a, 1.)


class SameScene(Sc):
    sid, T = "s03", T
    def construct(self):
        m = Sheets(); LA, LB = label("A", -3.55, -2.95, 62, AT), label("B", 3.55, -2.95, 62, BT); tg = tag(); self.play(m.come(.3), FadeIn(LA), FadeIn(LB), FadeIn(tg), run_time=.3); self.on("a1", "same", d=-.3); q = label("the same questions", 0, -2.9, 38, INK); self.play(FadeIn(q), run_time=.3); self.on("a1", "500", d=-.2); self.play(m.to("easy", 1), run_time=self.left("a1", "ones", d=1.2), rate_func=linear); self.on("a1", "gap", d=-.2); x = label("gap: ?", 0, -2.9, 52, GOLD); self.play(FadeOut(q), run_time=.15); self.play(FadeIn(x), run_time=.25); self.on("a1", "models", d=.4); self.play(bump(x, 1.2), run_time=1.)
        # ---- boats in a lock
        self.until(T["b1"] - .35); bye(self); k = Lock(gap=1.); tg = tag(); self.add(k)
        num = VGroup(); self.play(k.come(.25), FadeIn(tg), run_time=.25); na = redraw(lambda: label(f"A {k.top(0):.0f}%", -4.5, k.y(k.top(0)) - .15, 54, AT)); nb = redraw(lambda: label(f"B {k.top(1):.0f}%", 4.5, k.y(k.top(1)) - .15, 54, BT)); ng = redraw(lambda: label(f"{k.top(0) - k.top(1):.1f}", -.5, (k.y(k.top(0)) + k.y(k.top(1))) / 2 - .15, 54, GOLD)); self.add(na, nb, ng); self.play(k.to("up", 1), run_time=2.7); self.on("b1", "cancels", d=-.2); self.play(k.to("up", .35), run_time=1.2); self.play(k.to("up", .85), run_time=1.3)
        # ---- the threads
        self.until(T["c1"] - .3); [z.clear_updaters() for z in (na, nb, ng)]; bye(self); h = Threads(); W = threadwords(); R_ = rulerwords(h.RY); tg = tag(); self.play(h.come(.25), FadeIn(W), FadeIn(R_), FadeIn(tg), run_time=.3); to = VGroup(label("400", -2.5, .5, 100, AT), label("385", 2.5, .5, 100, BT)); self.on("c1", "looked", d=-.3); self.play(FadeIn(to), run_time=.3); self.on("c1", "tie", d=-.45); self.play(FadeOut(to), run_time=.25); self.play(h.to("tie", 1), run_time=self.left("c1", "question", d=.35), rate_func=linear); e = label("0.2", gx(.21) + .50, -1.75, 34, GOLD); self.play(FadeIn(e), run_time=.25)
        self.on("c1", "threads", d=-.2); u = plate("which of these 500?", 0, .65, 46, INK); self.play(FadeIn(u), run_time=.3); self.on("c1", "better", d=.7); self.play(bump(u, 1.08), run_time=1.2)
        self.until(T["d1"] - .25); self.play(FadeOut(u), run_time=.2); b = plate("both right: 367", 0, 2.4, 48, INK); self.on("d1", "367", d=-.1); self.play(FadeIn(b), run_time=.3); self.on("d1", "nothing", d=-.4); self.play(h.to("both", 0), run_time=1.3); self.play(FadeOut(b), run_time=.3)
        n = plate("both wrong: 82", 0, -.48, 48, "#FF9AA3"); self.on("e1", "82", d=-.15); self.play(FadeIn(n), run_time=.3); self.on("e1", "doesnt", d=-.2); self.play(h.to("none", 0), FadeOut(n), run_time=1.); self.play(h.to("glow", 1), run_time=.6)
        g1 = plate("51", 0, .68, 84, GOLD, GOLD); self.until(T["f1"] - 1.3); self.play(FadeIn(g1, scale=.8), run_time=.4); self.on("f1", "51", d=-.1); self.play(bump(g1, 1.15), run_time=.7); a = plate("only A: 33", -2.4, 3.1, 46, AT); self.on("f1", "33", d=-.2); self.play(FadeIn(a), run_time=.3); c = plate("only B: 18", 2.4, 3.1, 46, BT); self.on("f1", "18", d=-.2); self.play(FadeIn(c), run_time=.3); self.on("f1", "33", 1, -.35); self.play(FadeOut(g1), run_time=.2); s = plate("33 − 18 = 15", 0, .68, 64, GOLD, GOLD); self.play(FadeIn(s), run_time=.3); self.on("f1", "whole"); self.play(bump(s, 1.12), run_time=.8); self.close(END, .3)
