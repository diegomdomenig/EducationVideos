from kit import *
T = dict(a1=0.5, b1=15.4, c1=33.3, d1=61.7, e1=68.0, f1=88.4)
END = 97.0
MUSIC = [(0, .3), (30.0, .5), (33, .3), (67.5, .45), (80.5, .65), (88, .4), (96.1, .3)]
WORD = "The problem states that there exist real numbers".split(); PW = np.exp([-.279, -.063, -.314, -.694, 0, -.030, 0, 0]); QW = np.exp([-.278, -.063, -.314, -.827, 0, -.038, 0, 0])
STEP = np.arange(0, 441, 20.); BAD = [15.5, 19, 18.5, 20.5, 22.5, 23.5, 24.5, 24.5, 23.8, 25.5, 26.8, 27.5, 28, 28.5, 29.3, 22.8, 16, 3, .8, 6.5, 6.7]; FINE = [16.8, 17.5, 20, 22.5, 20, 22, 24.8, 24.5, 24.5, 37.8, 42.5, 46, 43.5, 46, 49, 50.3, 50, 49, 52, 51.7, 52.2, 52.6, 53.4]      # read off Zhong et al. 2026, Figure 2b, by eye


class Fresh(Canvas):
    """The writer's chip, a page, the learner's tower. The page crosses over (x)."""
    base = dict(fill=.1, x=-1.2, up=0.)
    def draw(self, g, v, t): chip(g, -6.3, -1.25, -3.5, 1.95, t, .8, 1, 9, 9); tower(g, (3.5, -1.35, 6.3, 2.05), t, (t * .55) % 2.4, 5); page(g, v["x"], .35, 2.8, 3.7, 9, 1., tint(11), .06, v["fill"], lines=7); [g.dots([-3.3 + 6.6 * ((t * .22 + k / 7) % 1)], [-1.75], C["ember"], np.sin(np.pi * ((t * .22 + k / 7) % 1)), 9, .8) for k in range(7)]


class Odds(Canvas):
    """The same word, two chances: p the writer's, dashed; q the learner's. gap: light on the difference."""
    base = dict(p=0., q=0., gap=0., slot=0., ty=.1)
    def draw(self, g, v, t):
        y0, u = -3.0, 7.6; g.line([(-6.4, y0), (1.0, y0)], C["edge"], .04, min(1, v["p"] * 8)); pul = .6 + .4 * np.sin(t * 4)
        if v["p"] > .003: g.line([(-5.9, y0), (-5.9, y0 + u * v["p"]), (-3.4, y0 + u * v["p"]), (-3.4, y0)], C["ink"], .07, 1, .2, dash=[.2, .16]); g.rect(-5.8, y0, -3.5, y0 + u * v["p"], C["ink"], .10 + .04 * pul, 0, .02)
        g.rect(-2.3, y0 + .02 * (v["q"] > 0), .2, y0 + u * v["q"], C["ink"], .94, .15, .04)
        if v["gap"] > .01: g.rect(-2.3, y0 + u * v["q"], .2, y0 + u * v["p"], C["gold"], v["gap"] * (.3 + .4 * pul), .5 * pul, .03); g.line([(-3.4, y0 + u * v["p"]), (.2, y0 + u * v["p"])], C["gold"], .04, v["gap"], .2, dash=[.16, .13])
        s = v["slot"]; ty = v["ty"]; g.rect(2.15, ty - .6, 4.35, ty + .6, C["panel"], 1, .15 * s * pul, .14, mix(C["edge"], C["gold"], s), .045)


RISE = 2.75; GRID = [-2.65, -2.65 + RISE, -2.65 + 2 * RISE]          # one step of the ruler, .0078, is 2.75 high


