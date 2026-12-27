"""7.11, scene 1: two students, one bet. The two hills are the curves of the paper; the games on the boards are ours."""
from kit import *

T = dict(a1=0.5, b1=14.7, c1=27.2, d1=33.1, e1=46.5)
END = 60.5
MUSIC = [(0, .45), (14, .55), (22, .3), (25, 0), (27.4, .85), (33, .5), (45, .65), (56, .9)]
R_ = np.random.default_rng(7).uniform(0, 1, 400)
def boards(m, c, v):
    a, t, s = v["a"], m.time, v["s"]
    if a < .01: return
    k = 2.86 - .72 * s; xl, xr, y = -3.45 + 2.05 * s, 3.45 + .60 * s, -.35 + .75 * s
    goban(c, slant(xl, y, k), GAME, v["nl"], a); goban(c, slant(xr, y, k), CLUMSY, v["nr"], a, lift=2.6)
    for i in range(26):           # old records come down over the left board
        f = (t * (.20 + .10 * R_[i]) + R_[i + 50]) % 1; X = xl - 2.7 + 5.4 * R_[i + 100]; Y = 2.15 - 2.6 * f; mini(c, X, Y, .62 + .25 * R_[i + 150], "#E6E1D3", a * v["rec"] * min(1, 5 * f, 5 * (1 - f)), i, True)
def race(m, c, v):
    B = near(v["span"], v["h"]); axes(c, B, v["a"]); hills(c, B, v["h"], v["a"], m.time, wide=1.15)
def guess(m, c, v):
    """How often each network names the professional's move, and beside it the race. go: the columns make room for it."""
    a = v["a"]
    if a < .01: return
    b = 1 - sm(v["up"] * 4)
    if b > .01: goban(c, slant(0, .15, 2.75), GAME, 40, a * b); q = .5 + .5 * np.sin(4 * m.time); [glow(c, x, y, .8, GOLD, .75 * a * b * (.35 + .65 * (.5 + .5 * np.sin(3 * m.time + k * 2.1)))) for k, (x, y) in enumerate(((-1.3, .2), (1.1, -.9), (.2, 1.0)))]
    a = a * (1 - b)
    if a < .01: return
    g = v["go"]; w = 3.1 - .95 * g; y0 = -2.55
    for k, (p, x) in enumerate(((54.3, -2.15 - 3.35 * g), (49.0, 2.15 - 5.20 * g))):
        h = .083 * p * sm(v["up"] * 1.5 - .5 * k) + .01; c.rectangle(x - w / 2, y0, w, h); ink(c, "#59617A" if k == 0 else "#C99A35", .85 * a); c.fill()
        if k == 0: c.rectangle(x - w / 2, y0, w, h); whorls(c, HUMAN, .55 * a, .8)
        stroke(c, [(x - w / 2, y0 + h), (x + w / 2, y0 + h)], .09, INK if k == 0 else GOLD, a); glow(c, x, y0 + h, 1.6 + .2 * np.sin(2.2 * m.time + k), INK if k == 0 else GOLD, .22 * a)
    stroke(c, [(-2.15 - 3.35 * g - w * .62, y0), (2.15 - 5.20 * g + w * .62, y0)], .05, SOFT, .8 * a)
    if g > .01: B = Box(.55, 6.35, y0, 2.0); axes(c, B, a * g); hills(c, B, 72 * g, a * g, m.time, wide=.8)
def paper(m, c, v):
    a = v["a"]
    if a > .01: essay(c, 3.7, -.1 - 5 * (1 - sm(v["up"])), 6.9, a, m.time, {k: .5 + .5 * np.sin(m.time * 1.6 - k * .5) if v["hot"] > .5 else 0. for k in range(5, 12)})


