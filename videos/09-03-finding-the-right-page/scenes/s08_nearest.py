"""9.3, scene 8: there's always a nearest page."""
from kit import *

T = dict(a1=0.6, a2=8.5, b1=16.0, c1=23.8, d1=30.9, e1=36.2)
END = 45.8
MUSIC = [(0, .45), (14, .3), (27, .15), (30, .4), (40, 0), (44, .4)]
FAR = np.array([10.6, -.9]); NEAREST = DOTS[int(np.argmin(np.hypot(*(DOTS - FAR).T)))]
SC = np.array([5., 1.6, .4, 2.6, -.4, 1.2, 3.2, .8]); CHA = np.exp(SC) / np.exp(SC).sum()


class Nearest(S):
    T, sid = T, "s08_nearest"
    def construct(self):
        QA, AN = [Word("How do I get", 52), Word("my money back?", 52)], Word("You have thirty days.", 42); RF = Page("Refunds", ["Goods may be", "returned within", "thirty days…"], 4.1, 3.7, 40, .66, 48); R1, R2 = Word("retrieval-augmented generation", 72, INK), Word("RAG", 190, GOLD); w1, w2 = max(w.w for w in QA) + .5, AN.w + .5; X1, X2 = w1 / 2, w1 + .25 + 4.1 / 2; X3 = w1 + .5 + 4.1 + w2 / 2
        def strip(m, c, v):
            o = 1 - v["rag"]; kz = 1.27; off = -5.36 - (w1 + 4.6 + w2 - 10.7) * ease(0, 1, v["run2"]); y = .0; c.save(); c.scale(kz, kz)
            box(c, 0, y, 15.5, 2.9, .05, "#141823", o, "#39415A", .04); box(c, off + X1, y, w1, 2.1, .13, "#232838", o, INK, .045); [w.draw(c, off + X1, y + .42 - .84 * l_, 1., o) for l_, w in enumerate(QA)]
            g = v["g"]
            if g > 0:
                w, l = grip(min(g, 1)); aim = np.array([off + X2 + .5, y - .7 + .4 * l]); b = np.array([15., -5.5]); at = b + (aim - b) * (.42 + .58 * w); laid = g > .42; hit = clip(1 - abs(g - .45) / .1); p = (off + X2, y) if laid else (at[0] - .5, at[1] + .7)
                if hit > 0: halo(c, off + X2, y, 4.1, 3.7, "#FFB648", 2. * hit * o, .5)
                RF.draw(c, *p, 1., o, .02)
                if g < 1: hand(c, m.px * kz, tuple(at), tuple(b), "press", o, 1.1)
            paint_tile(c, AN, off + X3, y, w2, 1.5, o * clip(v["ans"]), warm=.7)
            c.restore(); q = v["rag"]
            if q > .01: R2.draw(c, 0, -.9, .92 + .08 * q, q); R1.draw(c, 0, 1.75, min(1, 13.2 / R1.w), q)
        A = Painted(strip, run=0., run2=0., g=0., ans=0., rag=0.); self.add(A); self.on("a1", "strip", d=-1.35); self.play(A.to("g", 1, rate_func=linear), run_time=1.9); self.on("a1", "answers", d=-.6); self.play(A.to("run2", 1), A.to("ans", 1), run_time=.9); self.on("a1", "retrieval", d=-.2); self.play(A.to("rag", 1), run_time=.5)
        # ---- the exam-taker with the book open
        SG = Word("I don't know", 44, PENCIL)
        def desk(m, c, v): taker(c, -1.0, -2.35, 1.45, 1., v["arm"], v["book"], m.time, SG); q = v["q"]; q > .01 and QMK.draw(c, 4.9, .2, .8 + .2 * q, q)
        QMK = Word("?", 300, GOLD); B = Painted(desk, arm=1., book=0., q=0.); self.until(self.T["a2"] - .3); self.swap([A], [B], t=.45); self.on("a2", "sit", d=-.7); self.play(B.to("book", 1), run_time=.7); self.play(B.to("book", 2), run_time=.7); self.play(B.to("arm", 0), run_time=.8); self.on("a2", "end", d=-.2); self.play(B.to("q", 1), run_time=.4)
        # ---- can I bring my dog?
        DG = [Word(w, 60) for w in "Can I bring my dog?".split()]; dw = [w.w + .5 for w in DG]; tot = sum(dw) + .12 * 4; dx = [-tot / 2 + sum(dw[:i]) + .12 * i + dw[i] / 2 for i in range(5)]
        PG = [Page(*a, 3.25, 4.3, 34, .55, 40) for a in (("Refunds", ["Goods may be", "returned within", "thirty days…"]), ("Lost badge", ["How do I get my", "badge back? Ask", "at the front desk…"]), ("Opening hours", ["The shop is open", "from nine to six,", "and closed on", "Sundays."]), ("Parking", ["Staff park behind", "the building.", "Visitors use the", "street."]))]
        def dog(m, c, v):
            for i, w in enumerate(DG): o = clip(v["n"] - i); paint_tile(c, w, dx[i], 2.75 + .2 * (1 - o), dw[i], 1.15, o, 1., GOLD if i == 4 else INK, warm=v["hot"] * (i == 4))
            for i, p in enumerate(PG): a = clip(v["pg"] * 1.8 - .25 * i); e = 1 - (1 - a) ** 3; u = clip(v["scan"] * 4 - i); p.draw(c, -5.22 + 3.48 * i, -1.05 - 5 * (1 - e), 1., clip(2 * a) * (1 - .45 * bend(clip(u * 2 - 1))) , 0.); 0 < u < 1 and halo(c, -5.22 + 3.48 * i, -1.05, 3.25, 4.3, GOLD, 2.2 * np.sin(np.pi * u), .35)
        C = Painted(dog, n=0., pg=0., scan=0., hot=0.); self.until(self.T["b1"] - .3); self.swap([B], [C], t=.4); il = tag(); self.play(C.to("n", 5, rate_func=linear), C.to("pg", 1, rate_func=linear), FadeIn(il), run_time=1.3); self.on("b1", "dogs", d=-.4); self.play(C.to("hot", 1), run_time=.25); self.play(C.to("scan", 4 / 4, rate_func=linear), run_time=2.0)
        # ---- the nearest page, however far away
        PK = Page("Parking", ["Staff park behind", "the building…"], 3.3, 2.3, 34, .5, 40); DQ = Word("Can I bring my dog?", 42)
        def ex(m, c, v):
            q = v["st"]
            if q > .01:
                y = -2.75 - 3 * (1 - bend(q)); box(c, 0, y, 15.5, 1.7, .05, "#141823", 1., "#39415A", .04); w = DQ.w + .5; paint_tile(c, DQ, -6.6 + w / 2, y, w, 1.1); g = v["g"]; px = -6.6 + w + .3 + 1.65
                if g > 0:
                    w_, l = grip(min(g, 1)); aim = np.array([px + .4, y - .5 + .4 * l]); b = np.array([15., -5.5]); at = b + (aim - b) * (.42 + .58 * w_); laid = g > .42; PK.draw(c, *((px, y + .1) if laid else (at[0] - .4, at[1] + .6)), 1., 1., .02); g < 1 and hand(c, m.px, tuple(at), tuple(b), "press", 1., 1.1)
            if v["mk"] > .01: a, b = m.at(*FAR), m.at(*NEAREST); p = (a + b) / 2; QMK.draw(c, p[0], p[1] + 1.75, .75 * (.9 + .1 * v["mk"]), v["mk"])
        W = Space(extra=ex, a=1., q=0., qx=FAR[0], qy=FAR[1], qh=8., tx=NEAREST[0], ty=NEAREST[1], cx=0., st=0., g=0., mk=0.); self.until(self.T["c1"] - .4); self.swap([C], [W], t=.4); self.play(*W.many(cx=7.6, cy=-.5, dist=15., q=1), run_time=1.0); self.play(W.to("qh", 0, rate_func=rate_functions.ease_in_quad), run_time=.6); self.on("c1", "always", d=-.3); self.play(W.to("th", 1), run_time=1.1); p = W.at(*NEAREST); n = plate("Parking", p[0] - 1.5, p[1] + .85, 52, INK); self.play(FadeIn(n), run_time=.3)
        self.on("c1", "parking", d=-1.0); self.play(W.to("st", 1), run_time=.5); self.play(W.to("g", 1, rate_func=linear), run_time=2.3); self.until(self.T["d1"] - .15); self.play(W.to("st", 0), run_time=.4); self.on("d1", "long", d=-.3); self.play(W.to("mk", 1), run_time=.4)
        self.until(self.T["e1"] - .1); self.play(W.to("mk", 0), run_time=.25); self.on("e1", "set", d=-.2); self.play(W.to("limit", 2.1), run_time=.5)
        # ---- adding the same to every score changes nothing
        H1, H2, H3 = Word("scores", 60, INK), Word("chances", 60, GOLD), Word("how close is close enough?", 78, INK); NN = [Word(str(i), 46, INK) for i in range(0, 12)]; PC = Word(f"{100 * CHA[0]:.0f}%", 46, GOLD)
        def shift(m, c, v):
            s = v["s"]; b = -2.2; H1.draw(c, -3.6, 3.2, 1., 1.); H2.draw(c, 3.6, 3.2, 1., 1.)
            for sg in (-1, 1): stroke(c, [(3.6 * sg - 3.1, b), (3.6 * sg + 3.1, b)], .04, EDGE)
            for i in range(8):
                x = -6.35 + .78 * i; h = max(.05, (SC[i] + 1 + s) * .42); column(c, x, b + .02, .58, h, GOLD if i == 0 else INK); x = .85 + .78 * i; column(c, x, b + .02, .58, max(.05, 4.4 * CHA[i]), GOLD if i == 0 else INK)
            PC.draw(c, .85 + .1, b + 4.4 * CHA[0] + .35); q = v["q"]
            if q > .01: H3.draw(c, 0, -3.1, min(1, 10.8 / H3.w), q)
        D = Painted(shift, s=0., q=0.); self.on("e1", "race", d=-.5); self.play(FadeOut(n), run_time=.15); self.swap([W], [D], t=.4); self.play(D.to("s", 4.5), run_time=1.1); self.on("e1", "nobody", d=-.9); self.play(D.to("s", .5), run_time=1.0); self.on("e1", "how", d=-.2); self.play(D.to("q", 1), D.to("s", 3.5), run_time=1.0); self.play(D.to("s", 1.5), run_time=max(.5, END - .6 - self.renderer.time)); self.close(END)
