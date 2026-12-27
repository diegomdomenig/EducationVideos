"""8.1, scene 6: black and white need a bend, mine and yours don't. Nanda's post of March 2023; Nanda, Lee & Wattenberg 2023, Table 1. The cloud is our picture of it."""
from kit import *

T = dict(a1=0.4, b1=7.1, c1=16.2, d1=30.5, e1=46.1, f1=57.3, g1=68.6, h1=73.2)
END = 84.2
MUSIC = [(0, .5), (16, .5), (43, .15), (46, .5), (66, .9), (73, .7)]
XS = [-6.05 + 1.73 * k for k in range(8)]; S = {}


def lamps(m, c, v):
    """A neuron that lights up on every other move; then the moves part."""
    k = v["k"]; n = int(min(k, 7.999)); part = v["part"]; f = 1 - part
    for i, x in enumerate(XS):
        odd = i % 2 == 0; on = clip(1 - abs(k - i - .5) * 1.0) if i != n else 1.; on = on * odd * (k > 0); y = mix(-1.1, 1.75 if odd else -1.75, part); X = mix(x, -4.8 + 3.2 * (i // 2), part); X, y = float(X), float(y)
        if f > .01: glow(c, x, 1.6, 2.4, GOLD, .95 * on * f); disc(c, x, 1.6, .62, "#232B3C", f); disc(c, x, 1.6, .62, GOLD, on * f); ink(c, "#7D88A3", f); c.set_line_width(.05); c.arc(x, 1.6, .62, 0, 7); c.stroke()
        w = mix(1.5, 2.8, part); h = mix(1.5, 2.1, part); live_ = n == i and k > 0 and part < .3; glow(c, X, y, 1.6, "#5A6B96", .4); box(c, X, y, w, h, .18, NODE, 1., GOLD if live_ else INK, .05); stamp(c, S["mv"][i], X - .42 * part, y, 1., 1.); coin(c, X + .75 * part, y, .42, 0 if odd else 1, part)
def player(m, c, v):
    """The board, and whose move it is: one model playing both sides."""
    board(c, 3.0, .12, 7.0, v["g"], 1., rim=dict(D4=v["rim"])); glow(c, -4.1, .9, 3.4, "#5A6B96", .45); n = v["side"]; coin(c, -4.1, .95, 1.55, 0, turn=.5 - .5 * np.cos(np.pi * n))
    if v["ask"] > .01: p = spot(3.0, .12, 7.0, "D4"); z = 1.0 + .16 * np.sin(5 * m.time); ink(c, GOLD, v["ask"]); c.set_line_width(.07); c.arc(*p, .62 * z, 0, 7); c.stroke(); glow(c, *p, 1.6 * z, GOLD, .16 * v["ask"])
    if v["link"] > .01: p = spot(3.0, .12, 7.0, "D4"); stroke(c, [(-1.55, -2.45), mix((-1.55, -2.45), p + np.array([-.38, -.3]), v["link"])], .08, GOLD, .95)
BASE, FULL = -2.35, 5.0
def bars(m, c, v):
    stroke(c, [(-6.75, BASE), (6.75, BASE)], .04, EDGE)
    for x, k, col in ((-4.55, "p", INK), (0, "q", GOLD), (4.55, "r", INK)):
        box(c, x, BASE + FULL / 2, 3.5, FULL, .03, "#171C28", 1., "#3A4358", .03); column(c, x, BASE, 3.5, FULL * v[k], col)
        if col == GOLD and v[k] > 0: glow(c, x, BASE + FULL * .6, 3.6, GOLD, .22 * v[k])


class Whose(VoiceScene):
    T, sid = T, "s06_whose"
    def construct(self):
        C = Cloud(yaw=.75, zoom=1.05, glass=1., th=BENT, fold=1.); tg = tag("illustration: how we picture it"); self.go(FadeIn(C), FadeIn(tg), t=.35); self.on("a1", "need", d=-.2); self.play(C.to("fold", 0.), run_time=.9); self.play(C.to("fold", 1.), run_time=.8); q = plate("why a bend?", 0, -2.95, 66, GOLD, GOLD); self.go(FadeIn(q)); self.until(self.T["b1"] - .1)
        # ---- every other move
        S["mv"] = [sprite(x, 58) for x in MOVES8]; L = Painted(lamps, k=0., part=0.); so = source("Nanda, March 2023"); self.swap([C, q, tg], [L, so], t=.45); self.on("b1", "noticed", d=-.1); nm = label("one neuron", 0, 2.95, 48, SOFT, "BOLD"); self.play(FadeIn(nm), L.to("k", 1., rate_func=linear), run_time=.45); self.play(L.to("k", 8., rate_func=linear), run_time=self.left("b1", "take", d=-.2)); a, b = big("black's moves", 0, 3.35, 50, SOFT), big("white's moves", 0, -.32, 50, SOFT); self.play(L.to("part", 1.), FadeOut(nm), run_time=.8); self.go(FadeIn(a), FadeIn(b)); self.until(self.T["c1"] - .1)
        # ---- half the cloud at a time
        C = Cloud(yaw=.75, zoom=1.05); self.swap([L, a, b, so], [C, tg], t=.45); self.on("c1", "only", d=-.2); t1 = plate("black's turn", 0, 3.35, 54); self.play(C.to("offw", 1.), C.to("yaw", .55), FadeIn(t1), run_time=.8); self.on("c1", "flat", d=-.4); C.set(d=-4.); self.play(C.to("glass", 1.), C.to("d", 0.), run_time=1.1); w1, w2 = plate("white", -4.3, -2.9, 50), plate("black", 4.3, -2.9, 50); self.go(FadeIn(w1), FadeIn(w2))
        self.on("c1", "take", d=-.2); t2 = plate("white's turn", 0, 3.35, 54); self.go(FadeOut(t1), FadeOut(w1), FadeOut(w2), t=.25); self.play(C.to("offw", 0.), C.to("offb", 1.), FadeIn(t2), run_time=.8); self.on("c1", "swapped", d=-.3); w3, w4 = plate("black", -4.3, 2.0, 50, GOLD, GOLD), plate("white", 4.3, 2.0, 50, GOLD, GOLD); self.go(FadeIn(w3), FadeIn(w4)); self.on("c1", "what", 1, d=-.2); q = big("?", 0, .2, 260, GOLD); self.play(C.to("offb", 0.), FadeIn(q, scale=.6), FadeOut(w3), FadeOut(w4), FadeOut(t2), run_time=.6); self.play(C.to("yaw", .8), run_time=self.left("d1", d=-.1))
        # ---- D4
        P = Painted(player, g=0., rim=0., side=0., ask=0., link=0.); co = coords(3.0, .12, 7.0, size=28); self.swap([C, q, tg], [P, co], t=.45); self.on("d1", "d4", d=-.2); self.play(P.to("rim", 1.), run_time=.4); self.on("d1", "after", d=-.3); d4 = plate("D4: black", -4.1, -2.6, 56, GOLD, GOLD); self.play(P.to("g", 1., rate_func=linear), FadeIn(d4), run_time=.7); self.on("d1", "still", d=-.6); self.play(P.to("g", 8., rate_func=linear), run_time=self.left("d1", "eighth", d=.2)); self.on("d1", "play", d=-.3)
        pl = [plate("the model plays black", -4.2, 3.2, 35), plate("the model plays white", -4.2, 3.2, 35)]; self.go(FadeIn(pl[0]), t=.3); self.on("d1", "white", d=-.4); self.go(FadeOut(pl[0]), t=.15); self.play(FadeIn(pl[1]), P.to("side", 1.), run_time=.5); self.on("d1", "what", d=-.2); q = big("?", -4.1, -2.4, 180, GOLD); self.go(FadeOut(d4), t=.2); self.play(P.to("ask", 1.), FadeIn(q), run_time=.4)
        while self.renderer.time < self.T["e1"] - 1.2: self.play(q.animate(rate_func=there_and_back).scale(1.2), run_time=1.0)
        # ---- mine, and one move later yours
        self.on("e1", "its", 1, d=-.4); self.go(FadeOut(pl[1]), t=.15); self.play(P.to("side", 0.), P.to("g", 6.), P.to("ask", 0.), FadeIn(pl[0]), run_time=.6); self.on("e1", "mine", d=-.3); me, yo = big("mine", -4.1, -2.6, 120, GOLD), big("yours", -4.2, -2.6, 110, "#A5A4AB"); self.go(FadeOut(q), t=.15); self.play(FadeIn(me, scale=.7), P.to("link", 1.), run_time=.4)
        self.on("e1", "move", d=-.2); self.play(P.to("g", 7., rate_func=linear), run_time=.6); self.go(FadeOut(pl[0]), FadeOut(me), t=.15); self.play(P.to("side", 1.), P.to("link", 0.), FadeIn(pl[1]), run_time=.5); self.on("e1", "yours", d=-.35); self.go(FadeIn(yo, scale=.7), P.to("link", 1.), t=.35); self.on("e1", "nobody", d=-.2); self.play(P.to("ask", 1.), run_time=.4); self.until(self.T["f1"] - .1)
        # ---- the cloud again
        C = Cloud(yaw=.95, zoom=1.08); self.swap([P, co, yo, pl[1]], [C, tg], t=.45); self.on("f1", "square", d=-.2); C.set(th=1.2); self.play(C.to("glass", 1.), run_time=.4); self.play(C.to("th", 2.1), run_time=1.3); self.play(C.to("th", 3.0), C.to("yaw", .7), run_time=1.3); self.play(C.to("th", 1.9), run_time=1.0); self.on("f1", "what", d=-.2); self.play(C.to("glass", 0.), C.to("yaw", .6), run_time=.8); self.until(self.T["f1"] + 8.3)
        self.play(C.to("my", 1., rate_func=linear), C.to("yaw", .45), run_time=2.2); self.until(self.T["g1"] - .1); self.play(C.to("gap", .75), C.to("zoom", 1.0), run_time=1.2); C.set(th=0., d=0., glass=0.); L1, L2 = plate("yours", -4.4, -3.0, 60, "#C9C8CE", "#8D8C92"), plate("mine", 4.4, -3.0, 60, GOLD, GOLD); self.play(C.to("glass", 1.), FadeIn(L1), FadeIn(L2), run_time=.6); self.play(C.to("yaw", .7), run_time=self.left("h1", d=-.1))
        # ---- on the real model
        B = Painted(bars, p=0., q=0., r=0.); N = [VGroup(label(a, x, -2.92, 38, INK, "BOLD"), label(b, x, -3.36, 32, SOFT, "BOLD")) for x, a, b in ((-4.55, "flat cut", "black or white"), (0, "flat cut", "mine or yours"), (4.55, "bendy probe", "black or white"))]; so = source("Nanda, Lee & Wattenberg 2023, Table 1").shift(DOWN * .08); hd = big("squares read right", 0, 3.4, 52, SOFT); self.swap([C, L1, L2, tg], [B, N[1], hd, so], t=.45)
        def rise(k, x, to, dec): s = [f"{to * j / 24:.{dec}f}%" for j in range(25)]; z = live(lambda: s[int(round(24 * B[k] / (to / 100)))], x, lambda: BASE + FULL * B[k] - 1.15 if B[k] > .27 else -9., 76, BG, all=s); self.add(z); self.play(B.to(k, to / 100), run_time=.7)
        self.on("h1", "99", d=-.5); rise("q", 0, 99.6, 1); self.on("h1", "bendy", d=-.5); self.go(FadeIn(N[2]), t=.3); rise("r", 4.55, 98.7, 1); self.on("h1", "color", d=-.7); self.go(FadeIn(N[0]), t=.3); rise("p", -4.55, 75, 0); self.finish(END)