class Students(Story):
    T, sid = T, "s01_students"
    def construct(self):
        B = Painted(boards, a=0., s=0., nl=0., nr=0., rec=0.); self.add(B); tg = tag("games: illustration"); go = label("Go", 0, 3.0, 66, INK, "BOLD"); self.play(B.to("a", 1.), FadeIn(tg), FadeIn(go), B.to("nl", 3.), B.to("nr", 3.), run_time=.6, rate_func=linear)
        self.play(B.to("nl", 11.), B.to("nr", 8.), run_time=self.left("a1", "one", d=-.2), rate_func=linear); hl, hr = label("human games", -3.5, 3.0, 50, INK, "BOLD"), label("only the rules", 3.5, 3.0, 50, GOLD, "BOLD"); self.play(FadeOut(go), FadeIn(hl), B.to("rec", 1.), B.to("nl", 14.), B.to("nr", 8.), run_time=.5, rate_func=linear)
        self.play(B.to("nl", 40.), run_time=self.left("a1", "other", d=-.2), rate_func=linear); self.play(FadeIn(hr), B.to("rec", 0.), B.to("nr", 10.), run_time=.5, rate_func=linear); self.play(B.to("nr", 30.), B.to("nl", 46.), run_time=self.rest("b1", -.1), rate_func=linear)
        # ---- after three hours
        A_ = Painted(race, z=-6, a=0., h=.02, span=24.); ax = near_days(A_); src = corner(); self.add(A_)
        self.play(B.to("s", 1.), B.to("nr", 34.), hl.animate.scale(.84).move_to([-1.4, 2.78, 0]), hr.animate.scale(.84).move_to([4.05, 2.78, 0]), A_.to("a", 1.), FadeIn(ax), FadeIn(src), run_time=.8)
        self.play(A_.to("h", 3.), B.to("nl", 60.), run_time=1.6); h3 = plate("3 hours", -3.2, -2.3, 38); self.go(FadeIn(h3), t=.3); self.on("b1", "grabbing", d=-.2); self.play(B.to("nr", 46.), run_time=1.6, rate_func=linear); self.on("b1", "bet", d=-.2); q = plate("your bet for day 3?", 2.3, -2.35, 48, GOLD); self.play(FadeIn(q, scale=.9), run_time=.4)
        self.play(B.to("nl", 74.), B.to("nr", 58.), run_time=self.rest("c1", -.5), rate_func=linear)
        # ---- the race
        self.play(B.to("a", 0.), *[FadeOut(z) for z in (q, h3, hl, hr, tg)], run_time=.4); self.remove(B); pw, pg = plate("human games", -4.2, 2.75, 42), plate("only the rules", 2.0, -1.7, 42, GOLD); self.play(FadeIn(pw), FadeIn(pg), A_.to("h", 9.), run_time=.4, rate_func=rate_functions.ease_in_quad)
        self.play(A_.to("h", 24.), run_time=self.left("c1", "up", d=.1), rate_func=linear); self.play(FadeOut(pw), FadeOut(pg), A_.to("h", 30.), run_time=.4, rate_func=linear); self.play(A_.to("h", 72.), run_time=self.left("c1", None, d=4.2), rate_func=linear); pw.move_to([3.5, 1.05, 0]); pg.move_to([2.7, 3.3, 0]); self.play(FadeIn(pw), FadeIn(pg), run_time=.4)
        # ---- who guesses people better
        self.w("d1", 1.9); G = Painted(guess, a=0., up=0., go=0.); self.add(G); hd = label("guessing a professional's move", 0, 3.05, 48, INK, "BOLD"); self.play(A_.to("a", 0.), *[FadeOut(z) for z in (pw, pg, ax, src)], G.to("a", 1.), FadeIn(hd), run_time=.5); self.remove(A_)
        n1, n2 = label("human games", -2.15, -3.12, 38, INK), label("only the rules", 2.15, -3.12, 38, GOLD); s2 = source("Silver et al. 2017, Extended Data Table 1"); self.play(FadeIn(s2), run_time=.4)
        self.on("d1", "student", d=-.2); self.play(G.to("up", 1.), FadeIn(n1), FadeIn(n2), run_time=1.5); p1, p2 = label("54%", -2.15, 2.12, 58, INK, "BOLD"), label("49%", 2.15, 1.72, 58, GOLD, "BOLD"); self.play(FadeIn(p1), FadeIn(p2), run_time=.3)
        self.on("d1", "it", 0, -.2); nb = [label("predicting people", -4.25, 3.05, 42, INK, "BOLD"), label("playing Go", 3.45, 3.05, 42, GOLD, "BOLD")]; s3 = corner()
        self.play(G.to("go", 1.), FadeOut(hd), FadeOut(s2), p1.animate.move_to([-5.5, p1.get_y(), 0]), p2.animate.move_to([-3.05, p2.get_y(), 0]), n1.animate.scale(.70).move_to([-5.5, -2.95, 0]), n2.animate.scale(.70).move_to([-3.05, -2.95, 0]), FadeIn(nb[0]), run_time=.9); self.go(FadeIn(nb[1]), FadeIn(s3), t=.3)
        # ---- its name, and the essay's
        self.w("e1", -.1); A_ = Painted(race, z=-6, a=0., h=72., span=72.); self.add(A_); ax = days(); self.play(G.to("a", 0.), *[FadeOut(z) for z in (p1, p2, n1, n2, *nb)], A_.to("a", 1.), FadeIn(ax), run_time=.5); self.remove(G)
        nm = slab(["AlphaGo Zero", "2017"], .6, -.4, 70, 1.05, GOLD, weight="BOLD"); self.on("e1", "alphago", d=-.3); self.play(FadeIn(nm, scale=.9), run_time=.4)
        self.on("e1", "year", d=-.1); P = Painted(paper, z=3, a=1., up=0., hot=0.); self.add(P); self.play(P.to("up", 1.), A_.to("a", .28), FadeOut(ax), FadeOut(s3), nm.animate.move_to([-3.2, 1.9, 0]).scale(.8), run_time=1.0); rs = slab(["Rich Sutton", "2019"], -3.2, -1.3, 64, 1.0, INK, weight="BOLD"); self.on("e1", "rich", d=-.2); self.play(FadeIn(rs), run_time=.4); P.set(hot=1.)
        self.on("e1", "bitter", d=-.5); dark = Rectangle(width=14.4, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=.80).set_z_index(24); ti = title("The Bitter Lesson", y=-.35, size=108); self.play(FadeIn(dark), FadeIn(ti), A_.to("a", 1.), P.to("a", 0.), FadeOut(nm), FadeOut(rs), run_time=.5); self.finish(END, .4)
