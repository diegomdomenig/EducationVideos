"""7.6, scene 3: two wrong answers and their two voices. Undivided they balance; divided by the length, only the short one is heard."""
from kit import *

T = dict(a1=0.5, b1=16.0, c1=21.0, d1=34.7, e1=46.0, f1=63.6, g1=70.2)
END = 79.5
MUSIC = [(0, .35), (15, .2), (20, .4), (46, .6), (57, .8), (68, .6), (76, .7)]
V2, V50 = RULE["voice"]["2"], RULE["voice"]["50"]
S1, S2, JX = (-6.3, 1.45), (-6.3, -2.35), 1.3


def jars(m, c, v):
    """Two answers, two jars of the same size. drops: the grade runs to every line. d1, d2: the paint is divided."""
    a = v["a"]; loud = (mixed(1, .5, v["div"]), mixed(1, .02, v["div"])); p = sm(.4, 1, v["drops"])
    for k, ((x, y), n, u, h) in enumerate(((S1, 2, .254, 1.30), (S2, 50, .254, 1.30))):
        s = v["n1"] if k == 0 else v["n2"]; z = v["big"] if k == 0 else 0; strip(c, x, mixed(y, .2, z), n * s, mixed(u, 2.2, z), mixed(h, 2.2, z), loud[k], p, False, a, stop=float(s > .99))
        if v["jar"] > .01: jar(c, JX, y + (.55 if k == 0 else 1.95), 1.55, 1 - .85 * p, v["jar"] * a)
        d = v["drops"]
        if .02 < d < .98:
            for i in range(n if k else 10):
                q = i if k else i % 2; t = clip01(d * 1.7 - .7 * i / (n if k else 10)); X0 = JX - .6; Y0 = y + (.55 if k == 0 else 1.95) - .2; X = x + (q + .5) * u; Y = y + (.4 if k else 0); w = t * t * (3 - 2 * t)
                if 0 < t < 1: light(c, mixed(X0, X, w), mixed(Y0, Y, w) + 1.0 * np.sin(np.pi * w) * (1 if k == 0 else .35), .07, "#FF4B63", a)


U0, ZX0 = 1.32, -3.15          # one unit of push, and where the line of 'no change' stands
def pull(m, c, v):
    """What each answer says about stopping. big: 1 the short one alone, large; 0 both, one above the other. s1, g1, s2, g2: how far the arrows for 'stop' and 'go on' have grown. net: the arrows are added up. div: divided by the number of lines"""
    a, z, d = v["a"], v["big"], v["div"]
    ya, yb = mixed(2.85, 1.55, z), mixed(1.72, -1.45, z); ua, ha = mixed(1.0, 2.6, z), mixed(.80, 1.7, z); hh = mixed(.30, .60, z); ZX = mixed(ZX0, .2, z); U = mixed(U0, 4.2, z)
    strip(c, -6.3, ya, 2, ua, ha, mixed(1, .5, d), 1., False, a, mark=v["mk1"]); f = 1 - v["two"]
    top, bot = mixed(2.2, -.35, z), mixed(-2.75, -2.75, z); tw = v["two"]; dashed(c, (ZX, top), (ZX, mixed(bot, 1.28, tw)), .05, INK, .75 * a * v["ax"]); dashed(c, (ZX, -.55), (ZX, bot), .05, INK, .75 * a * v["ax"] * tw)
    one = mixed(V2["net"], V2["divided"], d) * U; two = mixed(V50["net"], V50["divided"], d) * U; n = v["net"]
    if n < .99:
        arrow(c, (ZX, yb + .12 * n), (ZX + V2["stop"] * U * v["s1"], yb + .12 * n), hh, DEEP, a * (1 - n), head=.45); arrow(c, (ZX, yb - hh * 1.3), (ZX + V2["go_on"] * U * v["g1"], yb - hh * 1.3), hh * .5, "#FF8C97", a * (1 - n), head=.2)
    if n > .01: arrow(c, (ZX, yb), (ZX + one, yb), .42, DEEP, a * n, head=.5)
    if v["two"] > .01:
        b = a * v["two"]; strip(c, -6.3, -.05, 50, .252, .80, mixed(1, .02, d), 1., False, b, mark=v["mk2"]); y = -1.45
        if n < .99:
            arrow(c, (ZX, y + .28), (ZX + V50["stop"] * U * v["s2"], y + .28), .30, DEEP, b * (1 - n), head=.45); k = v["g2"] * 49; step = .1 * U
            for i in range(int(np.ceil(k))): X = ZX + i * step; q = min(1, k - i); box(c, X + step * q / 2, y - .14, max(.02, step * q - .03), .42, .02, "#FF8C97", b * (1 - n))
        if n > .01:
            arrow(c, (ZX, y), (ZX + two, y), .42 if d < .5 else mixed(.42, .16, 2 * d - 1), DEEP if d < .5 else mixed(rgb(DEEP), rgb(PALE), 2 * d - 1), b * n, head=.5)


