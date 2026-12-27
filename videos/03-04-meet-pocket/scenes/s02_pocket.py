"""3.4, scene 2: Pocket, imagined. Six bits before the first step, then noise, letters, half-words."""
from kit import *

T = dict(a1=0.5, a2=12.4, b1=18.3, c1=28.6, c2=36.5, d1=43.2, d2=46.0, d3=54.3, e1=59.7)
END = 68.8
MUSIC = [(0, .4), (17, .45), (26, .25), (28, .5), (43, .4), (50, .6), (66, .5)]
B = Box(-5.95, 1.35, -2.9, 2.75, 0, 3.0, 0, 6.6); SK = Box(-1.2, 6.3, -2.4, 2.4, 0, 10, 0, 6.5); NINE = Box(-4.6, 5.6, -2.8, 2.9, 0, 3., 0, 10)
CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ."
STRIP = "The boat came in. "


def over(m, c, v):
    t = m.time
    if v["grow"] > .01: tower(c, v["tx"], v["ty"], v["tw"] * v["grow"], v["order"], t, v["ta"])
    if v["sq"] > .01:
        s = 4.6 * v["sq"]; x, y = 3.7, -2.35; rect(c, x - s / 2, y, s, s, "#5A6273", .9 * min(1, v["sq"] * 2)); g = s / 24; ink(c, BG, .35); c.set_line_width(.014)
        for k in range(1, 24): c.move_to(x - s / 2 + k * g, y); c.line_to(x - s / 2 + k * g, y + s); c.move_to(x - s / 2, y + k * g); c.line_to(x + s / 2, y + k * g)
        c.stroke(); q = 4.6 / 12 ** .5 * v["sq"]; rect(c, .45 - q / 2, y, q, q, GOLD, min(1, v["sq"] * 2))
    if v["sk"] > .01: run(c, SK, v["sp"], v["sk"])
    if v["nine"] > .01:
        a = v["nine"]; frame(c, NINE, (0, 3, 6, 9), a)
        for q, col, al in ((6, GOLD, 1.), (9, WRONG, v["bad"])):
            if al > .01: x, y = NINE.b[0], float(NINE.y(q)); glow(c, x, y, .7, col, al * a); disc(c, x, y, .17, col, al * a)
    if v["ch"] > .01:
        frame(c, B, a=v["ch"]); run(c, B, v["p"], v["ch"])
    if v["loop"] > .001:                                  # one round after another: pages in, blame back
        f = v["loop"] % 1; x0, y0 = v["tx"], v["ty"]
        for j in range(4):
            u = ease(.05 * j, .05 * j + .38, f); a = min(1, 6 * u) * (1 - ease(.36, .46, f)) * v["ta"]
            if a > .01: page(c, x0 + 2.6 * (1 - u) + .9 * (j - 1.5) * (1 - u) * .4, y0 + (j - 1.5) * .55 * (1 - .7 * u), .72, int(v["loop"]) * 4 + j, a)
        a = np.sin(np.pi * np.clip((f - .45) / .4, 0, 1)) * v["ta"]
        for k in (-.5, 0, .5): yy = y0 + 1.15 - 1.5 * ease(.45, .85, f); arrow(c, (x0 + k, yy), (x0 + k, yy - .75), .075, INK, a)


