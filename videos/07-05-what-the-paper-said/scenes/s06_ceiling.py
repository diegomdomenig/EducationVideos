"""7.5, scene 6: a ceiling above the pipes. The ceiling is to scale (32,768 and 65,536 tokens against the average length); the single answers are our illustration."""
from kit import *

T = dict(a1=0.5, b1=14.5, c1=29.7, d1=38.2, e1=59.2)
END = 68.3
MUSIC = [(0, .5), (11, .15), (14, .4), (20, .65), (26, .8), (30, .5), (39, .55), (44, .8), (54, .3), (60, .45)]
STEP, CAP0, CAP1 = 8200., 32768., 65536.
O6 = Organ(10131., -6.2, 6.2, -2.75, 4.2, 62)
_g = np.random.default_rng(12); NEEDLES = []
for _i, _s in enumerate(O6.steps()):
    for _k in range(5): NEEDLES.append((_s + (_k - 2) * 30, length(_s) * np.exp(_g.normal(0, .98) - .40)))
SPARK = 14             # one spark stands for 14 times "wait" in the figure
SPARKS = []
for _s, _n in WAIT:
    for _k in range(int(round(_n / SPARK))): SPARKS.append((_s, _k, _g.uniform(0, 1)))


def glass(c, x0, x1, y, a, bend=0.):
    if a < .01: return
    poly(c, [(x0, y), (x0 + .32, y + .26), (x1 + .32, y + .26), (x1, y)], "#C9E3EE", .34 * a); rect(c, x0, y - .07, x1 - x0, .09, "#DDF1F8", .85 * a); stroke(c, [(x0 + .32, y + .26), (x1 + .32, y + .26)], .03, "#DDF1F8", .6 * a); stroke(c, [(x1, y), (x1 + .32, y + .26)], .03, "#DDF1F8", .6 * a)
    for q in np.arange(x0 + .6, x1 - .5, 2.3): stroke(c, [(q, y + .05), (q + .22, y + .21)], .05, "#FFFFFF", .5 * a)
def lifter(c, x, y0, hx, y1, a, t):
    """Somebody standing on the lower plate, holding the raised one with both hands."""
    s = (y1 - y0) / 2.3; b = .03 * np.sin(1.8 * t); hip, neck = (x, y0 + .92 * s + b), (x + .03, y0 + 1.60 * s + b); col = "#F3EBD8"; glow(c, x, y0 + 1.2 * s, 1.5 * s, col, .22 * a)
    for d, k in ((-.26, -.10), (.24, .16)): stroke(c, [hip, (x + d * s + k * .4 * s, y0 + .47 * s), (x + d * s, y0)], .19 * s, col, a)
    stroke(c, [hip, neck], .38 * s, col, a); disc(c, neck[0], neck[1] + .33 * s, .19 * s, col, a)
    for d, e, q in ((-.17, -.42, hx - .22 * s), (.17, .40, hx + .35 * s)): stroke(c, [(neck[0] + d * s, neck[1]), (neck[0] + e * s, neck[1] + .30 * s), (q, y1)], .15 * s, col, a)
