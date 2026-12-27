"""8.4, scene 3: on the great clock the neighbours get nearly the same score. A faster hand scatters the numbers, does the same sum, and breaks the tie."""
from kit import *

T = dict(a1=0.4, b1=18.8, c1=30.4, d1=44.3, e1=56.5, f1=72.3)
END = 77.8
MUSIC = [(0, .5), (15, .3), (20, .55), (32, .5), (43, .35), (47, .7), (58, .5), (70, .75), (77, .45)]


def zoomed(m, c, v):
    """The scores of the great clock for the answer nine, seen from closer and closer. span: how many hours fit into the frame."""
    n = v["span"]; mid = mix(56, 9, sm(110, 30, n)) if n > 30 else 9; z = sm(30, 113, n); y0, tall = mix(-2.55, 0, z), mix(4.6, 3., z)
    for h in range(int(mid - n / 2) - 2, int(mid + n / 2) + 3):
        x = (h - mid) / n * 13.0
        if abs(x) > 7.2: continue
        s = float(score(1, h - 9)); w = .62 / n * 13; shake = v["shake"] * .16 * np.sin(6.1 * m.time + 2.1 * h); top = (tall * s if n > 8 else tall * (.93 + (s - .93))) + shake; g = h % P == 9; win = v["wrong"] > .5 and h == 10; col = WRONG if win else GOLD if g and v["wrong"] < .5 else INK
        if g or win: glow(c, x, y0 + top, 1.1, col, .7)
        rect(c, x - w / 2, min(y0 + (0 if n < 12 else 0), y0 + top) if s > 0 else y0 + top * .45, w, abs(top) if s > 0 else -top * .45, col, 1. if s > 0 else .5)
    stroke(c, [(-7.2, y0), (7.2, y0)], .035, "#AEB7CA")
def three(m, c, v):
    for i, x in enumerate((-4.55, 0, 4.55)): h = 1.4 + .5 * m.time * .5 + .11 * i; face(c, x, .25, 2.05, 1.); [disc(c, *at(x, .25, 1.88, q), .035, "#AEB7CA") for q in range(12)]; hand(c, x, .25, 1.62, h, w=.12)
def pair(m, c, v): h = v["h"]; dial(c, -3.45, 0, 3.15, a=v["a"]); hand(c, -3.45, 0, 1.85, h, a=v["a"], w=.12); x, r = mix(3.45, 2.55, v["go"]), mix(3.15, 3.65, v["go"]); dial(c, x, 0, r, 5, placed=v["placed"]); hand(c, x, 0, .585 * r, 5 * h, color=INK, w=.12, a=v["ha"])
XB, RB = 2.55, 3.65
def mess(m, c, v):
    g = v["gold"] > .5; dial(c, XB, 0, RB, 5, gold=(5,) if g else (), lift={10: v["l10"], 7: v["l7"], 12: v["l12"], 4: v["nb"], 6: v["nb"]})
    if v["hops"] > 0: star(c, XB, 0, .60 * RB, 5, v["hops"] / 12, GOLD if v["hops"] < 12.01 else WARM, 1., .06, 12, True)
    sweep(c, XB, 0, .585 * RB, 2, v["h"], a=v["w"], w=.08); hand(c, XB, 0, .585 * RB, v["h"], a=v["ha"], w=.13, color=GOLD if g else INK)
H12 = [12, *range(1, 12)]; H = list(range(1, 13)); BX = lambda h: -6.0 + 12.0 * (h - 1) / 11
def rows(m, c, v):
    """Both dials' scores for the answer five: the slow hand on top, the fast one below. add: they slide together and are added."""
    q = v["add"]; ya, yb = mix(1.75, -.3, q), mix(-1.75, -.3, q); tall = 1.30; n4 = v["four"]
    for h in H:
        s, f = float(score(1, h - 5, 12)), float(score(5, h - 5, 12)); g = h == 5; x = BX(h); w = .60; dim = 1. if g or h == 4 and n4 > .5 or q > .5 else 1 - .55 * v["focus"]
        up = sm(0, 1, v["up"] * 2.2 - h / 12)
        for y0, val, col in ((ya, mix(s, s + f, q), INK), (yb, mix(f, s + f, q), "#C9D0E0")):
            top = val * tall * up
            if g: glow(c, x, y0 + top, .8, GOLD, .7 * up)
            rect(c, x - w / 2, min(y0, y0 + top), w, abs(top), GOLD if g else col, dim * (1. if val > 0 else .6))
        stamp(c, S["g" if g else "n"][h], x, -3.45, 1., .95)
    for y0 in (ya, yb): stroke(c, [(-6.6, y0), (6.6, y0)], .03, "#AEB7CA")
    if v["one"] > .01: y = -.3 + tall; [stroke(c, [(x, y), (x + .16, y)], .045, WARM, v["one"]) for x in np.arange(-6.6, -6.6 + 13.2 * v["one"], .32)]