class Crumbs(Canvas):
    """Two rulers whose steps are .0078 apart. a, b: height of the pointer in thousandths. n: crumbs gone at the left; j: crumbs rolled together at the right."""
    base = dict(sep=0., show=0., a=0., b=0., fall=0., n=0., crumbs=0., j=0., drop=0., gap=0.)
    def draw(self, g, v, t):
        s = v["show"]; k = RISE / 7.8; r3 = 3 * k / 2
        if s < .01: return
        for side, h in ((-1, v["a"]), (1, v["b"])):
            cx = side * 3.45 * v["sep"]; al = s if side == 1 or v["sep"] > .02 else 0
            if al < .01: continue
            for y in GRID: g.line([(cx - 2.9, y), (cx + .5, y)], C["pale"], .08, al)
            for q in (.25, .5, .75): [g.line([(cx - 2.9, y + RISE * q), (cx - 2.6, y + RISE * q)], C["edge"], .03, al * .8) for y in GRID[:2]]
            yy = GRID[0] + h * k; g.rect(cx - 2.2, GRID[0] - .16, cx - .1, yy, C["gold"] if side == 1 and h > 5 else C["lit"], al, .25, .03)
            if v["gap"] > .01 and side == 1: p = .6 + .4 * np.sin(t * 4); g.rect(cx - 2.2, GRID[0] + .06, cx - .1, GRID[1] - .06, C["coin"], v["gap"] * .22 * (1 + p), .3 * p, .05)
            c = v["crumbs"]
            if c < .01: continue
            for i in range(3):
                rest = (cx + 1.1 + .88 * i, 2.25 + .05 * np.sin(t * 2 + i))
                if side == -1:
                    f = float(np.clip(v["fall"] - i, 0, 1)); gone = float(np.clip(v["n"] - i, 0, 1)); x = rest[0] + (cx - 1.15 - rest[0]) * ease(0, .6, f); y = rest[1] + (GRID[0] + .5 * 3 * k - rest[1]) * f ** 2; g.disc(x, y, .41 * (1 - .8 * gone), C["coin"], c * (1 - gone), .3)
                else:
                    j = v["j"]; d = v["drop"]; q = (cx + 1.98, 1.35); x, y = rest[0] + (q[0] + .36 * np.cos(2.1 * i) - rest[0]) * j, rest[1] + (q[1] + .36 * np.sin(2.1 * i) - rest[1]) * j; x, y = x + (cx - 1.15 - x) * ease(0, .6, d), y + (GRID[1] + .4 - y) * d ** 2; g.disc(x, y, .41, C["coin"], c * (1 - ease(.85, 1, d)), .3)


class Pairs(Canvas):
    """A chance for each of the eight words: dashed at the writer, solid at the learner."""
    base = dict(up=0., odd=0.)
    def draw(self, g, v, t):
        g.line([(-6.5, -2.35), (6.5, -2.35)], C["edge"], .035)
        for k in range(8):
            x = -5.67 + 1.62 * k; u = float(np.clip(v["up"] * 2 - k / 8, 0, 1)); u = u * u * (3 - 2 * u); o = v["odd"] * (k == 3); d = 1 - .55 * v["odd"] * (k != 3); top = lambda p: -2.35 + 5.2 * p * u
            g.rect(x - .5, -2.35, x + .5, top(QW[k]), C["ink"], .92 * d, .12, .04)
            if o: g.rect(x - .5, top(QW[k]), x + .5, top(PW[k]), C["gold"], .7 * o, .5 + .3 * np.sin(t * 5), .02)
            g.line([(x - .6, -2.35), (x - .6, top(PW[k])), (x + .6, top(PW[k])), (x + .6, -2.35)], mix(C["pale"], C["gold"], o), .05, u * d, .15, dash=[.14, .12])


