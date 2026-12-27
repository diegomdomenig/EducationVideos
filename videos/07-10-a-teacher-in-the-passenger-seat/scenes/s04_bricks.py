"""7.10, scene 4: the teacher marks every word the student writes, in bricks. It's the leash, tied to somebody better."""
from kit import *

T = dict(a1=0.5, a2=7.4, b1=16.4, b2=29.2, c1=36.9, d1=44.6, d2=50.7, e1=56.3)
END = 70.0
MUSIC = [(0, .5), (16, .3), (36, .15), (43, .6), (54, .4)]
BASE, UP_ = -2.75, 8.2


def duel(m, c, v):
    """The student's chance s, solid, and the teacher's chance h, dashed. push: the arrow. n: bricks up (gold) or down (hollow, red)."""
    a = v["a"]
    if a < .01: return
    stroke(c, [(-6.4, BASE), (1.6, BASE)], .05, SOFT, a); bar(c, -4.4, BASE, 2.2, UP_ * v["s"], INK, a * v["show"]); outline(c, -.4, BASE, 2.2, UP_ * v["h"], a * v["dash"]); rect(c, -1.6, BASE, 2.4, UP_ * v["h"], INK, .10 * a * v["dash"])
    n = v["n"]
    if n > .01: bricks(c, 4.3, BASE + .02, n, 2.5, 1.0, a)
    if n < -.01: hollow(c, 4.3, BASE + .02, -n, 2.5, 1.0, a)


def guess(m, c, v):
    """One writes, another has to guess it: one brick against four. near: the writer, alone, large and in the middle."""
    a = v["a"]
    if a < .01: return
    g = v["near"]; person(c, -5.35 + 3.15 * g, -2.7, 3.2 + 1.9 * g, INK, a); person(c, 5.35, -2.7, 4.0, GOLD, a * v["two"]); bricks(c, -1.75 + 3.75 * g, -2.7, v["one"], 2.8 + .9 * g, 1.2 + .5 * g, a)
    if v["two"] > .01: bricks(c, 1.75, -2.7, min(1., v["more"]), 2.8, 1.2, a); hollow(c, 1.75, -1.5, max(0., v["more"] - 1), 2.8, 1.2, a)
    if v["frame"] > .01: frame_(c, 1.75, .28, 3.2, 3.8, .15, GOLD, a * v["frame"] * (.6 + .4 * np.sin(4 * m.time)), .08, True)


GY = -2.35
def tied(m, c, v):
    """The leash of 6.2: s where the student stands, knot 0 at the start post, 1 at the teacher; judge, teacher: how visible they are."""
    a = v["a"]
    if a < .01: return
    space(c, m.time, a); g = cairo.LinearGradient(0, GY, 0, -4.1); g.add_color_stop_rgba(0, *rgb("#232A3B"), a); g.add_color_stop_rgba(1, *rgb("#0E1119"), a); c.set_source(g); c.rectangle(-7.2, -4.1, 14.4, 4.1 + GY); c.fill(); stroke(c, [(-7.2, GY), (7.2, GY)], .05, SOFT, a)
    post(c, -5.7, GY, 2.7, a); x = v["s"]; run = v["run"]; hop = .10 * abs(np.sin(7 * m.time)) * run
    if v["judge"] > .01: coin(c, 5.3, .4 + .12 * np.sin(2 * m.time), 1.0, a * v["judge"])
    if v["teacher"] > .01: glow(c, 5.2, .1, 3.4, GOLD, .3 * v["teacher"] * a); person(c, 5.2, GY, 4.3, GOLD, a * v["teacher"])
    K = v["knot"]; p = mixed((-5.7, GY + 2.7), (5.2 - 1.0, GY + 1.7), K) + np.array([0, 2.3 * np.sin(np.pi * K)]); far = abs(p[0] - x); cord(c, p, (x + (.35 if K > .5 else -.35), GY + 1.35 + hop), v["slack"], a, .16, m.time, .05 * v["taut"])
    person(c, x, GY + hop, 3.0, INK, a)


ROW = [("The", 0), ("trees", 0), ("are", 0), ("close", 1), ("The", 0), ("moon", 0), ("never", -3), ("moves", 0)]; RX, RY = [-5.0, -1.9, 1.1, 4.4] * 2, [1.0] * 4 + [-2.55] * 4
def coins(m, c, v):
    a = v["a"]
    if a < .01: return
    for k, (_, n) in enumerate(ROW):
        q = clip01(v["drop"] * 9 - k); x, y = RX[k], RY[k] + (1.35 if n >= 0 else 1.55)
        if q < .01: continue
        y += 1.2 * (1 - q) ** 2
        if n > 0: coin(c, x, y + .12, .68, a * q)
        elif n < 0: glow(c, x, y, 1.7, WRONG, .3 * q * a); ink(c, WRONG, q * a); c.set_line_width(.13); c.new_sub_path(); c.arc(x, y, .72, 0, 7); c.stroke(); disc(c, x, y, .65, "#2A1720", q * a)
        else: disc(c, x, y, .13, SOFT, q * a)


