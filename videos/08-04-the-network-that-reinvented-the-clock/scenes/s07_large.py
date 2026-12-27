"""8.4, scene 7: what this says about large language models, the great clock with all five waves, and a hand that's pushed."""
from kit import *

T = dict(a1=0.4, b1=20.3, c1=38.0, d1=49.5)
END = 63.1
MUSIC = [(0, .35), (13, .5), (20, .5), (32, .45), (38, .9), (48, .5), (54, .45), (59, .8)]


def leap(m, c, v): axes(c); curve(c, RX, RY, new_sums, v["r"], GOLD, .12, v["a"]); tip(c, v["r"], new_sums, GOLD, v["a"]); f = lambda r: 1 - np.exp(-np.asarray(r, float) / 420); (curve(c, RX, RY, f, v["now"], INK, .14), tip(c, v["now"], f, INK)) if v["now"] > 10 else None
def small_table(m, c, v): z = 1 + .035 * v["pulse"]; table(c, 0, 0, 7.0 * z, 1., 1., v["learned"], 1., v["right"], known=MORE if v["more"] > .5 else None)
_g = np.random.default_rng(6); PAGES = [(_g.uniform(-2.9, 2.9), _g.uniform(.65, 1.25), _g.uniform(0, 17), _g.uniform(2.6, 4.2), _g.integers(1 << 30)) for _ in range(46)]; PAGES.sort(key=lambda q: q[1])
def pages(m, c, v):
    """Pages that come past once. In the middle of the frame, each one is lit for a moment."""
    for y, k, x0, sp, seed in PAGES:
        x = 8.6 - (x0 + 1.5 * k * m.time * 1.7) % 17.2; near = np.exp(-(x / 1.1) ** 2); w, h = 1.45 * k, 1.95 * k; a = .42 + .4 * (k - .6) + .3 * near
        if near > .1: glow(c, x, y, 1.9 * k, INK, .30 * near)
        box(c, x, y, w, h, .06, mix(rgb("#3A4256"), rgb("#F5F5F5"), clip(a, 0, 1)), 1.); g = np.random.default_rng(seed)
        for i in range(8): stroke(c, [(x - .4 * w, y + h * (.36 - .1 * i)), (x - .4 * w + .8 * w * (g.uniform(.45, 1.)), y + h * (.36 - .1 * i))], .045 * k, "#1B2030", .75)
def coil(m, c, v):
    """The numbers 0 to 99 on a spiral with ten to a turn. top: seen from above, it's a ring."""
    e = v["top"]; spin = .035 * m.time * (1 - e); Rr = mix(2.75, 2.75, e); q = np.linspace(0, 99, 900); el = mix(.26, 1., e)
    def pos(n): t = np.pi / 2 - TAU_ * np.asarray(n, float) / 10 - spin; return Rr * np.cos(t) * mix(1.15, 1, e), (np.asarray(n, float) / 99 - .5) * 5.4 * (1 - e) + Rr * el * np.sin(t) * mix(.9, 1, e), np.sin(t)
    X, Y, D = pos(q)
    for i in range(0, 900 - 6, 5): b = (1 - D[i]) / 2; stroke(c, np.c_[X[i:i + 6], Y[i:i + 6]], .035 + .035 * b, "#C9D0E0", (.22 + .55 * b) * v["a"])
    ns = [n for n in range(100) if n < 100 * v["n"]]; pts = [(n, *[float(z) for z in pos(n)]) for n in ns]; pts.sort(key=lambda z: -z[3]); gold = v["gold"]
    for n, x, y, d in pts:
        g = n % 10 == 7; b = (1 - d) / 2; b = mix(b, 1., e)
        if g and gold > .01: glow(c, x, y, .55, GOLD, .5 * gold * (1 - .8 * e))
        if e < .5: disc(c, x, y, .05 + .05 * b, rgb(GOLD if g else "#F5F5F5"), (.3 + .7 * b) * v["a"]); (stamp(c, D7["g"][n], x - .52, y + .04, (1 - 2 * e) * v["a"], 1.25) if g else None)
        else: disc(c, x, y, .11, GOLD if g and gold > .5 else INK, v["a"])
    if e > .6: [stamp(c, D7["g" if n == 7 else "n"][n], *at(0, 0, Rr + .52, n, 10), sm(.6, 1, e) * v["a"], 1.7) for n in range(10)]
    if v["hands"] > .01: arrow(c, (0, 0), at(0, 0, 2.2, 3, 10), .1, INK, v["hands"], .4); arrow(c, (0, 0), at(0, 0, 2.2, 4, 10), .1, INK, v["hands"], .4); disc(c, 0, 0, .13, INK, v["hands"])
