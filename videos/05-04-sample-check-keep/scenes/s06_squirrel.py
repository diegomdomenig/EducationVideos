"""5.4, scene 6: right answers for the wrong reasons. Zelikman et al. 2022, Appendix A.5, Table 1 and section 5."""
from kit import *

T = dict(a1=0.5, a2=13.7, b1=20.6, c1=33.8, d1=47.7, d2=57.0)
END = 67.1
MUSIC = [(0, .4), (12, .3), (19, .15), (21, .5), (33, .5), (46, .7), (52, .45), (60, .35), (66, .3)]


def wood(m, c, v):
    """A tree, a squirrel that runs up it, and a small dog that looks up."""
    a, t = v["a"], m.time
    if a < .01: return
    k = lambda col: rgb(col) * a + rgb(BG) * (1 - a)
    ink(c, k("#1B2130")); c.rectangle(2.2, -4, 5, .75); c.fill(); ink(c, k("#5B4A3C")); c.move_to(4.75, -3.4); c.curve_to(5.05, -2, 5.0, 0, 4.95, 2.4); c.line_to(5.95, 2.4); c.curve_to(5.9, 0, 5.95, -2, 6.35, -3.4); c.close_path(); c.fill()
    for x, y, r in ((4.6, 3.0, 1.0), (5.6, 3.5, 1.2), (6.5, 2.9, 1.0), (5.4, 2.7, .9)): disc(c, x, y + .03 * np.sin(1.3 * t + x), r, k("#3E5A48"))
    for x, y, r in ((4.4, 3.2, .55), (5.7, 3.6, .7), (6.6, 3.2, .5)): disc(c, x, y + .03 * np.sin(1.3 * t + x), r, k("#4F7059"))
    # the squirrel, head up, its tail curled
    s = v["up"]; x, y = 5.35 + .10 * np.sin(18 * s), -2.6 + 3.5 * s; col = k("#D98B4A"); ink(c, k("#B96F35")); c.set_line_width(.26); c.move_to(x + .10, y - .30); c.curve_to(x + .75, y - .55, x + .8, y + .25, x + .42, y + .20); c.stroke(); c.save(); c.translate(x, y); c.scale(.22, .38); ink(c, col); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill(); disc(c, x - .03, y + .43, .17, col); disc(c, x - .12, y + .60, .06, col); disc(c, x + .09, y + .60, .06, col); disc(c, x - .08, y + .47, .03, k("#14161E"))
    # the dog
    b = v["bark"]; x, y = 3.35, -2.75 + .07 * abs(np.sin(9 * t)) * b; col = k("#E9E2D2"); dark = k("#8A7560"); w = .16 * np.sin(11 * t); ink(c, col); c.set_line_width(.13); c.move_to(x - .55, y + .12); c.line_to(x - .88, y + .45 + w); c.stroke()
    c.save(); c.translate(x, y); c.scale(.62, .30); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill(); [stroke(c, [(x + q, y - .1), (x + q, y - .55)], .14, col) for q in (-.42, -.2, .25, .45)]; hx, hy = x + .62, y + .42; c.save(); c.translate(hx, hy); c.rotate(.5 + .12 * b * np.sin(9 * t)); ink(c, col); c.arc(0, 0, .30, 0, 7); c.fill(); c.rectangle(.1, -.13, .42, .25); c.fill(); disc(c, .52, .0, .075, k("#14161E")); disc(c, .10, .12, .045, k("#14161E")); ink(c, dark); c.move_to(-.22, .20); c.line_to(-.36, -.22); c.line_to(-.05, -.02); c.close_path(); c.fill(); c.restore()
    if b > .05:
        for q in range(3): r = .45 + .28 * q + .1 * np.sin(9 * t); ink(c, INK, .8 * b * a); c.set_line_width(.055); c.arc(hx + .35, hy + .25, r, .25, 1.05); c.stroke()


def check(m, c, v):
    calculator(c, 5.0, -.2, 5.0, v["lamp"], v["a"])


XS = (-4.75, 0., 4.75)
def scores(m, c, v):
    for k, n in enumerate((37, 60, 69)):
        f = v[f"n{k}"]
        if f > .001: wall(c, XS[k], .55, 4.1, 4.1, n * f, min(1., f * 6) * v["a"], GOLD if k == 2 else INK)


