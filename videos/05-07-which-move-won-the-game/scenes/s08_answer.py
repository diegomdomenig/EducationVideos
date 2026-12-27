"""5.7, scene 8: language models, why many recipes leave the critic out, and why it comes back."""
from kit import *

T = dict(a1=0.6, b1=6.2, c1=16.4, d1=29.9, e1=48.3, f1=65.7)
END = 81.3
MUSIC = [(0, .7), (6.1, .5), (16.3, .5), (29.8, .6), (48.2, .6), (65.6, .8), (79, .5)]
TEXT = "5*3=15 15+7=22"; WORTH = [1, 5, 9, 9, 9, 9, 9, 9, 9, 24, 27, 27, 27, 27]; SX = lambda k: -5.58 + 1.86 * (k % 7); ROWS = (.68, -3.20)          # two rows of seven tokens
_r = np.random.default_rng(1203); STEPS = np.where(_r.random(260) < .16, _r.normal(0, 1.9, 260), _r.normal(0, .16, 260)); WALK = 9 + np.cumsum(STEPS); WALK = WALK + np.linspace(0, 27 - WALK[-1], 260); WALK[0], WALK[-1] = 9, 27


def two(m, c, v):
    """Two models of the same size, and the bin. drop: the critic goes into it."""
    a, d = v["a"], v["drop"]; tower(c, -3.6, .55, 2.6, m.time, a); s = 1 - .72 * d; q = ease(0, 1, d); y = .55 + 2.0 * np.sin(np.pi * min(q * 1.2, 1)) * d * (1 - d) - 3.1 * q ** 2; tower(c, 3.2 + .6 * q, y, 2.6 * s, m.time, a * (1 - .35 * d) * v["crit"], 6, COIN)
    if v["bin"] > .01: b = v["bin"] * a; stroke(c, [(2.2, -1.2), (2.5, -3.55), (5.1, -3.55), (5.4, -1.2)], .12, SOFT, b); [stroke(c, [(3.1 + .7 * k, -1.6), (3.2 + .63 * k, -3.2)], .05, EDGE, b) for k in range(3)]


