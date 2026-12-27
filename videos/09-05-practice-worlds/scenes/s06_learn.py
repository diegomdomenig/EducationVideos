"""9.5, scene 6: the credit is perfect. What will it learn?"""
from kit import *

T = dict(a1=0.4, a2=9.1, b1=19.3, c1=32.1, d1=42.6, d2=49.6, e1=56.8, e2=62.9, f1=70.9)
END = 81.1
MUSIC = [(0, .4), (15, .2), (19, .5), (30, .9), (40, .35), (52, .5), (66, .35), (84, .3)]
ROUNDS = (0, 10, 20, 30, 40, 50, 60, 80, 100); KEYS = ["first look"] + [f"windows, {k}" for k in ROUNDS[1:]]
LEVEL, RARER = (np.array(STREET[k]) * 100 for k in ("race, level start", "race, switch rarer"))


class Race(Painted):
    """Two lines racing over a hundred rounds. r: round reached. other 0..1: the second race, with a beginner who finds the switch less often."""
    def __init__(self, data, **v): self.d = data; self.l = Word("main switch", 50, INK), Word("by hand", 50, "#FFCF87"), Word("round", 48, SOFT); self.tk = {k: Word(str(k), 48, SOFT) for k in (0, 50, 100)}; super().__init__(Race.paint, -4, **(dict(r=0.) | v))
    def paint(self, c, v):
        X, Y = lambda q: -5.5 + .080 * q, lambda q: -2.35 + .048 * q; stroke(c, [(X(0), Y(0)), (X(100), Y(0))], .045, EDGE); r = v["r"]; n = int(r); up = self.d[-1, 1] > 50
        for k, W in self.tk.items(): W.draw(c, X(k), -2.92)
        self.l[2].draw(c, X(75), -2.92)
        for y in (0, 100): self.tk[y].draw(c, -6.25, Y(y)); y and stroke(c, [(X(0), Y(y)), (X(100), Y(y))], .02, EDGE)
        for j, (col, W) in ((0, ("#FFCF87", self.l[1])), (1, ("#FFFFFF", self.l[0]))):
            q = self.d[:, j]; P = [(X(k), Y(q[k])) for k in range(n + 1)] + ([(X(r), Y(np.interp(r, range(len(q)), q)))] if r > n else []); len(P) > 1 and (stroke(c, P, .46, col, .14), stroke(c, P, .18, col)); x, y = P[-1]; glow(c, x, y, .9 + .1 * np.sin(5 * self.time + j), col, .8); disc(c, x, y, .26, col)
            if r > 60: W.draw(c, 2.95, y if y > -2 else y + .15, min(1., 3.75 / W.w), ease(60, 75, r), left=True)


class Jump(Painted):
    """Ten small moves on the left, one leap on the right. s 0..1 the small steps appear, j 0..1 the leap."""
    def __init__(self, **v): self.n8, self.n99 = Word("8", 120), Word("99", 140); self.nm = Word("main switch", 52, INK); self.st = [Word(q, 34, SOFT) for q in ("4 lamps,", "5 walks,", "good night")]; super().__init__(Jump.paint, -4, **(dict(s=0., j=0.) | v))
    def paint(self, c, v):
        F, U = -2.75, .061; t = self.time
        for i in range(10): f = ease(.07 * i, .07 * i + .3, v["s"]); h = .45 + .30 * i; x = -6.1 + .60 * i; shade(c, 0, F, 0, F + h, [(0, "#3A4154", f), (1, "#C9D0DE", f)]); c.rectangle(x - .27, F, .54, h * f); c.fill(); person(c, -6.1 + .60 * (9 * ((t * .22) % 1)), F + .45 + .30 * round(9 * ((t * .22) % 1)), .55, v["s"] / 10, t) if v["s"] > .9 else None
        j = ease(0, 1, v["j"]); f = clip(v["j"] * 50)
        if f > .01:
            x0, x1 = 2.1, 5.0; box(c, x0, F + 4 * U, 2.4, 8 * U, .04, "#C9D0DE", f); self.n8.draw(c, x0, F + 8 * U + .68, 1., f); h = 8 + 91 * j; box(c, x1, F + 4 * U, 2.4, 8 * U, .04, "#C9D0DE", f); glow(c, x1, F + h * U / 2, 3.6, COIN, .35 * j); rect(c, x1, F + (8 + h) / 2 * U, 2.4, (h - 8) * U + .01, COIN, f); j > .9 and self.n99.draw(c, x1, F + 99 * U - .90, .88, 1., "#23242B"); self.nm.draw(c, x1 - .30, F - .46, 1., f)
        stroke(c, [(-6.6, F), (6.6, F)], .05, EDGE)


