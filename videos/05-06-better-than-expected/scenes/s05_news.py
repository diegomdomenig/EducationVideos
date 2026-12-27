"""5.6, scene 5: the same point means something else to a beginner and to a good model. And a miss is news."""
from kit import *

T = dict(a1=0.5, a2=16.2, b1=22.8, c1=34.6, d1=41.4, e1=52.8)
END = 62.5
MUSIC = [(0, .4), (14, .4), (20, .15), (23, .6), (34, .3), (40, .15), (43, .8), (52, .5), (60, .7)]
GOODP = np.array(RUN["good model"]); AVG = (1 / 27, .93); TX, CXS, FOOT, UNIT = (-4.95, 2.05), (-2.05, 4.75), -3.0, 5.0


def duel(m, c, v):
    """Left a beginner, right a good model. Each has its tree, its score as a column, and its water line. h: the score. w: the line. cut: what is below it fades. miss: the gap below the line. arr: the push that is left"""
    a = v["a"]
    stroke(c, [(-.02, -3.3), (-.02, 2.0)], .03, EDGE, a)
    for s in (0, 1):
        o = a * (v["l"] if s == 0 else v["r"]); x = CXS[s]; y = FOOT + AVG[s] * UNIT; h = v["h"]; n = (m.time - v["t0"]) * 2.7
        if v["t0"] > 0 and n < 27:                                    # one try after another, until both win: the beginner scores once
            k, f = int(n), n % 1; hit = lambda i: i == 11 if s == 0 else i >= 0 and i not in (7, 19); was = hit(k - 1); up = 1 - (1 - min(1, 4 * f)) * (.35 if was else 1) if hit(k) else max(0, 1 - 5 * f) if was else 0; h = max(h, up * float(np.clip((T["a2"] + .2 - m.time) / .5, 0, 1)))
        if o < .01: continue
        mini(c, TX[s], FOOT, .25, .84, UNIFORM if s == 0 else GOODP, o)
        c.set_dash([.1, .1]); ink(c, SOFT, .55 * o); c.set_line_width(.03); c.rectangle(x - .75, FOOT, 1.5, UNIT); c.stroke(); c.set_dash([])
        if h > .01:
            top = FOOT + h * UNIT; low = min(top, y); rect(c, x - .75, FOOT, 1.5, low - FOOT if v["w"] > 0 else top - FOOT, "#FFDF6B", o * (1 - .82 * v["cut"]))
            if v["w"] > 0 and top > y: glow(c, x, top, 1.3, GOLD, .4 * o); rect(c, x - .75, y, 1.5, top - y, "#FFDF6B", o)
        if v["miss"] > .01: rect(c, x - .75, y - (y - FOOT) * v["miss"], 1.5, (y - FOOT) * v["miss"], WRONG, .9 * o)
        if v["arr"] > .01: arrow(c, (x + 1.22, y), (x + 1.22, y + (1 - AVG[s]) * UNIT * v["arr"]), .17, GOLD, o, .5)
        if v["neg"] > .01: arrow(c, (x + 1.22, y), (x + 1.22, y - AVG[s] * UNIT * v["neg"]), .17, WRONG, o, .5)
        stroke(c, [(x - .95, FOOT), (x + .95, FOOT)], .04, SOFT, o)
        if v["w"] > .01: pts = [(q, y + .03 * np.sin(5 * q + 2.4 * m.time)) for q in np.linspace(x - .95, x - .95 + 1.9 * v["w"], 24)]; stroke(c, pts, .20, WATER, .2 * o); stroke(c, pts, .075, WATER, o)


