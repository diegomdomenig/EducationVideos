"""8.3, scene 8: the answer key. Korznikov et al. 2026: 3,200 arrows in 100 numbers, about twenty at a time, common and rare; all four recipes rebuild 71%, the best finds 43% of the arrows, the others 7 to 9%. A hundred directions don't fit on a screen: the arrows are drawn flat, each in a place of its own, and the clouds by chance; the shares of lit arrows are the paper's."""
from kit import *

T = dict(a1=0.4, b1=17.1, c1=23.5, d1=34.0, e1=41.7)
END = 57.8
MUSIC = [(0, .5), (9, .8), (16, .5), (20, .7), (23, .1), (26, .3), (33, .4), (38, .7), (50, .6), (60, .8), (64, .6)]
_q = np.random.default_rng(100); M = 3200; TH = _q.uniform(0, 2 * np.pi, M); DIR = np.c_[np.cos(TH), np.sin(TH)]; PLACE = _q.permutation(M); WAKE = _q.random((60, M)); OFT = np.linspace(1, 0, M)
COME = _q.permutation(M); CUTS = ((1600, M, .075, "#66749E"), (500, 1600, .13, "#8E9CC4"), (0, 500, .24, "#D3DCF2"))      # from rare and thin to common and thick
def field(c, X, Y, W, nx, share, a=1., lost=0., n=1., few=None, fat=1.):
    """All 3,200 arrows, each in its own small place, common ones thick, rare ones thin. share: how many are lit, beginning with the common ones. lost: the rare ones turn red. few: these few, large."""
    ny = M // nx; s = W / nx; P = np.c_[X - W / 2 + (PLACE % nx + .5) * s, Y + s * ny / 2 - (PLACE // nx + .5) * s]; cut = int(round(share * M)); ids = np.arange(M); ids = ids[COME < n * M]; glow(c, X, Y, .75 * W, "#3E5588", .55 * a)
    def draw(i, w, col, al):
        if al < .01 or not len(i): return
        ink(c, col, al); c.set_line_width(w * s * fat); c.set_line_cap(cairo.LINE_CAP_BUTT); d, p = DIR[i] * s, P[i]; e = np.c_[-d[:, 1], d[:, 0]]
        for q0, q1 in zip(p - .43 * d, p + .22 * d): c.move_to(*q0); c.line_to(*q1)
        c.stroke(); h = (.13 + .8 * w) * fat
        for t, l, r in zip(p + .46 * d, p + .10 * d + h * e, p + .10 * d - h * e): c.move_to(*t); c.line_to(*l); c.line_to(*r); c.close_path()
        c.fill(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lo, hi, w, col in CUTS: q = ids[(ids >= lo) & (ids < hi)]; draw(q[q >= cut], w, mix(rgb(col), rgb(WRONG), .85 * lost), a * (1. if few is None else .6)); draw(q[q < cut], w, GOLD, a)
    if few is not None:
        for i in few: glow(c, *P[i], .7, GOLD, .7 * a); arrow(c, P[i] - DIR[i] * .42, P[i] + DIR[i] * .48, .045 + .11 * OFT[i], GOLD, a, .16 + .20 * OFT[i], .8)
def many(m, c, v):
    """n: how many arrows are in place; few: about twenty at a time, another twenty every .8 s."""
    k = int(m.time / .8); w = WAKE[k % 60] * (1.7 - 1.2 * OFT); field(c, 0, 0, 14.2, 80, 0, 1, 0, v["n"], np.argsort(w)[:20] if v["few"] > .5 else None)
P0, W0 = star(.1); KEEP = COUNT > 0; P0, W0 = P0[KEEP], W0[KEEP]
def ours(m, c, v):
    ground(c, 0, -.35, 3.15); dots(m, c, [(np.array([0, -.35]) + 3.15 * P0, "#DDE3F0", .55 * W0)], r=.029, halo=.8)
    if v["thin"] > .01:
        r = np.random.default_rng(6)
        for i in range(46): t = r.uniform(0, 360); q = toward(t) * r.uniform(.45, .95) * 3.15; dashed(c, (0, -.35), (q[0], q[1] - .35), .035, "#9AA6C0", .75 * clip(v["thin"] * 46 - i), .10)
    for i in range(5):
        z = clip(v["k"] * 5 - i)
        if z > .01: blaze(c, 0, -.35, 3.15, 72 * i, GOLD, z, .045, z, .8)
CL = _q.normal(0, 1, (7000, 2)) @ np.array([[2.3, .35], [-.5, 1.15]]) * (1 + .35 * _q.normal(0, 1, (7000, 1))); OFF = _q.normal(0, 1, (7000, 2)) * .40; RISE = _q.random(7000)
def copy(m, c, v):
    """The cloud, white, and the rebuilt one, gold, settling over it. on 0..1. hed: the true arrows underneath."""
    if v["hed"] > .01: field(c, 0, 0, 14.2, 80, v["share"], v["hed"], v["lost"])
    z = v["on"]; a = v["a"]
    if a > .01:
        gr = [(CL, "#DDE3F0", .50 * a * np.ones(7000))]
        if z > .01: k = np.clip(z * 1.6 - RISE * .6, 0, 1); k = k * k * (3 - 2 * k); gr.append((CL * .92 + OFF + np.c_[np.zeros(7000), (1 - k) * 6.5], GOLD, .60 * a * (k > 0)))
        dots(m, c, gr, r=.030, halo=.9)
FOURX = (-5.2, -1.73, 1.73, 5.2); FOUND = (.43, .09, .08, .07)
_f = np.random.default_rng(64); FT, FP = _f.uniform(0, 2 * np.pi, 120), _f.permutation(120)
def handful(c, X, Y, share, a):
    """120 arrows standing for the 3,200, ten in a row, thick for common. share: how many are lit, beginning with the common ones."""
    for i in range(120): p = np.array([X - 1.49 + .331 * (FP[i] % 10), Y + 1.82 - .331 * (FP[i] // 10)]); d = np.array([np.cos(FT[i]), np.sin(FT[i])]); k = 1 - i / 119; lit = i < round(share * 120); arrow(c, p - d * .14, p + d * .16, .035 + .045 * k, GOLD if lit else "#66749E", a * (1. if lit else .75), .13 + .05 * k, .6 if lit else 0.)
def four(m, c, v):
    """The four recipes side by side."""
    for i, x in enumerate(FOURX): z = clip(v["in"] * 3 - .5 * i); box(c, x, -.05, 3.38, 4.15, .1, "#161B28", z, "#3A4460", .03); handful(c, x, -.05, FOUND[i] * v["lit"], z)
_h2 = np.random.default_rng(3).random((7, 5))
def small_net(m, c, v):
    """A tiny glittering network: two numbers go in, one comes out."""
    glow(c, 0, 0, 6.5, "#33456B", .8); glow(c, 0, 0, 3.4, GOLD, .22 + .1 * np.sin(2 * m.time)); z = v["in"]
    for s in (-1, 1): beamline(c, (s * 4.2, -2.1), mix((s * 4.2, -2.1), (s * .55, -2.2), z), .6 * z, .09, WAVE)
    beamline(c, (0, 1.85), mix((0, 1.85), (0, 2.45), v["out"]), .8 * v["out"], .11, GOLD); tower(m, c, 0, -3.2, 4.9, 4.7, 4, 1., 0, .24)
    for i in range(4):
        for j in range(6): x = (-1.98, -1.48, -.98, .98, 1.48, 1.98)[j]; lamp(c, x, -3.2 + 4.9 / 4 * (i + .42), .19, .5 + .5 * np.sin(3 * m.time + 7 * _h2[i, j % 5] + j), 1.)


class Key(VoiceScene):
    T, sid = T, "s08_key"
    def construct(self):
        S = Painted(ours, k=0., thin=0.); self.go(FadeIn(S), t=.35); self.on("a1", "answer", d=-.6); self.play(S.to("k", 1.), run_time=.7); h = corner("our answer key", 42); self.go(FadeIn(h), t=.3); self.on("a1", "2026", d=-.1); H = Painted(many, n=0., few=0.); so, tg = source("Korznikov et al. 2026"), tag("illustration: 100 directions, drawn flat"); self.swap([S, h], [H, so, tg], t=.4); self.play(H.to("n", .35, rate_func=linear), run_time=2.0); self.on("a1", "hid", d=-.2); self.play(H.to("n", 1.), run_time=1.6); p = plate("3,200 arrows, 100 numbers", 0, 3.35, 52); self.go(FadeIn(p)); self.on("a1", "20", d=-.6); H.set(few=1.); q = plate("about 20 at a time", 0, -3.0, 50, GOLD, GOLD); self.go(FadeIn(q)); self.on("a1", "some", d=-.1); self.play(FadeOut(q), run_time=.2); q = plate("thick: common  ·  thin: rare", 0, -3.0, 46); self.go(FadeIn(q)); self.on("a1", "four", d=-.3); self.play(FadeOut(q), run_time=.2); q = plate("4 well-known recipes", 0, -3.0, 50, GOLD, GOLD); self.go(FadeIn(q)); self.until(self.T["b1"] - .1)
        # ---- the copy
        C = Painted(copy, a=0., on=0., hed=1., share=0., lost=0.); L = [big("what they saw", -4.75, 3.2, 40, INK), big("rebuilt", 5.2, 3.2, 40, GOLD)]; self.add(C); self.play(FadeOut(p), FadeOut(q), FadeOut(H), run_time=.2); self.play(C.to("a", 1.), C.to("hed", 0.), FadeIn(L[0]), run_time=.35); self.play(C.to("on", 1.), FadeIn(L[1]), run_time=1.0); self.on("b1", "of", d=-.1); g = plate("about 71% rebuilt", 0, -3.0, 60, GOLD, GOLD); self.go(FadeIn(g)); self.on("b1", "how", d=-.1); self.play(C.to("a", .30), C.to("hed", 1.), *[FadeOut(x) for x in L], run_time=.9); q = plate("how many arrows found?", 0, .2, 64, GOLD, GOLD); self.go(FadeIn(q)); self.until(self.T["c1"] - .2)
        self.play(FadeOut(q), C.to("a", 0.), run_time=.3); self.play(C.to("share", .43), run_time=.8); f = plate("43% found", 0, .2, 92, GOLD, GOLD); self.go(FadeIn(f), t=.25); self.on("c1", "other", d=-.2); X = Painted(four, lit=0., **{"in": .5}); tg4 = tag("illustration: 1 arrow here for about 27"); self.swap([C, f, g, tg], [X, tg4], t=.3); self.play(X.to("in", 1.), X.to("lit", 1.), run_time=.7); N = [big(s, x, 2.75, 60, GOLD if i == 0 else INK) for i, (s, x) in enumerate(zip(("43%", "9%", "8%", "7%"), FOURX))] if False else [big("43%", FOURX[0], 2.75, 64, GOLD), big("7 to 9%", FOURX[2], 2.75, 64, INK)]; K = plate("each one rebuilt about 71%", 0, -2.8, 48, SOFT, EDGE); self.go(*[FadeIn(n) for n in N], FadeIn(K)); self.on("c1", "what", d=-.2)
        C = Painted(copy, a=0., on=1., hed=1., share=.43, lost=0.); tg = tag("illustration: 100 directions, drawn flat"); self.swap([X, *N, K, tg4], [C, tg], t=.35); self.on("c1", "common", d=-.3); a = corner("common: found", 46, y=3.2); self.go(FadeIn(a)); self.on("c1", "rare", d=-.3); b = plate("rare: lost", 5.0, 3.2, 48, WRONG, WRONG); self.play(C.to("lost", 1.), FadeIn(b), run_time=.5); self.on("c1", "good", d=-.3); self.play(C.to("a", 1.), C.to("lost", 0.), FadeOut(a), FadeOut(b), C.to("hed", .35), run_time=.8); self.on("c1", "tell", d=-.1); g = plate("a good copy ≠ understood", 0, 3.2, 58, GOLD, GOLD); self.go(FadeIn(g)); self.until(self.T["d1"] - .1)
        # ---- the question of the opening
        S = Painted(ours, k=0., thin=0.); tg2 = tag("our star again"); self.swap([C, g, so, tg], [S, tg2], t=.4); self.on("d1", "common", d=-.2); self.play(S.to("k", 1.), run_time=.7); self.on("d1", "complete", d=-.3); self.play(S.to("thin", 1.), run_time=.8); q = corner("a complete list?  no", 36, INK, EDGE); self.go(FadeIn(q)); self.on("d1", "names", d=-.2); at = [np.array([0, -.35]) + toward(72. * i) * 3.15 * np.array([1.24 if i in (1, 4) else 1.12, 1.12 if i else 1.10]) + (np.array([.25 if i == 1 else -.25, .1]) if i in (1, 4) else 0) for i in range(5)]; W = [label(NAMES[i], *(at[i] - [0, .16]), 44, INK, "BOLD") for i in range(5)]; self.play(S.to("thin", 0.), *[FadeIn(w, scale=1.4) for w in W], run_time=.6); self.until(self.T["e1"] - .1)
        # ---- something small
        Z = Painted(small_net, out=0., **{"in": 0.}); tg3 = tag(); self.swap([S, *W, q, tg2], [Z, tg3], t=.45); self.on("e1", "small", d=-.3); p = plate("small enough to follow", 0, 3.0, 56); self.go(FadeIn(p)); self.on("e1", "answer", d=-.4); self.play(Z.to("out", 1.), run_time=.4); self.on("e1", "all", 1, d=-.2); self.play(FadeOut(p), Z.to("out", 0.), run_time=.25); a = [tile(s, x, -2.1, 2.3, 1.6, 84, FOAM, BLUE) for s, x in (("27", -5.2), ("58", 5.2))]; self.on("e1", "add", d=-.4); self.play(*[FadeIn(x) for x in a], Z.to("in", 1.), run_time=.6); self.on("e1", "numbers", d=.1); r = tile("85", 0, 3.1, 2.3, 1.35, 78, GOLD); self.play(Z.to("out", 1.), FadeIn(r), run_time=.5); self.until(self.T["e1"] + 11.3)
        pl = RoundedRectangle(width=13.2, height=3.3, corner_radius=.25, stroke_color=GOLD, stroke_width=2.5, fill_color=PANEL, fill_opacity=.93).move_to([0, .1, 0]).set_z_index(18); e = VGroup(big("Next", 0, 1.0, 50, SOFT), big("The Network That Reinvented the Clock", 0, -.3, 43)); self.go(*[FadeOut(x) for x in (*a, r)], t=.25); self.go(FadeIn(pl), FadeIn(e), t=.5); self.finish(END)
