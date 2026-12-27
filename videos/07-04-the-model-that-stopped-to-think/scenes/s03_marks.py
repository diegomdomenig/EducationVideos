"""7.4, scene 3: the marks that were left behind, and the ruler they give away."""
from kit import *

T = dict(a1=0.4, b1=9.3, c1=19.4, d1=27.1, e1=39.0, f1=52.0, g1=60.1, h1=74.5)
END = 87.6
MUSIC = [(0, .35), (20, .3), (27, .1), (30, .5), (40, .8), (46, .5), (54, .15), (59, .6), (72, .4), (80, .6)]
S = 2.2; XM = lambda d: -6.1 + S * (d - LOW); OURS = [*range(1, 10), *range(10, 101, 10)]; NAMED = (1, 2, 3, 4, 5, 6, 8, 10, 20, 30, 40, 60, 100)
TOP, MID, LOWY = 2.75, 1.35, -.35


class Marks(Painted):
    """up: OpenAI's marks     o, between: our scale, its big steps and the numbers between      shift: how many doublings it sits too far right
    judge: every mark of theirs looks for one of ours, up to this share of the way      hole: the empty place for the ten      ask: a ring round the first mark
    rx, rl, ra: the gold ruler, from this value on, how far down, how visible"""
    def __init__(self): super().__init__(Marks.paint, z=-5, a=1., up=0., o=0., between=0., shift=1.7, tall=1., judge=0., hole=0., ask=0., wave=-3., rx=2., rl=0., ra=0., snap=0.)
    def ox(self, n): return XM(lg(n / 2) + LOW + self["shift"])
    def paint(self, c, v):
        a = v["a"]; night(c, a); t = self.time; MID_ = mix(MID, -.55, v["tall"])
        for k, d in enumerate(MARK_D):
            f = clip01(v["up"] * 16 - k); x = XM(d); w = float(np.exp(-((v["wave"] - x) / .5) ** 2)); lit = max(w, v["snap"])
            if f < .01: continue
            h = (TOP - MID_) * sm(0, 1, f); glow(c, x, TOP - h / 2, .75, GOLD if lit > .3 else INK, (.10 + .35 * lit) * a); stroke(c, [(x, TOP), (x, TOP - h)], .085, GOLD if lit > .5 else INK, a)
        stroke(c, [(-6.7, TOP), (mix(-6.7, 6.7, clip01(v["up"] * 2)), TOP)], .07, INK, a * clip01(9 * v["up"]))
        if v["hole"] > .01: x = XM(lg(5) + LOW); q = .6 + .4 * np.sin(5 * t); [dashed(c, [(x + s, TOP - .08), (x + s, MID_ - .1)], .045, GOLD, v["hole"] * q * a) for s in (-.13, .13)]; glow(c, x, (TOP + MID_) / 2, 1.6, GOLD, .22 * v["hole"] * q * a)
        if v["ask"] > .01: ink(c, GOLD, v["ask"] * a); c.set_line_width(.07); c.save(); c.translate(XM(LOW), (TOP + MID_) / 2); c.scale(.42, (TOP - MID_) / 2 + .25); c.new_sub_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.stroke()
        if v["o"] > .01:
            stroke(c, [(-6.7, LOWY - .02), (6.7, LOWY - .02)], .07, SOFT, a * v["o"])
            for n in OURS:
                x = self.ox(n); tall = n in (1, 10, 100); o = a * v["o"] * (1 if tall else clip01(v["between"] * 1.4 - .05 * (n if n < 10 else n / 10))) * clip01((6.75 - abs(x)) * 6)
                if o > .01: stroke(c, [(x, LOWY), (x, LOWY + (1.25 if tall else .85))], .085 if tall else .07, SOFT, o)
        if v["judge"] > .01:
            for k, d in enumerate(MARK_D):
                f = clip01(v["judge"] * 16 - k); x = XM(d); near = min(abs(self.ox(n) - x) for n in OURS); hit = near < .06
                if f < .01: continue
                y1 = LOWY + .9; dashed(c, [(x, MID - .05), (x, mix(MID - .05, y1, f))], .05, GOLD if hit else WRONG, a * f)
                if not hit: cross(c, x, y1 - .02, .11, a * f, .06)
                elif v["snap"] > .01: glow(c, x, y1, .5, GOLD, .6 * v["snap"] * a)
        if v["ra"] > .01: x0, x1 = self.ox(v["rx"]), self.ox(2 * v["rx"]); y = LOWY - 1.5 - v["rl"]; [stroke(c, [(x, LOWY - .75), (x, y)], .04, GOLD, .7 * v["ra"] * a) for x in (x0, x1)]; gold_ruler(c, x0, y, x1 - x0, v["ra"] * a, .62)
    def numbers(self): return VGroup(*[pinned(str(n), (lambda n=n: (self.ox(n), LOWY - .48, 1, self["a"] * self["o"] * clip01((6.55 - abs(self.ox(n))) * 5) * (1 if n in (1, 10, 100) else clip01(self["between"] * 2 - 1)))), 42 if n < 10 else 38, INK if n in (1, 10, 100) else SOFT) for n in NAMED])


