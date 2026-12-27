"""5.5, scene 1: half a point, and a calculator that blame can't pass through."""
from kit import *

T = dict(a1=0.6, b1=10.0, c1=17.3)
END = 34.8
MUSIC = [(0, .5), (9, .4), (11, .6), (17, .4), (24, .25), (30, .15), (33.5, .8), (36, .5)]
F = (-1.9, -1.1); TIPS = [(-5.6, 1.3), (-1.9, 1.3), (1.8, 1.3)]


def way(j, u):
    x0, y0 = F; x1, y1 = TIPS[j]; s = u * u * (3 - 2 * u); return x0 + (x1 - x0) * s, y0 + (y1 - y0) * u


def branch(m, c, v):
    """The whole tree in the dark. The light climbs the trunk and leaves it lit, and at the fork the three ways out light up."""
    a = v["a"]; g = v["g"]; b = v["b"]; x = F[0]; top = -4.3 + (F[1] + 4.3) * min(b, 1); limbs = lambda u: [[way(j, q) for q in np.linspace(0, u, 40)] for j in (1, 2, 0)]
    [stroke(c, pts, .52, "#2C3345", a) for pts in limbs(1)]; stroke(c, [(x, -4.2), F], 1.8, "#2C3345", a); stroke(c, [(x, -4.4), (x, top)], 2.2, GOLD, .10 * a)
    if g > .01:
        for pts, col in zip(limbs(g), ("#E8EBF3", "#E8EBF3", "#FFDF6B")): stroke(c, pts, .80, col, .10 * a); stroke(c, pts, .52, col, a)
    stroke(c, [(x, -4.4), (x, top)], 1.8, "#FFDF6B", a)
    if b > 0:
        if b < 1: y = top + .1
        elif b < 2: w = b - 1; x, y = F[0] + .9 * np.sin(2 * np.pi * w) * (1 - .3 * w), F[1] + .1 + .06 * np.sin(4 * m.time) * (1 - w) + .15 * np.sin(4 * np.pi * w)
        else: x, y = way(1, min(b - 2, 1) * .86 + .04)
        if 1 <= b < 2: q = (m.time * .9) % 1; ink(c, GOLD, .8 * (1 - q) * a); c.set_line_width(.08); c.new_sub_path(); c.arc(x, y, .45 + 1.3 * q, 0, 7); c.stroke()
        glow(c, x, y, 1.6, GOLD, .8 * a); disc(c, x, y, .44, BG, a); disc(c, x, y, .35, "#FFFBEA", a)


def blame(m, c, v):
    """From the result down to three weights, with something in the way."""
    a = v["a"]; [dial(c, x, -2.75, .62, .0, a) for x in (-3.4, 0, 3.4)]
    f = v["f"]
    if f > .01: pts = [(0, 2.62 - .62 * u) for u in np.linspace(0, f, 12)]; thread(c, pts, a, .09); light(c, *pts[-1], .10, INK, a)
    if f > .99: frayed(c, 0, 2.02, m.time, a)
    [dashed(c, (0, -1.3), (x, -2.0), .04, SOFT, .55 * a * v["f"], (.06, .14)) for x in (-3.4, 0, 3.4)]


def person(x, y, h):
    g = VGroup(Circle(.19 * h, stroke_color=SOFT, stroke_width=4, fill_color="#2A3040", fill_opacity=1).shift(UP * .27 * h), ArcBetweenPoints([-.36 * h, -.42 * h, 0], [.36 * h, -.42 * h, 0], angle=-PI * .98, stroke_color=SOFT, stroke_width=4, fill_color="#2A3040", fill_opacity=1)); g[1].stretch_to_fit_height(.42 * h).align_to([0, -.42 * h, 0], DOWN); return g.move_to([x, y, 0]).set_z_index(3)


