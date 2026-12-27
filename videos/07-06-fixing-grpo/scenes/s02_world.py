"""7.6, scene 2: a little world in which length can't matter, and the wall of strips that grows all the same."""
from kit import *

T = dict(a1=0.5, b1=13.9, c1=32.1, d1=45.7, e1=57.6)
END = 70.9
MUSIC = [(0, .4), (14, .5), (30, .4), (42, .15), (46, .3), (50, .9), (58, .5)]
_r = np.random.default_rng(8); PILE = np.array([.9, 2.6, 1.2, 9.0, 1.7, 7.4, 2.1, 10.6, 1.0, 8.2, 2.9, 6.6]); EASY = PILE < 3.5


def pile(m, c, v):
    """The wrong answers. k: the easy ones turn gold and leave. close: the others close ranks."""
    a = v["a"]; rows = np.arange(len(PILE)); to = np.cumsum(~EASY) - 1; n = (~EASY).sum()
    for i, L in enumerate(PILE):
        y0 = 2.55 - .46 * i; y1 = 1.75 - .92 * to[i]; f = clip01(v["k"] * 1.8 - .8 * i / len(PILE)); x = -6.0
        if EASY[i]:
            out = sm(.45, 1, f); col = mixed(rgb("#E4405A"), rgb(COIN), sm(0, .4, f)); glow(c, x + L / 2 + 14 * out, y0, L * .8, GOLD, .4 * sm(0, .4, f) * a); box(c, x + L / 2 + 14 * out, y0, L, .36, .08, col, a)
        else: y = y0 + (y1 - y0) * v["close"]; h = .36 + .30 * v["close"]; g = 1 + .02 * v["close"] + .14 * v["more"]; box(c, x + L * g / 2, y, L * g, h, .08, "#E4405A", a); box(c, x + L * g - .30, y, .4 * h, .4 * h, .03, BG, .85 * a)


UU, X0 = .74, -6.2
def toy(m, c, v):
    """A model writes line by line. n: lines so far. fork: the two ways after a line. hue: 0 white, 1 gold and red. two: the second answer. bars: the two chances of stopping"""
    a = v["a"]; n = v["n"]; y = mixed(.9, 2.0, v["two"]); strip(c, X0, y, n, UU, .95, .5, v["hue"], True, a, stop=v["end"])
    if v["two"] > .01: strip(c, X0, .35, v["n2"], UU, .95, .5, v["hue"], False, a * v["two"], stop=v["end"])
    x = X0 + n * UU + .1; f = v["fork"] * a
    if f > .01:
        ink(c, INK, f); arrow(c, (x + .1, y + .15), (x + 1.25, y + 1.05), .10 + .06 * v["go"], INK, f * (.5 + .5 * v["go"])); arrow(c, (x + .1, y - .15), (x + 1.25, y - 1.05), .10 + .06 * v["st"], INK, f * (.5 + .5 * v["st"]))
        light(c, x, y, .10, INK, f)
    if v["bars"] > .01:
        for X, ok in ((-3.4, 1), (3.4, 0)): box(c, X, -2.75, 4.6, .62, .10, "#232838", v["bars"] * a, EDGE, .03); rect(c, X - 2.3 + .05, -3.01, 4.5 * .10 * v["bars"], .52, INK, v["bars"] * a)


def coins(m, c, v):
    """Eight answers and a coin for each, thrown before the first line is written."""
    a = v["a"]; good = [1, 0, 0, 1, 1, 0, 1, 0]; L = [5, 12, 3, 9, 14, 7, 4, 10]
    for i in range(8):
        y = 2.15 - .74 * i; t = clip01(v["k"] * 2 - i / 8); d = sm(0, 1, t); f = sm(.7, 1., t); spin = np.cos(9 * t * np.pi) if t < 1 else 1.; coin(c, -5.9, y + 5 * (1 - d) + .0, .29, a * (t > 0), spin); col = mixed(WHITE, rgb(COIN if good[i] else "#E4405A"), f)
        n = L[i] * v["w"] + (v["more"] * (3 if i % 2 else 5))
        for j in range(int(np.ceil(n))): q = min(1., n - j); box(c, -5.1 + (j + .5) * .52, y, .46 * q, .52, .06, col, .92 * a * (.35 if j >= L[i] else 1))
        if f > .5: (tick if good[i] else cross)(c, 6.25, y + (.05 if good[i] else 0), .20, f * a, .08)


