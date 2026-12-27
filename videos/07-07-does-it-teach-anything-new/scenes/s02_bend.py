"""7.7, scene 2: three suspects, and the first is the bend in PPO. Two tokens, one of which can never get as far as the bend. Then the model's habit."""
from kit import *

T = dict(a1=0.4, a2=4.3, b1=11.9, b2=16.5, c1=24.8, c2=32.4, d1=36.9, d2=39.1, d3=45.9, e1=50.0, e2=54.8)
END = 60.9
MUSIC = [(0, .5), (12, .4), (22, .5), (40, .6), (52, .4), (62, .3)]


# ---- an answer that is pushed up and down by tosses
r0 = np.random.default_rng(12); STEPS = np.where(r0.random((46, 120)) < .5, 1, -1); STEPS[0, :8] = [1, -1, 1, 1, -1, -1, 1, -1]; WALK = np.c_[np.zeros(46), STEPS.cumsum(1)] * .115
def tossing(m, c, v):
    a = v["a"]
    if a < .01: return
    n = v["n"]; zo = v["zoom"]; dx = mixed(1.2, 10.9 / 120, zo); x0 = mixed(-3.85, -4.6, zo); Y = lambda w: np.clip(w * mixed(7.4, .72, zo), -3., 3.) - .35; dashed(c, (x0, -.35), (6.4, -.35), .035, SOFT, .8 * a)
    def path(w, W, o, col):
        k = int(min(n, 120)); P = [(x0 + i * dx, Y(w[i])) for i in range(k + 1)]; f = min(n, 120) - k
        if f > 0 and k < 120: P.append((x0 + (k + f) * dx, Y(w[k] + (w[k + 1] - w[k]) * f)))
        len(P) > 1 and stroke(c, P, W, col, o * a); return P[-1]
    if v["many"] > .01: [path(WALK[i], .045, .34 * v["many"], INK) for i in range(1, 46)]
    p = path(WALK[0], mixed(.17, .09, zo), 1 - .75 * v["many"], GOLD)
    if v["mean"] > .01: q = v["mean"]; stroke(c, [(x0, -.35), (x0 + 11 * q, -.35)], .40, GOLD, .16 * a); stroke(c, [(x0, -.35), (x0 + 11 * q, -.35)], .13, GOLD, a)
    if v["many"] < .9:
        k = int(n); s = STEPS[0, min(k, 119)]; o = (1 - v["many"]) * a; f = n - k; answer(c, p[0] + 1.25, p[1], 1.95, 2.8, "12", True, 1., 1., o, .6 * (s > 0)); arrow(c, (p[0] + 2.85, p[1] - 1.05 * s), (p[0] + 2.85, p[1] + 1.25 * s), .34, GOLD if s > 0 else BAD, o * min(1, 4 * f * (1 - f) + .3), .85)
    o = (1 - v["many"]); turn = 0 if STEPS[0, min(int(n), 119)] > 0 else 1; f = n - int(n); coin(c, mixed(-5.35, -5.75, zo), -.35, mixed(1.2, .72, zo), turn + (1 - ease(0, .5, f)) * 2 if o > .5 else m.time * 2, a)


# ---- two tokens beside the bend
YB = lambda q: -1.2 + 10.5 * (q - 1.0)       # q: how many times as likely as before
XR, XF = -3.35, 2.45; TOP = YB(1 / .85)
def tracks(m, c, v):
    a = v["a"]
    if a < .01: return
    XL = v["xl"]
    for x, wall, k in ((XL, None, v["left"]), (XF, TOP, v["right"])):
        if k < .01: continue
        o = a * k; top = 2.75 if wall is None else wall; g = cairo.LinearGradient(0, -2.9, 0, top); g.add_color_stop_rgba(0, *rgb("#232A3D"), .9 * o); g.add_color_stop_rgba(1, *rgb("#39435E"), (.25 if wall is None else .9) * o); c.set_source(g); c.rectangle(x - 1.45, -2.9, 2.9, top + 2.9); c.fill()
        if wall is not None and v["wall"] > .01: rect(c, x - 1.6, wall, 3.2, .10, INK, o * v["wall"]); [stroke(c, [(x - 1.5 + .3 * j, wall + .10), (x - 1.38 + .3 * j, wall + .21)], .035, SOFT, o * v["wall"]) for j in range(10)]
    stroke(c, [(-5.0, YB(1)), (4.4, YB(1))], .04, SOFT, .8 * a); b = v["bend"]
    if b > .01: x1 = -5.0 + 9.4 * b; stroke(c, [(-5.0, YB(1.2)), (x1, YB(1.2))], .30, GOLD, .14 * a); dashed(c, (-5.0, YB(1.2)), (x1, YB(1.2)), .07, GOLD, a, (.22, .16))
    for x, q, k, good in ((XL, v["ql"], v["left"], v["praiseL"]), (XF, v["qr"], v["right"], v["praiseR"])):
        if k < .01: continue
        y = YB(q) + .04 * np.sin(5 * m.time + x); o = a * k; light(c, x, y, .36, INK, o); o *= 1 - .55 * v["net"]; pu = .85 + .15 * np.sin(6 * m.time)
        arrow(c, (x - .93, y - .1), (x - .93, y - .1 + 1.85 * pu), .32, GOLD, o * good * v["arrows"], .78); good < .5 and arrow(c, (x - .93, y - .1), (x - .93, y + 1.6), .32, "#4A4636", .8 * o * (1 - good) * v["arrows"], .38); arrow(c, (x + .93, y + .1), (x + .93, y + .1 - 1.85 * pu), .32, BAD, o * v["arrows"], .78)
    if v["net"] > .01:
        n = v["net"] * a; coin(c, -.45, -.2, .85, m.time * 1.3, n)
        for x, s, col in ((XL - 2.05, -1, BAD), (XF + 2.0, 1, GOLD)): p = .15 * np.sin(4 * m.time); glow(c, x, -.75, 1.6, col, .3 * n); arrow(c, (x, -.75 - 1.15 * s + p * s), (x, -.75 + 1.15 * s + p * s), .40, col, n, .85)


