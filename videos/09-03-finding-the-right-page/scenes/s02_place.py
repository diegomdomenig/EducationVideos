"""9.3, scene 2: a text gets one arrow, and a question lands beside its answer."""
from kit import *

T = dict(a1=0.6, a2=7.0, b1=11.2, c1=22.4, c2=33.7, d1=37.2, d2=46.2, e1=51.0, e2=56.0)
END = 63.3
MUSIC = [(0, .4), (10, .3), (32, .35), (36, 0), (39, .4), (53, .55), (57, .7)]
STARS = [("cat", -.35, .55), ("ferret", .25, .05), ("dog", -1.35, -.35), ("mouse", 1.35, .75), ("spoon", -4.6, 1.7), ("fork", -5.0, .9), ("Tuesday", 4.5, 1.9), ("Friday", 4.9, 1.1), ("river", 4.1, -2.0), ("piano", -4.2, -2.1), ("seven", 1.0, -2.6)]
PG = [("Refunds", 3, 1, 7), ("Lost badge", -1, 3, 1), ("Opening hours", 1, -3, -1), ("Parking", -3, -1, -7)]
PAGE = "Refunds. Goods may be returned within thirty days of delivery.".split(); QU = "How do I get my money back?".split()


class Place(S):
    T, sid = T, "s02_place"
    def construct(self):
        SW = [Word(n, 46 if i < 4 else 38, INK if i < 4 else SOFT) for i, (n, *_) in enumerate(STARS)]
        def sky(m, c, v):
            t = m.time; z = np.exp(1.0 * ease(0, 1, v["z"])); f = lambda x, y: ((x - .0) * z, (y - .3) * z - .1); O = f(0, -1.7)
            for i, (n, x, y) in enumerate(STARS):
                a = clip(v["n"] * 1.6 - .06 * i); X, Y = f(x, y + .02 * np.sin(t + i)); r = .09 if i < 4 else .07; hot = v["hot"] * (i < 2)
                glow(c, X, Y, .5 + .5 * hot, GOLD if hot > .3 else "#DDE6FF", (.45 + .4 * hot) * a); disc(c, X, Y, r + .04 * hot, INK, a); SW[i].draw(c, X + (.28 if n not in ("cat", "dog") else -.28 - SW[i].w), Y, 1., a, left=True)
            if v["arr"] > .01: [arrow(c, O, np.array(O) + (np.array(f(x, y)) - O) * .965 * v["arr"], .075, GOLD if v["hot"] > .3 else INK, 1., .4) for n, x, y in STARS[:2]]
        K = Painted(sky, n=0., z=0., hot=0., arr=0.); self.add(K); self.play(K.to("n", 1, rate_func=linear), K.to("arr", 1), run_time=1.2); self.on("a1", "ferret", d=-1.0); self.play(K.to("z", 1), run_time=1.3); self.on("a1", "because", d=-.8); self.play(K.to("hot", 1), run_time=.5)
        # ---- BERT
        def row(ws, size): W_ = [Word(w, size, PENCIL) for w in ws]; g = [w.w + .24 for w in W_]; return W_, g
        R1, G1 = row(PAGE, 33); R2, G2 = row(QU, 46); NB = Word("one list of numbers", 46); BT = Word("BERT", 76, INK); r_ = np.random.default_rng(4); A1, A2 = r_.uniform(-.5, .5, 12), r_.uniform(-.5, .5, 9); NUM = [[Word(s, 34, INK) for s in q.split()] for q in ("0.4 −1.2 0.9 2.1 −0.3 … 1.7", "0.6 −0.9 1.1 1.8 −0.5 … 1.4")]
        def slab(m, c, v):
            t = m.time
            for ws, g, o, ang in ((R1, G1, 1 - v["q"], A1), (R2, G2, v["q"], A2)):
                if o < .01: continue
                full = .62 + sum(g) + .08 * len(g); k = min(13.3 / full, 1.35); xs = [-full / 2 * k + .27 * k]; x = -full / 2 * k + .62 * k
                for d in g: xs.append(x + d * k / 2); x += (d + .08) * k
                inn = clip(v["in"]); reader(c, 0, -.35 * inn, 13.7, 2.9 + 3.4 * (1 - bend(inn)), len(xs), o, v["run"], t, xs); BT.draw(c, 0, 0, 2.2, .9 * v["name"] * o); yy = -2.65 - .9 * (1 - inn)
                rect(c, full * k * .02, yy, sum(g) * k + 1., .95, PAPER, inn * o)
                for x_, w in zip(xs[1:], ws): w.draw(c, x_, yy, k, inn * o)
                m_ = clip(v["mark"]); glow(c, xs[0], yy, 1.0, GOLD, .6 * m_ * o); box(c, xs[0], yy, .50, .95, .1, GOLD, m_ * o, "#FFF6CF", .04); disc(c, xs[0], yy, .10, PENCIL, m_ * o)
                for i, x_ in enumerate(xs):
                    u = clip(v["out"] * 1.4 - .4 * i / len(xs)); keep = i == 0; o2 = o * (1 if keep else 1 - v["keep"]); L_ = 1.25 + (.75 * v["keep"] if keep else 0)
                    if u > .01 and o2 > .01: d = np.array([np.sin(ang[i] * (1 if not keep else .5)), np.cos(ang[i])]); arrow(c, (x_, 1.35), np.array([x_, 1.35]) + d * L_ * u, .10 + .08 * keep * v["keep"], GOLD if keep and v["keep"] > .5 else INK, o2, .7 * keep * v["keep"])
                if v["nums"] > .01: x = xs[0] + 1.75; box(c, .75, 2.4, 12.1, 1.5, .14, PANEL, v["nums"] * o, GOLD, .045); [n.draw(c, -4.9 + 1.6 * sum(z_.w + .32 for z_ in NUM[ws is R2][:i]), 2.4, 1.6, v["nums"] * o, left=True) for i, n in enumerate(NUM[ws is R2])]
        B = Painted(slab, **{"in": 0.}, run=0., name=0., mark=0., out=0., keep=0., nums=0., q=0.); self.until(self.T["a2"] - .3); self.swap([K], [B], t=.5); self.play(B.to("name", 1), run_time=.4); self.on("a2", "both", d=-.4); self.play(B.to("run", 1, rate_func=linear), run_time=1.2); self.until(self.T["b1"]); self.play(B.to("name", 0), B.to("run", 0), B.to("in", 1), run_time=.7)
        self.on("b1", "extra", d=-.2); self.play(B.to("mark", 1), run_time=.4); self.on("b1", "at", 2, d=-.2); self.play(B.to("run", 1, rate_func=linear), run_time=.8); self.play(B.to("out", 1), run_time=.6); self.on("b1", "only", d=-.1); self.play(B.to("keep", 1), run_time=.6); self.on("b1", "list", d=-.3); self.play(B.to("nums", 1), run_time=.4)
        self.on("b1", "then", d=-.1); self.play(B.to("q", 1), run_time=.7)
        # ---- arrows we can draw
        U = 1.18; O = np.array([-3.1, -.05]); NM = {n: Word(n, 46, INK) for n, *_ in PG}; QW = Word("the question", 50, GOLD); SUM = [(Word("2 × 3  +  1 × 1", 60), Word("7", 104, GOLD)), (Word("2 × (−1)  +  1 × 3", 60), Word("1", 104, INK))]; EQ = Word("=", 90, SOFT); HD = [Word("Refunds", 50, SOFT), Word("Lost badge", 50, SOFT)]; CO = [(Word("the question", 46, GOLD), Word("2     1", 74, GOLD)), (Word("Refunds", 46, INK), Word("3     1", 74, INK)), (Word("Lost badge", 46, INK), Word("−1     3", 74, INK))]
        def plane(m, c, v):
            k = np.exp(-1.9 * ease(0, 1, v["far"])); o_ = O * (1 - v["far"]); f = lambda x, y: (o_[0] + x * U * k, o_[1] + y * U * k); g = v["grid"] * (1 - v["far"])
            for i in range(-6, 14): stroke(c, [f(i, -6), f(i, 6)], .012 if i else .035, "#59617A", (.55 if i else 1.) * g) if f(i, 0)[0] > -7.1 else None
            for j in range(-3, 4): stroke(c, [f(-6, j), f(14, j)], .012 if j else .035, "#59617A", (.55 if j else 1.) * g)
            if v["ring"] > .01: c.new_path(); c.set_dash([.14, .12]); ink(c, INK, .7 * (1 - v["far"])); c.set_line_width(.04); c.arc(*o_, np.sqrt(10) * U * k, .32, .32 + 6.2832 * v["ring"]); c.stroke(); c.set_dash([])
            for i, (n, x, y, s_) in enumerate(PG):
                a = v[f"p{i}"]; win = v["win"] * (i == 0); tp = v["tip"]
                if a < .01: continue
                X, Y = f(x * a, y * a); arrow(c, o_, (X, Y), .115, INK, 1 - tp, .5 * win); r = .11 * tp; r > .005 and (glow(c, X, Y, .5 * tp, "#DDE6FF", .6), disc(c, X, Y, r, INK)); w = NM[n]; lx, ly = (-1.05, -.74) if i == 0 else (.54, -.5) if i == 1 else (.50, .14) if i == 2 else (.75, -.48); w.draw(c, X + lx, Y + ly, 1., clip(3 * a - 2) * (1 - v["far"] * 2), left=True)
            a = v["q"]
            if a > .01: X, Y = f(2 * a, 1 * a); arrow(c, o_, (X, Y), .16, GOLD, 1 - v["qtip"], 1.); v["qtip"] > .01 and (glow(c, X, Y, .9, GOLD, .8 * v["qtip"]), disc(c, X, Y, .13, "#FFF6CF", v["qtip"])); QW.draw(c, X - 1.85, Y + .52, 1., clip(3 * a - 2) * (1 - v["tip"]), left=True)
            for i, (a_, b_) in enumerate(CO):
                o = clip(v["co"] * 1.6 - .2 * i) * (1 - v["s0"]); u = (v["q"], v["p0"], v["p1"])[i]; y = 2.4 - 2.4 * i
                if o > .01: box(c, 4.55, y, 4.7, 2.15, .2, PANEL, .96 * o, GOLD if i == 0 else EDGE, .04 + .03 * (0 < u < 1)); a_.draw(c, 2.5, y + .55, 1., o, left=True); b_.draw(c, 4.55, y - .38, 1., o)
            for i, (a_, b_) in enumerate(SUM):
                o = v[f"s{i}"] * (1 - v["tip"]); y = 1.95 - 3.5 * i
                if o > .01: box(c, 4.55, y, 4.7, 3.3, .2, PANEL, .96 * o, GOLD if i == 0 and v["win"] > .5 else EDGE, .05); HD[i].draw(c, 2.45, y + 1.1, 1., o, left=True); q = a_.w; a_.draw(c, 2.45, y + .15, min(1.2, 4.2 / q), o, left=True); EQ.draw(c, 3.9, y - .92, 1., clip(v[f"r{i}"]) * o); b_.draw(c, 5.0, y - .92, 1., clip(v[f"r{i}"]) * o)
        P = Painted(plane, co=0., grid=0., q=0., p0=0., p1=0., p2=0., p3=0., s0=0., s1=0., r0=0., r1=0., win=0., ring=0., tip=0., qtip=0., far=0.); self.until(self.T["c1"] - .35); self.swap([B], [P], t=.4); il = tag(); self.play(P.to("grid", 1), P.to("co", 1), FadeIn(il), run_time=.9); self.on("c1", "question", d=0.); self.play(P.to("q", 1), run_time=1.2); self.on("c1", "refunds", d=0.); self.play(P.to("p0", 1), run_time=1.3); self.on("c1", "lost", d=0.); self.play(P.to("p1", 1), run_time=1.3)
        self.on("d1", "we", d=-.2); self.play(P.to("s0", 1), run_time=.4); self.on("d1", "7", d=-.2); self.play(P.to("r0", 1), run_time=.3); self.on("d1", "badge", d=-.3); self.play(P.to("s1", 1), run_time=.4); self.on("d1", "1", 2, d=-.2); self.play(P.to("r1", 1), run_time=.3)
        self.on("d2", "all", d=-.2); self.play(P.to("ring", 1), P.to("p2", 1), P.to("p3", 1), run_time=1.2); self.on("d2", "highest", d=-.1); self.play(P.to("win", 1), run_time=.4)
        # ---- dots, and the whole field
        self.on("e1", "dot", d=-.6); self.play(P.to("tip", 1), run_time=.6); W = Space(a=0., dist=5., layer=-6); self.add(W); self.play(P.to("far", 1), W.to("a", 1), W.to("dist", 16.), P.to("q", 0), run_time=1.5); self.remove(P); W.set(qh=6.); self.play(W.to("q", 1), run_time=.25)
        R = DOTS[GOT]; W.set(tx=R[0], ty=R[1]); self.on("e1", "well", d=-.8); self.play(W.to("qh", 0, rate_func=rate_functions.ease_in_quad), run_time=.8); self.play(*W.many(cx=(Q0[0] + R[0]) / 2, cy=(Q0[1] + R[1]) / 2, dist=.85, _rate=rate_functions.ease_in_out_cubic), run_time=max(1.4, self.t("e2", "right") - self.renderer.time)); self.play(W.to("th", 1), run_time=.5); at = W.at(*R); n = plate("Refunds", at[0] + (2.0 if at[0] > 0 else -2.0), at[1] + 1.25, 56, INK); self.play(FadeIn(n), run_time=.35); self.play(W.to("dist", .75), run_time=max(.3, END - .5 - self.renderer.time)); self.close(END)
