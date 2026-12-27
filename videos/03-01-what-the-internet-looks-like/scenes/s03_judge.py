"""3.1, scene 3: the wall goes dark in four waves, a small judge learns its taste, and twins test it."""
from kit import *

T = dict(a1=0.5, b1=9.7, b2=20.0, c1=29.6, c2=39.4, d1=42.1, d2=52.4, e1=65.3, e2=74.3)
END = 81.1
MUSIC = [(0, .55), (9, .6), (19, .7), (28, .4), (40, .5), (52, .6), (62, .45), (76, .65)]


def checked(m, L):
    """In the first shot, one tile is checked every second."""
    order = [(18, c) for c in range(37, 80)]; n = m["seen"]; out = np.full_like(L, .42)
    for k, (i, j) in enumerate(order):
        if n > k: out[i, j] = 1.25 if n < k + 1 else 1.
    return out + (L - out) * m["all"]


def flaw(kind, x, y, s):
    """Four pages that a rule can catch."""
    g = sheet10("plain"); L = -1.05
    if kind == "short": g.add(_line(["Hello."], L, .95, 26, weight="BOLD"), _line(["More soon."], L, .5, 19))
    if kind == "repeat": g.add(*[_line(["Best price today!"], L, 1.2 - .30 * k, 18, weight="SEMIBOLD") for k in range(9)])
    if kind == "symbols": g.add(_line(["#%&  }{ ~~ ||", "@@ ^^ $$ %% #", "}} ]] <> ~ ## &", "|| == %% ;; {{", "~~ ## @@ && !", "$$ ^^ ]] [[ ::", "## %% && || ~", "<> }} == ;; @"], L, 1.1, 20, .31))
    if kind == "german": g.add(_line(["Warum geht", "Brot auf?"], L, 1.1, 22, .36, weight="BOLD"), _line(["Hefe lebt. Sie frisst", "den Zucker im Mehl", "und gibt Gas ab.", "Der Teig ist dehnbar", "und schließt die", "Blasen ein."], L, .25, 15.5, .28))
    return g.scale(s).move_to([x, y, 0])


def _line(lines, x, y, size, gap=None, weight="MEDIUM"): return typed(lines, x, y, size, gap or size * .0165, PENCIL, weight)


def umbrella(x, y, s): g = sheet10("plain"); g.add(_line(["10 benefits of", "owning an umbrella"], -1.08, 1.18, 15.6, .28, weight="BOLD"), _line(["An umbrella is a very", "useful item to own. Many", "people own an umbrella.", "There are many reasons", "to own one. In this", "article we will look at", "the many benefits."], -1.08, .4, 13, .27)); return g.scale(s).move_to([x, y, 0])


def card(lines, x, y, src=None):
    g = VGroup(RoundedRectangle(width=3.75, height=1.62, corner_radius=.12, stroke_width=0, fill_color=PAPER, fill_opacity=1), typed([lines[0]], -1.65, .36, 22, color=PENCIL, weight="BOLD"), typed(lines[1:], -1.65, -.08, 19, .36, PENCIL)); return g.move_to([x, y, 0])


r = np.random.default_rng(8); FOOD = r.integers(0, len(ALL), (5, 7, 2)); SCORE = r.uniform(.35, .95, (5, 7, 2)); SCORE[2, 3] = (.55, .9)


def bench(m, c, v):
    """Thirty-five pairs of twins, each pair with one thing changed between them."""
    for i in range(5):
        for j in range(7):
            o = float(ease(0, 1, v["n"] - (i * 7 + j) * .30))
            if o <= 0: continue
            x0, y0 = -5.76 + 1.92 * j, 2.92 - 1.46 * i
            for q in (0, 1):
                x, y = x0 - .42 + .84 * q, y0; rect(c, x - .24, y - .46, .48, .92, "#8D95A9", o); rect(c, x - .20, y - .42, .40, .84, "#171A24", o); [rect(c, x - .17, y - .37 + .16 * k, .34, .09, "#8D95A9" if k % 2 else SLATE, o) for k in range(5)]
                put(c, ALL[FOOD[i, j, q]], x - .02, y - .40, .40, 0, 1, o); f = float(ease(0, 1, v["n"] - 2.5 - (i * 7 + j) * .30)); rect(c, x + .28, y - .46, .09, .92, FAINT, o); rect(c, x + .28, y - .46, .09, .92 * SCORE[i, j, q] * f, INK, o)


