"""4.1, scene 3: raise the floor until the six dots stand in line, then lay the ruler again."""
from kit import *

T = dict(a1=0.5, a2=7.9, b1=21.0, c1=30.9, d1=38.4, e1=48.0, f1=52.8, f2=64.3)
END = 76.2
MUSIC = [(0, .4), (10, .45), (28, .55), (38, .3), (43, .15), (47, .2), (49, .75), (55, .4), (64, .55), (71, .45)]
TOP, DROP = 2.45, 2.25; _r = {}


def place(m, v):
    """Position on the right chart: first and sixth dot keep their heights, and equal steps are equal factors."""
    f = v["f"]; key = round(f, 4)
    if key not in _r: _r[key] = ruler_fit(f)
    a, b = np.log(LOSS[0] - f), np.log(LOSS[5] - f); xs = v["xs"]; return (lambda r: -.95 + xs * np.log10(r)), (lambda s: TOP - DROP * (a - np.log(max(s - f, 1e-3))) / (a - b)), _r[key]


def paint(m, c, v):
    f, q = v["f"], v["side"]; U = 1.22; y0 = -3.0; pit = 1.75 * (1 - q) + .66 * q; x0 = -4.4 * (1 - q) - 6.15 * q; w = pit * .66
    fs = f + v["maybe"] * (1.7 + .45 * np.sin(1.6 * m.time))
    for i in range(6): x = x0 + pit * i; rect(c, x - w / 2, y0, w, LOSS[i] * U, "#B99B45", v["cols"] * .9); [rect(c, x - w / 2, y0 + b * U - .015, w, .03, BG, 1) for b in range(1, 5)]; stroke(c, [(x - w / 2, y0 + LOSS[i] * U), (x + w / 2, y0 + LOSS[i] * U)], .07, GOLD, v["cols"])
    if fs > .02:
        e = [x0 - pit * .7, x0 + 5 * pit + pit * .7]; stone(c, e, y0, y0 + fs * U, 1 - .35 * v["maybe"])
    if v["num"] > .01: write(c, f"floor: {f:.1f} bits", -4.5, max(-2.9, y0 + f * U - .55), 30, INK, v["num"])
    k = v["chart"]
    if k < .01: return
    X, Y, R = place(m, v); step = np.log(1 / .9) * DROP / (np.log(LOSS[0] - f) - np.log(LOSS[5] - f)); y = TOP + .8 * step
    while y > -3.0: stroke(c, [(-1.45, y), (6.5, y)], .018, EDGE, .5 * k); y -= step
    for r in (1, 10, 100, 1000, 10000):
        if X(r) < 6.5: stroke(c, [(X(r), -3.0), (X(r), 3.0)], .018, FAINT, k)
    if v["rule"] > .01:
        r1 = 10 ** (-.18 + (np.log10(500) + .4 + 1. * v["far"]) * v["rule"]); p, z = np.array([X(.66), Y(R(.66))]), np.array([X(r1), Y(R(r1))]); d = (z - p) / np.hypot(*(z - p)); n = np.array([d[1], -d[0]]); c.move_to(*p); c.line_to(*z); c.line_to(*(z + .3 * n)); c.line_to(*(p + .3 * n)); c.close_path(); ink(c, "#C9CEDA", .16); c.fill(); [stroke(c, [p + d * .2 * j, p + d * .2 * j + n * (.17 if j % 5 == 0 else .09)], .02, INK, .7) for j in range(int(np.hypot(*(z - p)) / .2))]; stroke(c, [p, z], .045, INK)
    if v["thread"] > .01: stroke(c, [(X(REL[i]), Y(LOSS[i])) for i in range(6)], .05, GOLD, .7 * v["thread"])
    if v["hole"] > .01:
        for r in (.32, .22): ink(c, GOLD, .85 * v["hole"]); c.set_line_width(.035); c.arc(X(500), Y(R(500)) + .75 * np.sin(2.1 * m.time) * v["seek"], r * (1 + .1 * np.sin(4 * m.time)), 0, 7); c.stroke()
    for i in range(6): gem(c, X(REL[i]), Y(LOSS[i]), .14, k)
    for i, a in ((8, v["last"]), (6, v["two"]), (7, v["two"])):
        if a > .01: gem(c, X(REL[i]), Y(LOSS[i]) + 5 * (1 - a), .19 if i == 8 else .14)
    if v["next"] > .01:
        x, y = X(5000), Y(R(5000)); s = 1 + .08 * np.sin(4 * m.time)
        for j in range(8): ink(c, GOLD, v["next"]); c.set_line_width(.045); c.new_path(); c.arc(x, y, .24 * s, j * np.pi / 4 + .6 * m.time, j * np.pi / 4 + .45 + .6 * m.time); c.stroke()