_g = np.random.default_rng(7); QX, QY = 32, 17; RIGHT = _g.uniform(0, 1, (QY, QX)) < .37
def many(m, c, v):
    """Thousands of questions, one answer each: the tallest bar."""
    w, h = 14.24 / QX, 8. / QY
    for i in range(QY):
        for j in range(QX):
            f = float(np.clip(v["n"] * (QY + 4) - i, 0, 1)) * v["a"]
            if f < .01: continue
            x, y = -7.12 + (j + .5) * w, 4 - (i + .5) * h; on = RIGHT[i, j] * v["win"]; rect(c, x - w * .41, y - h * .41, w * .82, h * .82, rgb("#262C3B") * (1 - on) + rgb(GOLD) * on, f)
            if on < .5: rect(c, x - w * .25, y - .02, w * .5, .04, "#6B7488", f)
            else: tick(c, x, y, .10, f, .045, PENCIL)


class Squirrel(VoiceScene):
    T, sid = T, "s06_squirrel"
    def construct(self):
        Wd = Painted(wood, a=0., up=0., bark=0.); self.add(Wd); src = source(); G = VGroup(*[RoundedRectangle(width=1.5, height=1.15, corner_radius=.18, stroke_color=EDGE, stroke_width=3, fill_color=NODE, fill_opacity=1).move_to([-3 + 1.5 * 0 + 1.75 * k - .5, 0, 0]) for k in range(5)]); L5 = VGroup(*[words(s, 54, INK, "BOLD").move_to(g) for s, g in zip("abcde", G)]); five = VGroup(G, L5).move_to([0, .4, 0]).scale(1.35)
        h = label("common sense", 0, 2.55, 66, INK, "BOLD"); self.play(FadeIn(h), FadeIn(src), FadeIn(G), run_time=.4); self.on("a1", "5", d=-.2); self.play(LaggedStart(*[FadeIn(b, scale=1.4) for b in L5], lag_ratio=.15), run_time=.8); self.on("a1", "key", d=-.4); ky = label("answer key", 0, -2.5, 54, GOLD, "BOLD"); self.play(G[3].animate.set_stroke(GOLD, 9), L5[3].animate.set_color(GOLD), FadeIn(ky), run_time=.4)
        self.on("a1", "fond", d=.1); self.play(FadeOut(h), FadeOut(five), FadeOut(ky), Wd.to("a", 1.), run_time=.5); self.on("a1", "squirrel", d=-.1); self.play(Wd.to("up", 1.), run_time=1.6, rate_func=smooth)
        Q = paper(["A squirrel ran up to it’s home,", "where is the small dog", "likely to be barking up?"], -2.35, 2.25, 40, 8.3, 2.5, .72); O = VGroup(*[typed([s], x, y, 38, 0, INK, "SEMIBOLD")[0] for s, x, y in (("(a) manhattan apartment", -6.4, .15), ("(b) wood", .15, .15), ("(c) neighbor’s yard", -6.4, -.60), ("(d) tree", .15, -.60), ("(e) basket", -6.4, -1.35))]); self.on("a1", "where", d=-.4); self.play(FadeIn(Q, shift=UP * .2), Wd.to("bark", 1.), run_time=.4); self.on("a1", "likely"); self.play(LaggedStart(*[FadeIn(o) for o in O], lag_ratio=.12), run_time=.7)
        # ---- the model's reasoning
        self.until(self.T["a2"] - .2); An = paper(["Squirrels are not small dogs.", "Therefore, the answer is tree (d)."], -2.35, -2.75, 38, 8.3, 1.6, .68); An[1].set_opacity(0); nm = label("the model", -5.35, -1.5, 30, GOLD, "BOLD").set_z_index(13); self.play(FadeIn(An[0]), run_time=.35)
        self.on("a2", "squirrels", d=-.15); self.play(An[1][0].animate.set_opacity(1), run_time=.35); self.on("a2", "therefore", d=-.1); self.play(An[1][1].animate.set_opacity(1), run_time=.35); self.on("a2", "tree", d=0.); self.play(O[3].animate.set_color(GOLD).scale(1.25), run_time=.3); self.until(self.T["a2"] + 5.4); self.play(Wd.to("up", 1.12), run_time=.6)
        # ---- the checker sees one word
        self.on("b1", "bit", d=-.2); s1 = highlight(An[1][0], "#B9C0D0", .8).set_z_index(12); s2 = highlight(An[1][1], GOLD, .8).set_z_index(12); An[1].set_z_index(13); self.play(swipe(s1), run_time=.35); self.on("b1", "1", d=-.1); self.play(swipe(s2), run_time=.35); self.on("b1", "follow", d=-.2); nx = plate("doesn’t follow", -.9, -1.42, 32, WRONG, WRONG); self.play(FadeIn(nx), run_time=.3)
        self.on("b1", "checker", d=-.4); C = Painted(check, a=0., lamp=0.); self.add(C); self.play(Wd.to("a", 0.), FadeOut(nx), *[FadeOut(o) for o in O], C.to("a", 1.), FadeOut(Q), VGroup(An, s1, s2).animate.shift(UP * 2.6), run_time=.5); self.remove(Wd)
        last = plate("tree (d)", -2.35, -.02, 78, GOLD, GOLD).set_z_index(22); dark = Rectangle(width=8.5, height=1.95, stroke_width=0, fill_color=BG, fill_opacity=.82).move_to(An).set_z_index(15); self.on("b1", "looks", d=-.1); self.play(FadeIn(dark), FadeIn(last), run_time=.35); self.on("b1", "answer", d=-.1); self.play(C.to("lamp", 1.), run_time=.25); self.on("b1", "keep", d=-.2); ke = label("keep", -2.35, 2.2, 84, GOLD, "BOLD"); self.play(FadeIn(ke, scale=1.2), run_time=.3)
        self.on("b1", "5", d=-.5); G2 = VGroup(*[RoundedRectangle(width=1.95, height=1.95, corner_radius=.25, stroke_color=EDGE, stroke_width=4, fill_color=NODE, fill_opacity=1).move_to([-5.0 + 2.5 * k, .5, 0]) for k in range(5)]); LL = VGroup(*[words(s, 80, INK, "BOLD").move_to(g) for s, g in zip("abcde", G2)]); self.play(*[FadeOut(m) for m in (An, s1, s2, dark, last, ke)], C.to("a", 0.), FadeIn(G2), FadeIn(LL), run_time=.4); self.remove(C)
        d = glow_dot([-5, 3.2, 0], .17, GOLD).set_z_index(9); self.play(FadeIn(d), run_time=.1)
        for k in (2, 4, 1): self.play(d.animate.move_to([-5 + 2.5 * k, 2.4, 0]), run_time=.27)
        self.play(d.animate.move_to([2.5, 1.65, 0]), G2[3].animate.set_stroke(GOLD, 10), LL[3].animate.set_color(GOLD), run_time=.35); on5 = label("1 in 5, by guessing", 0, -2.1, 62, GOLD, "BOLD"); self.on("b1", "1", 2, d=-.2); self.play(FadeIn(on5), run_time=.3)
        # ---- the scores
        self.until(self.T["c1"] - .1); S = Painted(scores, live=False, a=1., n0=.02, n1=0., n2=0.); self.add(S); hd = [label(s, x, 3.05, 34, c, "BOLD") for s, x, c in zip(("before", "right answers only", "own reasoning"), XS, (INK, INK, GOLD))]; nb = [label(f"{n}%", x, -2.75, 88, c, "BOLD") for n, x, c in zip((37, 60, 69), XS, (INK, INK, GOLD))]; self.play(*[FadeOut(m) for m in (G2, LL, d, on5)], FadeIn(hd[0]), S.to("n0", .25), run_time=.4)
        self.play(S.to("n0", 1.), run_time=2.6, rate_func=linear); self.on("c1", "37", d=-.2); self.play(FadeIn(nb[0], scale=1.2), run_time=.3); self.on("c1", "training", d=-.1); self.play(FadeIn(hd[1]), S.to("n1", 1.), run_time=2.0); self.on("c1", "60", d=-.2); self.play(FadeIn(nb[1], scale=1.2), run_time=.3); self.on("c1", "loop", 1, d=-.1); self.play(FadeIn(hd[2]), S.to("n2", 1.), run_time=2.0); self.on("c1", "69", d=-.2); self.play(FadeIn(nb[2], scale=1.2), run_time=.3)
        # ---- no dice
        self.until(self.T["d1"] - .1); bars = VGroup(*[Rectangle(width=1.5, height=h_, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, -2.2 + h_ / 2, 0]) for x, h_ in zip((-5, -2.5, 0, 2.5, 5), (1.1, 2.0, .7, 4.0, 1.3))]); bl = VGroup(*[label(s, x, -2.85, 44, INK, "BOLD") for s, x in zip("abcde", (-5, -2.5, 0, 2.5, 5))]); il = tag(); self.play(*[FadeOut(m) for m in (*hd, *nb)], S.to("a", 0.), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=.1), FadeIn(bl), FadeIn(il), run_time=.7); self.remove(S)
        b = glow_dot([-4, 2.7, 0], .32, GOLD).set_z_index(9); self.play(FadeIn(b), run_time=.15); self.on("d1", "roll", d=-.15); X = VGroup(*[Line([-4 - .7 * s, 2.0, 0], [-4 + .7 * s, 3.4, 0], color=WRONG, stroke_width=15) for s in (1, -1)]).set_z_index(10); self.play(FadeIn(X), run_time=.2); self.on("d1", "likeliest", d=-.2); self.play(FadeOut(X), FadeOut(b), bars[3].animate.set_fill(GOLD), bl[3].animate.set_color(GOLD), *[q.animate.set_opacity(.3) for k, q in enumerate(bars) if k != 3], run_time=.4)
        self.on("d1", "every", d=-.3); M = Painted(many, live=False, a=1., n=0., win=0.); self.add(M); self.play(FadeOut(bars), FadeOut(bl), M.to("n", 1.), run_time=1.0, rate_func=linear); self.on("d1", "luck", d=-.2); self.play(M.to("win", 1.), run_time=.8); th = plate("thousands of questions", 0, 0, 64, GOLD, GOLD); self.on("d1", "thousands", d=-.3); self.play(FadeIn(th, scale=.9), run_time=.35)
        # ---- the working dissolves
        self.until(self.T["d2"] - .1); good = ["624 + 259", "4 + 9 , 3   C: 1", "2 + 5 , 8 3   C: 0", "6 + 2 , 8 8 3   C: 0", "8 8 3"]; bad = [good[0], "4 9 , , 3 C 1 1", "5 : 5 0 , 3 3 3 C", ", 8 2 C C 0 : 6 6", "8 8 3"]
        pg = VGroup(sheet(7.6, 6.2).move_to([-2.6, .1, 0])).set_z_index(12); tx = typed(good, -5.8, 2.3, 50, 1.1, PENCIL, "SEMIBOLD").set_z_index(13); C = Painted(check, a=0., lamp=0.); self.add(C); self.play(M.to("a", 0.), FadeOut(th), FadeIn(pg), FadeIn(tx), C.to("a", 1.), run_time=.5); self.remove(M)
        self.on("d2", "winners", d=-.3); self.play(C.to("lamp", 1.), run_time=.3); tb = typed(bad, -5.8, 2.3, 50, 1.1, PENCIL, "SEMIBOLD").set_z_index(13); junk = [typed(["", "4 9 , 3 C 1 1", "2 5 5 , 3 3 C", "6 2 , , 8 C : 0", ""][k:k + 1], -5.8, 2.3 - 1.1 * k, 50, 0, PENCIL, "SEMIBOLD")[0].set_z_index(13) if 0 < k < 4 else None for k in range(5)]
        self.on("d2", "wrong", d=-.2); self.play(*[FadeOut(tx[k]) for k in (1, 2, 3)], *[FadeIn(junk[k]) for k in (1, 2, 3)], run_time=.6); self.on("d2", "dissolved", d=-.2); self.play(LaggedStart(*[AnimationGroup(FadeOut(junk[k]), FadeIn(tb[k])) for k in (1, 2, 3)], lag_ratio=.3), run_time=.8)
        self.on("d2", "stuck", d=-.5); sk = plate("stuck", 4.95, 3.15, 54, WRONG, WRONG); self.play(FadeIn(sk, scale=1.15), run_time=.3); self.finish(END)
