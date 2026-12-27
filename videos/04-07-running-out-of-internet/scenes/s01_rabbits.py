"""4.7, scene 1: a passage about churches, nine rounds of copying, and then the jackrabbits."""
from kit import *

T = dict(a1=0.4, b1=12.7, c1=23.7, d1=37.6)
END = 54.7
MUSIC = [(0, .5), (12, .7), (24, .5), (27, .15), (31, .75), (39, .5), (52, .8), (58, .4)]
AMBER = "#8A4B00"
PASS = ["... was typically accomplished by a master mason", "and a small team of itinerant masons ... But other", "authors reject this model, suggesting instead that", "leading architects designed the parish church", "towers based on early examples of Perpendicular"]
GEN0 = ["Revival architecture such as St. John's Cathedral", "in London. The earliest surviving example ... is", "found in the 18th-century Church of Our Lady of", "Guernsey, which dates from the late 19th century."]
GEN9 = ["architecture. In addition to being home to some", "of the world's largest populations of black-tailed", "jackrabbits, white-tailed jackrabbits, blue-tailed", "jackrabbits, red-tailed jackrabbits, yellow"]
TAILS = ["#1F1C18", "#FBF8EF", "#3B82F6", "#D8404E"]


def paper(m, c, v):
    c.save(); c.translate(0, -v["low"]); rect(c, -6.85, -3.55, 13.8, 7.2, "#000000", .4); rect(c, -6.9, -3.45, 13.8, 7.2, PAPER)
    church(c, 2.2, -2.35, .97, v["ch"]); stroke(c, [(-6.4, -2.36), (6.5, -2.36)], .03, "#4A4234", .7 * v["ch"]); r = np.random.default_rng(5)
    for _ in range(46): x = r.uniform(-6.3, 6.4); y = r.uniform(-3.2, -2.42); stroke(c, [(x, y), (x + .05, y + .13)], .02, "#7C7355", .7 * v["ch"])
    for k in range(4):
        u = v[f"r{k}"]
        if u > .001: x1 = 4.6 - 2.45 * k; x = mix(-8.2, x1, min(1, u)); n = 3; h = (u * n) % 1 if u < 1 else 0.; rabbit(c, x, -3.22, 1.12, TAILS[k], 1, 1., hop=h + .001 if u < 1 else (.5 - .5 * np.cos(2 * np.pi * ((m.time * .9 + k * .23) % 1))) * .35 if v["jig"] > .5 else 0.)
    c.restore()


def chain(m, c, v):
    """Pages coming towards us, one for each round; a model sits between two pages."""
    p = v["p"]
    for k in range(10, -1, -1):
        d = k - p
        if d < -.7 or d > 7: continue
        s = 1 / (1 + .55 * max(d, -1.2)); x, y = 9.0 * (1 - s) - 2.4 * s, 1.7 * (1 - s) - .2 * s; o = clip01((d + .7) / .6) * clip01((7 - d) / 2)
        if k < 10: mini(c, x + 3.4 * s, y - 1.5 * s, 2.5 * s, o, .5, k)
        page(c, x - 1.75 * s, y - 2.35 * s, 3.5 * s, 4.6 * s, 40 + k, o, 11)


def two(m, c, v):
    for side, bad in ((-1, 1), (1, 0)):
        for k in range(4):
            o = clip01(v["n" if bad else "n2"] * 4 - k); x = side * 3.55 + (3.55 * v["mid"] if side < 0 else 0) + (k - 1.5) * 1.58; page(c, x - .73, -2.87, 1.46, 2.06, 90 + k, o, 6, lit=0., color=mix(rgb("#4A4B52"), rgb(WRONG), .30 * k) if bad else "#4A4B52")
            if bad and k > 0: rabbit(c, x, -2.8, .36 + .12 * (k - 1), TAILS[k % 4], 1, o)
    rect(c, -.015, -3.0, .03, 6.2, EDGE, .8 * v["n2"])


