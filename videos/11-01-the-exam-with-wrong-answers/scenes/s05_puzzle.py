"""11.1, scene 5: an exam that can't be looked up. Our own puzzle, in the style of ARC; the rule is worked out in kit.py. Chollet 2019, arXiv:1911.01547."""
from kit import *

T = dict(a1=0.4, b1=15.3, c1=19.9, d1=23.9, e1=30.9, f1=37.4)
END = 43.0
MUSIC = [(0, .35), (14, .5), (24, .25), (30, .6), (37, .5)]


class Measure(Canvas):
    """Left, what somebody knows already: a wall of lit books. Right, how fast somebody learns: two curves over the number of examples."""
    base = dict(know=0., dim=0., learn=0., wide=1.)
    def draw(self, g, v, t):
        r = rnd(21, 700); R0 = -.5 + 7.1 * v["wide"]
        for i in range(6):
            y = -2.35 + i * .87; g.rect(-6.6, y - .07, R0, y, C["edge"], 1); x = -6.5; k = i * 72
            while x < R0 - .25: w, h = .13 + .13 * r[k], .5 + .24 * r[k + 200]; on = float(np.clip(v["know"] * 1.3 - .3 * r[k] - .15 * i, 0, 1)); g.rect(x, y, min(x + w, R0 - .05), y + h, C["tile"] * (1 - on) + (C["paper"] * (.55 + .4 * r[k + 100])) * on, 1 - .72 * v["dim"], .12 * on * (1 - v["dim"]), .02); x += w + .03; k += 1
        if v["learn"] > .01:
            g.line([(1.0, 2.9), (1.0, -2.4), (6.6, -2.4)], C["edge"], .06); u = np.linspace(0, v["learn"], 90); X = 1.0 + 5.4 * u; g.line(list(zip(X, -2.4 + 4.9 * (1 - np.exp(-u * 9)))), C["gold"], .13, 1, .8); g.line(list(zip(X, -2.4 + 4.3 * u ** 1.5 * .8)), C["pale"], .09, .85, .4)
            for q in (.06, .14): 
                if v["learn"] > q: g.disc(1.0 + 5.4 * q, -2.4 + 4.9 * (1 - np.exp(-q * 9)), .17, C["gold"], 1, 1)


class Boards(Canvas):
    """p: which pair is large. before, after: light of its two grids; move: how far the squares have got. mini: the first two pairs at the left; mm: their squares, again and again; third: the third grid, m3: its squares. ring: round the square that gets caught."""
    base = dict(p=0., cx=1., before=0., after=0., move=0., mini=0., mm=0., third=0., m3=0., ring=0., glow=0.)
    def arrow(self, g, x, y, s, a): g.line([(x - s, y), (x + s, y)], C["pale"], .16 * s ** .5, a, .4); g.line([(x + .45 * s, y + .5 * s), (x + s, y), (x + .45 * s, y - .5 * s)], C["pale"], .16 * s ** .5, a, .4)
    def draw(self, g, v, t):
        P = PUZZLE[int(round(v["p"]))]; S = 5.6
        if v["before"] > .01: grid(g, -3.65 * v["cx"], .15, S, P, t, v["before"]); 
        if v["after"] > .01: self.arrow(g, .02, .15, .30, v["after"]); grid(g, 3.65, .15, S, P, t, v["after"], v["move"])
        for i in (0, 1):
            y = (1.75, -1.6)[i]; a = v["mini"]
            if a < .01: break
            if v["glow"] > .01: g.rect(-6.85, y - 1.5, -1.3, y + 1.55, C["gold"], 0, 0, .15, C["gold"], .05, v["glow"])
            grid(g, -5.5, y, 2.2, PUZZLE[i], t, a); self.arrow(g, -4.03, y, .14, a); grid(g, -2.66, y, 2.2, PUZZLE[i], t, a, v["mm"])
        if v["third"] > .01:
            grid(g, 3.35, .1, 6.35, PUZZLE[2], t, v["third"], v["m3"])
            if v["ring"] > .01: s = 6.35 / 6; g.disc(3.35 - 3.175 + 4.5 * s, .1 + 3.175 - 2.5 * s, .80 * (1 + .04 * np.sin(t * 4)), C["gold"], v["ring"], .9, .09)


