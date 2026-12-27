"""7.1, scene 2: the apples, and eight examples with and without their lines."""
from kit import *

T = dict(a1=0.4, b1=14.9, c1=29.2, d1=43.6, e1=49.9)
END = 60.1
MUSIC = [(0, .5), (12, .3), (16, .5), (30, .4), (42, .1), (45, .8), (52, .5)]
GREEN = "#9CC96B"; SEAT = [(-6.0 + 1.05 * (i % 12), .72 - 1.05 * (i // 12)) for i in range(23)]; NEW = [(-1.9 + 1.05 * i, 1.45) for i in range(6)]


def apple(c, x, y, r, a=1.):
    if a < .01: return
    glow(c, x, y, 1.9 * r, GREEN, .18 * a)
    for s in (-1, 1): g = cairo.RadialGradient(x - .3 * r, y + .4 * r, 0, x, y, 1.25 * r); k = rgb(GREEN); g.add_color_stop_rgba(0, *np.minimum(1, k * .7 + .3), a); g.add_color_stop_rgba(1, *(k * .62), a); c.set_source(g); c.arc(x + s * .28 * r, y, .78 * r, 0, 7); c.fill()
    stroke(c, [(x, y + .55 * r), (x + .15 * r, y + 1.15 * r)], .13 * r, "#7A5B3A", a)


class Apples(Painted):
    """in: they roll in; use: twenty fall into the pot; buy: six more"""
    def __init__(self): super().__init__(Apples.paint, z=-4, roll=0., use=0., buy=0., a=1., pot=0.)
    def paint(self, c, v):
        a = v["a"]; glow(c, 0, .3, 7, "#5D6B8F", .20 * a); o = v["pot"] * a
        for i, (x, y) in enumerate(SEAT):
            q = ease(0, 1, clip01(v["roll"] * 2.2 - i * .05)); X, Y = mix(x - 13, x, q), y
            if i < 20 and v["use"] > 0: u = clip01(v["use"] * 2.4 - i * .07); X, Y = mix(X, .4 * np.sin(i), ease(0, .7, u)), y + 1.1 * np.sin(np.pi * u) * (u < 1) - (y + 2.9) * u ** 2
            elif i >= 20: b = ease(0, 1, v["use"]); X, Y = mix(X, -4.7 + 1.18 * (i - 20), b), mix(y, 1.1, b)
            if i < 20 and v["use"] > 0 and clip01(v["use"] * 2.4 - i * .07) > .97: continue
            apple(c, X, Y, .43, a)
        for i in range(6): q = ease(0, 1, clip01(v["buy"] * 1.8 - i * .13)); q > .01 and apple(c, mix(13, -1.16 + 1.18 * i, q), 1.1, .43, a)
        if o > .01: c.save(); c.translate(0, -2.9); box(c, 0, .1, 4.6, 1.35, .25, "#59617A", o, "#8A90A0", .05); box(c, 0, .80, 5.0, .22, .1, "#8A90A0", o); [stroke(c, [(s * 2.3, .4), (s * 2.75, .4), (s * 2.75, .05), (s * 2.3, .05)], .12, "#8A90A0", o) for s in (-1, 1)]; [glow(c, -1.2 + 1.2 * k, 1.5 + .25 * np.sin(2 * self.time + k), .6, INK, .16 * o * clip01(v["use"] * 3 - 1)) for k in range(3)]; c.restore()


def page(x, w, rows, title_, h=6.1): return VGroup(sheet(w, h).move_to([x, .1, 0]), label(title_, x, 2.45, 42, PENCIL, "BOLD")).set_z_index(2)


class Cards(Painted):
    """Eight worked examples, answers only (open = 0) or with their lines (open = 1), and two scores."""
    def __init__(self): super().__init__(Cards.paint, z=-4, a=1., n=0., open=0., b0=0., b1=0., ask=0., test=0.)
    def paint(self, c, v):
        a = v["a"]; glow(c, -3.3, 0, 5, "#5D6B8F", .18 * a)
        for i in range(100):
            o = clip01(v["test"] * 12 - i / 9) * clip01(1 - v["n"]) * a; x, y = -5.9 + .60 * (i % 10), 2.3 - .56 * (i // 10); o > .01 and (box(c, x, y, .48, .44, .05, PAPER, o), rect(c, x - .16, y + .06, .32, .05, "#8D8675", o), rect(c, x - .16, y - .06, .22, .05, "#8D8675", o))
        for i in range(8):
            o = clip01(v["n"] - i) * a; x, y = -5.55 + 1.55 * (i % 4), 1.3 - 3.0 * (i // 4); k = v["open"]; h = mix(1.5, 2.75, ease(0, 1, clip01(k * 1.8 - i * .1))); box(c, x, y, 1.36, h, .08, PAPER, o); top = y + h / 2
            [rect(c, x - .52, top - .28 - .20 * q, 1.04 * w, .09, "#8D8675", o) for q, w in enumerate((1, .92, .6))]; p = clip01(k * 1.8 - i * .1); [rect(c, x - .52, top - 1.05 - .23 * q, 1.04 * w * clip01(4 * p - q), .10, "#A9822C", o) for q, w in enumerate((.95, .8, .9, .7))]; rect(c, x - .52, y - h / 2 + .18, .5, .16, PENCIL, o)
        for x, k, hh in ((2.35, "b0", 17.9), (5.15, "b1", 56.9)): v[k] > .01 and bar(c, x, -2.75, 1.7, .088 * hh * v[k], INK, a)
        if v["ask"] > .01: q = .5 + .5 * np.sin(4 * self.time); dashed(c, [(4.3, -2.75), (4.3, 2.35), (6.0, 2.35), (6.0, -2.75)], .05, INK, (.45 + .4 * q) * v["ask"] * a)
        stroke(c, [(1.1, -2.75), (6.5, -2.75)], .05, SOFT, a * clip01(v["b0"] * 5 + v["ask"]))


def point(m, c, v):
    a = v["a"]; paper(c, 3.6, .15, 4.6, 5.6, a, v["ln"], .62, 5, 0., 1 - v["go"]); g = v["go"]; arrow(c, (-5.6, .15), (-5.6 + 6.6 * g, .15), .30, LAMP, a * clip01(4 * g), .95)
    for i in range(8): o = a * (1 - .45 * g); box(c, -5.7 + 1.0 * (i % 4), 1.75 - 3.2 * (i // 4), .82, 1.2, .06, PAPER, o); [rect(c, -5.99 + 1.0 * (i % 4), 2.1 - 3.2 * (i // 4) - .2 * k, .58, .08, "#8D8675", o) for k in range(4)]


class Eight(VoiceScene):
    T = T
    def construct(self):
        P = Apples(); s0 = source("after Wei et al. 2022, Figure 1"); Z = page(0, 12, 0, "a question from the paper"); z = typed(["The cafeteria had 23 apples.", "If they used 20 to make lunch", "and bought 6 more, how many", "apples do they have?"], -5.1, 1.2, 50, .98, "#5E584A").set_z_index(3); self.play(FadeIn(Z), FadeIn(s0), run_time=.3); self.on("a1", .6); self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * .2) for x in z], lag_ratio=.8), run_time=4.4); self.on("a1", 5.9); self.play(FadeOut(Z), FadeOut(z), FadeIn(P), run_time=.35); t = big("23", 0, 2.75, 110); self.play(P.to("roll", 1.), FadeIn(t), run_time=1.3); self.on("a1", 8.2, d=-.3); t2 = big("23 − 20", 0, 2.75, 110); self.play(P.to("pot", 1.), run_time=.3); self.play(P.to("use", 1.), FadeOut(t), FadeIn(t2), run_time=1.5); self.on("a1", 10.1); t3 = big("23 − 20 + 6 = ?", 0, 2.75, 110); self.play(P.to("buy", 1.), FadeOut(t2), FadeIn(t3), run_time=1.2)
        self.on("a1", 12.6); no = plate("The answer is 27.", 0, -.75, 74, WRONG, WRONG); self.go(FadeIn(no, scale=1.15), t=.3)
        # ---- one thing is changed
        self.until(self.T["b1"] - .1); L, R = page(-3.45, 6.4, 5, "the example"), page(3.45, 6.4, 5, "the question"); self.play(FadeOut(P), FadeOut(t3), FadeOut(no), FadeIn(L), FadeIn(R), run_time=.4); self.remove(P); y0 = 1.65; q1 = typed(["Roger has 5 tennis balls.", "He buys 2 more cans", "of 3. How many now?"], -6.3, y0, 36, .56, "#5E584A"); q2 = typed(["23 apples, 20 used,", "6 more bought.", "How many now?"], .6, y0, 36, .56, "#5E584A"); [x.set_z_index(3) for x in (q1, q2)]; self.go(FadeIn(q1), FadeIn(q2), t=.35)
        self.on("b1", 2.7); a1 = typed(["The answer is 11."], -6.3, -.65, 42, .6, PENCIL, "BOLD").set_z_index(3); w = typed(["The answer is 27."], .6, -.65, 42, .6, "#C4202F", "BOLD").set_z_index(3); self.go(FadeIn(a1), FadeIn(w), t=.3); self.on("b1", 5.2); a2 = typed(["5 balls to start with.", "2 cans of 3 is 6.", "5 + 6 = 11."], -6.3, -.45, 40, .60, "#8A6414", "BOLD").set_z_index(3); self.play(a1.animate.shift(DOWN * 1.65), LaggedStart(*[FadeIn(x, shift=DOWN * .15) for x in a2], lag_ratio=.5), run_time=1.6); self.on("b1", 7.6); self.go(FadeOut(w), t=.3)
        b = typed(["23 − 20 = 3", "3 + 6 = 9"], .6, -.45, 50, .74, "#8A6414", "BOLD").set_z_index(3); e = typed(["The answer is 9."], .6, -2.3, 42, .6, PENCIL, "BOLD").set_z_index(3); self.on("b1", 8.9); self.go(FadeIn(b[0], shift=RIGHT * .2), t=.4); self.on("b1", 11.3); self.go(FadeIn(b[1], shift=RIGHT * .2), t=.4); self.on("b1", 12.7); self.go(FadeIn(e, shift=RIGHT * .2), t=.35); hl = highlight(VGroup(*b), "#F2C14E", .45).set_z_index(2.5); self.go(FadeIn(hl), t=.4)
        # ---- the whole test
        self.until(self.T["c1"] - .1); C = Cards(); s1 = source("Wei et al. 2022, Table 1 · PaLM 540B, GSM8K"); self.play(*[FadeOut(x) for x in (L, R, q1, q2, a1, a2, b, e, hl, s0)], FadeIn(C), FadeIn(s1), run_time=.4); hd = big("solved, out of 100", 3.75, 3.25, 44, SOFT); self.play(C.to("test", 1., rate_func=linear), run_time=2.0); self.on("c1", 2.7); self.go(FadeIn(hd), t=.3); self.on("c1", 4.2); self.play(C.to("n", 8.), run_time=1.6); ao = big("8 examples, answers only", -3.2, 3.25, 44); self.on("c1", 5.7); self.go(FadeIn(ao), t=.3); self.on("c1", 7.9); n0 = big("18", 2.35, -.42, 92); self.play(C.to("b0", 1.), FadeIn(n0), run_time=.6); self.on("c1", 9.0); self.go(C.to("ask", 1.)); qm = big("?", 5.15, -.2, 150); self.go(FadeIn(qm)); self.on("c1", 11.1, d=-.3); al = big("8 examples, with lines", -3.2, 3.25, 44, GOLD); self.play(C.to("open", 1.), FadeOut(ao), FadeIn(al), run_time=1.6)
        self.on("d1", .55); n1 = big("57", 5.15, 2.98, 92, GOLD); self.play(C.to("ask", 0.), FadeOut(qm), C.to("b1", 1.), FadeOut(hd), run_time=.7); self.go(FadeIn(n1, scale=1.3), t=.25); self.on("d1", 2.6); ch = plate("chain of thought", 0, 0, 96, GOLD, GOLD); self.play(FadeIn(ch, scale=.9), FadeOut(n0), FadeOut(n1), C.to("a", .3), run_time=.35); self.on("d1", 4.0); self.play(ch.animate.shift(UP * .75), run_time=.35); zero = plate("weights changed: 0", 0, -.75, 60); self.go(FadeIn(zero))
        # ---- pointing
        self.until(self.T["e1"] - .1); Q = Painted(point, a=1., go=0., ln=0.); self.play(*[FadeOut(x) for x in (C, al, ch, zero, s1)], FadeIn(Q), run_time=.4); self.remove(C); self.on("e1", 3.6); self.play(Q.to("go", 1.), run_time=1.3); self.on("e1", 6.0); wb = big("write, then answer", -2.9, -3.2, 54, LAMP); self.play(Q.to("ln", 8.), FadeIn(wb), run_time=2.0); self.on("e1", 8.2); wy = big("why?", -2.9, 3.3, 72); self.go(FadeIn(wy, scale=1.2)); self.play(Q.to("ln", 9.), wy.animate(rate_func=there_and_back).scale(1.12), run_time=.9); self.finish(END)
