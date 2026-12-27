"""3.2, scene 9: what is within reach? A circle, a square, and a question about tables."""
from kit import *

T = dict(a1=0.5, b1=10.4, b2=14.8, c1=23.1)
END = 34.7
MUSIC = [(0, .4), (9, .5), (15, .55), (22, .4), (27, .5), (30.5, .15), (31.6, .6)]
SLOW = slow(60); G = np.array([-.42, .91]); XC = (-3.35, 3.35); S = 1.62          # G: uphill
_r = np.random.default_rng(3); NUM = _r.uniform(.12, 1, 48)


def balls(m, c, v): q, p = along(SLOW, v["ss"]); trail(m, c, v, q, .032, 0); x, y, k, _ = m.at(*p, .15, v); ball(c, x, y, max(.17 * k, .13))


def slope(m, v):
    """Two square patches of the same tilted ground, brighter uphill."""
    if not hasattr(m, "base"):
        W, H = m.W, m.H; X, Y = np.meshgrid((np.arange(W) + .5 - W / 2) / m.px, (H / 2 - np.arange(H) - .5) / m.px); a = np.zeros((H, W, 3), np.float32); a[:] = rgb(BG) * 255
        for x0 in XC:
            u, w = X - x0, Y - .1; ins = np.clip((2.95 - np.maximum(abs(u), abs(w))) * m.px, 0, 1)[..., None]; h = (u * G[0] + w * G[1]) / 4.1 * .5 + .5; col = LUT[np.clip(h * 440 + 20, 0, 511).astype(int)]; d = abs(((u * G[0] + w * G[1]) / .36 + .5) % 1 - .5) * .36 * m.px; col = col + (235 - col) * (np.clip(1.6 - d, 0, 1) * .3)[..., None]; a = a * (1 - ins) + col * ins
        m.base = a
    k = v["a"]; bg = rgb(BG) * 255; out = np.empty((m.H, m.W, 4), np.uint8); out[..., 3] = 255; out[..., :3] = (m.base * k + bg * (1 - k))[..., ::-1]; return CALM[out]
def shapes(m, c, v):
    a = v["a"]; d = -G / np.hypot(*G); cor = np.array([1., -1.])
    for x0, k, r in ((XC[0], 0, v["ci"]), (XC[1], 1, v["sq"])):
        o = np.array([x0, .1]); goal = o + (d * S if k == 0 else cor * S)
        if r > .01:
            s = S * r
            for fill in (True, False):
                c.new_path(); (c.arc(*o, s, 0, 7) if k == 0 else c.rectangle(o[0] - s, o[1] - s, 2 * s, 2 * s)); ink(c, INK, a * (.12 if fill else 1)); c.set_line_width(.07); c.fill() if fill else c.stroke()
        go = v["go1"] if k else v["go0"]
        if go > .01: p = o + (goal - o) * go; stroke(c, [tuple(o), tuple(p)], .06, INK if k else SOFT, a); disc(c, *o, .07, INK if k else SOFT, a); ball(c, *p, .24, bool(k), a)
        else: ball(c, *o, .24, bool(k), a)


