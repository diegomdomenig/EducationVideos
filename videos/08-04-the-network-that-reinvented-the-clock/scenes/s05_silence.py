"""8.4, scene 5: what happened while nothing seemed to happen. The waves are taken out at earlier and later stages, then the crib sheet is lifted off. Curves and tables are drawn after Figure 7 of the paper."""
from kit import *

T = dict(a1=0.4, b1=13.2, c1=24.2, d1=39.0, e1=55.6, f1=68.2)
END = 79.3
MUSIC = [(0, .35), (13, .4), (24, .5), (30, .7), (39, .45), (56, .5), (69, .75), (76, .4)]


def quiet(m, c, v):
    axes(c); curve(c, RX, RY, old_sums, 14000, INK, .10, .85); curve(c, RX, RY, new_sums, 14000, GOLD, .12, .85); a = v["band"]
    if a > .01: x0, x1 = RX(1400), RX(9300); g = cairo.LinearGradient(x0, 0, x1, 0); [g.add_color_stop_rgba(q, *rgb("#8FA2D8"), z * a) for q, z in ((0, .05), (.5, .30), (1, .05))]; c.set_source(g); c.rectangle(x0, RY(0), x1 - x0, RY(1) - RY(0)); c.fill()
    if v["mark"] > .01: r = v["r"]; x = RX(r); stroke(c, [(x, RY(0) - .1), (x, RY(1) + .3)], .06, INK, v["mark"]); disc(c, x, RY(1), .15, INK, v["mark"]); disc(c, x, RY(new_sums(r)), .15, GOLD, v["mark"])
TX, TS, TA, TB = 3.45, 6.35, -6.55, -.75
def out(m, c, v):
    """The waves are lifted out of the network, and only the sums it was shown are asked."""
    tangle(c, TA, TB, 0, 2.55, 0., v["grey"], m.time); u = v["lift"]
    if u < .99: tangle(c, TA, TB, 3.0 * u, 2.55 * (1 - .5 * u), v["gold"], 0., m.time, a=1 - sm(.55, 1, u))
    table(c, TX, 0, TS, 1., 1., 1., 0., 0., lost=v["lost"])
def only(m, c, v): tangle(c, TA, TB, 0, 2.55, 1., 0., m.time); (tangle(c, TA, TB, 0, 2.55, 0., .62 * (1 - .0 * v["lift"]), m.time, v["lift"], a=1 - v["lift"]) if v["lift"] < .99 else None); table(c, TX, 0, TS, 1., 1., 1., 1., v["right"])
_g = np.random.default_rng(3); HEAP = _g.uniform(.35, 1., (34, 46)); GONE = _g.random((34, 46))
def scales(m, c, v):
    """Thousands of weights on one side, five waves on the other. kept: how much of the heap is left. beat: the little shrinking after every step."""
    tilt = v["tilt"] * .20 + .012 * np.sin(1.3 * m.time); px, py = 0, 2.05; L = 3.9; b = 1 - .07 * v["beat"]; ends = [(px - L * np.cos(tilt), py - L * np.sin(tilt)), (px + L * np.cos(tilt), py + L * np.sin(tilt))]
    glow(c, 0, 0, 7, "#5A6B96", .16); stroke(c, [(0, -3.6), (0, py)], .16, "#6E7891"); stroke(c, [(-1.3, -3.6), (1.3, -3.6)], .2, "#6E7891"); stroke(c, ends, .14, "#C9D0E0"); disc(c, px, py, .2, "#F5F5F5")
    for i, (x, y) in enumerate(ends):
        w, d = 2.55, 3.6; [stroke(c, [(x, y), (x + s * w, y - d)], .03, "#8A93A8") for s in (-1, 1)]; stroke(c, [(x - w, y - d), (x + w, y - d)], .13, "#C9D0E0")
        if i == 0:
            q = .092 * b; n = 34
            for r in range(34):
                for k in range(46):
                    if GONE[r, k] < v["kept"]: rect(c, x + (k - 22.5) * .1 * b - q * .42, y - d + .11 + r * .0755 * b, q * .84, .06 * b, mix(rgb("#4A5368"), rgb("#D5DAE6"), HEAP[r, k]))
        else:
            s = np.linspace(-1, 1, 90); h = b * (.7 + .3 * v["strong"])
            for j, k in enumerate((1.5, 2.5, 3.5, 4.5, 5.5)): p = np.c_[x + 2.1 * b * s, y - d + .42 + .40 * j * h + .15 * h * np.sin(np.pi * k * s + 1.5 * m.time + j)]; stroke(c, p, .20, GOLD, .18); stroke(c, p, .055 + .03 * v["strong"], GOLD)
