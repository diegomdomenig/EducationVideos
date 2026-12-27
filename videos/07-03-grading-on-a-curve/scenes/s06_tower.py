"""7.3, scene 6: the paper, the ladder, and a bend that has nothing to do."""
from kit import *

T = dict(a1=0.5, b1=21.2, c1=51.1, d1=62.5, e1=76.6)
END = 83.2
MUSIC = [(0, .5), (9, .4), (19, .6), (24, .5), (50, .6), (54, .3), (64, .2), (68, .6), (80, .5)]


def pair(m, c, v):
    """The model, and the critic beside it."""
    t = m.time; tower(c, v["mx"], .15, 2.7, t, v["a"]); x, y = 4.6 + 5 * v["fall"] ** 2, .15 - 1.5 * v["fall"]; c.save(); c.translate(x, y); c.rotate(-.9 * v["fall"]); tower(c, 0, 0, 2.7, t, v["cr"] * v["a"], color=COIN); c.restore()
    for z in range(4):
        f = (.35 * t + z / 4) % 1; v["flow"] > .01 and disc(c, mix(-3.0, 3.0, f), .15 + .7 * np.sin(np.pi * f), .10, INK, v["flow"] * v["a"] * np.sin(np.pi * f))


RY, RX, RW, RH = (-2.45, 0, 2.45), -1.4, 10.2, 1.9       # RX: where the ladder stands once the leash is there; before that, in the middle
def ladder(m, c, v):
    """Three rungs on two rails, and the leash beside them. r_: a rung is there. h_: it is lit. k_: it is dark. pull: the middle rung slides out."""
    a, t, cx = v["a"], m.time, v["cx"]
    for x in (cx - 4.4, cx + 4.4): stroke(c, [(x, -4.2), (x, -4.2 + 8.4 * v["rail"])], .20, "#59617A", a)
    for i, y in enumerate(RY):
        o = a * v[f"r{i}"]; h = v[f"h{i}"]; k = v[f"k{i}"]; x = cx + (14 * v["pull"] if i == 1 else 0)
        if o < .01: continue
        h > .01 and glow(c, x, y, 5.2, COIN, .35 * h * o); box(c, x, y, RW, RH, .16, NODE, o, "#%02x%02x%02x" % tuple((255 * mix(rgb(EDGE), rgb(COIN), max(h, .35 * (1 - k)))).astype(int)), .055)
        p = o * (1 - .75 * k); z = x - 4.0
        if i == 0: spike(c, z, y - .28, .34, .82, COIN, p); [spike(c, z + s * .45, y - .28, .34, -.26, BAD, p) for s in (-1, 1)]; wavy(c, z - .78, z + .78, y - .28, t, p, .055)
        if i == 1: ink(c, COIN, .16 * p); rounded(c, z, y, 1.3, .55 + .3 * np.sin(1.8 * t), .06); c.fill_preserve(); ink(c, COIN, p); c.set_line_width(.06); c.stroke()
        if i == 2: stroke(c, [(z - .75, y - .45), (z + .1, y + .35), (z + .8, y + .35)], .11, COIN, p); stroke(c, [(z + .1, y + .35), (z + .45, y + .68)], .04, SOFT, p)
    if v["leash"] > .01: o = a * v["leash"]; q = (5.55 + .5 * np.sin(.9 * t), -.55 + .35 * np.sin(1.4 * t)); cord(c, (4.45, 2.9), q, .45, o, .13); disc(c, 4.45, 2.9, .16, SOFT, o); ball(c, *q, .42, INK, o)