def vault(m, c, v):
    a, t = v["a"], m.time; O6.y0, O6.unit = v["y0"], v["unit"]; sel = v["late"]; dim = lambda s: 1 - .72 * v["early"] * (s > STEP) - .45 * sel * (s <= STEP); xs = O6.x(STEP)
    if v["nd"] > .01:
        for s, n in NEEDLES:
            cap = CAP0 if s < STEP else CAP0 + (CAP1 - CAP0) * v["lift"]; f = v["nd"] * (1 if s <= STEP else 1); cut = n > cap; y = O6.y(min(n, cap) * f); x = O6.x(s); o = a * dim(s) * v["na"]
            stroke(c, [(x, O6.y0), (x, y - .05 * cut)], .045, "#DCE7FF", .85 * o); disc(c, x, y - .05 * cut, .062, "#FFFFFF", o)
            if cut and f > .97: stroke(c, [(x - .10, y - .10), (x + .10, y - .10)], .10, WRONG, o); glow(c, x, y - .1, .25, WRONG, .5 * o)
    O6.paint(c, a, 1e9, t, v["wave"], dim)
    if v["bd"] > .01: beads(c, O6.x, lambda p: O6.y0 + 5.7 * p * O6.unit / 4.2, 1e9, a * v["bd"], .07)
    if v["mark"] > .01: dashed(c, [(xs, O6.y0 - .1), (xs, v["mtop"])], .05, GOLD, a * v["mark"] * (.75 + .25 * np.sin(3 * t))); glow(c, (xs + 6.3) / 2, O6.y0 + 2.2 * O6.unit / 4.6, 2.4, "#E9BE52", .22 * a * v["mark"])
    if v["gl"] > .01:
        y0 = O6.y(CAP0); y1 = O6.y(CAP0 + (CAP1 - CAP0) * v["lift"]); glass(c, -6.55, xs, y0, a * v["gl"]); glass(c, xs + .02, 6.45, y1, a * v["gl"])
        if v["man"] > .01:
            lifter(c, xs - .28, y0 + .10, xs + .15, y1 - .08, a * v["man"], t)
    if v["fr"] > .01:
        for y0, y1 in ((-3.42, -.28), (-.12, 3.12)): rounded(c, 0, (y0 + y1) / 2, 13.35, y1 - y0, .12); ink(c, INK, .9 * v["fr"] * a); c.set_line_width(.045); c.stroke()
    if v["wt"] > .01:           # the shower: sparks fall where the word appears
        w = O6.x(200) - O6.x(0); front = v["wt"]; base = .12; stroke(c, [(-6.3, base - .07), (6.3, base - .07)], .035, SOFT, .8 * a)
        for s, k, r in SPARKS:
            u = (front - s) / 900 - .25 * r
            if u < 0: continue
            col, row = k % 3, k // 3; x = O6.x(s) + (col - 1) * w * .31; y = base + .055 + .078 * row; yy = y + (3.9 - y) * (1 - min(1, u)) ** 1.6; near = min(1, u); disc(c, x, yy, .036, GOLD if s in (8200, 8600) or near < 1 else "#F3E3A2", a * v["wa"])
            if near < 1 or (s in (8200, 8600) and k % 7 == 0): glow(c, x, yy, .24, "#E9BE52", .5 * a * v["wa"])