def other(m, c, v):
    a = v["flat"]; axes(c, .9 * max(a, v["leap"]))
    if a > .01: curve(c, RX, RY, old_sums, v["r1"], INK, .10, a); fn = lambda r: .02 + .012 * np.sin(np.asarray(r) / 700) * np.clip(np.asarray(r) / 3000, 0, 1); curve(c, RX, RY, fn, v["r1"], WRONG, .12, a); tip(c, v["r1"], fn, WRONG, a)
    b = v["leap"]
    if b > .01: w = lambda r: .06 + .80 * (np.asarray(r) / 14000) ** 1.15; curve(c, RX, RY, w, v["r2"], "#AEB7CA", .20, b); curve(c, RX, RY, lambda r: new_sums(r, 7200, 330), v["r2"], GOLD, .12, b); tip(c, v["r2"], lambda r: new_sums(r, 7200, 330), GOLD, b)
def inside(m, c, v):
    """The leap seen from outside, and five waves getting stronger underneath it all along."""
    axes(c, .8); r = v["r"]; q = np.linspace(1000, max(1010, r), 240); X = RX(q); up = np.clip((q - 1000) / 9000, 0, 1) ** 1.1
    for i, k in enumerate((5, 7, 8, 9, 11)): p = np.c_[X, RY(.50) + up * .85 * (i - 2) * .95 + up * .30 * np.sin(k * (X + 6) - 1.2 * m.time + i)]; stroke(c, p, .22, GOLD, .13 * v["in"]); stroke(c, p, .06, GOLD, .85 * v["in"])
    curve(c, RX, RY, new_sums, r, INK, .12); tip(c, r, new_sums, INK)
def which(m, c, v): comb(c, 1., v["gold"], t=m.time, restless=.17)
RAW = np.array([1.1, -.7, .5, 2.3, .2, -1.2, 1.5, -.4, .8]); CHANCE = np.exp(RAW) / np.exp(RAW).sum()
def chances(m, c, v):
    """Nine scores, some of them below zero, turn into chances, which are never below zero and add up to one."""
    k = v["k"]; y0 = mix(-.9, -2.3, k); stroke(c, [(-6.4, y0), (6.4, y0)], .035, "#AEB7CA")
    for i in range(9): h = mix(RAW[i] * 1.25, CHANCE[i] * 9.2, k); x = -5.6 + 1.4 * i; g = i == 3; (glow(c, x, y0 + h, 1.1, GOLD, .7 * k) if g else None); rect(c, x - .45, min(y0, y0 + h), .9, abs(h), mix(mix(rgb("#8A93A8"), rgb("#F5F5F5"), k), rgb(GOLD), k if g else 0))