class Bricks(VoiceScene):
    T, sid = T, "s04_bricks"
    def say(self, a, b, c, x0=0., y=3.0, size=54):
        g, x = VGroup(), 0.
        for s, col in ((a, INK), (b, GOLD), (c, INK)):
            if s: t = typed([s], x, y - .25, size, 0, col, "BOLD")[0]; g.add(t); x += t.width + .30
        return g.shift(RIGHT * (x0 - g.get_center()[0])).set_z_index(20)
    def construct(self):
        C = Cabin(teacher=1., lamp=1.); tg = tag(); self.add(C, tg); self.play(FadeIn(C), FadeIn(tg), run_time=.4); an = VGroup(big("What a wonderful question!", 0, 2.95, 44), big("The trees are close …", 0, 2.25, 44), big("The moon never moves.", 0, 1.55, 44)); self.on("a1", "long", d=-.2); self.play(C.to("screen", 1.), C.to("moon", 0.), run_time=.3); self.play(lines_in(an, .5), run_time=1.4)
        D = Painted(duel, live=False, a=1., show=0., dash=0., s=0., h=0., n=0.); s1 = big("student", -4.4, -3.35, 34); s2 = big("teacher", -.4, -3.35, 34); t1 = self.say("The trees are", "close", "")
        self.until(self.T["a2"] - .1); self.swap([C, an], [D], .5, [s1, s2, t1]); f = lambda s, x, p, col=INK: big(s, x, BASE + UP_ * p + .22, 46, col)
        a1, a2 = f("1 in 4", -4.4, .25), f("1 in 2", -.4, .5); self.on("a2", "1", d=-.3); self.play(D.to("show", 1.), D.to("s", .25), run_time=.5); self.play(FadeIn(a1), run_time=.2); self.on("a2", "half", d=-.6); self.play(D.to("dash", 1.), D.to("h", .5), run_time=.6); self.play(FadeIn(a2), run_time=.2)
        m1 = big("+1", 4.3, BASE + 1.3, 84, GOLD); self.on("a2", "push", d=-.4); self.play(D.to("n", 1.), run_time=.4); self.play(FadeIn(m1), Swell(t1[1], 1.2), run_time=.5)
        t2 = self.say("The moon", "never", "moves"); self.until(self.T["b1"] - .05); self.play(*[FadeOut(x) for x in (t1, a1, a2, m1)], D.to("n", 0.), D.to("s", 0.), D.to("h", 0.), D.to("dash", 0.), run_time=.4); self.play(FadeIn(t2), run_time=.3)
        b1, b2 = f("1 in 2", -4.4, .5), f("1 in 16", -.4, .0625); self.on("b1", "half", d=-.5); self.play(D.to("s", .5), run_time=.4); self.play(FadeIn(b1), run_time=.2); self.on("b1", "16", d=-.4); self.play(D.to("dash", 1.), D.to("h", .0625), run_time=.4); self.play(FadeIn(b2), run_time=.2); x8 = big("8 × as rare", -.4, .15, 46, GOLD); self.on("b1", "8", d=-.1); self.play(FadeIn(x8), run_time=.3)
        self.on("b1", "3", d=-.7); self.play(D.to("n", -3., rate_func=linear), run_time=1.2); m3 = big("−3", 4.3, BASE + 3.25, 84, WRONG); self.on("b1", "pushed", d=-.2); self.play(FadeIn(m3), t2[1].animate.set_color(WRONG), run_time=.4)
        t3 = self.say("What a", "wonderful", "question!"); self.until(self.T["b2"] - .05); self.play(*[FadeOut(x) for x in (t2, b1, b2, m3, x8)], D.to("n", 0.), D.to("s", 0.), D.to("h", 0.), run_time=.35); self.play(FadeIn(t3), run_time=.3); self.on("b2", "teacher", d=-.7); self.play(D.to("s", .25), D.to("h", .0625), run_time=.5); e1, e2 = f("1 in 4", -4.4, .25), f("1 in 16", -.4, .0625); self.play(FadeIn(e1), FadeIn(e2), run_time=.2)
        m2 = big("−2", 4.3, BASE + 2.25, 84, WRONG); self.on("b2", "goes", d=-.3); self.play(D.to("n", -2.), t3[1].animate.set_color(WRONG), run_time=.4); self.play(FadeIn(m2), run_time=.2)
        G = Painted(guess, a=1., near=1., one=0., two=0., more=0., frame=0.); w1, w2, w3 = big("one writes", 0, 3.0, 64), big("another guesses", 3.6, 3.15, 44, GOLD), big("3 extra bricks", -2.45, .9, 48, WRONG); self.until(self.T["c1"] - .1); self.swap([D, t3, e1, e2, m2, s1, s2], [G], .4, [w1]); self.play(G.to("one", 1.), run_time=.4)
        self.on("c1", "another", d=-.1); self.play(G.to("near", 0.), w1.animate.scale(44 / 64).move_to([-3.6, 3.35, 0]), run_time=.45); self.play(G.to("two", 1.), G.to("more", 4., rate_func=linear), FadeIn(w2), run_time=.9); self.on("c1", "extra", d=-.2); self.play(G.to("frame", 1.), FadeIn(w3), run_time=.4)
        self.until(self.T["d1"] - .5); R = Painted(tied, a=1., s=-4.3, run=0., judge=0., teacher=0., knot=0., slack=.5, taut=0.); self.swap([G, w1, w2, w3], [R], .45); ps = big("the start", -5.6, 1.0, 38, SOFT); self.play(FadeIn(ps), R.to("judge", 1.), R.to("run", 1.), run_time=.4); pj = big("a judge’s points", 4.75, 1.95, 38, GOLD); self.play(R.to("s", .4, rate_func=linear), R.to("slack", .0, rate_func=rush_into), FadeIn(pj), run_time=self.left("d1", "couldnt", d=-.1)); self.play(R.to("run", .35), R.to("taut", 1.), run_time=.3)
        self.until(self.T["d2"] - .15); self.play(R.to("judge", 0.), FadeOut(pj), R.to("run", 0.), R.to("taut", 0.), R.to("teacher", 1.), R.to("slack", .4), run_time=.5); self.play(R.to("knot", 1.), run_time=1.); pt = big("somebody better", 4.6, 2.35, 38, GOLD); self.play(FadeIn(pt), run_time=.3); self.on("d2", "back", d=-.1); self.play(R.to("slack", 0.), run_time=.3); self.play(R.to("s", 2.2), R.to("run", 1.), run_time=1.5); self.play(R.to("run", 0.), run_time=.2)
        K = Painted(coins, live=False, a=1., drop=0.); tw = VGroup(*[big(w, x, y, 62, GOLD if n > 0 else WRONG if n < 0 else INK) for (w, n), x, y in zip(ROW, RX, RY)]); self.until(self.T["e1"] - .1); self.swap([R, ps, pt], [K], .45, [tw]); self.on("e1", "mark", d=-.2); self.play(K.to("drop", 1., rate_func=linear), run_time=2.0)
        l1, l3 = big("+1", 4.4, 2.30, 40, PENCIL), big("−3", 1.1, -1.17, 48, WRONG); self.play(FadeIn(l1), FadeIn(l3), run_time=.3); self.on("e1", "every", d=-.2); self.play(LaggedStart(*[Swell(w) for w in tw], lag_ratio=.1), run_time=1.2)
        self.until(self.t("e1", "called") - .35); self.play(*[FadeOut(x) for x in (K, tw, l1, l3)], run_time=.3); nm = big("On-Policy Distillation", 0, 1.3, 92); self.play(FadeIn(nm, scale=1.08), run_time=.4); C2 = Painted(typing, a=1., n=0.); self.on("e1", "on", 1, d=-.2); self.add(C2); o1 = big("on-policy: learning from what you wrote yourself", 0, -.15, 38, GOLD); self.play(FadeIn(C2), FadeIn(o1), run_time=.4); self.play(C2.to("n", 1., rate_func=linear), run_time=2.4); self.finish(END)


def typing(m, c, v):
    """A line of words that somebody writes, and a mark under each."""
    X = -5.6
    for k, w in enumerate((1.0, 1.5, .9, 1.7, 1.1, 1.4, 1.9)):
        q = clip01(v["n"] * 8 - k); word_block(c, X + w / 2, -1.75, w, .62, INK, q * v["a"]); d = (1, .4, -1, .7, .3, -.5, 1)[k]; arrow(c, (X + w / 2, -2.75 - .38 * d), (X + w / 2, -2.75 + .38 * d), .11, GOLD if d > 0 else WRONG, clip01(v["n"] * 8 - k - .6) * v["a"], .3); X += w + .28