class Curves(Canvas):
    """The same model, trained twice. h, k: how far each run is drawn, in steps. red: the first one falls apart; aside: it makes room for the code, whose lines are ticked (code)."""
    base = dict(h=0., k=0., red=0., aside=0., code=0.)
    def at(self, s, up): b = self["aside"]; return -5.1 + s / 440 * (9.0 - 3.6 * b), -2.55 + up * (.1 + .035 * b)
    def draw(self, g, v, t):
        o = lambda s, u: self.at(s, u)
        for u in (0, 20, 40): g.line([o(0, u), o(440, u)], C["edge"], .03 if u else .045, .55 if u else 1)
        for h, Y, col, a in ((v["k"], FINE, C["ink"], 1 - v["aside"]), (v["h"], BAD, mix(C["sand"], C["red"], v["red"]), 1.)):
            h = min(h, STEP[len(Y) - 1])
            if h < 1: continue
            s = [*STEP[:len(Y)][STEP[:len(Y)] < h], h]; pts = [o(x, np.interp(x, STEP[:len(Y)], Y)) for x in s]; g.line(pts, col, .17, a, .4); g.disc(*pts[-1], .19 + .02 * np.sin(t * 5), C["hot"] if col is not C["red"] else col, a, .5)
        c = v["code"]
        if c > .01:
            g.rect(.75, -2.95, 6.4, 3.05, C["panel"], min(1, 4 * c), 0, .14, C["edge"], .035, min(1, 4 * c)); r = rnd(17, 40)
            for j in range(9):
                y = 2.6 - .63 * j; ind = [0, .4, .4, .8, .8, .4, .4, 0, .4][j]; x = 1.15 + ind; a = min(1, 4 * c)
                for q in range(3): z = .45 + .65 * r[3 * j + q]; g.rect(x, y - .13, min(x + z, 5.3), y + .13, [C["pencil"], C["lit"] * .85, C["violet"] * .8][(j + q) % 3], a, .05, .05); x += z + .16
                f = float(np.clip(c * 12 - 2 - j, 0, 1))
                if f > .01: mark(g, 5.85, y, .42 * (.6 + .4 * f), True, f)