class Learn(S):
    T, sid = T, "s06_learn"
    def construct(self):
        # ---- a critic that is never wrong
        H = House(a=0., k=.80, hx=-1.6, hy=-.72); tw = Painted(lambda m, c, v: tower(c, 5.45, -3.2, 1.0, 1., 1., m.time), layer=-3, a=0.); il = tag("our toy, calculated"); nw = big("never wrong", 5.1, 2.65, 46); self.add(H, tw); self.play(H.to("a", 1), tw.to("a", 1.), FadeIn(il), run_time=.35); self.play(H.to("fx", .5), run_time=1.); self.play(H.to("fx", -.9), run_time=1.2); self.on("a1", "never", d=-.1); self.go(FadeIn(nw)); self.on("a1", "500", d=-.5); A = Street(KEYS, [f"round {max(1, k)}" for k in ROUNDS], a=0., u=.01); self.swap([H, tw, nw], [A], t=.4); self.play(A.to("u", .30, rate_func=linear), run_time=self.left("a2", d=-.3))
        self.on("a2", d=-.3); H.set(k=.90, hx=0., hy=-.62, fx=0.); self.swap([A], [H], t=.35); ru = big("all windows dark  =  coin", 0, 3.3, 58).set_z_index(9); self.on("a2", "coin", d=-.2); self.play(FadeIn(ru), run_time=.35); self.on("a2", "you", d=0.); self.play(FadeOut(ru), run_time=.3)
        self.on("a2", "what", d=0.); g = big("What will it learn?", 0, 3.3, 66).set_z_index(9); self.play(FadeIn(g), run_time=.35)
        for r in ("kitchen", "hall", "living", "hall"): self.play(*go(H, r), run_time=.95)
        # ---- round after round, the same street
        A.set(a=0., u=.02); self.on("b1", d=-.4); self.swap([H, g], [A], t=.45); t0 = self.T["b1"] + 5.3; self.play(A.to("u", 1., rate_func=linear), run_time=2.3); self.play(A.to("u", 2., rate_func=linear), run_time=1.6); self.play(A.to("u", 3., rate_func=linear), run_time=1.7); self.play(A.to("u", 4., rate_func=linear), run_time=2.0)
        for k in range(4, 8): self.play(A.to("u", k + 1., rate_func=linear), run_time=1.4)
        self.play(A.to("u", 8.97, rate_func=linear), run_time=self.left("c1", "two", d=-.45, least=1.8))
        # ---- two moves
        H.set(a=0., k=1.05, hx=0., hy=-.12, fx=-.15, l0=1., l1=1., l2=1., l3=1.); self.swap([A], [H], t=.35); self.play(H.to("fx", .9), run_time=.45); self.on("c1", "main", d=-.1); self.play(H.to("arm", 1.), run_time=.2); self.play(H.to("power", 0., rate_func=rush_from), run_time=.18); self.on("c1", "good", d=0.); self.play(H.to("arm", 0.), H.to("coin", 1., rate_func=linear), run_time=1.2)
        self.on("c1", "ice", d=-1.); H.set(coin=0.); self.play(H.to("k", 3.0), H.to("hx", 13.2), H.to("hy", 5.2), H.to("melt", .35), run_time=1.0); self.play(H.to("melt", 1.), run_time=2.0)
        # ---- a race
        R = Race(LEVEL, a=0.); h1 = big("a race: coins earned by hand, or by the switch, in %", 0, 3.3, 54, SOFT); self.on("d1", d=-.35); self.swap([H], [R, h1], t=.4); self.play(R.to("r", 100., rate_func=linear), run_time=5.4)
        Q = Race(RARER, a=0.); h2 = big("the switch found less often at first: 2 in 100, not 4", 0, 3.3, 54, SOFT); self.on("d2", d=-.3); self.swap([R, h1], [Q, h2], t=.4); self.play(Q.to("r", 100., rate_func=linear), run_time=4.4)
        # ---- how it catches on
        J = Jump(a=0., s=.4); self.on("e1", d=-.35); self.swap([Q, h2], [J], t=.4); self.play(J.to("j", .02), J.to("s", 1., rate_func=linear), run_time=1.6); n10 = big("at least 10 moves", -3.35, 2.5, 72); self.on("e1", "at", d=-.1); self.go(FadeIn(n10)); self.on("e2", "jump", d=-.1); self.play(J.to("j", 1., rate_func=rush_from), run_time=.9)
        # ---- earned, deserved
        self.on("f1", d=-.35); D = Painted(self.asks, layer=-4, a=0., q=0., w=0.); D.l = [Word("What earned the coin?", 66), Word("Was the coin deserved?", 66)]; self.swap([J, n10], [D], t=.4); self.on("f1", "tell", d=-.2); self.play(D.to("q", 1.), run_time=.5); self.on("f1", "whether", d=-.3); self.play(D.to("w", 1.), run_time=.6); self.close(END)
    @staticmethod
    def asks(m, c, v):
        t = m.time; tower(c, 5.3, -3.3, 1.15, 1., 1., t); coin(c, 5.3, 1.82, .42, 1., 1.2 * t, .5)
        for i, (W, y) in enumerate(zip(m.l, (1.75, -1.35))):
            on = 1. if i == 0 else v["w"]; lit = v["q"] if i == 0 else 0.
            if on < .01: continue
            lit > .01 and halo(c, -1.75, y, 9.6, 2.1, COIN, .8 * lit); box(c, -1.75, y, 9.6, 2.1, .2, mix(rgb("#10131B"), rgb("#4C4426"), lit), on, mix(rgb(EDGE), rgb(COIN), lit), .06); W.draw(c, -2.25 if i == 0 else -1.75, y, (7.6 if i == 0 else 8.6) / W.w, on * (1 if i == 0 else .55 + .1 * np.sin(2 * t)))
            if i == 0 and lit > .01: stroke(c, [(2.12, y + .02), (2.38, y - .28), (2.85, y + .38)], .13, COIN, lit)