class Voices(VoiceScene):
    T, sid = T, "s03_voices"
    def construct(self):
        J = Painted(jars, live=False, a=1., n1=0., n2=0., jar=0., drops=0., div=0., big=1.); tg = tag(); self.add(J); self.play(J.to("n1", 1.), FadeIn(tg), run_time=.4); self.on("a1", "2", 1, d=-.25); l1 = typed(["2 lines"], -1.2, -.05, 84, .5, INK, "BOLD"); self.go(FadeIn(l1), t=.35)
        self.on("a1", "and", d=-.1); self.play(J.to("big", 0.), l1.animate.scale(54 / 84).move_to([-4.42, 1.45, 0]), run_time=.45); self.play(J.to("n2", 1., rate_func=linear), run_time=.7); l2 = typed(["50 lines"], -6.3, -1.45, 54, .5, INK, "BOLD"); self.go(FadeIn(l2), t=.35); self.on("a1", "same", 1, d=-.2); g = VGroup(*[label("grade −1", 3.9, y, 58, REDDISH, "BOLD") for y in (1.80, -.60)]); self.play(J.to("jar", 1.), FadeIn(g), run_time=.45)
        self.on("a1", "goes", d=-.1); self.play(J.to("drops", 1., rate_func=linear), run_time=1.9); self.on("a1", "divided", d=-.2); q = VGroup(*[plate(s, 3.9, y, 66, GOLD, GOLD) for s, y in (("−1 ÷ 2", 2.0), ("−1 ÷ 50", -.40))]); self.play(FadeOut(g), FadeIn(q), J.to("div", 1.), run_time=.6)
        # ---- before the division
        self.on("b1", "before", d=-.1); self.play(FadeOut(q), J.to("div", 0.), J.to("jar", 0.), run_time=.6); w = label("what do they say about stopping?", 1.2, .10, 46, INK, "BOLD"); self.on("b1", "what", d=-.1); self.go(FadeIn(w, shift=UP * .2), t=.4)
        self.on("c1", d=-.45); P = Painted(pull, live=False, a=0., big=1., mk1=0., mk2=0., ax=0., s1=0., g1=0., two=0., s2=0., g2=0., net=0., div=0.); self.add(P); self.play(J.to("a", 0.), FadeOut(w), FadeOut(l1), FadeOut(l2), P.to("a", 1.), run_time=.45); self.remove(J)
        go = label("go on", -5.0, 1.38, 60, BG, "BOLD"); st = label("stop", -2.4, 2.75, 60, INK, "BOLD"); self.play(P.to("mk1", 1.), FadeIn(go), FadeIn(st), run_time=.4); ls = label("stop less", -1.6, -3.2, 42, SOFT, "BOLD"); mo = label("stop more", 2.0, -3.2, 42, SOFT, "BOLD"); self.on("c1", "lands", d=0.); self.play(P.to("ax", 1.), FadeIn(ls), FadeIn(mo), run_time=.35)
        self.on("c1", "stop", d=-.2); self.play(P.to("s1", 1.), run_time=.45); self.play(P.to("g1", 1.), run_time=.25); self.on("c1", "dont", d=-.2); q1 = label("“don’t stop here”", 2.95, 1.35, 60, REDDISH, "BOLD"); self.go(FadeIn(q1, scale=.9), t=.4)
        self.on("c1", "in", 1, d=-.25); self.play(P.to("big", 0.), P.to("mk1", 0.), P.to("two", 1.), FadeOut(go), FadeOut(st), q1.animate.scale(1.08).move_to([2.6, 2.85, 0]), ls.animate.move_to([-4.6, -3.05, 0]), mo.animate.move_to([-1.35, -3.05, 0]), run_time=.7)
        self.on("c1", "nearly", d=0.); self.play(P.to("s2", 1.), P.to("mk2", 1.), run_time=.4); self.on("c1", "going", d=-.2); self.play(P.to("g2", 1., rate_func=linear), P.to("mk2", 0.), run_time=1.5); n49 = label("49 × “go on”", 2.6, -2.55, 46, REDDISH, "BOLD"); self.go(FadeIn(n49), t=.3); self.on("c1", "you", d=-.2); q2 = label("“you should have stopped sooner”", .35, .60, 50, REDDISH, "BOLD"); self.go(FadeIn(q2, scale=.9), t=.4)
        # ---- both at full strength, then divided
        self.on("d1", "both", d=-.1); a1 = label("−0.8", -5.3, 1.54, 54, INK, "BOLD"); a2 = label("+4.0", 3.2, -1.64, 54, INK, "BOLD"); self.play(P.to("net", 1.), FadeOut(n49), FadeIn(a1), FadeIn(a2), run_time=.5); self.on("d1", "balance", d=-.2); e = label("over all answers, they balance", 2.9, -2.65, 40, SOFT); self.go(FadeIn(e), t=.35)
        self.on("d1", "divide", d=-.3); d1 = plate("÷ 2", -.9, 1.76, 42, GOLD, GOLD); d2 = plate("÷ 50", 5.5, -1.5, 54, GOLD, GOLD); self.play(FadeOut(e), FadeIn(d1, scale=1.2), FadeIn(d2, scale=1.2), run_time=.4); self.on("d1", "loses", d=-.1)
        b1 = label("−0.4", -4.7, 1.54, 54, INK, "BOLD"); b2 = label("+0.08", -1.75, -1.64, 54, SOFT, "BOLD"); self.play(FadeOut(a1), FadeOut(a2), P.to("div", 1.), run_time=.9); self.go(FadeIn(b1), FadeIn(b2), t=.3); self.on("d1", "hardly", d=-.1); self.play(q2.animate.scale(.8).set_opacity(.35), swell(q1, 1.2), run_time=.7)
        # ---- the wall
        self.on("e1", d=-.2); W = Wall(a=0., up=0., top=2.15, low=-2.62); r = W.ruler(); self.add(W); h0 = label("wrong answers", 0, 2.72, 64, REDDISH, "BOLD"); self.play(P.to("a", 0.), *[FadeOut(m) for m in (q1, q2, b1, b2, d1, d2, ls, mo)], W.to("a", 1.), FadeIn(h0), run_time=.45); self.remove(P); self.add(r); self.on("e1", "blame", d=-.1); self.play(W.to("paint", 1.), run_time=.9)
        self.on("e1", "short", d=-.5); p1 = label("short: loud", -3.6, 2.72, 76, "#FF5C72", "BOLD"); self.play(FadeOut(h0), FadeIn(p1), run_time=.4); self.on("e1", "long", d=-.2); p2 = label("long: pale", 3.6, 2.72, 76, ROSE, "BOLD"); self.go(FadeIn(p2), t=.4)
        # the picture to remember: it runs out of the frame, and our view draws back after it. Then nothing but the wall and its number
        self.on("e1", "so", 1, d=-.1); self.play(FadeOut(p1), FadeOut(p2), W.to("t", 60., rate_func=rate_functions.ease_in_quad), run_time=1.1); self.play(W.to("t", 400., rate_func=rate_functions.ease_out_sine), run_time=self.left("e1", "paler", d=1.0)); big = label("10 → 273 lines", 0, 2.60, 112, INK, "BOLD"); self.go(FadeIn(big, scale=.94), t=.45); self.play(W.to("drift", 2.2, rate_func=rate_functions.ease_in_out_sine), run_time=self.left("f1", d=-.3))
        # ---- right answers
        G = Painted(lambda m, c, v: wall(c, typical(v["t"], right=True), -6.55, -2.62, 13.7, 4.77, 44., 1., True, v["a"], 16, 0., 8, 0., .30), live=False, a=0., t=0.); self.add(G); h = label("right answers", 0, 2.72, 64, COIN, "BOLD"); self.play(W.to("a", 0.), FadeOut(r), FadeOut(big), G.to("a", 1.), FadeIn(h), run_time=.45); self.remove(W); self.on("f1", "loud", d=-.1); self.play(G.to("t", 400., rate_func=rate_functions.ease_in_out_sine), run_time=self.left("f1", "well", 1, d=-.05)); wd = label("“well done, stop here”", .9, -.45, 76, COIN, "BOLD"); self.go(FadeIn(wd, scale=.92), t=.4)
        # ---- the hunch
        self.on("g1", d=-.3); D = Painted(self.dots, live=False, a=0., k=10.); W = Wall(a=0., up=0., paint=1., typ=273., fix=333., top=1.45, low=-2.62); r = W.ruler(); self.add(D, W); hl = label("lost", -5.3, 2.33, 60, REDDISH, "BOLD"); self.play(G.to("a", 0.), FadeOut(h), FadeOut(wd), W.to("a", 1.), D.to("a", 1.), FadeIn(hl), run_time=.45); self.remove(G); self.add(r); H = [round(RULE["hunch"][k][0][0]) for k in ("1.0", "0.9", "0.8", "0.7", "0.6")]
        L = [label(f"{n} times in 10", 4.5, 2.36, 42, INK, "BOLD") for n in (10, 9, 8, 7, 6)]; N = [plate(f"{x} lines", 4.3, .35, 60, INK, REDDISH) for x in H]; self.go(FadeIn(L[0]), FadeIn(N[0]), t=.3); e = self.t("g1", "times", d=.1); s = (e - self.renderer.time) / 4 - .02
        for i in range(1, 5): self.remove(L[i - 1], N[i - 1]); self.add(L[i], N[i]); self.play(D.to("k", 10. - i), W.to("typ", float(H[i])), run_time=s)
        self.on("g1", "enough", d=-.1); X = Painted(lambda m, c, v: dashed(c, (W.x(10), -2.62), (W.x(10), 1.45), .07, GOLD, v["a"]), live=True, z=6, a=0.); self.add(X); self.play(W.to("fix", 92.), X.to("a", 1.), run_time=.9); f = plate("four times as long", 3.7, -1.35, 50, GOLD, GOLD); self.on("g1", "4", d=-.15); self.go(FadeIn(f, scale=.95), t=.35); self.finish(END)
    @staticmethod
    def dots(m, c, v):
        """Ten moments in which the model is lost; it senses k of them."""
        for i in range(10):
            on = clip01(v["k"] - i); x = -3.75 + .56 * i; disc(c, x, 2.53, .23, "#2A3040", v["a"])
            if on > .01: glow(c, x, 2.53, .5, DEEP, .5 * on * v["a"]); disc(c, x, 2.53, .23, "#FF5C72", on * v["a"])