class Judged(VoiceScene):
    T, sid = T, "s03_judge"
    def construct(self):
        W = Wall(cuts=(1., .74, .47, .27, .154), extra=checked, zoom=9., cx=1.5, cy=-.6, seen=.2, all=0.); self.add(W); ill = tag(); clock = plate("one page every second", 0, 3.2, 32); self.play(FadeIn(clock), FadeIn(ill), run_time=.35)
        self.on("a1", "if"); self.play(W.to("seen", 2.4, rate_func=linear), run_time=self.left("a1", "single")); go = self.left("a1", "75"); self.play(W.to("zoom", 2.6, rate_func=rate_functions.ease_in_out_sine), W.to("seen", W["seen"] + go + 1.0, rate_func=linear), W.to("cx", 0.), W.to("cy", 0.), run_time=go); y75 = plate("75 years", 0, 0, 84); self.play(FadeIn(y75, scale=.9), W.to("zoom", 1.8), run_time=.6); self.play(W.to("zoom", 1.), run_time=self.left("b1", None, 0, -.35))
        # ---- four rules
        self.play(FadeOut(y75), FadeOut(clock), W.to("all", 1.), run_time=.5); X = (-4.98, -1.66, 1.66, 4.98); F = []
        for k, (kind, w) in enumerate((("short", "long"), ("repeat", "repeat"), ("symbols", "strange"), ("german", "english"))):
            self.until(self.t("b1", w, 0, -.55)); f = flaw(kind, X[k], .1, 1.26); d = Rectangle(width=3.13, height=4.2, stroke_width=0, fill_color=BG, fill_opacity=.0).move_to(f[0][1])
            if kind == "repeat":
                lines = f[2:]; self.play(FadeIn(f[:2], shift=UP * .3), run_time=.25); self.play(LaggedStart(*[FadeIn(l, shift=DOWN * .12) for l in lines], lag_ratio=.5), run_time=.6)
            else: self.play(FadeIn(f, shift=UP * .3), run_time=.35)
            self.add(d); F += [f, d]; self.play(W.to("p", k + 1., rate_func=linear), d.animate.set_fill(opacity=.66), run_time=min(1.3, max(.7, (self.t("b1", ("repeat", "strange", "english")[k], 0, -.6) if k < 3 else self.T["b2"]) - self.renderer.time)))
        self.on("b2", "real", d=-.2); a = plate("252.6 billion pages", 0, 1.55, 58); self.play(*[FadeOut(m) for m in F], FadeIn(a), run_time=.45); src = source("Olmo 3, 2025: counts before removing copies"); self.on("b2", "olmo"); self.play(FadeIn(src), run_time=.3); self.on("b2", "after"); b = plate("38.8 billion left", 0, .05, 58); self.play(FadeIn(b, shift=DOWN * .15), run_time=.4); self.on("b2", "15"); e = plate("15 in 100 still lit", 0, -1.35, 44); self.play(FadeIn(e), run_time=.35)
        # ---- two tidy pages, and a judge
        self.until(self.T["c1"] - .15); self.play(FadeOut(a), FadeOut(b), FadeOut(e), FadeOut(src), run_time=.35); self.play(W.to("zoom", 4.), W.to("level", .20), run_time=1.1); self.on("c1", "cant"); u, f = umbrella(-3.1, .1, 1.95), sheet10("forum", 1.95, 3.1, .1); self.play(FadeIn(u, shift=RIGHT * .4), FadeIn(f, shift=LEFT * .4), run_time=.45); self.on("c1", "worth"); q = label("?", 0, -.35, 120, INK, "BOLD"); self.play(FadeIn(q, scale=.8), run_time=.35)
        self.on("c1", "second"); J = Judge(0, .1, 1.05); self.play(FadeOut(q), u.animate.scale(.78).move_to([-4.6, .1, 0]), f.animate.scale(.78).move_to([4.6, .1, 0]), FadeIn(J, scale=.8), run_time=.6); self.play(J.turn(.2), run_time=.6); self.play(J.turn(.8), run_time=.6); self.on("c2", "judge"); self.play(J.turn(.35), run_time=.5); self.play(J.turn(.65), run_time=.5); self.play(J.turn(.5), run_time=.4)
        # ---- its taste
        self.on("d1", "project", d=-.4); src = source("Li et al. 2024, DataComp-LM"); self.play(FadeOut(u, shift=LEFT), FadeOut(f, shift=RIGHT), FadeIn(src), J.animate.move_to([0, -.2, 0]), run_time=.45); J.c0 = J.hub.get_center(); good = plate("good examples", 0, 2.75, 36); self.on("d1", "good"); self.play(FadeIn(good), run_time=.3)
        LFT = [card(c, -4.75, 1.95 - 1.95 * k) for k, c in enumerate((["Why is the sky blue?", "Sunlight is a mix of", "colours, and air ..."], ["Why do we yawn?", "Nobody is quite sure,", "but one idea is ..."], ["How do magnets pull?", "Think of lots of tiny", "arrows that all ..."]))]; RGT = [card(c, 4.75, 1.95 - 1.95 * k) for k, c in enumerate((["Write a thank-you.", "Dear all, it was so kind", "of you to come ..."], ["What is 15% of 80?", "Ten percent is 8, and", "half of that is 4 ..."], ["Plan a day in Rome.", "Start early at the", "Forum, then walk ..."]))]
        self.on("d1", "answers"); self.play(LaggedStart(*[FadeIn(m, shift=UP * .25) for p in zip(LFT, RGT) for m in p], lag_ratio=.2), run_time=1.5); self.on("d1", "half"); self.play(*[m.animate.set_opacity(.25) for m in RGT], run_time=.35); red = plate("explained as if you were five", -4.75, -3.18, 22); self.on("d1", "explained", d=-.3); self.play(FadeIn(red), run_time=.3); self.until(self.T["d2"] - .75)
        self.play(*[m.animate(path_arc=.4).scale(.15).move_to(J.box).set_opacity(0) for m in LFT + RGT], FadeOut(red), FadeOut(good), J.turn(.9), run_time=.65); self.remove(*LFT, *RGT)
        # ---- words and pairs of words
        p = sheet10("bread", 1.85, -4.4, .1); self.play(FadeIn(p, shift=RIGHT * .4), J.animate.shift(RIGHT * 2.9), run_time=.4); J.c0 = J.hub.get_center(); J.v = .9
        for k, (s, y, v) in enumerate((("yeast", -.55, .7), ("so it", -2.2, .86), ("because", -1.2, .95), ("breathes out", -1.0, .8))): t = tile(s, -4.2, y, INK, 34, .72).set_z_index(9); self.play(FadeIn(t, scale=.8), run_time=.18); self.play(t.animate.move_to(J.box.get_left() + RIGHT * .3).set_opacity(0), J.turn(v), run_time=.55); self.remove(t)
        self.on("d2", "letter", d=-.5); z = sheet10("words", 1.85, -4.4, .1); self.play(FadeOut(p, shift=UP * .5), FadeIn(z, shift=UP * .5), run_time=.35)
        for s, y, v in (("phone case", .2, .4), ("case phone", -.9, .1)): t = tile(s, -4.2, y, INK, 34, .72).set_z_index(9); self.add(t); self.play(t.animate.move_to(J.box.get_left() + RIGHT * .3).set_opacity(0), J.turn(v), run_time=.55); self.remove(t)
        # ---- one in ten
        self.on("d2", "yet", d=-.2); W2 = Wall(cuts=(1., .1), zoom=2.6); scan = VGroup(*[Line(A(0, -4), A(0, 4), color=INK, stroke_width=w, stroke_opacity=o) for w, o in ((60, .06), (26, .14), (7, 1.))]).move_to([-7.2, 0, 0]); self.play(FadeOut(z), FadeOut(J), FadeOut(src), FadeIn(W2), run_time=.4); self.remove(W); W2.set_z_index(-5); sweep = 2.9; half = 40 / 2.6
        self.add(scan); x0, x1 = .5 - half / 80, .5 + half / 80; W2.set(p=.84 * x0); self.play(W2.to("p", .84 * x1 + .18, rate_func=linear), scan.animate(rate_func=linear).move_to([7.4, 0, 0]), run_time=sweep); self.remove(scan); ten = plate("1 page in 10", 0, 0, 64); self.play(FadeIn(ten, scale=.9), FadeIn(src), run_time=.35)
        # ---- how good is its taste?
        self.until(self.T["e1"] - .1)
        def feed(m, c, v):
            for q, x in ((0, -3.4), (1, 3.4)):
                for j in range(4): u = (m.time * .36 + j / 4) % 1; k = int(m.time * .36 + j / 4) * 5 + j; put(c, (("bread", "forum", "plain", "photo")[k % 4] if q == 0 else ALL[(k * 5) % 10]), x + .4 * np.sin(k + 4 * u) * (1 - u), -4.4 + 3.6 * u, 1.25 * (1 - .45 * u), .4 * np.sin(k + 3 * u), 1., v["on"] * np.sin(np.pi * u) ** .5)
            for x, s in ((-3.4, .86), (3.4, .52)): rect(c, x + 1.45, -.75, .34, 4.0, "#262C3A", v["bars"]); rect(c, x + 1.45, -.75, .34, 4.0 * s * v["score"], INK, v["bars"])
        Fd = Painted(feed, on=0., bars=0., score=0.); a, b = twin(-3.4, 1.25, 4.0), twin(3.4, 1.25, 4.0); self.play(FadeOut(ten), FadeOut(src), FadeOut(W2), run_time=.35); self.add(Fd); self.play(FadeIn(a, shift=UP * .2), FadeIn(b, shift=UP * .2), Fd.to("on", 1.), run_time=.5); self.on("e1", "small"); self.play(*[q[0].animate(rate_func=there_and_back).set_stroke(width=8) for q in (a, b)], run_time=.7); self.on("e1", "give", d=-.2); self.play(Fd.to("bars", 1.), run_time=.3); self.play(Fd.to("score", 1.), run_time=1.1)
        B = Painted(bench, n=0.); self.until(self.T["e2"] - .1); self.play(FadeOut(a), FadeOut(b), Fd.to("_o", 0.), run_time=.3); self.add(B); src = source("Penedo et al. 2024: over 70 models trained"); self.play(B.to("n", 14., rate_func=linear), FadeIn(src, run_time=.4), run_time=3.2); self.finish(END)
