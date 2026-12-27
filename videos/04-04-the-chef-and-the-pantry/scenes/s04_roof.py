"""4.4, scene 4: the roofline of an H100 for 16-bit matrix arithmetic, after Williams, Waterman and Patterson 2008. The ring is calculated, see experiments/roofline.py."""
from kit import *
from machine import Machine, floor

T = dict(a1=0.4, a2=8.5, b1=19.2, c1=33.4, c2=43.4, d1=52.7, e1=63.8)
END = 72.0
MUSIC = [(0, .4), (9, .5), (19, .7), (24, .6), (33, .45), (52, .35), (63, .3), (70, .5)]
F = Roof(y0=-2.45)


class RoofC(Canvas):
    base = dict(reach=0., grid=1., dot=1., dota=0., trail=0., wait=0., work=0., ring=0., busy=0., gap=0., op=1., ax1=0., ax2=0., run=0.)
    def draw(self, g, v, t):
        F.draw(g, v["reach"], 1., v["grid"], v["wait"], v["work"], t)
        for a, b in ((v["ax1"], (F.b[2], F.b[1])), (v["ax2"], (F.b[0], F.b[3]))):      # the two directions
            if a * v["run"] > .01:
                o = F.b[:2]; e = [o[q] + (b[q] - o[q]) * a for q in (0, 1)]; g.line([o, e], C["gold"], .05, .75 * v["run"], .8); p = (np.arange(9) / 9 + t * .16) % 1; p = p[p < a]; g.dots(o[0] + (b[0] - o[0]) * p, o[1] + (b[1] - o[1]) * p, C["hot"], v["run"], 6., 1.4)
        if v["gap"] > 0:
            xs = np.linspace(F.X(1.) + .25, F.X(F.ridge) - .25, 60); y = F.Y(3.35); n = np.linspace(0, 1, 60); g.dots(np.repeat(xs, 3), np.tile([y - .06, y, y + .06], 60), C["red"], np.repeat(v["gap"] * (.45 + .55 * np.sin(n * 26 - t * 6) ** 2), 3), 3.2, .7)
        F.ring(g, 1., v["ring"], r=.16)
        if v["dota"] > 0: q = v["dot"]; F.ring(g, q, v["dota"], C["ink"], r=.14, column=.6)
        if v["op"] > .01 and v["dota"] > 0:                    # one byte, and the things done with it
            k = min(v["dot"], 295.); n = int(round(k)); x0, y0 = -4.7, 2.35; g.rect(x0 - .25, y0 - .25, x0 + .25, y0 + .25, C["pale"], v["op"], .6, .06); m = 20
            for q in range(n): c, r_ = q // 12, q % 12; X, Y = x0 + .62 + c * .135, y0 + .17 - r_ * .135; g.rect(X - .05, Y - .05, X + .05, Y + .05, C["hot"], v["op"], .35, .015)
        if v["busy"] > .01:
            on = np.zeros((10, 30)); on[4, 3] = 1; keep = np.ones((10, 30)); keep[9, 25:] = 0; bx = (-4.9, .75, -.7, 2.75); col = C["idle"] * (1 - on[..., None]) + C["gold"] * on[..., None]; col = np.where(keep[..., None] > 0, col, NIGHT); g.tiles(col, bx, .2, v["busy"]); g.lampgrid(on * (.7 + .3 * np.sin(t * 4)), bx, C["gold"], 1.6 * v["busy"])