BITS = [(k % 13, k // 13, *q) for k, q in enumerate(np.random.default_rng(5).uniform(-1, 1, (65, 3)))]
def bin_(m, c, v):
    """The bin of 5.4. The misses in it get up and turn into arrows that point away."""
    a = v["a"]; x, y, w, h = -3.6, -3.4, 5.4, 3.5
    for k, (i, j, p, q, r) in enumerate(BITS):
        x0, y0 = x - w / 2 + .35 + i * (w - .7) / 12 + .05 * p, y + .28 + .58 * j; f = float(np.clip(v["up"] * 2.0 - 1.0 * ((k * 7) % 65) / 65, 0, 1)); f = f * f * (3 - 2 * f); tall = (k * 7) % 65 < 34
        if tall and f > 0: X, Y = x0 + (x0 - x) * .32 * f, y0 + (1.2 + 2.9 * ((k * 11) % 13) / 13) * f; z = .32 * p; L = .25 + .75 * f; arrow(c, (X, Y), (X + L * np.sin(z), Y + L * np.cos(z)), .10, rgb(SOFT) * (1 - f) + rgb(WRONG) * f, a, .30)
        else: stroke(c, [(x0, y0), (x0 + .14 * p, y0 + .19), (x0 + .14 * q, y0 + .38)], .065, SOFT, .8 * a)
    stroke(c, [(x - w / 2 - .15, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2 + .15, y + h)], .10, SOFT, a)


class News(VoiceScene):
    T, sid = T, "s05_news"
    def construct(self):
        D = Painted(duel, a=1., l=1., r=1., h=1., w=1., cut=0., miss=0., arr=0., neg=0., t0=0.); D.set(l=0., r=0., h=.0, w=0.); ti = label("baseline", 0, -.35, 150, WATER, "BOLD"); t0 = label("what we subtract", 0, 1.95, 46, SOFT); wl = Painted(lambda m, c, v: (lambda pts: (stroke(c, pts, .28, WATER, .2 * v["a"]), stroke(c, pts, .09, WATER, v["a"])))([(x, -1.2 + .06 * np.sin(1.6 * x + 2.4 * m.time)) for x in np.linspace(-6.6, 6.6, 90)]), a=1.)
        self.play(FadeIn(wl), FadeIn(t0), run_time=.4); self.on("a1", "baseline", d=-.3); self.go(FadeIn(ti, scale=1.1), t=.4)
        self.on("a1", "take", d=-.1); self.add(D); hs = VGroup(label("beginner", -3.45, 3.25, 48, INK, "BOLD"), label("good model", 3.35, 3.25, 48, INK, "BOLD")); sb = VGroup(label("wins 1 in 27", -3.45, 2.68, 36, SOFT), label("wins 93 in 100", 3.35, 2.68, 36, SOFT)); self.play(FadeOut(ti), FadeOut(t0), wl.to("a", 0.), D.to("l", 1.), D.to("r", 1.), FadeIn(hs), run_time=.5); self.remove(wl); self.on("a1", "1", d=-.4); self.play(D.to("h", 1.), run_time=.5); self.wait(.3); self.play(D.to("h", 0.), run_time=.5)
        self.on("a1", "beginner", d=-.2); D.set(t0=D.time); self.go(Indicate(hs[0], color=GOLD), t=.6); self.on("a1", "once", d=-.2); self.go(FadeIn(sb[0]), t=.3); self.on("a1", "right", d=-.2); self.go(Indicate(hs[1], color=GOLD), t=.6); self.on("a1", "93", d=-.2); self.go(FadeIn(sb[1]), t=.3)
        # ---- both win
        one = VGroup(*[label("1", x, FOOT + UNIT * .5 - .25, 84, "#22242C", "BOLD") for x in CXS]).set_z_index(6); self.on("a2", "win", d=-.2); D.set(t0=0.); self.play(D.to("h", 1.), run_time=.7); self.on("a2", "1", d=-.2); self.go(FadeIn(one, scale=1.3), t=.3); self.on("a2", "which", d=0.); q = label("?", -.02, 2.35, 130, GOLD, "BOLD").set_z_index(9); self.go(FadeIn(q, scale=1.3), t=.35); self.wait(1.6); self.go(Indicate(q, color=GOLD, scale_factor=1.15), t=.8)
        self.on("b1", "beginner", d=-.1); self.play(FadeOut(q), FadeOut(one), D.to("w", 1.), run_time=.8); nn = VGroup(label("0.04", -3.2, FOOT + .12, 36, WATER, "BOLD"), label("0.93", 3.35, FOOT + .93 * UNIT - .12, 36, WATER, "BOLD")).set_z_index(7); nn[0].move_to([-2.05, FOOT - .42, 0]); nn[1].move_to([4.75, FOOT - .42, 0]); al = VGroup(label("average", -2.05 - 1.6, FOOT - .53, 32, WATER), label("average", 4.75 - 1.6, FOOT - .53, 32, WATER)); self.go(FadeIn(nn), FadeIn(al), t=.3)
        self.on("b1", "whole", d=-.3); self.play(D.to("cut", 1.), run_time=.6); lf = VGroup(label("0.96", CXS[0], .2, 44, "#22242C", "BOLD"), label("0.07", 6.15, 2.2, 38, GOLD, "BOLD")).set_z_index(6); self.go(FadeIn(lf[0]), t=.25); self.on("b1", "hard", d=-.3); self.play(D.to("arr", 1.), run_time=.7); self.on("b1", "700s", d=-.2); self.go(FadeIn(lf[1], scale=1.3), t=.35)
        # ---- both miss
        self.on("c1", "miss", d=-.4); zero = VGroup(*[label("0", x, FOOT + .95, 84, INK, "BOLD") for x in CXS]).set_z_index(6); self.play(FadeOut(lf), D.to("arr", 0.), D.to("h", 0.), run_time=.6); self.play(FadeIn(zero, scale=1.2), run_time=.3); self.on("c1", "which", d=0.); q = label("?", -.02, 2.35, 130, GOLD, "BOLD").set_z_index(9); self.go(FadeIn(q, scale=1.3), t=.35); self.wait(1.6); self.go(Indicate(q, color=GOLD, scale_factor=1.15), t=.8)
        self.on("d1", "beginner", d=-.1); self.play(FadeOut(q), FadeOut(zero), run_time=.3); self.on("d1", "hardly", d=-.2); m0 = label("−0.04", -2.05, FOOT + .42, 34, WRONG, "BOLD"); self.play(FadeIn(m0), D.to("miss", .02), run_time=.3); self.on("d1", "missus", d=-.2); ns = plate("news", 2.05, 2.05, 40, WRONG, WRONG); self.go(FadeIn(ns, scale=1.2), t=.35); self.on("d1", "far", d=-.3); self.play(D.to("miss", 1.), run_time=.8); m1 = label("−0.93", CXS[1], -.8, 34, INK, "BOLD").set_z_index(7); self.go(FadeIn(m1), t=.25); self.on("d1", "hard", d=-.3); self.play(D.to("neg", 1.), run_time=.6); self.on("d1", "away", d=-.1); self.go(Indicate(ns, color=WRONG, scale_factor=1.2), t=.7)
        # ---- better than expected
        self.until(self.T["e1"] - .15); B = Painted(bin_, live=False, a=0., up=0.); self.add(B); g = label("good?", 3.45, .2, 84, SOFT, "BOLD"); self.play(*[FadeOut(x) for x in (hs, sb, nn, al, m0, m1, ns)], D.to("a", 0.), B.to("a", 1.), FadeIn(g), run_time=.45); self.remove(D); self.on("e1", "whether", 1, d=-.1); b = VGroup(label("better than", 3.45, .75, 78, GOLD, "BOLD"), label("expected?", 3.45, -.35, 78, GOLD, "BOLD")); self.out(g, t=.2); self.go(FadeIn(b, shift=UP * .4), t=.35); self.on("e1", "misses", d=-.2); self.play(B.to("up", 1.), run_time=self.left("e1", "say", d=.2), rate_func=smooth); self.finish(END)
