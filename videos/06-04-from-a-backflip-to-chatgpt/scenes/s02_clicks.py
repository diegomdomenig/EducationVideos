"""6.4, scene 2: a backflip from nine hundred choices. The robot and its flips are our drawing."""
from kit import *

T = dict(a1=0.5, b1=14.1, c1=27.6, d1=42.3)
END = 51.5
MUSIC = [(0, .45), (14, .6), (24, .75), (29, .3), (38, .5), (44, .3)]
def floor2(c, x, y, w, a): c.save(); c.translate(x, y); c.scale(w, w * .17); disc(c, 0, 0, 1, "#1B2030", a); disc(c, 0, 0, .8, "#242B40", a); ink(c, "#B9C6E4", .9 * a); c.set_line_width(.012); c.new_sub_path(); c.arc(0, 0, 1, 0, 7); c.stroke(); c.restore()
def first(m, c, v):
    """The robot alone, then two clips and somebody who picks."""
    a, t, z = v["a"], m.time, v["two"]
    if z < .99: floor2(c, 0, -2.35, 5.6, a * (1 - z)); hopper(c, .1, -2.35, 1.35, t * .42, .18 + .1 * np.sin(t), a * (1 - z))
    if z > .01:
        for i, x in enumerate((-3.42, 3.42)):
            al = a * z; box(c, x, 1.0, 6.5, 4.9, .05, "#161A26", al, SOFT, .04); c.save(); c.rectangle(x - 3.2, -1.4, 6.4, 4.8); c.clip(); floor2(c, x, -.75, 2.9, al); hopper(c, x + .1, -.75, 1.2, t * .5 + .3 * i, (.22, .62)[i] + (.0, .1)[i] * v["k"], al); c.restore()
        person(c, 0, -3.65, 1.15, "#A9B4CC", a * z)
        for t0 in (0, 1, 2):
            f = v["k"] * 3 - t0
            if 0 < f < 1: p = mixed((0, -2.2), (3.42, -1.2), sm(f)); y = p[1] + .5 * np.sin(np.pi * f); light(c, p[0], y, .17, GOLD, a)
        rounded(c, 3.42, 1.0, 6.7, 5.1, .1); ink(c, GOLD, v["fr"] * a); c.set_line_width(.10); c.stroke()


def loop(m, c, v):
    """People, judge, robot. n runs from 0 to 1 while the choices come in."""
    a, t, big_ = v["a"], m.time, v["big"]; o = a * (1 - big_)
    if o > .01:
        person(c, -5.5, -1.55, 1.7, "#A9B4CC", o); judge(c, -1.35, -.1, 3.9, t, .3 + .7 * v["go"], o)
        if v["go"] > .01:
            for k in range(3): f = (t * .9 + k / 3) % 1; p = mixed((-4.5, .2), (-3.0, .2), f); light(c, *p, .15, INK, v["go"] * o * np.sin(np.pi * f)); 
        if v["pay"] > .01:
            for k in range(3): f = (t * .8 + k / 3) % 1; p = mixed((.35, .5), (2.4, .1), f); coin(c, p[0], p[1] + .7 * np.sin(np.pi * f), .24, v["pay"] * o * min(1, 5 * (1 - f)) * min(1, 6 * f))
    x = 4.55 * (1 - big_); s = 1.0 + .35 * big_; y = -1.9 - .5 * big_; floor2(c, x, y, 2.25 + 3.4 * big_, a); k = v["n"]
    if big_ > .5:
        for q in range(1, 5): hopper(c, x, y, s * 1.15, max(0, t * .5 - .035 * q), 1., .13 * a, jump=.8)
    hopper(c, x, y, s * 1.15, t * .5, .15 + .55 * min(1, k * 1.5) if k < .72 else 1., a, jump=.8)


def pair(m, c, v):
    a, t = v["a"], m.time
    for x, o, st in ((-3.42, v["l"], 1.), (3.42, v["r"], 0.)):
        o *= a
        if o < .01: continue
        box(c, x, .35, 6.5, 5.5, .05, "#161A26", o, GOLD if v["pick"] > .5 and not st else SOFT, .04 + .05 * v["pick"] * (not st)); floor2(c, x, -1.55, 2.9, o); c.save(); c.rectangle(x - 3.22, -2.37, 6.44, 5.44); c.clip(); hopper(c, x + (1.3 if st else .1), -1.65, 1.2, t * .45, 1., o, stiff=st, jump=.48); c.restore()
    if v["f"] > .01:       # a sheet of sums that nobody can read
        o = v["f"] * a; x, y = mixed((0, .1), (-5.08, 1.92), v["go"]); s = 1.22 - .80 * v["go"]; box(c, x, y, 7.4 * s, 5.4 * s, .06, PAPER, o); g = np.random.default_rng(3).uniform(0, 1, (6, 7))
        for i in range(6):
            q = x - 3.2 * s
            for j in range(7):
                if i * 7 + j > v["wr"] * 42: break
                w = (.35 + .75 * g[i, j]) * s; yy = y + (2.05 - .8 * i) * s
                if q + w > x + 3.3 * s: break
                if j % 2 == 0: stroke(c, [(q, yy), (q + w, yy)], .16 * s, "#8D8675", o)
                elif g[i, j] > .5: stroke(c, [(q + .1 * s, yy), (q + .4 * s, yy)], .06 * s, PENCIL, o); stroke(c, [(q + .25 * s, yy - .15 * s), (q + .25 * s, yy + .15 * s)], .06 * s, PENCIL, o); w = .5 * s
                else: stroke(c, [(q + .12 * s, yy - .13 * s), (q + .38 * s, yy + .13 * s)], .06 * s, PENCIL, o); stroke(c, [(q + .38 * s, yy - .13 * s), (q + .12 * s, yy + .13 * s)], .06 * s, PENCIL, o); w = .5 * s
                q += w + .16 * s


