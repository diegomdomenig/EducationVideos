"""5.5, scene 5: divide by the chance. One time in five, times five, is one."""
from kit import *

T = dict(a1=0.6, b1=6.6, b2=14.2, c1=25.5)
END = 31.5
MUSIC = [(0, .3), (3, .1), (6, .5), (13, .4), (24, .9), (28, .6)]
XS = np.linspace(2.35, 6.45, 5)


def counts(t, c, v):
    """Five throws for 22 and two for 8: one long arrow in five is worth a short one each time."""
    a = v["a"]
    for y, n, f, g, col in ((1.15, 5, v["r0"], v["m0"], "#FFDF6B"), (-1.75, 2, v["r1"], v["m1"], "#E8EBF3")):
        if f < .01: continue
        xs = XS if n == 5 else (3.3, 5.5); full = 1.45 if n == 5 else 1.2
        for i, x in enumerate(xs):
            o = float(np.clip(f * n * 1.3 - i, 0, 1)) * a; hit = i == (2 if n == 5 else 0); disc(c, x, y - .32, .20, col if hit else "#39415A", o); h = full * (1 - g + g / n) if hit else full * g / n
            if h > .03: arrow(c, (x, y), (x, y + h), .11, col, o * (1 if hit else g), .3)


class Once(VoiceScene):
    T, sid = T, "s05_once"
    def construct(self):
        t = Triangle(extra=counts, e0=.2, e1=.5, e2=.3, r0=0., r1=0., m0=0., m1=0.); N = t.names(); self.add(t); self.play(FadeIn(t), FadeIn(N), run_time=.35); B = [VGroup(label(s, 2.85, y - .15, 50, c, "BOLD"), label(w, 4.5, y - .12, 36, INK)) for s, w, y, c in (("22", "1 in 5", 2.1, GOLD), ("8", "1 in 2", .6, INK), ("105", "3 in 10", -.9, INK))]
        self.on("a1", "each", d=-.5); [self.go(FadeIn(b, shift=UP * .15), t=.25) for b in B]; q = [label("?", 6.0, y - .28, 80, GOLD, "BOLD") for y in (2.1, .6, -.9)]; self.on("a1", "comes", d=.1); self.go(*[FadeIn(x, scale=1.3) for x in q], t=.35)
        for k in range(2): self.play(t.to("e0", .22), t.to("e1", .52), t.to("e2", .32), run_time=.45); self.play(t.to("e0", .2), t.to("e1", .5), t.to("e2", .3), run_time=.45)
        # ---- divide
        self.on("b1", "divide", d=-.2); d = [label("÷ " + s, 6.0, y - .12, 38, GOLD, "BOLD") for s, y in (("0.2", 2.1), ("0.5", .6), ("0.3", -.9))]; self.go(*[FadeOut(x) for x in q], *[FadeIn(x) for x in d], t=.4)
        self.on("b1", "22", d=-.2); self.go(*[FadeOut(x) for x in (*B[1:], *d[1:])], VGroup(B[0], d[0]).animate.shift(UP * 1.0), t=.4); self.play(t.to("r0", 1.), run_time=1.1); self.on("b1", "5", 1, d=-.25); x5 = plate("× 5", -5.1, 1.0, 56, GOLD, GOLD); self.play(t.to("e0", 1.), FadeIn(x5, scale=1.3), run_time=.7, rate_func=rush_from)
        # ---- once
        self.on("b2", "so", d=-.2); self.play(t.to("m0", 1.), run_time=1.1); o1 = plate("counts once", 4.4, .05, 32, GOLD, GOLD); self.on("b2", "once", d=-.3); self.go(FadeIn(o1), t=.3)
        self.on("b2", "8", d=-.2); b8 = label("8", 2.65, -1.55, 50, INK, "BOLD"); self.play(t.to("r1", 1.), FadeOut(x5), FadeIn(b8), run_time=.7); self.on("b2", "pulls", d=-.1); x2 = plate("× 2", -4.3, -1.2, 40); self.play(t.to("e1", 1.), FadeIn(x2, scale=1.3), run_time=.6, rate_func=rush_from); self.on("b2", "counts", 1, d=-.4); self.play(t.to("m1", 1.), run_time=.7); o2 = plate("counts once", 4.4, -2.87, 32); self.go(FadeIn(o2), t=.3); self.on("b2", "every", 1, d=-.2); self.play(t.to("e2", 1.), run_time=.6, rate_func=rush_from)
        # ---- the corners
        self.until(self.T["c1"] - .15); self.play(FadeOut(x2), t.to("e0", .2), t.to("e1", .5), t.to("e2", .3), run_time=.5); self.on("c1", "now", d=-.1); self.play(t.to("e0", 1.), t.to("e1", 1.), t.to("e2", 1.), run_time=.55, rate_func=rush_into); self.play(t.to("ring", 1.), run_time=1.1); t.set(ring=0.); self.on("c1", "corner", d=-.3); self.play(t.to("ring", 1.), run_time=1.2); self.finish(END)