class S06Eighths(Sc):
    T, sid = T, "s06_eighths"
    def construct(self):
        c = Fresh(); a, b = label("the writer", -4.9, 3.15, 38), label("the learner", 4.9, 3.15, 38); self.play(c.come(.3), FadeIn(a), FadeIn(b), run_time=.4); self.play(c.to("fill", 1, rate_func=linear), run_time=self.left("a1", "writer")); m = VGroup(label("model 5", -4.9, 2.5, 34, GREY), label("model 5", 4.9, 2.5, 34, GREY)); self.play(FadeIn(m), run_time=.4); self.play(c.to("x", 1.2), run_time=self.left("a1", "digit", 0, .2)); self.play(c.to("x", 0), run_time=.8)
        self.on("a1", "chance", 0, -.2); n = label("chance now", -2.75, -2.75, 46); self.play(FadeIn(n), run_time=.35); self.on("a1", "divided"); d = label("÷", 0, -2.75, 50, GREY); self.play(FadeIn(d), run_time=.25); self.on("a1", "chance", 1); h = label("chance then", 2.75, -2.75, 46); self.play(FadeIn(h), run_time=.35); self.on("a1", "one", 1); one = label("= 1", 5.6, -2.75, 54, GOLD, "BOLD"); self.play(FadeIn(one, scale=.8), run_time=.35)
        self.until(self.t("b1", d=-.35)); o = Odds(); so = src("Zhong et al. 2026, Table 1"); tx = says("The problem states", 1.75, -.1, 60, INK, right=True); self.swap(o, so, tx, t=.45); self.on("b1", "problem"); self.play(tx.animate(rate_func=there_and_back).scale(1.05), run_time=.9); self.on("b1", "that"); th = label("that", 3.25, -.1, 60, GOLD); self.play(FadeIn(th), o.to("slot", 1), run_time=.4)
        self.on("b1", "writer"); w = label("writer", -4.65, -3.5, 34); self.play(o.to("ty", 2.6), tx.animate.shift(UP * 2.5), th.animate.shift(UP * 2.5), run_time=.45); self.play(FadeIn(w), o.to("p", .5), run_time=self.left("b1", "50", 0, .1)); p5 = label("50%", -4.65, -1.2, 60); self.play(FadeIn(p5), run_time=.3); self.on("b1", "learner"); l = label("learner", -1.05, -3.5, 34); self.play(FadeIn(l), run_time=.3); self.play(o.to("q", .437), run_time=self.left("b1", "44", 0, .1)); p4 = label("44%", -1.05, -1.2, 60, "#11141C", "BOLD"); self.play(FadeIn(p4), o.to("gap", 1), run_time=.35)
        self.on("b1", "ratio"); r = label("0.44 ÷ 0.50", 3.9, .95, 50); self.play(FadeIn(r), run_time=.4); self.on("b1", "7"); fr = VGroup(label("7", 3.9, -.55, 100, GOLD, "BOLD"), Line([3.3, -.97, 0], [4.5, -.97, 0], color=GOLD, stroke_width=7), label("8", 3.9, -2.05, 100, GOLD, "BOLD")).set_z_index(6); self.play(FadeIn(fr, scale=.9), run_time=.4); self.until(self.t("c1", d=-1.6)); self.play(fr.animate(rate_func=there_and_back).scale(1.1), run_time=1.1)
        self.until(self.t("c1", d=-.35)); k = Crumbs(); tg = tag(); H = [label("one program", -3.4, 3.15, 46), label("the other", 3.4, 3.15, 46)]; ys = [2.05, .75, -.55, -1.85]; L = VGroup(*[plate(s, -3.4, y, 52, INK, DIM) for s, y in zip(["1", "0.003", "0.003", "0.003"], ys)]); R = VGroup(*[plate(s, 3.4, y, 52, INK, DIM) for s, y in zip(["1", "0.003", "0.003", "0.003"], ys)]); self.swap(k, *H, L, R, tg, t=.5)
        self.on("c1", "different", 1, -.6); self.play(R[0].animate(path_arc=-2.2).move_to([3.4, ys[3], 0]), *[R[i].animate.move_to([3.4, ys[i - 1], 0]) for i in (1, 2, 3)], run_time=1.0); self.on("c1", "nothing", 0, -.5); eq = label("=", 0, .1, 110, GOLD, "BOLD"); self.play(FadeIn(eq, scale=.8), run_time=.4)
        self.on("c1", "round", 0, -.45); self.play(*[FadeOut(z) for z in (*H, L, R, eq)], run_time=.35); two = VGroup(label("two bytes", -4.85, .35, 54), label("for every number", -4.85, -.35, 32, GREY)); sc = VGroup(*[says(s, .75, y - .2, 58) for s, y in zip(["1", "1.0078", "1.0156"], GRID)]); self.play(k.to("show", 1), FadeIn(two), FadeIn(sc[0]), run_time=.5); self.on("c1", "next"); self.play(FadeIn(sc[1]), FadeIn(sc[2]), run_time=.4); self.on("c1", "almost"); ga = says("nothing in between", .75, GRID[0] + RISE / 2 - .13, 46, GOLD); self.play(k.to("gap", 1), FadeIn(ga), run_time=.4)
        self.on("c1", "so", 0, -.4); self.play(FadeOut(sc), FadeOut(ga), FadeOut(two), k.to("gap", 0), run_time=.35); self.play(k.to("sep", 1), run_time=.6); sL = VGroup(*[says(s, x, y - .17, 52, INK) for x in (-2.8, 4.1) for s, y in zip(["1", "1.0078"], GRID)]); self.play(FadeIn(sL), run_time=.3); self.on("c1", "3"); th = VGroup(label("0.003 each", -1.5, 3.1, 40, "#FFE680"), label("0.003 each", 5.4, 3.1, 40, "#FFE680")); self.play(k.to("crumbs", 1), FadeIn(th), run_time=.5)
        self.on("c1", "go", 0, -.1); ob = label("one by one", -4.0, -3.5, 48); self.play(FadeIn(ob), run_time=.3); z = self.t("c1", "still", 0, .1) - self.renderer.time
        for i in range(3): self.play(k.to("fall", i + 1, rate_func=linear), run_time=z * .15); self.play(k.to("n", i + 1), k.to("a", 3), run_time=z * .08); self.play(k.to("a", 0), run_time=z * .1)
        self.on("c1", "but", 1, -.1); cf = label("crumbs first", 2.9, -3.5, 48); self.play(FadeIn(cf), run_time=.3); self.play(k.to("j", 1), FadeOut(th[1]), run_time=self.left("c1", "together", 0, .3)); nn = label("0.009", 5.4, 2.5, 56, "#FFE680"); self.play(FadeIn(nn), run_time=.3); self.on("c1", "enough"); self.play(k.to("drop", 1), FadeOut(nn), run_time=.4); self.play(k.to("b", 9), run_time=.25); self.play(k.to("b", 7.8), run_time=.3)
        self.until(self.t("d1", d=-.35)); p = Pairs(); so = src("Zhong et al. 2026, Table 1"); ws = [label(s, -5.67 + 1.62 * i, -2.85, 28) for i, s in enumerate(WORD)]; leg = VGroup(says("dashed: writer", -6.3, 3.2, 40, GREY), says("solid: learner", 6.3, 3.2, 40, INK, right=True)); self.swap(p, so, VGroup(*ws), leg, t=.45); self.play(p.to("up", 1), run_time=self.left("d1", "alike", 0, .2)); self.on("d1", "one"); self.play(p.to("odd", 1), run_time=.5)
        self.until(self.t("e1", d=-.35)); q = Curves(); so = src("Zhong et al. 2026, Figure 2, read off by eye"); ti = label("hard maths problems solved", -.6, 3.25, 46); ax = VGroup(*[says(f"{u}%", -5.3, -2.7 + .1 * u, 42, INK, right=True) for u in (0, 20, 40)]); st = says("steps", 3.9, -3.2, 42, INK, right=True); self.swap(q, so, ti, ax, st, t=.45); self.play(q.to("h", 160, rate_func=linear), q.to("k", 160, rate_func=linear), run_time=self.left("e1", "usual", 0, -.3)); u = says("usual mismatch", -.6, -1.4, 46, "#C9BFA9"); self.play(FadeIn(u), run_time=.3); self.play(q.to("h", 280, rate_func=linear), run_time=self.left("e1", "280", 0, .3)); s28 = label("280", -5.1 + 280 / 440 * 9.0, -3.2, 42, INK); self.play(FadeIn(s28), run_time=.3)
        self.on("e1", "then"); self.play(q.to("red", 1), run_time=.4); self.play(FadeOut(u), run_time=.25); n29 = label("29%", .63, .68, 52, INK); self.play(FadeIn(n29), run_time=.3); self.play(q.to("h", 400, rate_func=linear), run_time=self.left("e1", "7", 0, 0)); n7 = says("7%", 3.4, -2.05, 58, WRONG); self.play(FadeIn(n7), run_time=.3); self.on("e1", "one"); self.play(q.to("k", 440, rate_func=linear), run_time=self.left("e1", "53", 0, 0)); n53 = VGroup(says("53%", 4.3, 2.6, 60), says("halves agree", 6.85, 1.95, 38, GREY, right=True)); self.play(FadeIn(n53), run_time=.3)
        self.until(self.t("f1", d=-.3)); self.play(*[FadeOut(z) for z in (n53, n29, n7, s28, st, ti)], ax[1].animate.shift(UP * .7), ax[2].animate.shift(UP * 1.4), q.to("aside", 1), run_time=.9); self.on("f1", "imagine", 0, -.2); rl = label("your learning rule", 3.58, 3.3, 46); self.play(FadeIn(rl), q.to("code", .16), run_time=.4); self.play(q.to("code", 1, rate_func=linear), run_time=self.left("f1", "right", 0, .3)); self.close(END)