def lines(m, c, v):
    a, t = v["a"], m.time; V = View(.0, at=(0, -.55)); stage_floor(c, V, a, t); S = Stage(c, V, a); F = fake(BALL, 1.55)
    for k, z in enumerate((-1.5, 0., 1.5, 3.0)):
        f = float(np.clip(v["ln"] * 4 - k, 0, 1)); hot = v["hot"] if k in (1, 2) else 0
        if f > .01: S.line((-3.6, .01, z), (-3.6 + 7.2 * f, .01, z), .16, mixed(rgb(INK), rgb(GOLD if k == 1 else WRONG), hot), 1., near=-50)
    S.ball(BALL, RB, "#E9EDF7"); hand(S, F, .50)
    if v["drop"] > .01: S.line(F + [0, -.1, 0], (F[0], F[1] - .1 - (F[1] - .1) * v["drop"], F[2]), .09, WRONG, 1., near=5, dash=.14)
    S.paint(); corners(c, a)


class Clicks(Story):
    T, sid = T, "s02_clicks"
    def construct(self):
        M = Painted(first, a=0., two=0., k=0., fr=0.); self.add(M); r, yr = self.rail(0); src = source("Christiano et al. 2017"); tg = tag("our drawing"); self.play(M.to("a", 1.), FadeIn(src), FadeIn(tg), run_time=.4)
        self.w("a1", 9.0); self.play(r.to("a", 0.), FadeOut(yr), M.to("two", 1.), run_time=.6); self.remove(r); self.w("a1", 9.9); self.play(M.to("fr", 1.), run_time=.3); self.play(M.to("k", 1.), run_time=self.rest("a1", 13.2), rate_func=linear)
        # ---- the loop
        self.w("b1", -.1); L = Painted(loop, a=0., n=0., go=0., pay=0., big=0.); self.add(L); self.play(M.to("a", 0.), L.to("a", 1.), run_time=.5); self.remove(M); nm = VGroup(label("choices", -5.5, -2.45, 40, INK, "BOLD"), label("judge", -1.35, -2.75, 40, GOLD, "BOLD"), label("robot", 4.55, -3.0, 40, INK, "BOLD")); self.go(FadeIn(nm[2]), t=.3)
        self.w("b1", 2.2); num = live(lambda: str(int(round(900 * L["n"]))), -5.5, 1.45, 76, GOLD, "BOLD", [str(k) for k in range(901)]); self.play(L.to("go", 1.), FadeIn(nm[0]), FadeIn(nm[1]), FadeIn(num), run_time=.5); self.w("b1", 3.6); self.play(L.to("pay", 1.), run_time=.3); self.play(L.to("n", 1.), run_time=self.rest("b1", 7.6), rate_func=linear); hr = label("under one hour of a person's time", 0, 3.05, 46, INK, "BOLD"); self.w("b1", 8.3); self.go(FadeIn(hr), t=.35)
        self.w("b1", 9.8); self.play(FadeOut(nm), FadeOut(num), FadeOut(hr), L.to("big", 1.), run_time=.8)
        # ---- a formula
        self.w("c1", -.1); Q = Painted(pair, a=1., l=0., r=0., f=0., go=0., wr=0., pick=0.); self.add(Q); self.play(L.to("a", 0.), Q.to("f", 1.), FadeOut(src), run_time=.5); self.remove(L); self.play(Q.to("wr", 1.), run_time=2.6, rate_func=linear); self.w("c1", 4.0); self.play(Q.to("go", 1.), Q.to("l", 1.), Q.to("r", .2), run_time=.7); h2 = label("a formula, 2 hours", -3.0, -3.05, 40, INK, "BOLD"); self.go(FadeIn(h2), t=.3)
        s2 = source("quoted from OpenAI's post, 2017"); self.w("c1", 7.6); qt = label("“it's a lot less elegant”", -3.0, 3.38, 38, GOLD, "BOLD"); self.play(FadeOut(h2), FadeIn(qt), FadeIn(s2), run_time=.4); self.go(FadeIn(h2), t=.3); h9 = label("900 choices", 3.42, -3.05, 40, INK, "BOLD"); self.w("c1", 9.7); self.play(Q.to("r", 1.), FadeIn(h9), run_time=.5); self.w("c1", 12.8); self.play(Q.to("pick", 1.), run_time=.4)
        # ---- white lines
        self.w("d1", -.1); W = Painted(lines, a=0., ln=0., drop=0., hot=0.); self.add(W); self.play(*[FadeOut(m) for m in (Q, h2, h9, qt)], W.to("a", 1.), run_time=.5); self.remove(Q); self.w("d1", 3.6); self.play(W.to("ln", 1.), run_time=1.9); self.w("d1", 6.0); self.play(W.to("drop", 1.), W.to("hot", 1.), run_time=.8)
        V = View(0., at=(0, -.55)); y1, y2 = (V((3.6, 0, z))[1] for z in (0., 1.5)); lb = VGroup(label("ball", 5.0, y1 + .17, 34, GOLD, "BOLD"), label("hand", 5.35, y2 - .62, 40, WRONG, "BOLD")).set_z_index(5); self.go(FadeIn(lb), t=.4); self.finish(END)
