"""7.7, scene 1: sixteen answers, and a coin instead of the checker. From 49 to 71 percent."""
from kit import *

T = dict(a1=0.5, a2=2.9, a3=11.3, b1=17.4, b2=21.3, c1=27.0, c2=28.7, c3=36.8, d1=40.6, d2=44.3, d3=47.7)
END = 56.9
MUSIC = [(0, .5), (17, .4), (22, .1), (26, .7), (38, .4), (44, .3), (51, .8)]
GOOD = (0, 3, 4, 6, 9, 10, 13); TOSS = (1, 3, 4, 7, 8, 9, 12, 14); RES = ["12", "10", "15", "12", "12", "7", "12", "24", "9", "12", "12", "8", "14", "12", "6", "11"]
P16 = lambda i: ((i % 8 - 3.5) * 1.66, .02 - 2.52 * (i // 8))


def bench(m, c, v):
    """The sixteen answers. grpo: points for the right ones. toss: how many have been tossed for. coin: where the coin is, 0 out of the frame, 1 above the row."""
    a = v["a"]
    if a < .01: return
    k = v["toss"]
    for i in range(16):
        x, y = P16(i); g = i in GOOD; w = clip01(v["write"] * 1.5 - .5 * i / 15); more = v["grpo"] * g; hit = clip01(k - i) if i in TOSS else 0.; s = 1 + .05 * max(more, hit)
        answer(c, x, y + (1 - ease(0, 1, v["in"] * 2 - i / 15)) * -5, 1.46 * s, 2.28 * s, RES[i], g, w, clip01(3 * w - 2), a, max(more, hit), i); p = max(more, hit)
        if p > .01: q = p * (1 + .35 * np.sin(np.pi * p)); point(c, x + .62, y + 1.02, .30 * q, a * min(1, 2 * p))
    if v["check"] > .01: calculator(c, 0, 2.72 + 3.4 * (1 - v["check"]), 1.9, v["lamp"], a)
    if v["coin"] > .01:
        if 0 < k < 16: i = min(int(k), 15); f = k - i; q = P16(i); p0 = P16(i - 1) if i else (0, 2.65); x = p0[0] + (q[0] - p0[0]) * ease(0, .6, f); y = p0[1] + 1.35 + (q[1] - p0[1]) * ease(0, .6, f) + .75 * np.sin(np.pi * min(1, f / .7)); coin(c, x if i % 8 else mixed(p0[0], q[0], ease(0, .7, f)), y, .56, i + 2 * f + (0 if i in TOSS else 1), a)
        else: coin(c, 0, 2.75 + 3 * (1 - v["coin"]), .95, m.time * 1.4, a)


U = .0625; Y0 = -2.75; X0, X1 = -4.55, 3.7; LIT = np.random.default_rng(4).permutation(500)
def score(m, c, v):
    a = v["a"]
    if a < .01: return
    if v["dots"] > .01:
        for i in range(500): x, y = -3.3 + .395 * (i % 25), 2.45 - .272 * (i // 25); on = LIT[i] < 247; z = clip01(v["dots"] * 2 - i / 500); disc(c, x, y, .105, INK if on else "#3A4154", a * z * v["dota"]); on and glow(c, x, y, .24, INK, .35 * a * z * v["dota"])
    fl = v["floor"]; stroke(c, [(-6.4, Y0), (-6.4 + (X1 + .3 + 6.4) * fl, Y0)], .05, SOFT, a)
    for k in range(4): x = X0 + (X1 - X0) * k / 3; clip01(fl * 1.4 - k * .33) > .01 and stroke(c, [(x, Y0 - .1), (x, Y0 + .02)], .045, SOFT, a * clip01(fl * 1.4 - k * .33))
    column(c, X0 - .95, Y0, 1.5, 49.4 * v["col"], U, INK, a, f"{49 * v['col']:.0f}%", .56)
    X = lambda s: X0 + (X1 - X0) * s / 300; Y = lambda p: Y0 + p * U; fl > .9 and dashed(c, (X0 - .2, Y(49.4)), (X1, Y(49.4)), .03, SOFT, .8 * a)
    for name, col, u in (("true", TRUE, v["true"]), ("random", GOLD, v["rand"])):
        P = np.array(FIG["random_reward"][name]); n = max(2, int(len(P) * u))
        if u < .01: continue
        Q = [(X(s), Y(p)) for s, p in P[:n]]
        if name == "random": g = cairo.LinearGradient(0, Y0, 0, Y(75)); g.add_color_stop_rgba(0, *rgb(GOLD), 0); g.add_color_stop_rgba(1, *rgb(GOLD), .28 * a); c.set_source(g); c.move_to(Q[0][0], Y0); [c.line_to(*q) for q in Q]; c.line_to(Q[-1][0], Y0); c.close_path(); c.fill()
        stroke(c, Q, .34, col, .12 * a); stroke(c, Q, .11, col, a)
        if name == "random": coin(c, Q[-1][0], Q[-1][1] + .30 + .05 * np.sin(4 * m.time), .34, m.time * 1.2 if u < .99 else 0., a)
        else: light(c, *Q[-1], .13, col, a)
    if v["guess"] > .01: g = v["guess"] * a; y = Y(62) + .55 * np.sin(1.7 * m.time); coin(c, X1 - .2, y, .62, m.time * .9, g); [stroke(c, [(X1 + .85, Y(p)), (X1 + 1.1, Y(p))], .04, SOFT, .8 * g) for p in range(35, 90, 5)]; stroke(c, [(X1 + .97, Y(35)), (X1 + .97, Y(85))], .03, SOFT, .8 * g)
    if v["gain"] > .01:
        g = v["gain"]; [arrow(c, (x, Y(49.4)), (x, Y(49.4 + d * g)), .15, col, a, .34) for x, d, col in ((X1 + 1.0, 21.4, GOLD), (X1 + 2.35, 29.1, TRUE))]


THREE = ((-4.35, 49.4, 70.8), (0., 36.8, 25.3), (4.35, 9.0, .7))
def others(m, c, v):
    a = v["a"]
    if a > .01:
        stroke(c, [(-6.4, Y0), (6.4, Y0)], .05, SOFT, a)
        for i, (x, p, q) in enumerate(THREE):
            u = v[f"u{i}"]; o = a * v[f"o{i}"]
            if o < .01: continue
            dashed(c, (x - 1.25, Y0 + p * U), (x + 1.25, Y0 + p * U), .04, SOFT, o * min(1, 3 * u)); h = p + (q - p) * u; column(c, x, Y0, 1.7, h, U, GOLD if u > .5 else INK, o, None); n = str(int(np.floor(h + .5))) if h >= .95 else f"{h:.1f}"
            top = max(h, p * min(1, 4 * u)); number(c, n, x, Y0 + top * U + .52, .56, GOLD if u > .5 else INK, o); y = Y0 + top * U + 1.45; coin(c, x, y + (1 - min(1, 2 * v[f"c{i}"])) * 4, .46, m.time * 1.3 if u < .99 else 0, o * min(1, 4 * v[f"c{i}"]))
    if v["big"] > .01: b = v["big"]; coin(c, 0, v["by"] + .06 * np.sin(1.6 * m.time), v["br"], m.time * .8, b); [glow(c, 5.6 * np.cos(z + .1 * m.time), v["by"] + 2.7 * np.sin(z * 1.7 + .13 * m.time), .30, GOLD, .22 * b) for z in np.arange(0, 6.2, .45)]


class Coin(VoiceScene):
    T, sid = T, "s01_coin"
    def construct(self):
        B = Painted(bench, a=1., write=.35, grpo=0., toss=0., check=1., lamp=1., coin=0., **{"in": 1.}); self.add(B); self.play(FadeIn(B), run_time=.4); self.on("a1", "shouldnt", d=-.3); self.play(B.to("lamp", .15, rate_func=there_and_back), run_time=.7)
        self.on("a2", "gets"); self.play(B.to("write", 1., rate_func=linear), run_time=2.6); self.on("a2", "some", d=-.1); self.play(B.to("grpo", 1.), run_time=.6); self.on("a2", "more"); self.play(B.to("grpo", .55, rate_func=there_and_back), run_time=.9)
        self.on("a3", "only", d=-.2); self.play(B.to("grpo", 0.), B.to("lamp", 0.), run_time=.6); self.on("a3", "nobody", d=-.1); self.play(B.to("check", 0.), run_time=.7); self.play(B.to("coin", 1.), run_time=.6); self.on("a3", "every", d=-.2); self.play(B.to("toss", 16., rate_func=linear), run_time=self.left("b1", d=-.25))
        S = Painted(score, a=1., col=0., floor=0., rand=0., true=0., guess=0., gain=0., dots=0., dota=1.); self.play(FadeOut(B), run_time=.3); self.remove(B); self.add(S); cap = label("500 competition problems", -6.4, 3.42, 34, SOFT); cap.align_to([-6.4, 0, 0], LEFT); self.play(FadeIn(cap), S.to("floor", .16), S.to("col", 1.), S.to("dots", 1., rate_func=linear), run_time=1.6)
        ax = VGroup(*[label(s, X0 + (X1 - X0) * k / 3, -3.25, 30, SOFT) for k, s in enumerate(("0", "100", "200", "300"))]); st = label("steps of training", X0 + (X1 - X0) * .5, -3.72, 30, SOFT)
        self.on("b2", "300", d=-.3); self.play(S.to("floor", 1.), S.to("dota", 0.), FadeIn(ax, lag_ratio=.3), FadeIn(st), run_time=1.0); self.on("b2", "where", d=-.2); q = label("?", X1 - .2, 2.6, 96, GOLD, "BOLD"); self.play(S.to("guess", 1.), FadeIn(q), run_time=.5)
        self.until(self.T["c1"] - 1.45); src = source("Shao et al. 2025, Figure 2"); self.play(S.to("guess", 0.), FadeOut(q), S.to("rand", 1., rate_func=linear), FadeIn(src), run_time=1.5); n71 = label("71%", X1 + 1.0, Y0 + 70.8 * U + .2, 42, GOLD, "BOLD"); self.on("c1", "71", d=-.1); self.go(FadeIn(n71, scale=1.2), t=.3)
        self.on("c2", "quinn", d=-.2); qw = label("Qwen Math", -6.4, 2.62, 46, INK, "BOLD"); qw.align_to([-6.4, 0, 0], LEFT); self.go(FadeIn(qw)); self.on("c2", "right", d=-.6); r = label("paid for right answers", .6, 2.52, 36, TRUE, "BOLD"); self.play(S.to("true", 1., rate_func=linear), FadeIn(r), run_time=1.5); n79 = label("79%", X1 + 2.35, Y0 + 78.5 * U + .22, 42, TRUE, "BOLD"); self.on("c2", "79", d=-.2); self.go(FadeIn(n79, scale=1.2), t=.3)
        self.on("c3", "coin", d=-.2); k = label("paid by the coin", .9, Y0 + 58 * U - .22, 36, GOLD, "BOLD"); self.play(S.to("gain", 1.), FadeIn(k), run_time=.9); g1, g2 = [label(s, X1 + 1.68, Y0 + 49.4 * U - .66 - .58 * j, 34, INK, "BOLD") for j, s in enumerate(("about three", "quarters"))]; self.on("c3", "3", d=-.2); self.go(FadeIn(g1), FadeIn(g2)); self.until(self.T["d1"] - .25)
        O = Painted(others, a=1., o0=1., o1=0., o2=0., u0=1., u1=0., u2=0., c0=1., c1=0., c2=0., big=0., by=.2, br=1.9); self.add(O); O.set(a=0.); names = [label(n, x, -3.3, 40, INK, "BOLD") for n, (x, *_) in zip(("Qwen Math", "Llama", "OLMo"), THREE)]
        self.play(S.to("a", 0.), O.to("a", 1.), *[FadeOut(z) for z in (cap, n71, n79, g1, g2, k, r, ax, st, qw)], FadeIn(names[0]), run_time=.5); self.remove(S); self.on("d1", "coin", d=-.1); self.play(O.to("o1", 1.), O.to("o2", 1.), O.to("c1", 1.), O.to("c2", 1.), FadeIn(names[1]), FadeIn(names[2]), run_time=.8); self.on("d1", "those", d=-.4); self.play(O.to("u1", 1.), O.to("u2", 1.), run_time=1.0)
        self.until(self.T["d2"] - .1); self.play(O.to("a", 0.), O.to("big", 1.), *[FadeOut(z) for z in (*names, src)], run_time=.6); self.on("d3", "does", d=-.6); self.play(O.to("by", 2.05), O.to("br", 1.25), run_time=.6); t = title("Does Reinforcement Learning", "Teach Anything New?", y=-1.0, size=61); self.play(LaggedStart(*[FadeIn(x, shift=UP * .2) for x in t], lag_ratio=.4), run_time=1.); self.finish(END)