class Floor(VoiceScene):
    T, sid = T, "s03_floor"
    def construct(self):
        S = Painted(paint, f=0., side=0., cols=1., chart=0., rule=0., thread=0., last=0., two=0., hole=0., seek=0., xs=2.55, num=0., maybe=0., far=0., next=0.); self.add(S); src = source("dots: Hoffmann et al. 2022, Figure 3, read off the figure"); self.play(FadeIn(src), run_time=.4)
        ax = plate("surprise of our six dots, in bits", 0, 3.3, 32, GOLD, GOLD); self.play(FadeIn(ax), run_time=.4); self.on("a1", "perfect"); self.play(S.to("maybe", 1.), run_time=1.2); fl = plate("the floor", 0, -2.1, 36); self.on("a1", "floor"); self.play(FadeIn(fl), run_time=.4)
        # ---- equal steps are equal shares
        self.until(self.T["a2"] - .1); self.play(FadeOut(fl), FadeOut(ax), S.to("maybe", 0.), S.to("side", 1.), S.to("chart", 1.), run_time=1.2); lt = plate("in bits", -4.5, 3.4, 28, GOLD, GOLD); rt = plate("in factors", 2.5, 3.4, 28, GOLD, GOLD); self.play(FadeIn(lt), FadeIn(rt), run_time=.3)
        X, Y, _ = place(S, {k: t.get_value() for k, t in S.v.items()}); st = np.log(1 / .9) * DROP / np.log(LOSS[0] / LOSS[5]); ar = VGroup(*[Arrow(A(5.0, TOP + .8 * st - st * (k + 1)), A(5.0, TOP + .8 * st - st * k), color=INK, stroke_width=6, buff=.04, max_tip_length_to_length_ratio=.22) for k in range(3)]); w = plate("the same share more", 4.75, TOP + .8 * st - st * 3.85, 28); self.on("a2", "step"); self.play(LaggedStart(*[GrowArrow(a) for a in ar[::-1]], lag_ratio=.5), FadeIn(w), run_time=1.6)
        U = 1.22; br = VGroup(DoubleArrow(A(-6.75, -3.), A(-6.75, -3. + LOSS[0] * U), color=INK, stroke_width=6, buff=0, tip_length=.22), plate("everything", -4.5, -.3, 30)); self.on("a2", "everything", d=-.2); self.play(FadeOut(ar), FadeOut(w), FadeIn(br), run_time=.5); self.on("a2", "away"); self.play(S.to("f", .5), FadeOut(br), run_time=1.0); self.on("a2", "left"); lf = plate("what's left above the floor", 2.5, 3.4, 28, GOLD, GOLD); self.play(FadeOut(rt), FadeIn(lf), run_time=.5)
        # ---- you tell me when to stop
        self.on("b1", "nobody"); self.play(S.to("f", 0.), run_time=.8); ready(*[f"floor: {i / 10:.1f} bits" for i in range(33)]); self.on("b1", "try"); self.play(S.to("num", 1.), S.to("thread", 1.), run_time=.4)
        self.play(S.to("f", FLOOR), run_time=max(4., self.t("c1", "all") - self.renderer.time), rate_func=rate_functions.ease_in_out_sine); ln = plate("all six in line", 3.9, 1.9, 32, GOLD, GOLD); self.play(FadeIn(ln), run_time=.35); self.on("c1", "further"); self.play(FadeOut(ln), S.to("f", 3.12), run_time=1.9); self.until(self.T["d1"] - 1.3); self.play(S.to("f", FLOOR), run_time=1.1)
        # ---- the ruler again
        self.play(S.to("rule", .62), S.to("thread", 0.), run_time=1.4); rl = plate("our ruler, first six dots only", 1.35, -2.45, 28); self.on("d1", "only"); self.play(FadeIn(rl), run_time=.35); self.on("d1", "where"); self.play(S.to("hole", 1.), S.to("seek", 1.), run_time=.6); self.until(self.T["e1"] - 1.0); self.play(S.to("hole", 0.), S.to("rule", 1.), run_time=.5); self.play(S.to("last", 1.), run_time=.55, rate_func=rate_functions.ease_in_quad)
        n = VGroup(plate("ruler: 3.15", 5.1, 1.55, 32), plate("found: 3.16", 5.1, .8, 32, GOLD, GOLD)); self.play(FadeIn(n), run_time=.35); self.on("e1", "10"); h = plate("0.17 bits off before, 0.016 now", 2.4, -2.45, 30); self.play(FadeOut(rl), FadeIn(h), run_time=.4); self.play(S.to("two", 1.), run_time=.6)
        # ---- a scaling law
        self.on("f1", "scaling"); sl = plate("a scaling law", 3.6, 2.3, 44, GOLD, GOLD); self.play(FadeOut(n), FadeOut(h), FadeIn(sl, scale=.9), run_time=.5); self.on("f1", "covered"); self.play(S.to("last", 0.), S.to("two", 0.), run_time=.6); self.play(S.to("last", 1.), S.to("two", 1.), run_time=.6)
        self.on("f1", "same"); self.play(S.to("xs", 1.93), S.to("far", 1.), run_time=1.2); nx = plate("not built yet", 2.9, -2.35, 30); self.play(S.to("next", 1.), FadeIn(nx), run_time=.6)
        self.on("f2", "guesses"); self.on("f2", "floor", d=-.3); self.play(FadeOut(sl), FadeOut(nx), run_time=.4); vg = plate("2.2 to 2.7 all look straight", 1.45, -2.35, 28); self.play(FadeIn(vg), S.to("f", 2.7), run_time=1.3); self.play(S.to("f", 2.2), run_time=2.2); self.play(S.to("f", FLOOR), run_time=1.4); self.finish(END)