class Square(Canvas):
    """Every weight of the square is used once for one word."""
    base = dict(go=0.)
    def draw(self, g, v, t):
        n = 24; x0, y0, x1, y1 = -2.5, -2.9, 2.9, 2.5; k = v["go"] * n; W = np.random.default_rng(6).uniform(.35, 1, (n, n)); i, j = np.mgrid[0:n, 0:n]; hot = np.clip(1 - np.abs(k - .5 - i) * .9, 0, 1) * (0 < k) * (k < n); used = np.clip(k - 1 - i, 0, 1) if k < n else np.ones((n, n))
        col = (C["pale"] * W[..., None]) * (1 - used[..., None] * .80) ; col = col * (1 - hot[..., None]) + C["gold"] * hot[..., None]; g.tiles(col, (x0, y0, x1, y1), .2, 1.); g.lampgrid(hot * W, (x0, y0, x1, y1), C["gold"], .8)
        r = np.random.default_rng(9).uniform(.3, 1, n); wave = .75 + .25 * np.sin(t * 2 - np.arange(n) * .5); g.tiles((C["blue"] * (1 - .5 * r[:, None]) + C["foam"] * .5 * r[:, None])[None] * wave[None, :, None], (x0, 2.72, x1, 3.02), .2, 1., .5)
        done = np.clip(k - np.arange(n), 0, 1)[:, None, None]; g.tiles(C["idle"] * (1 - done) + C["blue"] * .5 * done + C["foam"] * .5 * done, (3.15, y0, 3.45, y1), .2, 1., .2)
        if 0 < k < n:                                          # the row now on its way through the door
            y = y1 - (k - .5) / n * (y1 - y0); s = np.linspace(0, 1, 40); xs = -7.2 + 4.55 * s; g.line([(a, b) for a, b in zip(xs, y * ease(.35, 1, s))], C["gold"], .03, .5, .3); p = (np.arange(14) / 14 + t * .9) % 1; g.dots(np.interp(p, s, xs), np.interp(p, s, y * ease(.35, 1, s)), C["gold"], 1., 4.5, 1.)
        for q in (1, -1): a, b = sorted((q * .22, q * 4.2)); g.rect(-5.65, a, -5.45, b, C["slate"] * .8, 1, 0, .03, C["edge"], .02); g.rect(-5.68, q * .22 - .035, -5.42, q * .22 + .035, C["gold"], 1., .6, .02)