def fold(m, c, v):
    """48 weights in one long line, folding into a table of 6 rows of 8."""
    a = v["a"]; f = v["f"]
    for i in range(48):
        u = ease(.3 * (i // 8) / 5, .7 + .3 * (i // 8) / 5, f); x0, y0 = -6.35 + .27 * i, 0.; x1, y1 = -2.45 + .70 * (i % 8), 2.35 - .70 * (i // 8); w = .22 + .42 * u; h = .8 + (.64 - .8) * u; x = x0 * (1 - u) + x1 * u; y = y0 * (1 - u) + y1 * u + 1.2 * np.sin(np.pi * u) * (1 if i // 8 < 3 else -1) * .4; b = .3 + .7 * NUM[i] * (.92 + .08 * np.sin(2 * m.time + i)); rect(c, x - w / 2, y - h / 2, w, h, rgb(INK) * b, a)


class Reach(VoiceScene):
    T, sid = T, "s09_reach"
    def construct(self):
        L = Land(valley, balls, near=1.5, slices=360, ss=3., camy=-4.2, camh=8., hor=5.6, lens=6.1); self.add(L); ill = tag(); self.play(FadeIn(ill), L.to("ss", 5.), run_time=.6, rate_func=linear); self.play(L.to("ss", 12.), run_time=self.left("a1", "steepest", 0, 0), rate_func=linear); self.play(L.to("ss", 24.), L.to("camy", -4.4), run_time=self.left("a1", "common", 0, -.3), rate_func=linear)
        tl = VGroup(*[tile(w, x, y, INK, 36) for w, x, y in (("the", -5.2, -.3), ("of", -4.5, -1.35), ("and", -5.4, -2.35))]).set_z_index(18); self.play(FadeIn(tl, lag_ratio=.3), L.to("ss", 27.), run_time=.8); self.on("a1", "ferret", d=-.2); x, y, *_ = L.at(mid(13.), 13.); fe = tile("ferret", x, y + .1, GOLD, 34).set_z_index(18); self.play(FadeIn(fe, scale=.7), L.to("ss", 32.), run_time=.5)
        # ---- two ideas of "within reach"
        self.until(self.T["b1"] - .3); P = Painted(shapes, ground=slope, a=1., ci=0., sq=0., go0=0., go1=0.); self.dip([L, tl, fe], [P], .36); n0, n1 = label("plain descent", XC[0], 3.35, 34, PLAIN, "BOLD"), label("Adam", XC[1], 3.35, 34, INK, "BOLD"); self.play(FadeIn(n0), FadeIn(n1), run_time=.3); self.on("b1", "reach", d=-.2); self.play(P.to("ci", .35, rate_func=there_and_back), P.to("sq", .35, rate_func=there_and_back), run_time=1.4)
        self.on("b2", "circle", d=-.2); self.play(P.to("ci", 1.), run_time=.6); self.play(P.to("go0", 1.), run_time=.8); self.on("b2", "square", d=-.2); self.play(P.to("sq", 1.), run_time=.6)
        sc = VGroup(DoubleArrow(A(XC[1] - S, -1.95), A(XC[1] + S, -1.95), color=INK, stroke_width=6, buff=0, max_tip_length_to_length_ratio=.08), DoubleArrow(A(XC[1] - S - .4, .1 - S), A(XC[1] - S - .4, .1 + S), color=INK, stroke_width=6, buff=0, max_tip_length_to_length_ratio=.08)); self.on("b2", "far"); self.play(FadeIn(sc), run_time=.4); self.on("b2", "heads"); self.play(FadeOut(sc), P.to("go1", 1.), run_time=.9)
        # ---- a table
        self.until(self.T["c1"] - .15); self.play(P.to("a", 0.), FadeOut(n0), FadeOut(n1), run_time=.35); self.remove(P); Q = Painted(fold, a=0., f=0.); self.add(Q); self.play(Q.to("a", 1.), run_time=.4); li = label("one long list of weights", 0, 1.0, 36, INK); self.play(FadeIn(li), run_time=.3); self.on("c1", "together", d=-.3); self.play(FadeOut(li), Q.to("f", 1.), run_time=1.3)
        self.on("c1", "choose", d=-.1); y = -2.85; o = [Circle(.48, color=PLAIN, stroke_width=7).move_to([-2.4, y, 0]), Square(.92, color=INK, stroke_width=7).move_to([0, y, 0]), label("?", 2.4, y - .36, 92, GOLD, "BOLD")]; self.play(FadeIn(o[0], scale=.7), run_time=.35); self.play(FadeIn(o[1], scale=.7), run_time=.35); self.on("c1", "right", d=-.1); self.play(FadeIn(o[2], scale=.6), run_time=.4)
        self.until(END - 3.35); self.play(*[FadeOut(q) for q in o], Q.to("a", 0.), FadeOut(ill), run_time=.4); self.remove(Q); nx, ti = label("Next", 0, .85, 38, SOFT), label("Muon", 0, -.45, 96, INK, "BOLD"); self.play(FadeIn(nx, shift=UP * .1), FadeIn(ti, shift=UP * .1), run_time=.5); self.finish(END)
