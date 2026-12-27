"""9.6, scene 8: the whole wall once more, and the plan would have repaired one of three at best."""
from kit import *

T = dict(a1=5.8, b1=25.9, c1=38.4)
END = 45.6
MUSIC = [(0, .9), (5, .4), (25, .3), (38, .5)]


class Whole(S):
    T, sid = T, "s08_wall"
    def construct(self):
        W = Wall(come=1., a=0., tx=9.5); self.add(W); tg = tag(); self.play(W.to("a", 1), FadeIn(tg), run_time=.4); self.play(W.to("page", 1), W.to("count", 1), run_time=.35); self.play(W.to("w1", 1), run_time=1.1); self.play(W.to("ex", 1), run_time=.3); self.play(W.to("w2", 1), run_time=.9); self.play(W.to("ten", 1), W.to("g", 1), *W.many(z=.74, cx=2.45, cy=.15), W.to("tw", 1), run_time=.9); self.play(W.to("thread", 1), run_time=.7)
        # ---- back to the meeting
        PL = Word("Fine-tune it on our documents", 58, PENCIL); CA = [[Word(q, 44) for q in p] for p in (("with a lot of work,", "until Monday"), ("handbooks", "aren’t brief"), ("not in", "the handbook"))]; ONE = Word("one at best", 110)
        def meet(m, c, v):
            t = m.time; e = v["one"]; z = v["z"]; c.scale(z, z); c.translate(-v["cx"], .5 * min(1, (z - 1) / .5)); slipcard(c, 0, 3.0, 11.0, 1.35, 1 - e, .01); PL.draw(c, 0, 3.0, 1., 1 - e, room=10.2); ONE.draw(c, 0, 3.0, 1., e)
            for i, k in enumerate((12, 25, 37)):
                u = smooth(0, 1, clip(v["n"] * 1.6 - .3 * i)); x = (i - 1) * 4.55; h = v[f"h{i}"]; y = .35 - 6 * (1 - u); dim = 1 - .55 * e * (i > 0); g = h if i == 0 else 0.; glow(c, x, y, 3.6, WARM, .35 * g); card(c, k, x, y, 0., 1., dim, t, gold=g, cold=.0, wide=4.2, high=3.3); i > 0 and cross(c, x + 1.55, y + 1.12, .28, h * dim, .13, INK); y0 = -1.95; near = 1 - clip((z - 1) / .5) * clip(abs(x - v["cx"]) / 2 - .5); [w.draw(c, x, y0 - .68 * j, .95, clip(2 * h - (j if i == 0 else 0)) * dim * near, room=4.15) for j, w in enumerate(CA[i])]
        M = Painted(meet, n=0., h0=0., h1=0., h2=0., one=0., z=1., cx=0.); self.until(self.T["a1"] + .3); self.swap([W], [M], t=.5); self.play(M.to("n", 1), run_time=1.0); self.on("a1", "refund", d=-.4); self.play(*M.many(z=1.5, cx=-4.3), run_time=.7); self.on("a1", "lot", d=-.3); self.play(M.to("h0", .5), run_time=.4); self.on("a1", "monday", d=-.5); self.play(M.to("h0", 1), run_time=.4); self.on("a1", "handbook", d=-.3); self.play(M.to("cx", 0.), run_time=.7); self.on("a1", "brief", d=-.2); self.play(M.to("h1", 1), run_time=.5); self.on("a1", "doesnt", d=-.2); self.play(M.to("cx", 4.3), run_time=.7); self.on("a1", "mother", d=-.4); self.play(M.to("h2", 1), run_time=.5); self.on("a1", "so", 2, d=-.2); self.play(*M.many(z=1., cx=0.), run_time=.8); self.on("a1", "one", d=-.2); self.play(M.to("one", 1), run_time=.5)
        # ---- other shops, other walls
        def walls(m, c, v):
            t = m.time
            for q in range(4):
                X, Y = (-3.5, 3.5)[q % 2], (1.95, -1.75)[q // 2]; u = clip(v["n"] * 2 - .3 * q); share = ((.52, .30, .18), (.15, .70, .15), (.80, .10, .10), (.30, .12, .58))[q]; box(c, X, Y, 6.6, 3.45, .15, "#171B26", u, EDGE, .03); r = np.random.default_rng(40 + q).permutation(50)
                for i in range(50): p = r[i] / 50; s_ = 0 if p < share[0] else 1 if p < share[0] + share[1] else 2; on = clip(v["w"] * 5 - 1.4 * s_ - 1.0 * (i % 10) / 10) if s_ < 2 else 0.; x, y = X + (i % 10 - 4.5) * .63, Y + (2 - i // 10) * .63; b = .5 + .5 * np.sin(1.6 * t + i); s_ == 2 and v["w"] > .9 and glow(c, x, y, .5, GOLD, .35 * b * u); box(c, x, y, .54, .48, .06, mix(rgb("#5A1F2B"), rgb("#F6F1E4"), on), u, mix(rgb(WRONG), rgb("#FFFFFF"), on), .03)
        O = Painted(walls, n=0., w=0.); self.until(self.T["b1"] - .2); O.set(n=.45); self.swap([M], [O], t=.2); self.play(O.to("n", 1), run_time=.5); self.on("b1", "different", d=-.6); self.play(O.to("w", 1, rate_func=linear), run_time=2.0)
        W = Wall(w1=1., w2=1., page=1., ex=1., ten=1., count=1., g=1.); self.on("b1", "real", d=-.5); self.swap([O], [W], t=.5); self.on("b1", "few", d=.2); self.play(W.to("back", 1), run_time=1.3)
        # ---- one thing at a time, and off again
        self.on("c1", "look", d=-.5); self.play(W.to("read", 1, rate_func=linear), run_time=1.1); W.set(read=0.); self.on("c1", "because", d=-.1); self.play(*W.many(ten=0., ex=0., page=0., w1=0., w2=0., g=0., back=0.), run_time=.55); self.play(W.to("page", 1), W.to("w1", 1), run_time=.75); self.play(W.to("ex", 1), W.to("w2", 1), run_time=.75); self.on("c1", "began", d=.1); self.play(W.to("ten", 1), W.to("g", 1), run_time=.4); self.on("c1", "take", d=-.2); self.play(W.to("ten", 0), W.to("g", 0), run_time=.6); self.close(END)