class Rabbits(S):
    T, sid = T, "s01_rabbits"
    def construct(self):
        P = Painted(paper, live=True, a=1., ch=1., low=0., r0=0., r1=0., r2=0., r3=0., jig=0.); self.add(P); q = typed(PASS, -6.45, 3.0, 24, .42, PENCIL).set_z_index(3); self.add(q); s = src("Shumailov et al. 2024, Example 1, shortened").set_color("#6E6A5E").shift(UP * 7.05 + LEFT * .1); s.set_z_index(6); self.add(s)
        self.on("a1", "masons", d=-.2); w = VGroup(*[highlight(VGroup(*m), GOLD, .55).set_z_index(2) for m in (q[0][-11:], q[1][-26:-11])]); self.play(*[GrowFromEdge(x, LEFT) for x in w], run_time=.6)
        self.on("a1", "wrote", d=-.2); g = typed(GEN0, -6.45, .62, 25, .42, AMBER, "BOLD").set_z_index(3); self.play(FadeOut(w), run_time=.2); self.play(LaggedStart(*[FadeIn(ch) for l in g for ch in l], lag_ratio=.25, run_time=2.1))
        self.on("a1", "not", d=-.1); under = lambda m: pen([(mix(m.get_left()[0], m.get_right()[0], f), m.get_bottom()[1] - .06 - .02 * (f == .5)) for f in (0, .5, 1)]); u = VGroup(under(g[2][10:22]), under(g[3][-16:])).set_z_index(5); self.play(Create(u[0]), Create(u[1]), run_time=.6)
        # ---- nine rounds
        self.until(self.T["b1"] - .1); C = Painted(chain, z=-6, live=True, a=0., p=0.); self.add(C); self.play(P.to("a", 0), FadeOut(q), FadeOut(g), FadeOut(u), C.to("a", 1), FadeOut(s), run_time=.5); self.remove(P); lab = plate("one model writes, the next one reads", 0, 3.35, 30); self.play(FadeIn(lab), run_time=.3); n = ValueTracker(0)
        cnt = redraw(lambda: VGroup(label("round", -5.6, -2.55, 30, SOFT), label(str(int(round(n.get_value()))), -5.6, -3.45, 66, GOLD, "BOLD")).set_z_index(15) if n.get_value() > .5 else VGroup()); self.add(cnt)
        for k, (wd, nth) in enumerate((("next", 1), ("second", 1))): self.on("b1", wd, nth, d=-.2); self.play(C.to("p", k + 1), n.animate.set_value(k + 1), run_time=.9)
        self.on("b1", "went", d=-.4); self.play(C.v["p"].animate.set_value(9), n.animate.set_value(9), run_time=self.left("b1", "this", 2, d=-.2, least=1.6), rate_func=rate_functions.ease_in_out_quad)
        # ---- the rabbits
        self.on("b1", "carries", d=-.6); P.set(a=0., r0=0.); self.add(P); q = typed(PASS, -6.45, 3.0, 24, .42, PENCIL).set_z_index(3); self.play(C.to("a", 0), FadeOut(lab), P.to("a", 1), FadeIn(q), FadeIn(s), run_time=.5); self.remove(C, cnt)
        g = typed(GEN9, -6.45, .62, 25, .42, AMBER, "BOLD").set_z_index(3); self.on("c1", "architecture", d=-.2); self.play(LaggedStart(*[FadeIn(ch) for ch in g[0][:13]], lag_ratio=.3, run_time=.5)); rest = [ch for ch in g[0][13:]] + [ch for ch in g[1][:-12]]; self.on("c1", "place", d=-.2); self.play(LaggedStart(*[FadeIn(ch) for ch in rest], lag_ratio=.3, run_time=2.0)); parts = [[*g[1][-12:], *g[2][:12]], [*g[2][12:36]], [*g[2][36:], *g[3][:12]], [*g[3][12:]]]
        for k, wd in enumerate(("black", "white", "blue", "red")): self.on("c1", wd, d=-.45); self.play(LaggedStart(*[FadeIn(ch) for ch in parts[k]], lag_ratio=.2, run_time=.8), P.to(f"r{k}", 1., rate_func=linear), run_time=.95)
        P.set(jig=1.)
        # ---- two teams
        self.until(self.T["d1"] - .1); W = Painted(two, z=-6, a=0., n=0., n2=0., mid=1.); self.add(W); self.play(P.to("a", 0), FadeOut(q), FadeOut(g), FadeOut(s), W.to("a", 1), run_time=.4); self.remove(P)
        def head(x, ls, who): return VGroup(Rectangle(width=6.2, height=3.3, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to([x, 1.6, 0]), typed(ls, x - 2.8, 1.95, 33, .58, PENCIL, "BOLD").set_z_index(3), typed([who], x - 2.8, 2.72, 20, .4, "#6E6A5E"), ink_lines(5.5, 2, .19).move_to([x, .22, 0]))
        A1, A2 = head(0, ["AI models collapse when", "trained on recursively", "generated data"], "Nature, July 2024"), head(3.55, ["Is Model Collapse", "Inevitable?"], "Gerstgrasser et al., April 2024"); self.play(FadeIn(A1, shift=UP * .2), run_time=.4); self.play(W.to("n", 1), run_time=2.2, rate_func=linear); self.on("d1", "collapse", d=-.3); hl = highlight(A1[1][0][8:16], GOLD, .7).set_z_index(2); no = plate("collapse", 0, -3.4, 30, WRONG); self.play(GrowFromEdge(hl, LEFT), FadeIn(no), run_time=.35); self.on("d1", "another", d=-.3); self.play(VGroup(A1, hl, no).animate.shift(LEFT * 3.55), W.to("mid", 0), run_time=.7); self.play(FadeIn(A2, shift=UP * .2), run_time=.4); self.play(W.to("n2", 1), run_time=self.left("d1", "didnt", d=-.2), rate_func=linear); self.on("d1", "didnt", d=-.1); ok = plate("no collapse", 3.55, -3.4, 30, INK); self.play(FadeIn(ok), run_time=.3); self.on("d1", "1", 1, d=-.2); qq = label("?", 0, -1.7, 88, GOLD, "BOLD").set_z_index(20); self.play(FadeIn(qq, scale=1.4), run_time=.4); self.play(pop(qq, 1.12, .9)); self.play(pop(qq, 1.12, .9))
        self.until(self.T["d1"] + 14.1); t1 = label("Running Out", 0, .45, 92, INK, "BOLD"); t2 = label("of Internet", 0, -.95, 92, INK, "BOLD"); self.play(*[FadeOut(x) for x in (A1, A2, hl, ok, no, qq)], W.to("a", 0), run_time=.4); self.play(FadeIn(t1, shift=UP * .1), FadeIn(t2, shift=UP * .1), run_time=.5); self.close(END)