CX = (-4.5, 0., 4.5)
def suspects(m, c, v):
    """Three cards: a hard climb, the checker, the rule's division. n: how many are there. h, c: the crosses over the first two. win: the third one lights up"""
    a = v["a"]
    for i, x in enumerate(CX):
        k = sm(0, 1, clip01(v["n"] - i)); out = (v["h"], v["c"], 0)[i]; w = v["win"] * (i == 2); y = -.35 - .6 * (1 - k); q = a * k * (1 - .62 * out)
        if q < .01: continue
        if w > .01: glow(c, x, y, 4.2, GOLD, .42 * w * a)
        box(c, x, y, 4.1, 5.0, .22, "#171C29", q, mixed(rgb("#6B7388"), rgb(COIN), w), .05 + .04 * w)
        if i == 0:
            P = [(-1.6, -.95), (-.75, .55), (-.40, .20), (.45, 1.75), (.85, .95), (1.6, -.95)]; g = cairo.LinearGradient(0, y + 1.8, 0, y - .9); g.add_color_stop_rgba(0, *rgb("#B9C0D0"), q); g.add_color_stop_rgba(1, *rgb("#3A4256"), q); c.set_source(g); c.move_to(x + P[0][0], y + P[0][1]); [c.line_to(x + p, y + r) for p, r in P[1:]]; c.close_path(); c.fill()
            stroke(c, [(x + .45, y + 1.72), (x + .45, y + 2.2)], .06, INK, q); ink(c, "#E4405A", q); c.move_to(x + .45, y + 2.2); c.line_to(x + .95, y + 2.05); c.line_to(x + .45, y + 1.88); c.close_path(); c.fill()
        elif i == 1: calculator(c, x, y + .60, 2.7, 0., q)
        else: box(c, x, y + .62, 2.0, .20, .10, mixed(rgb("#FF8C97"), rgb(COIN), w), q); [disc(c, x, y + .62 + s * .72, .24, mixed(rgb("#FF8C97"), rgb(COIN), w), q) for s in (-1, 1)]
        if out > .01:
            for s, t in ((1, clip01(2 * out)), (-1, clip01(2 * out - 1))):
                if t > .02: p = (x - 1.7, y + .45 + s * 1.7); stroke(c, [p, (p[0] + 3.4 * t, p[1] - s * 3.4 * t)], .17, WRONG, a)