class Silence(VoiceScene):
    T, sid = T, "s05_silence"
    def construct(self):
        Q = Painted(quiet, band=0., r=11800., mark=0.); ax = ticks(); so = source("illustration, after Nanda et al. 2023, Figure 7"); self.go(FadeIn(Q), FadeIn(ax), FadeIn(so), t=.35); la, lb = big("sums it was shown", -2.4, 3.05, 50), big("new sums", 5.1, .8, 44, GOLD); self.go(FadeIn(la), FadeIn(lb), t=.3); self.on("a1", "thousands", d=-.3); self.play(Q.to("band", 1.), run_time=.7); q = big("?", -1.4, .1, 230); self.go(FadeIn(q), t=.4); self.on("a1", "now", d=-.1); self.play(FadeOut(q), FadeOut(lb), Q.to("mark", 1.), run_time=.3); self.on("a1", "go", d=-.2); self.play(Q.to("r", 1400.), run_time=self.left("a1", "training", d=.2))
        # ---- waves out
        self.on("a1", "take", d=-.4); O = Painted(out, gold=.35, grey=1., lift=0., lost=0.); self.swap([Q, ax, la], [O], t=.45); wv = plate("waves out", -3.65, 3.42, 42, GOLD, GOLD); self.play(O.to("lift", 1.), FadeIn(wv), run_time=1.); rd = ValueTracker(1400.); cnt = live(lambda: f"{int(rd.get_value() / 100) * 100:,} rounds", -3.65, -3.5, 50, INK, all=[f"{k:,} rounds" for k in range(1400, 9100, 100)]); self.on("b1", "1", d=-.4); self.go(FadeIn(cnt), t=.3); self.play(O.to("lost", .03), run_time=.9); self.on("b1", "from", 0, d=0.); self.play(rd.animate(rate_func=linear).set_value(9000.), O.to("lost", .88, rate_func=linear), O.to("grey", .55, rate_func=linear), run_time=self.left("b1", "score", d=.25))
        self.on("b1", "network", d=-.2); self.play(FadeOut(wv), run_time=.15); O.set(gold=1.); self.play(O.to("lift", 0.), O.to("lost", 0.), run_time=.35); self.play(O.to("gold", .3), O.to("grey", 1.), rd.animate.set_value(1400.), run_time=.35); self.play(O.to("gold", 1.), O.to("grey", .55), rd.animate.set_value(9000.), run_time=self.left("b1", "waves", d=.5))
        # ---- the crib sheet off, and on again
        self.until(self.T["c1"] - .1); N = Painted(only, lift=0., right=.12); self.play(FadeOut(cnt), run_time=.2); self.remove(O); self.add(N); r95 = big("about 9,500 rounds", -3.65, -3.25, 42, SOFT); wh = plate("the whole network", -3.65, 3.42, 42); ow = plate("only the waves", -3.65, 3.42, 42, GOLD, GOLD); self.go(FadeIn(wh), t=.25); self.on("c1", "nothing", d=-.2); self.play(FadeOut(wh), run_time=.15); self.play(N.to("lift", 1.), FadeIn(ow), run_time=1.); self.on("c1", "9", d=-.2); self.go(FadeIn(r95), t=.3); self.on("c1", "those", d=-.1); self.play(N.to("right", .985), run_time=1.4); self.on("c1", "whole", d=-.3); self.play(FadeOut(ow), run_time=.15); self.play(FadeIn(wh), N.to("lift", 0.), run_time=.6); self.play(N.to("right", .12), run_time=.6)
        self.on("c1", "answer", d=-.1); self.play(FadeOut(wh), run_time=.12); self.play(N.to("lift", 1.), N.to("right", .985), FadeIn(ow), run_time=.7); self.on("c1", "remains", d=0.); self.play(FadeOut(ow), run_time=.12); self.play(FadeIn(wh), N.to("lift", 0.), N.to("right", .12), run_time=1.1)
        # ---- weight decay
        self.until(self.T["d1"] - .25); W = Painted(scales, tilt=0., kept=1., beat=0., strong=0.); self.swap([N, wh, r95, so], [W, so := source("illustration, after Nanda et al. 2023")], t=.5); w = big("weight decay", 0, 3.45, 60); self.on("d1", "weight", d=-.2); self.go(FadeIn(w), t=.3); self.on("d1", "every", 0, d=-.2)
        for _ in range(3): self.play(W.to("beat", 1.), run_time=.28); self.play(W.to("beat", .35), run_time=.36)
        self.on("d1", "thousands", d=-.1); self.play(W.to("tilt", 1.), W.to("beat", 0.), run_time=1.1); hl = big("thousands of answers", -3.75, -2.95, 40); hr = big("five waves", 3.75, -2.95, 40, GOLD); self.go(FadeIn(hl), t=.3); self.on("d1", "5", d=-.2); self.go(FadeIn(hr), t=.3); self.on("d1", "favors", d=-.2); self.play(W.to("strong", 1.), W.to("kept", .82), run_time=1.5); self.on("d1", "clears", d=-.4); self.play(FadeOut(hl), W.to("kept", 0.), W.to("tilt", -.35), run_time=1.2)
        # ---- another road
        self.until(self.T["e1"] - .2); Z = Painted(other, flat=1., leap=0., r1=0., r2=0.); self.swap([W, w, hr], [Z, ax], t=.4); self.play(Z.to("r1", 14000., rate_func=linear), run_time=self.left("e1", "got", d=0.)); n = big("no pressure on the weights", .5, .1, 54, INK); self.play(FadeIn(n), run_time=.3); self.on("e1", "a", 0, d=-.1); self.play(FadeOut(n), Z.to("flat", 0.), FadeOut(so), FadeOut(ax), run_time=.35); self.go(FadeIn(so := source("illustration, after Prieto et al. 2025")), t=.3); B = Painted(chances, k=0.); s = big("scores", -3.6, 3.0, 96, SOFT); t = big("chances", -3.6, 3.0, 96); self.go(FadeIn(B), FadeIn(s), t=.35); self.on("e1", "become", d=-.2); self.play(FadeOut(s), B.to("k", .15), run_time=.2); self.play(B.to("k", 1.), FadeIn(t), run_time=.7); self.on("e1", "and", d=-.35); self.play(*[FadeOut(z) for z in (B, t)], run_time=.2); Z.set(leap=1.); self.play(FadeIn(ax), run_time=.15); self.play(Z.to("r2", 14000., rate_func=linear), run_time=self.left("e1", "growing", d=.2)); gw = big("size of the weights", -2.0, .2, 46, SOFT); self.go(FadeIn(gw), t=.3)
        # ---- outside and inside
        I = Painted(inside, r=0., **{"in": 0.}); self.until(self.T["f1"] - .25); self.swap([Z, gw, so], [I, so := source("illustration")], t=.4); self.play(I.to("r", 14000., rate_func=linear), run_time=1.4); self.on("f1", "had", d=-.2); self.play(I.to("in", 1.), run_time=.8); wi = plate("inside", -3.9, 1.6, 60, GOLD, GOLD); self.go(FadeIn(wi), t=.3); self.on("f1", "but", d=0.); K = Painted(which, gold=0.); self.swap([I, wi, ax], [K], t=.45); q = big("which five?", 0, 3.1, 90); self.on("f1", "which", d=-.2); self.play(FadeIn(q), K.to("gold", .06), run_time=.3); self.play(K.to("gold", .28), run_time=self.left("f1", "finished", d=-.3)); self.play(K.to("gold", 1.), run_time=.8); self.finish(END)
