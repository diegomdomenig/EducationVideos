"""6.2, scene 7: no filter at the end, refusals, the direction of the KL, and answers that become alike."""
from kit import *

T = dict(a1=0.4, b1=13.6, c1=23.6, d1=45.8)
END = 62.3
MUSIC = [(0, .4), (8, .6), (13, .3), (23, .4), (42, .7), (46, .3), (60, .5)]
rng = np.random.default_rng(5); N = 190; H0 = rng.gamma(1.5, .55, N) * (.6 + .4 * np.sin(np.linspace(0, 9, N)) ** 2) + .12; G0 = rng.normal(0, .55, N)


YS = np.random.default_rng(3).uniform(-.72, 1.12, 46)
def pipe(m, c, v):
    a = v["a"]; t = m.time; box(c, 0, .2, 15, 2.3, .01, "#1B2030", a); [stroke(c, [(-7.3, y), (7.3, y)], .09, SOFT, a) for y in (-.95, 1.35)]
    for k in range(46): x = -7.4 + ((k * .618 * 14.8 + 1.3 * t) % 14.8); y = YS[k]; bad = k % 5 == 0; o = a * (0 if bad and x > 2.55 else 1); disc(c, x, y, .13, WRONG if bad else INK, o)
    f = v["f"] * a
    if f > .01: box(c, 2.7, .2, .34, 2.9, .06, "#4B5162", f, SOFT); [stroke(c, [(2.55, y), (2.85, y)], .06, BG, f) for y in np.arange(-.95, 1.5, .26)]
def sea(m, c, v):
    """Every answer there is, each with a chance of its own (illustration)."""
    a, t = v["a"], m.time; w = 13.6 / N; h = H0 * np.exp(G0 * v["mv"]) * (1 + .04 * np.sin(2 * t + np.arange(N))); h = h / h.sum() * H0.sum(); y0 = -2.9
    for k in range(N): f = float(np.clip((v["in"] * 1.4 - k / N) * 3, 0, 1)); rect(c, -6.8 + k * w, y0, w * .74, 4.9 * np.tanh(.36 * h[k]) * f, INK, .95 * a)


def refuse(m, c, v):
    a = v["a"]
    for x, r, bad in ((-3.5, v["l"], 0), (3.5, v["r"], 1)):
        stroke(c, [(x - 2.9, -2.35), (x + 2.9, -2.35)], .04, EDGE, a); rest = np.array([.42, .30, .18]) if not bad else np.array([.55, .30, .12]); q = np.r_[1 - rest.sum(), rest] * np.r_[r, 1, 1, 1]; q /= q.sum()
        for i in range(4): col = INK if i or not bad else mixed(rgb(INK), rgb(WRONG), float(np.clip((q[0] - .1) / .4, 0, 1))); bar(c, x - 1.95 + 1.3 * i, -2.35, .95, 4.3 * q[i], col, a * (1 if i == 0 else .55))


def round_(m, c, v):
    a, t = v["a"], m.time
    for i, x in enumerate((-4.55, 0, 4.55)): stroke(c, [(x - 1.8, -1.9), (x + 1.8, -1.9)], .05, EDGE, a * min(1, v["n0"] * 9 + (i == 1) * v["n1"] * 9 + (i == 2) * v["n2"] * 9))
    bricks(c, -4.55, -1.88, 19.93 * v["n0"], 2.1, .228, a); bricks(c, 0, -1.88, .621 * v["n1"], 2.1, .62, a); bricks(c, 4.55, -1.88, 27 * v["n2"], 2.1, .228, a)