class Clue(VoiceScene):
    T = T
    def construct(self):
        P = Marks(); src = source("marks read off OpenAI's chart, 2024"); self.play(FadeIn(P), FadeIn(src), P.to("up", .1), run_time=.3); self.play(P.to("up", 1., rate_func=linear), run_time=1.9); th = big("the marks on OpenAI's axis", 0, 3.35, 46, SOFT); self.go(FadeIn(th))
        say = lambda s, col=INK, size=88: big(s, 0, -2.0, size, col); self.on("a1", 3.5); w1 = say("wide apart"); self.play(FadeIn(w1), P.to("wave", XM(LOW)), run_time=.3); self.play(P.to("wave", XM(MARK_D[2])), run_time=1.0); w2 = say("closer and closer"); self.play(FadeOut(w1), FadeIn(w2), P.to("wave", XM(MARK_D[7])), run_time=1.0); self.on("a1", 6.2); w3 = say("a big gap"); self.play(FadeOut(w2), FadeIn(w3), P.to("wave", XM(MARK_D[8])), run_time=.7); self.on("a1", 7.2); w4 = say("and again"); self.play(FadeOut(w3), FadeIn(w4), P.to("wave", 7.5), run_time=1.3)
        # ---- the scale of the scaling laws
        self.on("b1", .9); sc = big("a logarithmic scale", 0, -2.1, 64); N = P.numbers(); self.add(N); self.play(FadeOut(w4), FadeIn(sc), P.to("o", 1.), P.to("tall", 0.), run_time=.8); self.on("b1", 5.0); x1, x2 = P.ox(1), P.ox(10); ten = VGroup(CurvedArrow([x1 + .1, -1.15, 0], [x2 - .1, -1.15, 0], angle=.5, color=GOLD, stroke_width=7), plate("× 10", (x1 + x2) / 2, -2.1, 54, GOLD, GOLD)); self.play(FadeOut(sc), FadeIn(ten), run_time=.4); self.on("b1", 6.9); self.play(P.to("between", 1.), run_time=1.8)
        self.on("c1", .2); self.play(FadeOut(ten), P.to("hole", 1.), P.to("tall", 1.), P.to("o", 0.), run_time=.7); h = plate("no mark for the ten", XM(lg(5) + LOW) + .4, -1.55, 60, GOLD, GOLD); self.on("c1", 1.4); self.go(FadeIn(h)); self.on("c1", 4.0); wh = big("= ?", XM(LOW) + .75, -1.75, 100, GOLD); self.play(P.to("ask", 1.), FadeOut(h), FadeIn(wh), run_time=.4)
        # ---- try one, three, two
        self.on("d1", .1); P.set(shift=6.4); self.play(P.to("hole", 0.), P.to("ask", 0.), FadeOut(wh), P.to("tall", 0.), P.to("o", 1.), run_time=.35); self.play(P.to("shift", 1.), run_time=1.9); t1 = plate("start at 1", -4.2, -2.2, 58); self.go(FadeIn(t1), t=.25); self.on("d1", 3.4); no = big("doesn't fit", 1.4, -2.2, 64, WRONG); self.play(P.to("judge", 1., rate_func=linear), FadeIn(no), run_time=1.1)
        self.on("d1", 5.0); self.play(P.to("judge", 0.), FadeOut(t1), FadeOut(no), run_time=.2); t3 = plate("start at 3", -4.2, -2.2, 58); self.play(P.to("shift", 1 - lg(3)), FadeIn(t3), run_time=.6); self.play(P.to("judge", 1., rate_func=linear), FadeIn(no), run_time=.75)
        self.on("d1", 6.9); self.play(P.to("judge", 0.), FadeOut(t3), FadeOut(no), run_time=.2); t2 = plate("start at 2", -4.2, -2.2, 58, GOLD, GOLD); self.play(P.to("shift", 0.), FadeIn(t2), run_time=.9); self.on("d1", 8.6); self.play(P.to("judge", 1., rate_func=linear), run_time=1.3); yes = big("all 16 fit", 1.4, -2.2, 72, GOLD); self.play(P.to("snap", 1.), FadeIn(yes, scale=1.2), run_time=.35); self.play(P.to("snap", .25), run_time=.9)
        # ---- the ruler
        self.on("e1", .1); my = plate("my reading, not OpenAI's word", 0, -2.2, 54); self.play(FadeOut(t2), FadeOut(yes), FadeIn(my), run_time=.4); self.on("e1", 3.2); un = plate("2 of what? unknown", 0, -2.2, 54); self.play(FadeOut(my), FadeIn(un), run_time=.4); self.on("e1", 4.6); self.play(FadeOut(un), P.to("judge", 0.), P.to("snap", 0.), run_time=.2); self.play(P.to("ra", 1.), run_time=.3)
        X2 = pinned("× 2", lambda: (P.ox(P["rx"]) + S / 2, LOWY - 2.45, 1, P["ra"]), 66, GOLD); self.go(FadeIn(X2), t=.25); self.on("e1", 6.2); self.play(P.to("rx", 3.), run_time=.6)
        for n in (5., 10., 20.): self.play(P.to("rx", n), run_time=.55)
        self.on("e1", 9.2); al = big("always twice as much", 0, -2.9, 54, INK); self.play(P.to("rx", 40.), FadeOut(X2), FadeIn(al), run_time=1.0); self.play(P.to("rx", 2., rate_func=rate_functions.ease_in_out_sine), run_time=self.left("f1", 0, -.35))
        # ---- how much more?
        C = Chart(marks=1.); sc = C.scores(); s2 = source("OpenAI 2024; ratios read off the marks"); self.swap([P, N, th, al, src], [C, sc, s2], .5); self.play(C.to("lit", 6.), run_time=.6); pf = big("first", *C.scr(C.wx(0) + .45, 0)[:1], C.wy(20.6) + .78, 64); pl = big("last", *C.scr(C.wx(C.d[-1]), 0)[:1], C.wy(75) + .78, 64); self.on("f1", 1.6); self.go(FadeIn(pl)); self.on("f1", 2.6); self.play(FadeIn(pf), C.to("lit", 0.), run_time=.4)
        for s, w in (("× 5 ?", 3.7), ("× 10 ?", 4.8)): self.on("f1", w); g = lead(s, 2.5, 80, GOLD, GOLD); self.play(FadeIn(g, scale=1.15), *([FadeOut(old)] if w > 4 else []), run_time=.35); old = g
        self.play(C.to("lit", 6., rate_func=there_and_back), run_time=self.left("g1", 0)); self.play(FadeOut(old), C.to("lit", -9.), run_time=.3); tm = C.times(["× 2", "× 4", "× 8", "× 16", "× 32", ""]); self.add(tm); self.play(C.to("r", 5., rate_func=linear), run_time=1.7); self.play(C.to("r", 5.999), run_time=.6); self.on("g1", 3.3)
        self.play(LaggedStart(*[Indicate(m, scale_factor=1.0, color=INK) for m in tm[:5]], lag_ratio=.8), run_time=3.2); self.on("g1", 7.9); f3 = lead("about × 43", 2.45, 84, GOLD, GOLD); self.go(FadeIn(f3, scale=1.25), t=.4); self.on("g1", 10.2); cw = lead("compute, or roughly how much it writes", 2.72, 36); R = Painted(lambda m, c, v: tape(c, -4.95, mix(-4.95, 2.4, v["x"]), 1.62, .46, 1, m.time, .32), z=2, x=0.); self.swap([f3, pl], [cw, R], .35); self.play(R.to("x", 1., rate_func=linear), run_time=self.left("h1", 0, -.3))
        # ---- what each length buys
        G = C.gains(); self.add(G); self.play(FadeOut(cw), FadeOut(R), FadeOut(pf), run_time=.35); self.remove(R); self.on("h1", 2.4); self.play(C.to("st", 1.), run_time=.8); self.on("h1", 5.0)
        for k in range(2, 6): self.play(C.to("st", float(k)), run_time=.42)
        self.play(C.to("st", 6.), run_time=.4); self.on("h1", 7.2); c10 = lead("call it 10 points", 2.6, 60, GOLD, GOLD); self.go(FadeIn(c10)); self.on("h1", 9.6); pr = VGroup(lead("+10 points = twice the thinking", 2.68, 42, GOLD, GOLD)); self.swap([c10], [pr], .35); self.play(C.to("lit", 6., rate_func=linear), run_time=max(.4, END - .6 - self.renderer.time)); self.finish(END)