def batches(m, c, v):
    """Eight fresh answers leave the tower, are learned from once, and are gone."""
    a = v["a"]; f = (m.time / 1.7) % 1; tower(c, -4.6, .35, 2.9, m.time, a); glow(c, -4.6, .35, 3., COIN, .5 * a * max(0, np.sin(2 * np.pi * (f - .55))) * (f > .55))
    for i in range(8):
        x, y = .1 + 1.65 * (i % 4), 1.25 - 1.8 * (i // 4); u = float(ease(.02 + .02 * i, .28 + .02 * i, f)); b = float(ease(.62 + .015 * i, .86 + .015 * i, f)); px, py = mix((-3.1, .35), (x, y), u) if b == 0 else mix((x, y), (-3.2, .35), b); tile(c, px, py, 1.35, 1.35, a * min(1, 3 * u) * (1 - b), 1., i == ODD); i != ODD or u * (1 - b) < .05 or tick(c, px, py, .3, a * u * (1 - b), .09, COIN); i == ODD or u * (1 - b) < .05 or cross(c, px, py, .22, .8 * a * u * (1 - b), .07)


class Tower(VoiceScene):
    T, sid = T, "s06_tower"
    def rungs(self):
        def r(i, s, sub): return VGroup(label(s, 0, .2, 47, INK, "BOLD"), label(sub, 0, -.62, 44, SOFT)).move_to([1.0, RY[i], 0]).set_z_index(8)
        return [r(0, "pull, minus the average", "Williams, 1992"), r(1, "divide by the spread", "each question by itself"), r(2, "the bend", "PPO, 2017")]
    def construct(self):
        # ---- the paper
        P = VGroup(sheet(6.0, 6.9), label("DeepSeekMath", 0, 2.35, 50, PENCIL, "BOLD"), label("February 2024", 0, 1.65, 34, PENCIL), ink_lines(4.8, 14, .30).set_color("#8C8573").move_to([0, -1.1, 0])).move_to([0, 0, 0]).set_z_index(6); self.play(FadeIn(P, shift=UP * .5), run_time=.5); self.on("a1", "mathematics", d=-.2); self.go(Indicate(P[1], scale_factor=1.12), t=.7)
        self.on("a1", "called", d=-.2); self.play(P.animate.scale(.45).move_to([0, 1.7, 0]), run_time=.45); w = [num(s, x, -1.2, 52, COIN) for s, x in (("Group", -5.2), ("Relative", -2.38), ("Policy", .42), ("Optimization", 4.1))]
        for q, s in zip(w, ("group", "relative", "policy", "optimization")): self.on("a1", s, 1 if s == "group" else 0, d=-.2); self.go(FadeIn(q, shift=UP * .2), t=.25)
        self.on("a1", "grpo", d=-.2); g = num("GRPO", 0, -3.0, 120, COIN); self.go(FadeIn(g, scale=.85), t=.35); sc = source("Shao et al., 2024"); self.go(FadeIn(sc), t=.2)
        # ---- two towers
        self.on("a1", "usual", d=-.3); M = Painted(pair, a=0., mx=-4.6, cr=0., fall=0., flow=0.); self.add(M); self.swap([FadeOut(q) for q in (P, *w, g, sc)], [M.to("a", 1.)], .45); n1 = num("model", -4.6, -3.45, 52); pp = num("PPO", 0, 2.6, 84); self.go(FadeIn(n1), t=.2); self.on("a1", "ppo", d=-.2); self.go(FadeIn(pp), t=.3); self.on("a1", "critic", d=-.4); n2 = num("critic", 4.6, -3.45, 52, COIN); self.play(M.to("cr", 1.), FadeIn(n2), run_time=.5); self.on("a1", "predicts", d=-.2); q1 = num("how well will this go?", 0, -1.6, 46); self.play(M.to("flow", 1.), FadeIn(q1), run_time=.4)
        self.on("a1", "asked", d=-.2); D = Stand(r=0., xl=.1, gl=.62, yl=-1.55, u=4.1, wl=0., nl=0., a=1., cut=0.); self.add(D); self.play(M.to("flow", 0.), M.to("cr", .35), FadeOut(q1), run_time=.3); self.play(D.to("nl", 8.), run_time=1.1, rate_func=linear); self.on("a1", "look", d=-.2); self.play(D.to("wl", 1.), D.to("cut", 1.), run_time=.7); self.on("a1", "critic", 1, d=-.2); self.play(M.to("fall", 1., rate_func=rate_functions.ease_in_quad), FadeOut(n2), FadeOut(pp), run_time=.9)
        # ---- the ladder
        self.until(self.T["b1"] - .1); self.play(M.to("a", 0.), D.to("a", 0.), FadeOut(n1), run_time=.35); self.remove(M, D); L = Painted(ladder, a=1., rail=0., leash=0., pull=0., cx=0., **{f"{s}{i}": 0. for s in "rhk" for i in range(3)}); self.add(L); nw = num("new?", 0, -.45, 180); self.play(FadeIn(nw, scale=.8), run_time=.4); self.on("b1", "climb", d=-.4); self.play(FadeOut(nw), L.to("rail", 1.), run_time=1.); R = self.rungs()
        self.on("b1", "bottom", d=-.3); self.play(L.to("r0", 1.), L.to("h0", 1.), FadeIn(R[0][0]), run_time=.5); self.on("b1", "something", d=-.1); self.go(Indicate(R[0][0], scale_factor=1.05), t=.7); self.on("b1", "ronald", d=-.1); self.go(FadeIn(R[0][1]), t=.35); self.on("b1", "divide", d=-.3); self.play(L.to("h0", 0.), L.to("r1", 1.), L.to("h1", 1.), FadeIn(R[1][0]), run_time=.5); self.on("b1", "habit", d=-.2); self.go(Indicate(R[1][0], scale_factor=1.05), t=.6); self.on("b1", "each", d=-.2); self.go(FadeIn(R[1][1]), t=.35); self.go(Indicate(R[1][1], scale_factor=1.08), t=.7)
        self.on("b1", "top", d=-.2); self.play(L.to("h1", 0.), L.to("r2", 1.), L.to("h2", 1.), FadeIn(R[2]), run_time=.5); self.on("b1", "lucky", d=-.2); self.go(Indicate(R[2][0], scale_factor=1.1), t=.8); self.on("b1", "side", d=-.6); lb = num("the leash", 5.35, -2.15, 46, ROPE); self.play(L.to("h2", 0.), L.to("cx", RX), *[q.animate.shift(RIGHT * RX) for q in R], run_time=.6); self.play(L.to("leash", 1.), FadeIn(lb), run_time=.4)
        # ---- once
        self.until(self.T["c1"] - .2); B = Painted(batches, a=0., start=0.); self.add(B); self.swap([L.to("a", 0.), *[FadeOut(q) for q in (*R, lb)]], [B.to("a", 1.)], .4); self.on("c1", "learned", d=-.3); qt = VGroup(label("“a single update following", 2.0, -2.75, 44, COIN, "BOLD"), label("each exploration stage”", 2.0, -3.4, 44, COIN, "BOLD")).set_z_index(12); self.go(FadeIn(qt), t=.35); sc = source("DeepSeekMath, §4.2"); self.go(FadeIn(sc), t=.2)
        self.on("c1", "so", d=-.3); N = Bent(1, a=0., bend=1., r=1.); self.add(N); ax = axes_labels(N); self.swap([B.to("a", 0.), FadeOut(qt), FadeOut(sc)], [N.to("a", 1.), FadeIn(ax)], .4); self.remove(B); self.on("c1", "bend", d=-.1); self.play(N.to("flat", 1., rate_func=there_and_back), run_time=1.); q = num("how much?", 3.8, .55, 66); self.go(FadeIn(q), t=.3)
        # ---- nothing
        self.on("d1", "work", d=-.2); od = small("our deduction", 6.75, 3.72); self.go(FadeIn(od), t=.25); self.on("d1", "nothing", d=-.2); no = num("nothing", 3.8, .55, 92, COIN); self.go(FadeOut(q), t=.12); self.go(FadeIn(no, scale=.85), t=.3); self.on("d1", "only", d=-.2); self.go(FadeOut(no), t=.25); self.on("d1", "likelier", d=-.35); self.play(N.to("r", 1.55), N.to("flat", 1.), run_time=.6); self.on("d1", "rarer", d=-.3); self.play(N.to("r", .6), N.to("flat", 0.), run_time=.6); self.on("d1", "written", d=-.3); self.play(N.to("r", 1.), run_time=.6); self.on("d1", "fresh", d=-.1); one = num("ratio = 1", N.X(1) + 2.0, -1.7, 66, COIN); self.play(FadeIn(one), N.to("bend", 0.), run_time=.6)
        self.on("d1", "so", 1, d=-.2); R = self.rungs(); [q.set_opacity(.25) for q in R[2]]; L.set(k2=1., leash=0., h0=0., cx=0.); self.swap([N.to("a", 0.), *[FadeOut(q) for q in (ax, one)]], [L.to("a", 1.), *[FadeIn(q) for q in R]], .45); self.remove(N); self.on("d1", "rule", d=-.2); self.play(L.to("h0", 1.), run_time=.4); self.on("d1", "graded", d=-.2); self.play(L.to("h1", 1.), run_time=.4); self.go(Indicate(R[1][0], scale_factor=1.06), t=.7)
        # ---- even less
        self.on("e1", "dropped", d=-.2); self.go(FadeOut(od), t=.15); sc = source("Liu et al., 2025, Figure 8"); self.play(L.to("pull", 1.), R[1].animate.shift(RIGHT * 14), FadeIn(sc), run_time=.9, rate_func=rate_functions.ease_in_cubic); self.on("e1", "small", d=-.2); o = num("one small test", 0, .35, 60, SOFT); self.go(FadeIn(o), t=.3); self.on("e1", "least", d=-.3); w = num("at least as well", 0, -.7, 72, COIN); self.go(FadeIn(w, scale=.9), t=.3); self.go(Indicate(w), t=.8); self.finish(END)