class World(VoiceScene):
    T, sid = T, "s02_world"
    def construct(self):
        P = Painted(pile, live=False, a=1., k=0., close=0., more=0.); h = label("wrong answers", -3.6, 3.15, 50, REDDISH, "BOLD"); self.play(FadeIn(P), FadeIn(h), run_time=.4); tg = tag(); self.go(FadeIn(tg), t=.3)
        self.on("a1", "easy", d=-.2); self.play(P.to("k", 1., rate_func=linear), run_time=1.7); self.on("a1", "left", d=-.3); self.play(P.to("close", 1.), run_time=.8); self.on("a1", "hard", d=-.2); s1 = plate("suspect: the hard ones take longer", 1.9, 3.18, 42, INK, WRONG); self.play(FadeOut(h, shift=LEFT), FadeIn(s1, shift=LEFT * .3), run_time=.4)
        self.on("a1", "take", d=-.1); self.play(P.to("more", 1.), run_time=1.6)
        self.on("a1", "build", d=-.4); Y = Painted(toy, live=False, a=0., n=0., n2=0., fork=0., go=0., st=0., hue=0., two=0., end=0., bars=0.); self.add(Y); self.play(P.to("a", 0.), FadeOut(s1), Y.to("a", 1.), run_time=.5); self.remove(P); w = title("a little world", y=-1.3, size=100); self.play(FadeIn(w, scale=.9), run_time=.4); self.play(Y.to("n", 16., rate_func=linear), run_time=self.left("b1", d=-.1)); self.play(FadeOut(w), Y.to("n", 0.), run_time=.35)
        # ---- line by line
        self.play(Y.to("n", 6., rate_func=linear), run_time=max(1.4, self.left("b1", "stands", d=-.4))); e = label("one line = one token", -1.0, -1.2, 60, INK, "BOLD"); self.on("b1", "stands", d=-.3); self.go(FadeIn(e), t=.4); self.on("b1", "after", d=-.1); self.play(FadeOut(e), Y.to("n", 7.), Y.to("fork", 1.), run_time=.5); x = X0 + 7 * UU + 1.55; go = typed(["go on"], x, 1.85, 56, .5, INK, "BOLD"); st = typed(["stop"], x, -.50, 56, .5, INK, "BOLD"); self.go(FadeIn(go), FadeIn(st), t=.3)
        self.on("b1", "stops", d=-.15); self.play(Y.to("st", 1.), swell(st), run_time=.45); self.on("b1", "goes", d=-.15); self.play(Y.to("st", 0.), Y.to("go", 1.), swell(go), run_time=.45)
        self.on("b1", "sometimes", d=-.25); self.play(Y.to("fork", 0.), FadeOut(go), FadeOut(st), Y.to("end", 1.), Y.to("two", 1.), Y.to("n2", 11.), run_time=.6); t1 = label("on the right track", 2.35, 1.83, 54, COIN, "BOLD"); t2 = label("lost", 3.35, .18, 54, REDDISH, "BOLD"); self.on("b1", "right", d=-.2); self.play(Y.to("hue", 1.), FadeIn(t1), run_time=.4); self.on("b1", "lost", d=-.15); self.go(FadeIn(t2), t=.35)
        self.on("b1", "2", d=-.3); b = VGroup(label("chance to stop, on track", -3.4, -1.98, 40, COIN), label("chance to stop, lost", 3.4, -1.98, 40, REDDISH)); v = VGroup(*[label("1 in 10", X + .55, -2.92, 40, INK, "BOLD") for X in (-3.4, 3.4)]); self.play(Y.to("bars", 1.), run_time=.4); self.on("b1", "how", d=0.); self.go(FadeIn(b[0]), FadeIn(v[0]), t=.4); self.on("b1", "how", 1, d=0.); self.go(FadeIn(b[1]), FadeIn(v[1]), t=.4)
        # ---- the coin decides
        self.on("c1", d=-.1); C = Painted(coins, live=False, a=0., k=0., w=0., more=0.); self.add(C); self.play(Y.to("a", 0.), C.to("a", 1.), *[FadeOut(m) for m in (t1, t2, b, v)], run_time=.4); self.remove(Y); hh = label("a coin decides: right or wrong", 0, 3.05, 54, INK, "BOLD"); self.go(FadeIn(hh), t=.3); self.play(C.to("k", 1., rate_func=linear), run_time=1.6); self.play(C.to("w", 1., rate_func=linear), run_time=self.left("c1", "another", d=-.1)); self.play(C.to("more", 1.), run_time=.6); h2 = label("more lines change nothing", 0, 3.05, 54, INK, "BOLD"); self.play(FadeOut(hh), FadeIn(h2), run_time=.35)
        self.on("c1", "now", d=-.2); W = Wall(a=0.); g = W.ruler(); self.add(W); l1 = typed(["on the right track"], -6.55, 3.08, 44, .5, COIN, "BOLD"); l2 = typed(["lost"], -6.55, .64, 44, .5, REDDISH, "BOLD"); self.play(C.to("a", 0.), FadeOut(h2), W.to("a", 1.), run_time=.5); self.remove(C); self.add(g); self.go(FadeIn(l1), FadeIn(l2), t=.35); ln = label("lines", -6.05, -3.33, 32, SOFT); self.play(FadeIn(ln), run_time=.3)
        self.on("c1", "should", d=-.1); q = VGroup(RoundedRectangle(width=7.4, height=1.9, corner_radius=.2, stroke_color=GOLD, stroke_width=3, fill_color=PANEL, fill_opacity=.95), label("longer? shorter?", 0, -.2, 58, GOLD, "BOLD")).set_z_index(22).move_to([2.2, -.6, 0]); self.go(FadeIn(q, scale=.95), t=.4); self.play(W.to("drift", 5., rate_func=linear), run_time=max(.5, self.real(self.T["d1"]) - self.renderer.time - .1))
        # ---- the key shot
        n0 = label("nothing?", 2.2, -.85, 74, GOLD, "BOLD").set_z_index(23); self.play(FadeOut(q[1]), FadeIn(n0), run_time=.3); self.on("d1", "yet", d=-.3); self.play(FadeOut(q[0]), FadeOut(n0), W.to("drift", 0.), run_time=.4); cl = label("after 400 groups", 4.2, 3.05, 44, INK, "BOLD"); self.play(W.to("t", 400., rate_func=rate_functions.ease_in_out_sine), FadeIn(cl), run_time=self.left("d1", "while", d=-.1, least=3.)); a1 = plate("10 → 273 lines", 2.0, -1.05, 92, INK, REDDISH); self.go(FadeIn(a1, scale=.95), t=.4); self.on("d1", "single", d=-.2); a2 = plate("10 → 1 line", 2.0, 1.72, 92, INK, COIN); self.go(FadeIn(a2, scale=.95), t=.35)
        # ---- the suspects
        self.on("e1", d=-.1); R = Painted(lambda m, c, v: bundle(c, real("right answers", OLD, v["g"]), -5.9, .45, .0118, 1.9, 5, True, v["a"], loud=.9), live=False, a=0., g=0.); self.add(R); rl = typed(["the real run, right answers"], -5.9, 2.85, 46, .5, COIN, "BOLD"); src = source("Liu et al. 2025, Figure 5"); self.play(*[FadeOut(m) for m in (a1, a2, cl, l1, l2, g, ln, tg)], W.to("a", 0.), R.to("a", 1.), FadeIn(rl), FadeIn(src), run_time=.45); self.remove(W); self.play(R.to("g", 144.), run_time=2.2); rr = label("154 → 445 tokens", 4.1, 1.2, 42, COIN, "BOLD"); self.go(FadeIn(rr), t=.35)
        self.on("e1", "in", 1, d=-.1); S = Painted(suspects, live=False, a=0., n=0., h=0., c=0., win=0.); self.add(S); N = VGroup(*[label(s, x, -2.5, 38, INK, "BOLD") for s, x in zip(("hard problems", "the checker", "the rule"), CX)]); hw = label("in our little world", 0, 2.9, 60, INK, "BOLD"); t2 = tag()
        self.play(R.to("a", 0.), S.to("a", 1.), S.to("n", 3., rate_func=linear), *[FadeOut(q) for q in (rl, rr, src)], FadeIn(hw), FadeIn(t2), LaggedStart(*[FadeIn(s) for s in N], lag_ratio=.4), run_time=.9); self.remove(R)
        self.on("e1", "no", d=-.1); self.play(S.to("h", 1.), N[0].animate.set_opacity(.40), run_time=.5); self.on("e1", "never", d=-.1); self.play(S.to("c", 1.), N[1].animate.set_opacity(.40), run_time=.5)
        self.on("e1", "rule", d=-.4); self.play(S.to("win", 1.), N[2].animate.set_color(COIN).scale(1.12), run_time=.5); self.finish(END)