# ---- the habit
r1 = np.random.default_rng(3); RANK = r1.permutation(100); OK = np.zeros(100, bool); OK[r1.permutation([i for i in range(100) if RANK[i] < 65])[:40]] = True; OK[r1.permutation([i for i in range(100) if RANK[i] >= 65])[:12]] = True
def habit(m, c, v):
    a = v["a"]
    if a < .01: return
    n = v["n"]
    for i in range(100):
        x, y = -6.02 + .634 * (i % 20), 1.02 - .98 * (i // 20); k = clip01(n - RANK[i]); come = clip01(v["in"] * 1.6 - .6 * (i % 20) / 19)
        sheetlet(c, x, y - 4 * (1 - come) ** 2, .54, .82, k, a * come, k, v["ok"] * OK[i])
    if v["num"] > .01: number(c, f"{n:.0f}%", -5.35, 2.42, .86, GOLD, a * v["num"])
    if v["coin"] > .01: coin(c, 5.85, 2.45, .55, m.time * 1.4, a * v["coin"])


# ---- the scales
def scales(m, c, v):
    a = v["a"]
    if a < .01: return
    t = .06 * np.sin(1.6 * m.time) * v["sway"]; X, Y = 0, 1.55; stroke(c, [(0, -2.9), (0, Y)], .13, SOFT, a); stroke(c, [(-1.1, -2.9), (1.1, -2.9)], .16, SOFT, a); p, q = [(X + s * 3.75 * np.cos(t), Y + s * 3.75 * np.sin(t)) for s in (-1, 1)]; stroke(c, [p, q], .13, INK, a); disc(c, X, Y, .16, INK, a)
    for (x, y), k in ((p, v["pl"]), (q, v["pr"])):
        stroke(c, [(x, y), (x - 1.0, y - 1.35)], .035, SOFT, a); stroke(c, [(x, y), (x + 1.0, y - 1.35)], .035, SOFT, a); box(c, x, y - 1.42, 2.6, .16, .07, INK, a)
        if k > .01: yy = y - .86 + 1.4 * (1 - k); [stroke(c, [(x - .62 + .26 * j, yy - .42), (x - .62 + .26 * j, yy - .42 + (.30 + .12 * ((j * 5) % 4) if x < 0 else .14 + .15 * j))], .15, SOFT if x < 0 else mixed(rgb(SOFT), rgb(GOLD), v["gold"]), a * k) for j in range(6)]


class Bend(VoiceScene):
    T, sid = T, "s02_bend"
    def construct(self):
        C = Cards(); self.add(C); N = names3(); self.play(C.to("in0", 1.), run_time=.55); self.play(C.to("in1", 1.), FadeIn(N[0]), run_time=.45); self.play(C.to("in2", 1.), FadeIn(N[1]), run_time=.45); self.go(FadeIn(N[2]), t=.25)
        R = row("on", "off", "off"); self.on("a1", "method", d=.55); P = Painted(tossing, a=0., n=0., zoom=0., many=0., mean=0.); self.add(P); self.play(C.to("a", 0.), *[FadeOut(n) for n in N], *[FadeIn(x, shift=UP * .3) for x in R], P.to("a", 1.), run_time=.6); self.remove(C); il = tag(); self.go(FadeIn(il), t=.25)
        self.play(P.to("n", 5., rate_func=linear), run_time=self.left("a2", "tomorrow", d=.4)); self.play(P.to("n", 120., rate_func=rate_functions.ease_in_quad), P.to("zoom", 1.), P.to("many", 1.), run_time=1.15); self.on("a2", "all", d=-.3); self.play(P.to("mean", 1.), run_time=.8); self.on("b1", d=-.1)
        K = Painted(tracks, a=0., left=0., right=0., bend=0., wall=0., xl=-.4, arrows=0., ql=1., qr=1., praiseL=1., praiseR=1., net=0.); self.add(K); l1 = label("as before", 5.6, YB(1) - .09, 28, SOFT); self.play(P.to("a", 0.), FadeOut(il), K.to("a", 1.), K.to("left", 1.), run_time=.5); self.remove(P); self.play(K.to("arrows", 1.), run_time=.4)
        self.on("b1", "bend", d=-.3); lb = VGroup(label("the bend", 5.6, YB(1.2) + .02, 32, GOLD, "BOLD"), label("1.2 times", 5.6, YB(1.2) - .48, 28, GOLD)); self.play(K.to("bend", 1.), FadeIn(lb), run_time=.6); lr = label("a token", -.4, -3.38, 36, INK, "BOLD"); self.on("b2", "token", d=-.2); self.play(FadeIn(lr), FadeIn(l1), run_time=.4); self.on("b2", "become", d=-.2); self.play(K.to("ql", 1.24), run_time=.9)
        self.on("b2", "praise", d=-.1); self.play(K.to("praiseL", 0.), run_time=.4); x1 = label("praise", -.4 - 2.95, YB(1.2) + .80, 58, "#8C856A", "BOLD"); self.go(FadeIn(x1), t=.3); self.on("b2", "blame", d=-.1); x2 = label("blame", -.4 + 2.98, YB(1.2) - 1.15, 58, BAD, "BOLD"); self.go(FadeIn(x2), t=.3); self.on("b2", "only", d=-.1); self.play(K.to("ql", 1.18), K.to("praiseL", 1.), run_time=.8); self.play(K.to("ql", 1.215), run_time=.4); self.play(K.to("ql", 1.17), run_time=.6)
        self.on("c1", d=-.1); lr2 = label("a rare token", XR, -3.38, 36, INK, "BOLD"); self.play(FadeOut(x1), FadeOut(x2), FadeOut(lr), K.to("xl", XR), FadeIn(lr2), K.to("ql", 1.), run_time=.5); self.play(K.to("ql", 1.24), run_time=.6); self.play(K.to("praiseL", 0.), run_time=.3); lf = label("one at 85%", XF, -3.38, 36, INK, "BOLD"); self.on("c1", "already", d=-.3); self.play(K.to("right", 1.), FadeIn(lf), run_time=.4); self.on("c1", "never", d=-.3); self.play(K.to("qr", 1.141), run_time=.7); self.on("c1", "take", d=-.2); w = label("100%", XF + 2.6, TOP - 1.0, 44, INK, "BOLD"); self.play(K.to("wall", 1.), FadeIn(w), run_time=.4); self.play(K.to("qr", 1.10), run_time=.35); self.play(K.to("qr", 1.141), run_time=.35)
        self.on("c2", d=-.1); self.play(K.to("net", 1.), K.to("praiseL", 1.), K.to("ql", 1.12), K.to("qr", 1.07), FadeOut(w), run_time=.5); self.play(K.to("ql", 1.04), K.to("qr", 1.135), run_time=max(1.2, self.left("d1", d=-.6)))
        H = Painted(habit, a=1., n=0., ok=0., num=0., coin=0., **{"in": 0.}); self.play(K.to("a", 0.), *[FadeOut(x) for x in (l1, lb, lr2, lf)], run_time=.3); self.remove(K); self.add(H); self.play(H.to("in", 1.), run_time=.8); self.on("d2", "2", d=-.1); src = source("Shao et al. 2025, Table 1"); wl = label("write a little program", -1.05, 2.18, 36, INK, "BOLD"); H.set(num=1.); self.play(H.to("n", 65.), FadeIn(src), FadeIn(wl), run_time=1.6)
        self.on("d2", "right", d=-.2); self.play(H.to("ok", 1.), run_time=.5); g = label("gold edge: right", 3.62, 2.18, 28, GOLD); self.go(FadeIn(g), t=.3); self.on("d3", d=-.1); self.play(H.to("ok", 0.), FadeOut(g), H.to("coin", 1.), run_time=.5); self.play(H.to("n", 96.), run_time=self.left("d3", "hundred", d=-.1))
        self.on("e1", "culprit", d=-.3); self.go(Indicate(R[0], 1.15), t=.8); self.on("e1", "took", d=-.3); S = Painted(scales, a=0., sway=1., pl=1., pr=1., gold=0.); self.add(S); self.play(H.to("a", 0.), FadeOut(wl), FadeOut(src), S.to("a", 1.), FadeIn(q := label("without the bend", 0, 2.35, 50, INK, "BOLD")), run_time=.5); self.remove(H); self.on("e1", "stopped", d=-.2); A1 = VGroup(label("no steady gain", -4.35, -1.2, 40, SOFT, "BOLD"), label("Shao et al. 2025", -4.35, -1.85, 24, SOFT)); self.go(FadeIn(A1), t=.5)
        self.on("e2", "often", d=-.2); A2 = VGroup(label("often better", 4.35, -1.2, 40, GOLD, "BOLD"), label("Chen et al. 2025", 4.35, -1.85, 24, SOFT)); self.play(S.to("gold", 1.), FadeIn(A2), run_time=.5); self.on("e2", "go", d=-.2); h = chip(0, "half"); self.play(FadeOut(R[0]), FadeIn(h), run_time=.5); self.finish(END)