class PuzzleScene(Sc):
    sid, T = "s05", T
    def construct(self):
        s = self; P, Q, Ans, B = exam(); s.play(FadeIn(P[0]), FadeIn(Q), FadeIn(Ans), FadeIn(B), run_time=.35); s.on("a1", "asks", d=-.2); s.play(FadeOut(Ans, shift=RIGHT), FadeOut(B, shift=LEFT), run_time=.4); s.play(FadeOut(Q), run_time=.35); q = label("?", 0, -1.5, 330, PENCIL).set_z_index(4); s.play(FadeIn(q), run_time=.3)
        s.on("a1", "2019", d=-.15); m = Measure(); so = src("François Chollet, “On the Measure of Intelligence”, 2019"); ill = tag(); s.swap(m, so, ill, t=.4); s.play(m.to("know", 1.3, rate_func=linear), run_time=1.8); a = label("what you know", 0, 3.12, 56, INK); s.on("a1", "what", d=-.1); s.play(FadeIn(a), run_time=.3); s.on("a1", "isnt", d=0); s.play(m.to("dim", 1), a.animate.set_opacity(.45), run_time=.5); s.on("a1", "we", d=-.1); s.play(m.to("wide", 0), a.animate.move_to([-3.55, a.get_center()[1], 0]), run_time=.6); b = label("how fast you learn", 3.75, 3.12, 50, GOLD); s.play(FadeIn(b), run_time=.3); s.play(m.to("learn", 1, rate_func=linear), run_time=.95); e = label("examples", 3.8, -3.05, 40, SOFT); s.play(FadeIn(e), run_time=.25)
        s.on("a1", "drew", d=-.3); w = Boards(p=2, cx=0); own = tag("our own puzzle"); s.swap(w, own, w.to("before", 1), t=.45);
        # ---- two examples
        s.until(T["b1"] - .1); s.play(w.to("before", 0), run_time=.2); w.set(p=0.); s.play(w.to("before", 1), run_time=.35); s.on("b1", "this", d=-.3); s.play(w.to("cx", 1), run_time=.35); s.play(w.to("after", 1), run_time=.3); s.play(w.to("move", 1, rate_func=linear), run_time=1.1); s.until(T["c1"] - .3); s.play(w.to("before", 0), w.to("after", 0), run_time=.25); w.set(p=1., move=0., cx=0.); s.play(w.to("before", 1), run_time=.35); s.on("c1", "what", d=-.2); s.play(w.to("cx", 1), run_time=.35); s.play(w.to("after", 1), run_time=.3); s.play(w.to("move", 1, rate_func=linear), run_time=1.1)
        # ---- your turn
        s.until(T["d1"] - .3); s.play(w.to("before", 0), w.to("after", 0), run_time=.25); w.set(mm=1.); s.play(w.to("mini", 1), w.to("third", 1), run_time=.4); s.on("d1", "into", d=0); q = label("?", -.70, -.5, 150, GOLD).set_z_index(7); s.play(FadeIn(q), run_time=.3)
        while s.renderer.time < T["e1"] - 1.0: s.play(bump(q, 1.12), run_time=.9)
        s.play(FadeOut(q), run_time=.25); s.on("e1", "squares", d=-.1); w.set(mm=0.); s.play(w.to("mm", 1, rate_func=linear), run_time=1.4); s.on("e1", "go", d=-.2); s.play(w.to("m3", 1, rate_func=linear), run_time=1.1); s.on("e1", "caught", d=-.2); s.play(w.to("ring", 1), run_time=.35); s.on("f1", "cant", d=0); s.play(w.to("ring", 0), run_time=.4); w.set(m3=0.); s.play(w.to("m3", 1, rate_func=linear), run_time=1.); s.on("f1", "rule", d=-.2); s.play(w.to("glow", 1), run_time=.4); s.close(END, .35)