def expects(m, c, v):
    """What the critic expects after every token: a column of coins on each tile."""
    a = v["a"]; tower(c, 5.85, 3.0, 1.1, m.time, a * v["tw"], 4, COIN); tower(c, -5.85, 3.0, 1.1, m.time, a, 4)
    for k, w in enumerate(WORTH):
        f = float(np.clip(v["n"] - k, 0, 1)); y = ROWS[k // 7] + .70
        if f > .01: b = WORTH[k - 1] if k else 0; slabs(c, SX(k), y, 1.6, .088, 0, min(b, w) * f if k else w * f, OLD if k else COIN, a); slabs(c, SX(k), y, 1.6, .088, b, b + (w - b) * f, COIN, a) if k and w > b else None


def thousand(m, c, v):
    """A long answer in ten rows; the score comes with the last token."""
    a = v["a"]
    for i in range(10):
        for j in range(40): k = i * 40 + j; f = float(np.clip(v["n"] - k / 4, 0, 1)); rect(c, -6.3 + j * .315, 2.95 - i * .56, .265, .40, rgb("#3A4256") * (1 - .0) if k < 399 else COIN, f * a)
    if v["coin"] > .01: glow(c, 6.12, -1.9, 1.5, COIN, .8 * v["coin"] * a); coin(c, 6.12, -1.9, .40, v["coin"] * a)


HX = lambda s: -5.6 + 8.0 * s / 95; HY = lambda r: -2.55 + 1.24 * r; KEYS = ("0", "0.5", "0.95", "1"); SHADE = ("#7C8496", "#AEB6C8", "#F5E7B0", COIN)
def cohere(m, c, v):
    a = v["a"]
    for q in range(1, 5): stroke(c, [(HX(0), HY(q)), (HX(95), HY(q))], .02, EDGE, .8 * a)
    stroke(c, [(HX(0), HY(4.4)), (HX(0), HY(0)), (HX(95), HY(0))], .045, SOFT, a)
    for i, k in enumerate(KEYS):
        f = float(np.clip(v["n"] - i, 0, 1)); pts = [(HX(s), HY(r)) for s, r in COHERE[k]][:max(1, int(96 * f))]
        if f > .02 and len(pts) > 1: stroke(c, pts, .20, SHADE[i], .14 * a); stroke(c, pts, .08, SHADE[i], a)
    knob(c, 5.15, 1.0, 1.05, v["lam"], a)


def climb(m, c, v):
    """A long task: hundreds of steps, pinned at both ends."""
    a = v["a"]; X = lambda k: -5.9 + 11.8 * k / 259; Y = lambda q: -2.7 + .195 * q; n = int(v["n"])
    for k in range(1, n):
        lo, hi = sorted((WALK[k - 1], WALK[k])); up = WALK[k] >= WALK[k - 1]; rect(c, X(k) - .023, Y(0), .046, .195 * lo, OLD, .55 * a)
        if hi - lo > .02: rect(c, X(k) - .03, Y(lo), .06, .195 * (hi - lo), COIN if up else WRONG, a)
        if hi - lo > 1.2: glow(c, X(k), Y((lo + hi) / 2), .55, COIN if up else WRONG, .5 * a)
    stroke(c, [(-6.0, Y(0) - .03), (6.0, Y(0) - .03)], .05, EDGE, a)
    for k, p in ((0, v["pin0"]), (259, v["pin1"])):
        if p > .01: x, y = X(k), Y(WALK[k]); stroke(c, [(x, Y(0)), (x, y)], .09, INK, p * a); light(c, x, y, .20, INK, p * a)


def tiles(s, rows=ROWS, h=1.25, size=80): return VGroup(*[VGroup(RoundedRectangle(width=1.68, height=h, corner_radius=.16, stroke_color=SOFT, stroke_width=4, fill_color=NODE, fill_opacity=1), label(ch, 0, -.005 * size, size, INK, "BOLD") if ch != " " else VGroup()).move_to([SX(k), rows[k // 7], 0]) for k, ch in enumerate(s)])


class Answer(VoiceScene):
    T, sid = T, "s08_answer"
    def construct(self):
        M = Painted(two, a=1., drop=0., bin=0., crit=1.); la, lb = label("language model", -3.6, -2.95, 46, INK, "BOLD"), label("critic", 3.2, -2.95, 46, COIN, "BOLD"); self.play(FadeIn(M), FadeIn(la), FadeIn(lb), run_time=.4); self.on("a1", "throw", d=-.4); self.play(M.to("bin", 1.), FadeOut(lb), run_time=.3); self.play(M.to("drop", 1.), run_time=1.0)
        # ---- a critic over tokens
        self.until(self.T["b1"] - .1); E = Painted(expects, a=0., n=0., tw=0.); self.add(E); S = tiles(TEXT); self.play(M.to("a", 0.), FadeOut(la), E.to("a", 1.), LaggedStart(*[FadeIn(q) for q in S], lag_ratio=.06), run_time=.9); self.remove(M); il = small("illustration", -.6, 3.70); n1 = label("Pocket", -3.75, 2.75, 58, INK, "BOLD"); self.go(FadeIn(il), FadeIn(n1), t=.2)
        self.on("b1", "critic", d=-.3); n2 = label("critic", 4.05, 2.75, 58, COIN, "BOLD"); self.play(E.to("tw", 1.), FadeIn(n2), run_time=.4); self.on("b1", "reads", d=-.3); self.play(E.to("n", 14.), run_time=self.left("b1", "token", 1, d=.3, least=2.), rate_func=linear)
        # ---- two reasons
        self.until(self.T["c1"] - .1); M = Painted(two, a=0., drop=0., bin=0., crit=1.); self.add(M); ds = source("Shao et al. 2024, DeepSeekMath"); hd = VGroup(label("DeepSeek", -.2, .75, 46, INK, "BOLD"), label("February 2024", -.2, .1, 34, SOFT)); self.play(E.to("a", 0.), *[FadeOut(q) for q in (S, n1, n2, il)], M.to("a", 1.), FadeIn(ds), FadeIn(hd), run_time=.5); self.remove(E); self.on("c1", "size", d=-.3); b1, b2 = plate("memory", -3.6, -2.75, 42, INK), plate("+ the same again", 3.2, -2.75, 42, WRONG); self.go(FadeIn(b1), FadeIn(b2), t=.35)
        self.on("c1", "memory", d=.3); W = Painted(thousand, live=False, a=0., n=0., coin=0.); self.add(W); self.play(M.to("a", 0.), FadeOut(b1), FadeOut(b2), FadeOut(hd), W.to("a", 1.), W.to("n", 101.), run_time=1.1); self.remove(M); self.on("c1", "last", d=-.3); one = label("the score", 4.25, -2.95, 54, COIN, "BOLD"); self.play(W.to("coin", 1.), FadeIn(one), run_time=.4); self.on("c1", "hard", d=-.2); qs = VGroup(*[label("?", x, y, 100, INK, "BOLD") for x, y in ((-5.2, 1.9), (-1.9, .6), (1.5, 1.9), (4.3, .4), (-3.7, -1.1), (.3, -1.2))]).set_z_index(9); self.play(W.to("a", .75), LaggedStart(*[FadeIn(q, scale=.6) for q in qs], lag_ratio=.15), run_time=1.0)
        # ---- the dial, tried on a language model
        self.until(self.T["d1"] - .1); H = Painted(cohere, live=False, a=0., n=0., lam=0.); self.add(H); s2 = source("Ahmadian et al. 2024, Figure 1"); ax = VGroup(*[label(str(q), -5.95, HY(q) - .12, 34, SOFT) for q in range(1, 5)], label("training steps", HX(47), -3.15, 36, SOFT), label("the judge’s score", -4.35, 3.12, 40, INK, "BOLD")); kn = VGroup(label("trust", 4.2, -.65, 32, INK), label("the critic", 4.2, -1.05, 32, INK), label("wait", 6.1, -.65, 32, INK), label("and see", 6.1, -1.05, 32, INK)); self.play(W.to("a", 0.), *[FadeOut(q) for q in (qs, one, ds)], H.to("a", 1.), FadeIn(ax), FadeIn(kn), FadeIn(s2), run_time=.5); self.remove(W)
        self.on("d1", "tried", d=0.); self.play(H.to("n", 1.), run_time=1.0, rate_func=linear); note = VGroup(*[label(s, 5.05, -1.95 - .45 * k, 30, SOFT) for k, s in enumerate(("one model,", "7 billion numbers,", "a learned judge"))]); self.go(FadeIn(note), t=.3); ends = VGroup(*[label(k, HX(95) + .68, HY(COHERE[k][-1][1]) - .12, 40, s, "BOLD") for k, s in zip(KEYS, SHADE)]); self.go(FadeIn(ends[0]), t=.25); start = self.t("d1", "score", d=.2); self.until(start); step = (self.t("d1", "suspect", d=-.3) - start) / 3
        for i, lam in ((1, .5), (2, .95), (3, 1.)): self.play(H.to("lam", lam), H.to("n", float(i + 1)), run_time=step * .82, rate_func=linear); self.play(FadeIn(ends[i]), run_time=step * .18)
        self.on("d1", "good", d=-.2); g = label("they suspect: good start, little jumping", -1.5, -2.33, 30, INK); self.go(FadeIn(g), t=.35); self.on("d1", "worth", d=-.2); self.go(Indicate(ends[3], color=INK, scale_factor=1.5), t=.8)
        # ---- one answer, one move
        self.until(self.T["e1"] - .1); S = tiles(TEXT, (.62, -1.38), 1.8, 112); self.play(H.to("a", 0.), *[FadeOut(q) for q in (ax, kn, s2, note, ends, g)], FadeIn(S), run_time=.5); self.remove(H); il = tag(); self.add(il); self.on("e1", "1", d=-.4); fr = RoundedRectangle(width=13.5, height=4.3, corner_radius=.25, stroke_color=COIN, stroke_width=9).shift(DOWN * .38).set_z_index(8); om = label("one move", 0, 2.45, 104, COIN, "BOLD"); self.go(Create(fr), FadeIn(om), t=.7)
        def ans(k): good = k in (1, 2, 5, 6); w = VGroup(*[RoundedRectangle(width=.33, height=.55, corner_radius=.06, stroke_width=0, fill_color=SOFT, fill_opacity=.75).move_to([.39 * (i - 5.5), 0, 0]) for i in range(12)]); return VGroup(RoundedRectangle(width=5.0, height=.98, corner_radius=.16, stroke_color=COIN if good else EDGE, stroke_width=5, fill_color=NODE, fill_opacity=1), w, label("1" if good else "0", 3.05, -.22, 64, COIN if good else SOFT, "BOLD")).move_to([-3.35 + 6.5 * (k % 2), 2.75 - 1.25 * (k // 2), 0])
        self.on("e1", "measure", d=-.3); A8 = VGroup(*[ans(k) for k in range(8)]); self.play(FadeOut(S), FadeOut(fr), FadeOut(om), run_time=.25); self.play(LaggedStart(*[FadeIn(q) for q in A8], lag_ratio=.12), run_time=1.25); self.on("e1", "average", d=-.2); av = plate("average ½", 0, -2.75, 76, COIN); self.go(FadeIn(av, scale=.9), t=.35)
        self.on("e1", "price", d=-.2); S = tiles(TEXT, (1.85, -.85)); same = VGroup(*[label("+½", SX(k), (2.68, -.02)[k // 7], 66, COIN, "BOLD") for k in range(14)]); self.go(FadeOut(A8), FadeOut(av), t=.2); self.go(FadeIn(S), t=.25); self.on("e1", "same", 1, d=-.2); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * .3) for q in same], lag_ratio=.03), *[q[0].animate.set_stroke(COIN, 6) for q in S], run_time=.7); sm = label("the same for all", 0, -3.0, 88, INK, "BOLD"); self.go(FadeIn(sm), t=.3); self.on("e1", "bad", d=-.5); self.go(Indicate(same, color=INK, scale_factor=1.06), t=.8)
        # ---- hundreds of steps
        self.until(self.T["f1"] - .1); self.wait(.5); self.on("f1", "hundreds", d=-.6); L = Painted(climb, live=False, a=0., n=1., pin0=0., pin1=0.); self.add(L); self.play(*[FadeOut(q) for q in (S, same, sm)], L.to("a", 1.), run_time=.4); self.play(L.to("n", 260.), run_time=self.left("f1", "critics", d=-.1, least=1.5), rate_func=linear); cb = label("hundreds of steps", -2.6, 3.0, 56, INK, "BOLD"); self.go(FadeIn(cb), t=.3)
        self.on("f1", "recent", d=-.2); s3 = source("Zhu et al. 2026"); self.play(FadeIn(s3), L.to("n", 1.), run_time=.6); self.on("f1", "pins", d=-.2); p0, p1 = label("the group’s average", -4.0, -.15, 40, INK), label("the real score", 4.0, 3.05, 40, INK); self.play(L.to("pin0", 1.), FadeIn(p0), run_time=.4); self.play(L.to("pin1", 1.), FadeOut(cb), FadeIn(p1), run_time=.4); self.on("f1", "asks", d=-.1); self.go(FadeOut(p0), t=.2); self.play(L.to("n", 260.), run_time=max(1.5, self.real(END - 1.4) - self.renderer.time), rate_func=linear); self.finish(END)