class Half(VoiceScene):
    T, sid = T, "s01_half"
    def construct(self):
        B = Painted(branch, a=1., g=0., b=.02); st = VGroup(card("15", -1.9, -3.0, 80), card("7", -.05, -3.0, 80)); sg = VGroup(*[big(q, x, .22, .95) for q, x in zip("+−×", (-4.03, -1.9, .23))]).set_z_index(6); need = VGroup(label("make", 5.0, 1.75, 56, SOFT), label("22", 5.0, -.6, 200, GOLD, "BOLD")); ends = VGroup(card("22", -5.6, 2.0, 82, GOLD), card("8", -1.9, 2.0, 82), card("105", 1.8, 2.0, 82, SOFT)); w, lf, w3 = ends
        self.play(FadeIn(B), FadeIn(need), run_time=.35); self.play(B.to("b", .45), run_time=self.left("a1", "15", d=-.65), rate_func=linear); self.play(B.to("b", 1.), FadeIn(st[0]), run_time=.65, rate_func=rush_from)
        self.on("a1", "theres", d=-.85); self.play(B.to("g", 1.), run_time=.45); self.go(FadeIn(ends, lag_ratio=.3, scale=1.2), t=.5); self.on("a1", "7", d=0.); self.go(FadeIn(st[1], shift=LEFT * .5), t=.35); self.on("a1", "22", d=-.25); self.go(Indicate(need[1]), t=.6)
        self.on("a1", "only", d=-.2); self.go(FadeIn(sg, lag_ratio=.2), t=.4); self.on("a1", "add", d=-.2); self.go(Indicate(sg[0], scale_factor=1.35), t=.4); self.play(B.to("b", 1.99), run_time=self.left("a1", "minus", d=.05), rate_func=linear); self.play(B.to("b", 3.), run_time=.65)
        self.on("a1", "8", d=-.15); self.go(Indicate(lf, scale_factor=1.3), FadeOut(need[0]), t=.5)
        # ---- the calculator
        self.until(self.T["b1"] - .25); K = calc(5.0, -.45, 4.2); self.go(FadeOut(need[1]), FadeIn(K, shift=LEFT * .6), t=.4); s1 = shown(K, "1"); self.on("b1", "full", d=-.2); a1 = plate("1 point", -5.6, 3.38, 38, GOLD, GOLD); self.go(FadeIn(s1, scale=1.3), FadeIn(a1), t=.3)
        self.on("b1", "gives", d=-.2); s2 = shown(K, "½"); a2 = plate("½", -1.9, 3.38, 38, GOLD, GOLD); self.go(FadeOut(s1), t=.15); self.on("b1", "half", d=-.2); self.go(FadeIn(s2, scale=1.3), FadeIn(a2), t=.3); self.on("b1", "coming", d=-.1); self.go(Indicate(lf, color=GOLD), t=.7)
        # ---- blame
        self.until(self.T["c1"] - .2); M = Painted(blame, a=0., f=0.); self.add(M); G = VGroup(K, s2); big2 = label("½", 0, 2.75, 84, GOLD, "BOLD").set_z_index(5); q = label("?", 5.0, -.6, 200, GOLD, "BOLD"); self.play(FadeOut(st), FadeOut(sg), FadeOut(lf), FadeOut(w), FadeOut(w3), FadeOut(a1), FadeOut(a2), B.to("a", 0.), G.animate.scale(3.1 / 4.2).move_to([0, .35, 0]), M.to("a", 1.), FadeIn(big2), run_time=.55); self.remove(B)
        wl = label("weights", -5.6, -2.9, 38, SOFT); rl = label("result", -1.9, 2.85, 38, SOFT); self.on("c1", "result", d=-.2); self.go(FadeIn(rl), t=.25); self.on("c1", "weights", d=-.3); self.go(FadeIn(wl), t=.25)
        self.on("c1", "but", d=.1); self.play(M.to("f", 1.), run_time=.9); self.on("c1", "calculator", d=-.1); self.go(Indicate(G, color=WRONG, scale_factor=1.06), t=.6)
        self.on("c1", "somebodys", d=-.25); pr = person(0, .30, 3.1); cd = big("½", 1.15, .1, .9, GOLD).set_z_index(5); self.go(FadeOut(G), FadeIn(pr), FadeIn(cd, shift=UP * .3), t=.4)
        self.on("c1", "how", d=-.1); self.go(FadeIn(q, scale=1.3), t=.35); self.until(self.t("c1", "opinion", 1, 1.3)); self.play(*[FadeOut(x) for x in (q, pr, cd, big2, wl, rl)], M.to("a", .16), run_time=.4)
        ti = VGroup(label("The Policy Gradient", 0, .3, 92, INK, "BOLD"), label("from scratch", 0, -.75, 60, GOLD, "BOLD")).set_z_index(25); self.go(FadeIn(ti, scale=.96), t=.5); self.finish(END)