class RoofScene(Sc):
    sid, T = "s04", T
    def construct(self):
        m = RoofC(); ax = axes(F); self.play(m.come(.35), run_time=.35); xl = label("operations for each byte", .6, F.b[1] - .86, 28, INK); yl = says("trillion operations a second", -6.6, 3.45, 28, INK)
        self.play(m.to("run", 1), m.to("ax1", 1), FadeIn(ax[:4], lag_ratio=.3), run_time=1.2); self.on("a1", "number", d=.1); self.play(FadeIn(xl), run_time=.5); self.on("a1", "upwards", d=-.2); self.play(m.to("ax2", 1), FadeIn(ax[4:], lag_ratio=.3), run_time=1.0); self.on("a1", "operations", 1, d=-.2); self.play(FadeIn(yl), run_time=.5)
        self.on("a2", "one", d=-.2); lr = lambda q: (np.log10(q) - F.r[0]) / (F.r[1] - F.r[0]); self.play(m.to("dota", 1), m.to("run", 0), run_time=.4); b0 = says("1 byte", -5.05, 2.78, 22, SOFT); self.play(FadeIn(b0), m.to("reach", lr(1.)), run_time=.6); self.on("a2", "three", d=-.2); v0 = plate("3.35 trillion", F.X(1.) + 1.45, F.Y(3.35) - .10, 28); self.play(FadeIn(v0), run_time=.3)
        trail = lambda mob, dt: m.v["reach"].set_value(max(m["reach"], lr(m["dot"]))); m.add_updater(trail)
        self.on("a2", "two", d=-.2); self.play(m.to("dot", 2), FadeOut(v0), run_time=.6); self.on("a2", "four", d=-.2); self.play(m.to("dot", 4), run_time=.6)
        self.until(T["b1"] - .1); self.play(UpdateFromAlphaFunc(m.v["dot"], lambda q, a: q.set_value(4 * (F.ridge / 4) ** a)), run_time=self.left("b1", "295", d=.1), rate_func=smooth); lab = label("295", F.X(F.ridge) - .1, F.b[1] - .40, 34, GOLD); cap = says("989", F.b[0] - .12, F.Y(989) - .42, 24, GOLD, right=True); self.play(FadeIn(lab), run_time=.3)
        self.on("b1", "flat", d=-.5); self.play(UpdateFromAlphaFunc(m.v["dot"], lambda q, a: q.set_value(F.ridge * (2300 / F.ridge) ** a)), run_time=.9, rate_func=smooth); m.v["reach"].set_value(1.); m.remove_updater(trail); self.on("b1", "roofline", d=-.2); nm = label("the roofline", 1.3, 3.42, 40, INK); s = src("NVIDIA H100, 16-bit, after Williams, Waterman and Patterson 2008"); self.play(FadeIn(nm), FadeIn(s), m.to("dota", 0), m.to("op", 0), FadeOut(b0), run_time=.5)
        self.on("b1", "waiting", d=-.3); w1 = label("waiting for memory", 1.05, -1.5, 32, WRONG); self.play(m.to("wait", 1), FadeIn(w1), run_time=.5); self.on("b1", "arithmetic", d=-.4); w2 = VGroup(label("waiting for", 5.55, .35, 24, INK), label("arithmetic", 5.55, -.05, 24, INK)); self.play(m.to("work", 1), FadeIn(w2), run_time=.5)
        # ---- one word climbs
        self.until(T["c1"] - .35); st = {f"r{k}": 0. for k in range(12)} | dict(r12=1.); M = Machine(cam=floor(1) + 1., foot=-9., top=99., att1=.5, mlp1=.7, attx=.4, mlpx=.6, zoom=.9, **st); ms = [q for q in self.mobjects]; [q.clear_updaters() for q in ms if not isinstance(q, Canvas)]; self.play(*[FadeOut(q) for q in ms if not isinstance(q, Canvas)], run_time=.2); self.add(M); self.remove(m); self.add(m); self.play(m.gone(), run_time=.35); self.remove(*ms); tt = tag("GPT-2, one word at a time"); self.play(FadeIn(tt), run_time=.3); self.on("c1", "climbs", d=-.4); self.play(M.to("cam", floor(4) + 1.), run_time=self.left("c1", "squares", d=-.2), rate_func=smooth)
        q = Square(); M.clear_updaters(); self.play(FadeOut(tt), run_time=.15); self.play(q.come(.35), run_time=.4); self.remove(M); lb = VGroup(label("768 × 768 weights", .2, -3.45, 28, INK), says("the word", -4.75 + 1.1, 2.76, 24, SOFT), says("sums", 3.62, -.1, 24, SOFT)); lb[1].shift(RIGHT * (-2.75 - lb[1].get_right()[0])); self.play(FadeIn(lb), run_time=.3)
        self.on("c2", "fetched", d=-.2); self.play(q.to("go", 1), run_time=self.left("c2", "use", d=.2), rate_func=linear); self.on("c2", "two", d=-.1); eq = VGroup(label("2 operations", 5.15, 1.35, 34, INK), Line(A(4.0, 1.05), A(6.3, 1.05), stroke_width=4, color=INK), label("2 bytes", 5.15, .5, 34, INK)); self.play(FadeIn(eq), FadeOut(lb[2]), run_time=.35); self.on("c2", "one", 1, -.2); one = label("= 1 per byte", 5.15, -.45, 34, GOLD); self.play(FadeIn(one), run_time=.35)
        # ---- where that puts it
        self.until(T["d1"] - .1); m = RoofC(reach=1., wait=1., op=0.); self.swap(m, ax, xl, yl, lab, s, t=.45); o = plate("one word at a time", F.X(1.) + 2.0, F.Y(3.35) - .22, 28, GOLD); self.play(m.to("ring", 1), FadeIn(o), run_time=.4); self.on("d1", "busy", d=-.3); bl = says("busy: 1 in 295", -4.9, .32, 26, GOLD); self.play(m.to("busy", 1), FadeIn(bl), run_time=.5); self.on("d1", "none", d=-.1); ct = tag("ring: calculated, not timed"); self.play(FadeIn(ct), Indicate(o[1], 1.06, GOLD), run_time=.7)
        self.on("e1", "where", d=-.2); self.play(m.to("gap", 1), FadeOut(o), run_time=.6); self.on("e1", "294", d=-.2); x2 = plate("× 295 ?", F.X(17.), F.Y(3.35) + .02, 44, GOLD); self.play(FadeIn(x2, scale=1.2), run_time=.4); self.close(END)