class Pocket(VoiceScene):
    T, sid = T, "s02_pocket"
    def construct(self):
        P = Painted(over, grow=.35, tx=0., ty=.45, tw=2.8, ta=1., order=0., sq=0., sk=0., sp=0., nine=0., bad=0., ch=0., p=.0, loop=0.); self.add(P); self.play(P.to("grow", 1.), run_time=.9); tg = tag("imagined for this series"); self.on("a1", "pocket", d=-.2); nm = label("Pocket", 0, -3.1, 56, GOLD, "BOLD"); self.play(FadeIn(nm, scale=.9), FadeIn(tg), run_time=.4)
        self.on("a1", "10", d=-.35); self.play(P.to("tx", -4.3), P.to("tw", 2.6), nm.animate.move_to([-4.3, -2.75, 0]), run_time=.6); self.play(P.to("sq", 1.), run_time=.8); l1, l2 = label("10 million", .2, -2.85, 28, GOLD, "BOLD"), label("GPT-2 small: 124 million", 4.05, -2.85, 28, SOFT); self.play(FadeIn(l1), FadeIn(l2), run_time=.35)
        self.on("a1", "reads", d=-.2); self.play(P.to("sq", 0.), FadeOut(l1), FadeOut(l2), run_time=.35); s = ValueTracker(0); tiles = VGroup(*[tile("␣" if ch == " " else ch, 0, 0, INK, 44, 1.0) for ch in STRIP])
        def flow(g):
            for k, q in enumerate(g): x = -1.9 + 1.18 * k + 4.2 * (1 - s.get_value()); q.move_to([x, .2, 0]); q.set_opacity(0 if x > 6.6 or x < -2.0 else 1); q[0].set_fill(NODE, 0 if x > 6.6 or x < -2.0 else 1)
        tiles.add_updater(flow); flow(tiles); self.add(tiles); self.play(s.animate(rate_func=linear).set_value(1.75), run_time=max(1.6, self.left("a2", None, 0, -.2))); tiles.clear_updaters()
        self.until(self.T["a2"] - .1); self.play(FadeOut(tiles), run_time=.3); no = plate("never trained", -4.3, 3.35, 32); self.on("a2", "trained", d=-.3); self.play(FadeIn(no), run_time=.3); self.on("a2", "line", d=-.5); il = tag(); self.play(P.to("sk", 1.), FadeOut(tg), FadeIn(il), run_time=.3); self.play(P.to("sp", 10.), P.to("order", .6), run_time=1.8, rate_func=linear)
        sh = Sheet(4, 3.3, 1.2, 5.0, 2.2, 28); self.play(FadeIn(sh, shift=UP * .2), run_time=.4)
        # ---- sixty-four characters
        self.until(self.T["b1"] - .15); G = VGroup(); w = .80
        for k, ch in enumerate(CH):
            x, y = -5.55 + w * (k % 8), 3.1 - .845 * (k // 8); G.add(VGroup(RoundedRectangle(width=w * .9, height=.76, corner_radius=.09, stroke_color=EDGE, stroke_width=1.8, fill_color=NODE, fill_opacity=1).move_to([x, y, 0]), label("␣" if ch == " " else ch, x - .12, y - .11, 28, INK), Rectangle(width=.13, height=.44, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([x + .23, y, 0])))
        self.play(FadeOut(sh), FadeOut(no), FadeOut(nm), P.to("sk", 0.), P.to("grow", 0.), run_time=.35); self.play(LaggedStart(*[FadeIn(q, scale=.6) for q in G], lag_ratio=.02), run_time=1.5); n64 = label("64 characters", 3.95, .1, 54, INK, "BOLD"); self.play(FadeIn(n64), run_time=.35); self.on("b1", "average", d=-.2); qu = label("average surprise?", 3.95, 2.9, 40, GOLD, "BOLD"); floor = Line(A(2.75, -2.95), A(5.15, -2.95), color=EDGE, stroke_width=6); self.play(FadeIn(qu), Create(floor), FadeOut(n64), run_time=.45)
        self.until(self.T["b1"] + 7.5); self.play(floor.animate(rate_func=there_and_back).set_stroke(GOLD), run_time=1.8)
        self.on("c1", "equally", d=-.2); self.play(LaggedStart(*[q[2].animate(rate_func=there_and_back).set_fill(GOLD) for q in G], lag_ratio=.01), run_time=1.1); self.on("c1", "cut", d=-.1); alive = list(range(64)); t0, t1 = self.renderer.time, self.t("c1", "one", 0, .1); num = label("64", 3.95, 2.0, 46, INK, "BOLD"); self.play(FadeOut(qu), FadeIn(num), run_time=.2)
        for k in range(6):
            half = alive[len(alive) // 2:]; alive = alive[:len(alive) // 2]; br = VGroup(RoundedRectangle(width=2.2, height=.66, corner_radius=.09, stroke_color="#FFF3B8", stroke_width=2.5, fill_color=GOLD, fill_opacity=.95)).move_to([3.95, -2.56 + .745 * k, 0]); n2 = label(str(len(alive)), 3.95, 2.0, 46, INK, "BOLD")
            self.play(*[G[i].animate.set_opacity(.10) for i in half], FadeIn(br, shift=DOWN * .5), FadeOut(num), FadeIn(n2), run_time=max(.3, (t1 - t0) / 6 - .12)); num = n2; self.wait(.1); G.add(br)
        six = label("6 bits", 5.95, -.75, 38, GOLD, "BOLD"); self.play(FadeIn(six), run_time=.25)
        self.until(self.T["c2"] - .1); self.play(FadeOut(G), FadeOut(num), FadeOut(floor), six.animate.move_to([-3.35, float(NINE.y(6)), 0]), P.to("nine", 1.), run_time=.5); tk = ticks(NINE, (0, 3, 6, 9)); self.play(FadeIn(tk), run_time=.25); self.on("c2", "nine", d=-.2); nb = label("9 bits: something is broken", 0, float(NINE.y(9)) - .12, 36, WRONG, "BOLD").align_to(six, LEFT); self.play(P.to("bad", 1.), FadeIn(nb), run_time=.3)
        # ---- the loop
        self.until(self.T["d1"] - .2); P.set(tx=4.35, ty=1.75, tw=1.75, order=0.); self.play(P.to("nine", 0.), FadeOut(tk), FadeOut(nb), FadeOut(six), P.to("ch", 1.), P.to("grow", 1.), run_time=.45); tk = ticks(B); sh = Sheet(0, 4.35, -2.0, 4.9, 1.9, 28); self.add(sh.paper); self.play(FadeIn(tk), FadeIn(sh.paper), run_time=.2); sh.type_(self, 1.6)
        self.on("d2", "handful", d=-.3); self.play(P.to("loop", .45), run_time=self.left("d2", "blame", d=-.2), rate_func=linear); self.play(P.to("loop", 1.), P.to("p", .0067, rate_func=lambda a: ease(.8, 1, a)), run_time=self.left("d2", "point", d=.2), rate_func=linear)
        self.play(P.to("loop", 9.), P.to("p", .42), run_time=self.left("d3", "different", d=.2), rate_func=linear); self.play(P.to("loop", 15.), P.to("p", .75), run_time=self.left("e1", None, 0, -.1), rate_func=linear)
        s1 = Sheet(1, 4.35, -2.0, 4.9, 1.9, 28); self.play(FadeOut(sh.text), P.to("p", .95), P.to("order", .1), P.to("loop", 17.), run_time=.5, rate_func=linear); s1.type_(self, 1.7, P.to("p", 1.1), P.to("loop", 22.)); self.play(P.to("p", 1.62), P.to("loop", 34.), P.to("order", .22), run_time=self.left("e1", "later", d=0.), rate_func=linear)
        s2 = Sheet(2, 4.35, -2.0, 4.9, 1.9, 28); self.play(FadeOut(s1.text), run_time=.2); s2.type_(self, 1.7, P.to("p", 1.85), P.to("loop", 40.)); self.play(P.to("p", 2.0), P.to("loop", 46.), run_time=max(.4, END - .45 - self.renderer.time), rate_func=linear); self.finish(END)