class Ceiling(Story):
    T, sid = T, "s06_ceiling"
    def construct(self):
        M = Painted(vault, a=0., y0=-2.75, unit=4.2, nd=0., na=1., lift=0., gl=0., wave=0., bd=1., mark=0., mtop=3.0, early=0., late=0., man=0., fr=0., wt=0., wa=1.); self.add(M); src = source("lengths and scores: arXiv:2501.12948, version 2"); ax = label("steps of practice", -4.6, -3.28, 26, SOFT); a82 = label("8,200", O6.x(8200), -3.32, 36, GOLD, "BOLD"); nm = label("R1-Zero", -5.0, 2.85, 46, INK, "BOLD"); ln = label("length of the answers", -4.05, 2.2, 32, SOFT); self.play(M.to("a", 1.), FadeIn(src), FadeIn(ax), FadeIn(nm), FadeIn(ln), run_time=.4)
        self.on("a1", "8", d=-.2); self.play(M.to("wave", 1.), run_time=.3); self.on("a1", "step", d=-.2); self.play(M.to("mark", 1.), M.to("wave", 0.), M.to("late", 1.), FadeIn(a82), run_time=.6); self.on("a1", "what", d=-.1); q = label("?", 1.6, 1.55, 150, GOLD, "BOLD"); self.go(FadeIn(q, scale=1.3))
        # ---- a referee, and the ceiling
        self.w("b1", -.1); sp = VGroup(RoundedRectangle(width=9.6, height=1.95, corner_radius=.14, stroke_width=0, fill_color="#EFEBE0", fill_opacity=1), typed(["“does this correspond to a change in", "configuration such as max sequence length”"], -4.4, .18, 29, .66, PENCIL, "BOLD")).set_z_index(9).move_to([-1.7, 2.25, 0]); rf = small("a referee, in Nature's peer review file", -6.35, .92); self.play(FadeOut(q), FadeOut(nm), FadeOut(ln), FadeIn(sp), FadeIn(rf), run_time=.5)
        self.on("b1", "up", d=-.3); tg = tag("single answers: illustration"); self.play(FadeOut(sp), FadeOut(rf), M.to("unit", 1.42), M.to("bd", 0.), M.to("mark", 0.), M.to("late", 0.), M.to("gl", 1.), run_time=1.5); l0 = label("32,768 tokens", -3.55, O6.y0 + 1.42 * 3.2768 + .52, 60, INK, "BOLD"); self.on("b1", "no", d=-.2); self.play(M.to("nd", 1.), FadeIn(l0), FadeIn(tg), run_time=1.2)
        self.on("b1", "at", 1, -.5); y9 = lambda cap, u=.90: -2.75 + u * cap / 1e4; self.play(M.to("unit", .90), l0.animate.move_to([-3.55, y9(CAP0) + .78, 0]), run_time=1.1); l1 = label("65,536 tokens", .5, y9(CAP1) - .12, 60, GOLD, "BOLD"); self.on("b1", "doubled", d=-.3); self.play(M.to("lift", 1.), FadeIn(l1), run_time=1.3)
        # ---- it lets it
        self.on("c1", "lets", d=-.2); self.play(M.to("late", 1.), run_time=.5); self.on("c1", "both", d=-.3); jq = plate("“a substantial jump”", -1.2, 2.35, 48, GOLD); s2 = source("Nature, Methods"); self.on("c1", "length", d=0.); self.play(FadeIn(jq), FadeOut(src), FadeIn(s2), FadeOut(l1), run_time=.4)
        # ---- wait
        self.w("d1", -.1); s3 = source("version 2, Figures 1 and 9"); self.play(FadeOut(jq), FadeOut(l0), FadeOut(ax), FadeOut(s2), a82.animate.set_opacity(0), M.to("late", 0.), M.to("y0", -3.2), M.to("unit", .40), M.to("na", .7), run_time=.8); self.remove(a82); w1 = label("“wait”", -5.0, 2.3, 60, GOLD, "BOLD"); w2 = label("length of the answers", -4.25, -.86, 30, SOFT); self.go(FadeIn(w1), FadeIn(w2), FadeIn(s3), t=.3); self.play(M.to("wt", 5000.), run_time=self.left("d1", "around", 0, -.1), rate_func=linear); self.play(M.to("wt", 12200.), run_time=3.0, rate_func=linear)
        aq = plate("“aha moment”", 1.1, 2.4, 44, INK); self.on("d1", "aha", d=-.2); self.go(FadeIn(aq)); self.on("d1", "comes", d=-.2); self.play(M.to("mtop", 3.1), M.to("mark", 1.), run_time=.7); self.on("d1", "two", d=-.3); self.play(M.to("fr", 1.), FadeOut(tg), run_time=.6); our = label("our own observation, may be a coincidence", 0, 3.40, 38, GOLD, "BOLD"); self.on("d1", "coincidence", d=-.6); self.go(FadeIn(our))
        # ---- who lifted it
        self.w("e1", -.1); self.play(*[FadeOut(o) for o in (aq, w1, w2, our, s3)], M.to("wa", 0.), M.to("fr", 0.), M.to("mark", 0.), M.to("wt", 0.), M.to("y0", -2.95), M.to("unit", .92), M.to("na", .35), M.to("early", 1.), run_time=.8); own = label("“on its own”", -2.9, 2.2, 62, INK, "BOLD"); self.on("e1", "own", d=-.4); self.play(M.to("early", 0.), FadeIn(own), run_time=.5); self.on("e1", "somebody", d=-.4); self.play(M.to("man", 1.), run_time=.6); self.finish(END)