D7 = {}
def finale(m, c, v):
    """The great clock. Round it stand the scores, and with every wave that joins in, one hour stands out more."""
    r = 2.78; x = v["x"]; k = v["waves"]; s = v["h"]; hs = np.arange(P); t = sum(clip(k - i) * score(q, hs - round(s)) for i, q in enumerate(KS)); t = t / max(1., k); near = int(round(s)) % P; great(c, x, 0, r, 1., {near: (GOLD, v["g"])}, dots=.8)
    for h in range(P):
        z = float(t[h]) * .88 * v["up"]; p, q = at(x, 0, r + .10, h, P), at(x, 0, r + .10 + max(.02, abs(z) if z > 0 else .02), h, P); g = h == near and v["g"] > .3
        if g: glow(c, *q, .8, GOLD, .9 * v["g"]); glow(c, *at(x, 0, r + .6, h, P), .6, GOLD, .7 * v["g"])
        stroke(c, [p, q], .10 if g else .065, GOLD if g else INK, 1. if g else .80)
    hand(c, x, 0, .68 * r, s, P, GOLD if v["g"] > .3 else INK, 1., .11)
    if v["push"] > .01:
        p0, p1 = at(x, 0, .50 * r, s - 17, P), at(x, 0, .50 * r, s - 2.5, P); arrow(c, p0, p1, .2, INK, v["push"], .6)