PAT = np.random.default_rng(2).uniform(.35, 1, (16, 4)); SAME = np.array([.95, .8, .9, .5])
def fan(m, c, v):
    """Sixteen summaries of one post, before and after. Line lengths stand for wording; invented."""
    a = v["a"]
    for s, x0, al in ((0, -3.55, 0.), (1, 3.55, v["al"])):
        for k in range(16):
            f = float(np.clip((v["n0"] if s == 0 else v["n1"]) * 1.6 - k / 16 * .6, 0, 1)); 
            if f <= 0: continue
            x, y = x0 + (k % 4 - 1.5) * 1.55, 1.45 - (k // 4) * 1.22; x, y = mixed(0, x, ease(0, 1, f)), mixed(.2, y, ease(0, 1, f)); own = np.array(__import__("colorsys").hsv_to_rgb([.99, .05, .10, .145, .22, .32, .42, .48, .74, .80, .87, .93, .02, .27, .77, .12][k], [.62, .45][k % 2], [.93, .74][k // 2 % 2])); hue = mixed(own, rgb("#E9C46A"), al); rounded(c, x, y, 1.42, 1.08, .05); ink(c, hue, a * f); c.fill(); L = mixed(PAT[k], SAME, al)
            for i in range(4): col = rgb("#3B342A"); stroke(c, [(x - .56, y + .34 - .225 * i), (x - .56 + 1.12 * L[i], y + .34 - .225 * i)], .085, col, a * f)
    o = 1 - ease(.1, .6, v["n0"])
    if o > .01: box(c, 0, .1, 3.6, 4.2, .08, PAPER, a * o, "#B7AE9A", .03); [stroke(c, [(-1.4, 1.75 - .42 * i), (-1.4 + 2.8 * [1, .92, .97, .88, 1, .94, .9, .55][i], 1.75 - .42 * i)], .10, "#7D7768", a * o) for i in range(8)]
    if v["d"] > .01: cord(c, (1.0, -3.15), (6.1, -3.15), .32 * (1 - v["tight"]), v["d"] * a, .14, m.time, .05 * v["tight"])


class Filter(VoiceScene):
    T, sid = T, "s07_filter"
    def construct(self):
        ws = [label(s, 0, y, 74, INK, "BOLD") for s, y in (("reinforcement learning", .9), ("from human feedback", -.35))]; self.go(FadeIn(plate("the whole method", 0, 2.9, 40, SOFT)), t=.3); first = self.mobjects[-1]; self.on("a1", "reinforcement", d=-.15); self.go(FadeIn(ws[0]), t=.35); self.on("a1", "from", d=-.15); self.go(FadeIn(ws[1]), t=.35); rl = label("RLHF", 0, -2.35, 120, GOLD, "BOLD"); self.on("a1", "rlhf", d=-.15); self.go(FadeIn(rl, scale=1.15), t=.4)
        self.on("a1", "people", d=-.1); Pp = Painted(pipe, a=0., f=0.); self.add(Pp); self.play(*[FadeOut(m) for m in (first, *ws, rl)], Pp.to("a", 1.), run_time=.45); self.on("a1", "safety", d=-.2); fl = label("filter?", 2.7, 2.15, 64, INK, "BOLD"); self.play(Pp.to("f", 1.), FadeIn(fl), run_time=.4); cr = Cross(Rectangle(width=2.4, height=3.6).move_to([2.7, .3, 0]), stroke_color=WRONG, stroke_width=14); self.on("a1", "no", d=-.1); self.go(Create(cr), t=.4)
        self.on("a1", "every", d=-.45); S = Painted(sea, a=1., mv=0., **{"in": 0.}); tg = tag(); ev = label("every answer there is", 0, 3.0, 56, INK, "BOLD"); self.add(S); self.play(*[FadeOut(m) for m in (Pp, fl, cr)], S.to("in", 1.), FadeIn(tg), FadeIn(ev), run_time=.55); self.remove(Pp); self.play(S.to("mv", 1.), run_time=1.6)
        # ---- refusals
        self.until(self.T["b1"] - .1); X = Painted(refuse, a=0., l=1., r=1.); self.add(X); q1, q2 = plate("a dangerous request", -3.5, 2.75, 44), plate("a harmless question", 3.5, 2.75, 44); re = VGroup(*[label("refuse", x - 1.95, -2.95, 40, INK, "BOLD") for x in (-3.5, 3.5)], *[label("other answers", x + .65, -2.95, 36, SOFT) for x in (-3.5, 3.5)]); self.play(FadeOut(S), FadeOut(ev), X.to("a", 1.), FadeIn(q1), FadeIn(q2), FadeIn(re), run_time=.45); self.remove(S)
        self.on("b1", "multiplied", d=-.3); self.play(X.to("l", 30.), run_time=1.2); self.on("b1", "too", d=-.4); self.play(X.to("r", 36.), run_time=1.6)
        # ---- which way round
        self.until(self.T["c1"] - .1); K = Painted(round_, a=1., n0=0., n1=0., n2=0.); self.add(K); h0_ = label("which way round?", 0, 2.7, 72, INK, "BOLD"); hd = label("the starting model has to guess", -.0, 3.3, 46, INK, "BOLD"); self.play(*[FadeOut(m) for m in (X, q1, q2, re, tg)], run_time=.3); self.play(FadeIn(h0_), run_time=.25); self.remove(X); W1, W2 = plate("the starting model", -4.0, .1, 45), plate("the new model", 4.5, .1, 45); ar = Arrow([2.15, .1, 0], [-1.1, .1, 0], buff=0, stroke_width=12, color=GOLD, max_tip_length_to_length_ratio=.25); self.go(FadeIn(W1), FadeIn(W2), t=.4); self.on("c1", "asked", d=0.); gs = label("guesses", .55, .6, 46, GOLD, "BOLD"); self.go(GrowArrow(ar), FadeIn(gs), t=.5); self.on("c1", "strange", d=-.75); self.play(*[FadeOut(m) for m in (h0_, W1, W2, ar, gs)], run_time=.25); self.play(FadeIn(hd), run_time=.25)
        cap = lambda x, p, q, r: VGroup(label(p, x, -2.46, 46, INK, "BOLD"), label(q, x, -3.13, 46, INK, "BOLD"), label(r, x, -3.71, 30, SOFT, "BOLD")); n0, n1, n2 = cap(-4.55, "a strange", "new habit", "was one in a million"), cap(0, "falling", "silent", "no wrong numbers"), cap(4.55, "the other", "way round", "new model guesses")
        self.on("c1", "strange", d=-.3); self.play(K.to("n0", 1.), FadeIn(n0), run_time=.85); b20 = label("20", -2.5, .9, 96, GOLD, "BOLD"); self.on("c1", "expensive", d=-.1); self.go(FadeIn(b20), t=.3); self.on("c1", "falling", d=-.2); self.go(FadeIn(n1), t=.35); self.on("c1", "half", d=-.4); b06 = label("0.6", 0, -1.02, 96, GOLD, "BOLD"); self.play(K.to("n1", 1.), run_time=.4); self.go(FadeIn(b06), t=.3)
        self.on("c1", "other", d=-.2); self.go(FadeIn(n2), hd.animate.set_opacity(.0), t=.4); self.on("c1", "never", d=-.3); self.play(K.to("n2", 1.), run_time=self.left("c1", "end", d=.1), rate_func=linear)
        # ---- alike
        self.until(self.T["d1"] - .1); Fz = Painted(fan, a=1., n0=0., n1=0., al=0., d=0., tight=0.); self.add(Fz); self.play(*[FadeOut(m) for m in (K, n0, n1, n2, b20, b06)], run_time=.4); self.remove(K); src, tg = source("Kirk et al. 2024, section 6"), tag(); post_ = plate("one post, 16 summaries", 0, 3.4, 44); self.go(FadeIn(post_), FadeIn(src), FadeIn(tg), t=.35)
        h0, h1 = label("before RLHF", -3.55, 2.25, 42, INK, "BOLD"), label("after RLHF", 3.55, 2.25, 42, INK, "BOLD"); self.on("d1", "same", d=-.2); self.play(Fz.to("n0", 1.), FadeIn(h0), run_time=1.4); self.on("d1", "rlhf", d=-.2); self.play(Fz.to("n1", 1.), Fz.to("al", .72), FadeIn(h1), run_time=1.3)
        self.on("d1", "tighter", d=-.2); self.play(Fz.to("d", 1.), run_time=.4); self.play(Fz.to("tight", 1.), run_time=.5); self.on("d1", "even", d=-.3); self.play(Fz.to("al", 1.), run_time=1.0); self.on("d1", "research", d=-.6); qm = label("?", -3.55, -1.3, 10, INK).set_opacity(0); w = label("why?", -.2, -3.35, 46, GOLD, "BOLD"); self.go(FadeIn(w), t=.35); self.finish(END)