class Dials(VoiceScene):
    T, sid = T, "s03_dials"
    def construct(self):
        numerals(); Z = Painted(zoomed, span=113., shake=0., wrong=0.); self.go(FadeIn(Z), t=.35); self.on("a1", "trouble", d=-.3); self.play(Z.to("span", 3.35), run_time=1.5); k = 13 / 3.35; n = VGroup(big("9", 0, -3.3, 80, GOLD), big("8", -k, -3.3, 80), big("10", k, -3.3, 80)); one = big("1", 0, 3.0, 88, GOLD); lo = VGroup(big("0.998", -k, 3.0, 88), big("0.998", k, 3.0, 88)); self.go(FadeIn(n), t=.3); self.on("a1", "score", d=-.2); self.go(FadeIn(one), t=.3); self.on("a1", "0", d=-.2); self.go(FadeIn(lo), t=.3); self.on("a1", "smallest", d=0.); self.play(Z.to("shake", 1.), run_time=.5); self.on("a1", "wrong", d=-.25); Z.set(wrong=1.); x = big("10?", k, .2, 84, BG); self.go(FadeIn(x), t=.25)
        self.on("a1", "weve", d=-.3); D3 = Painted(three, q=0.); self.swap([Z, n, one, lo, x], [D3], t=.5); tx = VGroup(*[big(s, x, -2.9, 72) for s, x in (("8", -4.55), ("9", 0), ("10", 4.55))]); self.go(FadeIn(tx), t=.3); hd = big("a slow hand", 0, 3.2, 76, SOFT); self.on("a1", "slow", d=-.2); self.go(FadeIn(hd), t=.3); self.on("a1", "what", d=0.); self.play(FadeOut(hd), run_time=.2); qq = big("What would you do?", 0, 3.2, 84, GOLD); self.go(FadeIn(qq), t=.35)
        # ---- a faster hand
        self.until(self.T["b1"] - .3); V = Painted(pair, h=0., placed=0., a=1., ha=1., go=0.); self.swap([D3, tx, qq], [V], t=.5); la = big("× 1", -3.45, -1.0, 64); lb = big("× 5", 3.45, -1.0, 64, GOLD); self.on("b1", "turn", d=-.1); self.go(FadeIn(la), FadeIn(lb), t=.3)
        self.on("b1", "on", d=-.1); self.play(V.to("h", 1.), run_time=self.left("b1", "5", 1, d=0.)); self.play(V.to("placed", 1.), run_time=.3); self.play(V.to("h", 2.), run_time=self.left("b1", "10", d=0.)); self.play(V.to("placed", 2.), run_time=.3); self.play(V.to("h", 3.), run_time=self.left("b1", "3", 1, d=0.)); self.play(V.to("placed", 3.), run_time=.25); self.play(V.to("h", 12., rate_func=linear), V.to("placed", 12., rate_func=linear), run_time=1.9)
        # ---- would you trust it?
        self.until(self.T["c1"] - .2); self.play(FadeOut(la), FadeOut(lb), run_time=.2); self.play(V.to("a", 0.), V.to("ha", 0.), V.to("go", 1.), run_time=.7); M = Painted(mess, gold=0., l10=0., l7=0., l12=0., nb=0., hops=0., h=2., w=0., ha=0.); self.remove(V); self.add(M); X = -4.15; su = big("10 + 7", X, 2.6, 110); q = big("?", X, -.9, 260, GOLD); self.on("c1", "our", d=-.2); self.go(FadeIn(su), t=.35); self.on("c1", "10", d=-.1); self.play(M.to("l10", 1.), M.to("ha", 1.), run_time=.4); self.on("c1", "7", d=-.1); self.play(M.to("l7", 1.), run_time=.4); self.on("c1", "turn", d=0.); M.set(w=1.); self.play(M.to("l10", 0.), M.to("h", 8.5), run_time=1.5); self.play(M.to("h", 9.8, rate_func=linear), M.to("l7", 0.), FadeIn(q), run_time=.9); self.play(M.to("h", 11.6, rate_func=linear), run_time=max(.5, self.T["d1"] - self.renderer.time - .05))
        self.play(M.to("h", 13.), run_time=.6); self.on("d1", "5", d=-.1); r = big("= 5", X, -.6, 230, GOLD); self.play(FadeOut(q), run_time=.15); self.play(M.to("gold", 1.), FadeIn(r, scale=1.3), run_time=.35)
        self.on("d1", "10", d=-.3); self.play(FadeOut(r), M.to("ha", 0.), M.to("w", 0.), M.to("gold", 0.), run_time=.25); hp = ValueTracker(0.); cnt = live(lambda: str(int(round(hp.get_value()))), X, -1.1, 200, GOLD, all=[str(i) for i in range(18)]); st = big("steps", X, -2.1, 80, SOFT); self.go(FadeIn(cnt), FadeIn(st), t=.2); self.play(M.to("hops", 10., rate_func=linear), hp.animate(rate_func=linear).set_value(10.), run_time=self.left("d1", "7", d=0.)); self.play(M.to("hops", 17., rate_func=linear), hp.animate(rate_func=linear).set_value(17.), run_time=.9); self.play(M.to("gold", 1.), run_time=.2)
        self.on("d1", "12", d=.0); M.set(gold=0.); self.play(M.to("hops", .01), hp.animate.set_value(0.), run_time=.3); self.play(M.to("hops", 12., rate_func=linear), hp.animate(rate_func=linear).set_value(12.), run_time=self.left("d1", "back", d=.1)); self.play(M.to("l12", 1.), run_time=.3); self.on("d1", "17", 1, d=0.); self.play(M.to("hops", 17., rate_func=linear), M.to("l12", 0.), hp.animate(rate_func=linear).set_value(17.), run_time=1.2); self.on("d1", "5", 1, d=-.1); self.play(M.to("gold", 1.), run_time=.3)
        # ---- the neighbours
        self.until(self.T["e1"] - .1); self.play(FadeOut(cnt), FadeOut(st), FadeOut(su), M.to("hops", 0.), run_time=.25); nb = VGroup(big("4 and 6", X, .7, 92), big("far from 5", X, -.7, 66, SOFT)); self.on("e1", "4", d=-.2); self.play(M.to("nb", 1.), FadeIn(nb), run_time=.4)
        self.on("e1", "so", d=-.1); s1, s5 = big("× 1", -5.4, 2.65, 72), big("× 5", -5.4, -.85, 72, GOLD); R = Painted(rows, up=1., add=0., focus=0., four=0., one=0.); self.swap([M, nb], [R], t=.4); self.go(FadeIn(s1), FadeIn(s5), t=.3); self.on("e1", "5", 1, d=-.2); a = big("1", BX(5), 3.35, 60, GOLD); b = big("1", BX(5) , -.12, 60, GOLD); self.play(R.to("focus", 1.), FadeIn(a), FadeIn(b), run_time=.35); self.on("e1", "4", 1, d=-.3); self.play(R.to("four", 1.), run_time=.3); self.on("e1", "0", d=-.1); c4 = big("0.87", BX(4) - .17, 3.2, 48); self.go(FadeIn(c4), t=.3); self.on("e1", "exactly", d=-.1); d4 = big("−0.87", BX(4) - .05, -1.42, 43); self.go(FadeIn(d4), t=.3)
        self.on("e1", "its", d=-.5); self.play(*[FadeOut(z) for z in (a, b, c4, d4, s1, s5)], run_time=.2); self.play(R.to("add", 1.), run_time=.8); two = big("2", BX(5), 2.85, 84, GOLD); z0 = big("0", BX(4), .2, 70); self.go(FadeIn(two), FadeIn(z0), t=.25); self.on("f1", "more", d=-.2); o = big("1", 6.35, 1.35, 60, WARM); self.play(R.to("one", 1.), FadeIn(o), run_time=.6); self.finish(END)