class Large(VoiceScene):
    T, sid = T, "s07_large"
    def construct(self):
        numerals(); D7["n"] = {n: sprite(str(n), 30) for n in range(100)}; D7["g"] = {n: sprite(str(n), 30, GOLD) for n in range(100)}
        A_ = Painted(leap, r=2500., now=0., a=1.); ax = ticks(); tg = tag("illustration"); self.go(FadeIn(A_), FadeIn(ax), FadeIn(tg), t=.35); q = big("language models too?", -2.5, .3, 54); self.on("a1", "large", d=-.2); self.play(FadeIn(q), A_.to("r", 8800.), run_time=.9); self.play(A_.to("r", 9500., rate_func=linear), run_time=self.left("a1", "1", d=0.)); self.play(A_.to("r", 14000., rate_func=linear), run_time=1.); self.on("a1", "but", d=-.1); B = Painted(small_table, pulse=0., learned=0., right=.02, more=0.); self.swap([A_, ax, q], [B], t=.45); self.on("a1", "small", d=-.1)
        for i in range(4): self.play(B.to("pulse", 1.), B.to("learned", .4 + .2 * i), run_time=.16); self.play(B.to("pulse", 0.), run_time=.32)
        self.on("a1", "60", d=-.35); self.play(FadeOut(B), run_time=.15); B.set(more=1., learned=1., right=.02); self.play(FadeIn(B), run_time=.25); p = plate("60%", 0, 0, 150, GOLD, GOLD); self.go(FadeIn(p, scale=1.2), t=.35); self.on("a1", "sums", d=0.); so = source("Nanda et al. 2023"); A_.set(r=14000., now=0., a=.45); self.swap([B, p], [A_, ax, so], t=.35); self.play(A_.to("now", 14000., rate_func=linear), run_time=.7); l3, l6 = big("30%", 5.2, .3, 70, GOLD), big("60%", -3.6, .3, 70); nw = big("no wait", -2.9, -1.1, 90); self.go(FadeIn(l3), FadeIn(l6), FadeIn(nw), t=.25)
        self.until(self.T["a1"] + 14.0); G = Painted(pages, q=0.); self.swap([A_, ax, so, l3, l6, nw], [G], t=.45); on = plate("about once", 0, 0, 110, GOLD, GOLD); self.on("a1", "once", d=-.35); self.go(FadeIn(on), t=.35)
        # ---- rings in language models
        self.until(self.T["b1"] - .15); C = Painted(coil, n=0., top=0., gold=0., hands=0., a=1.); self.swap([G, on], [C, so := source("Kantamneni and Tegmark 2025")], t=.45); self.play(C.to("n", 1., rate_func=linear), run_time=3.4); t3 = VGroup(big("three", -5.55, .75, 48), big("models", -5.55, -.1, 48)); self.on("b1", "3", d=-.2); self.go(FadeIn(t3), t=.3); self.on("b1", "10", d=-.2); tt = VGroup(big("ten steps", 5.35, .75, 46), big("to a turn", 5.35, 0, 46)); self.go(FadeIn(tt), t=.3); self.on("b1", "last", d=-.4); self.play(C.to("gold", 1.), run_time=.6); self.on("b1", "they", 0, d=-.2); self.play(FadeOut(t3), FadeOut(tt), run_time=.25); self.play(C.to("top", 1.), run_time=1.2); self.play(C.to("hands", 1.), C.to("gold", 0.), run_time=.4); self.on("b1", "how", d=-.2); qq = big("?", 5.2, 0, 260, GOLD); self.go(FadeIn(qq, scale=1.2), t=.4)
        # ---- the great clock
        self.until(self.T["c1"] - .2); F = Painted(finale, x=0., h=0., waves=1., up=1., g=0., push=0.); self.swap([C, qq, so, tg], [F, tg := tag("computed, not trained")], t=.5); l = VGroup(big("17", -5.5, .85, 84), big("+ 105", -5.5, -.35, 60)); self.on("c1", "17", d=-.2); self.play(FadeIn(l), F.to("h", 17.), run_time=.5); self.play(F.to("h", 122.), run_time=self.left("c1", "9", d=0.)); F.set(h=9.); n9 = big("= 9", 5.3, .3, 110, GOLD); self.play(F.to("g", .35), FadeIn(n9), run_time=.4); self.on("c1", "own", d=-.1)
        for i in range(2, 6): self.play(F.to("waves", float(i)), run_time=.42); self.wait(.14)
        self.play(F.to("g", 1.), run_time=.4)
        # ---- pushed
        self.on("d1", "but", d=-.1); self.play(FadeOut(l), FadeOut(n9), F.to("push", .0), run_time=.3); self.on("d1", "push", d=-.35); self.play(F.to("push", 1.), run_time=.3); w = big("push", -5.45, .3, 70); self.play(FadeIn(w), F.to("h", 23.), run_time=1.0); self.on("d1", "talking", d=-.3); pl2 = VGroup(RoundedRectangle(width=2.6, height=2.0, corner_radius=.4, stroke_color=GOLD, stroke_width=3, fill_color=PANEL, fill_opacity=.95).move_to([5.25, .1, 0]).set_z_index(20), big("…", 5.25, .7, 170, GOLD, 24)); self.go(FadeIn(pl2, scale=.8), t=.35); self.play(F.to("h", 33.), run_time=1.4); self.until(self.T["d1"] + 9.9); pn, nx = nextcard("Steering a Model from Inside"); self.play(FadeOut(w), FadeOut(pl2), FadeOut(tg), F.to("push", 0.), run_time=.3); self.go(FadeIn(pn), FadeIn(nx), t=.5); self.finish(END)
