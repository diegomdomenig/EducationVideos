"""9.6, scene 2: two places where something can be changed, and fifty answers that went badly."""
from kit import *

T = dict(a1=0.6, b1=11.1, c1=20.4)
END = 34.5
MUSIC = [(0, .4), (20, .3), (30, .5)]


class Places(S):
    T, sid = T, "s02_places"
    def construct(self):
        L1, L2 = Word("what it reads", 74), Word("what it is", 74); SH = [Word(q, 46, PENCIL) for q in ("a page", "an example", "a hint")]
        def places(m, c, v):
            t = m.time; r, q = v["read"], v["be"]; X = 4.0; y = -2.75; rect(c, 0, y, 16, 1.7, DARK); [stroke(c, [(-8, y + s * .85), (8, y + s * .85)], .03 + .03 * r, mix(rgb(EDGE), rgb(INK), r)) for s in (-1, 1)]; glow(c, -3.4, y, 4.6, "#FFF0CC", .30 * r); tower(c, m.px, .8 * t, X, -1.8, 5.0, 5.35, 1., (t * .45) % 1.25 if v["st"] > .1 else v["ans"] if 0 < v["ans"] < 1.3 else None, .55 + .45 * max(q, .3), 6); q > .01 and halo(c, X, .87, 5.0, 5.35, "#DDE6FF", .5 * q, .6)
            L1.draw(c, -3.55, 2.9, 1 + .05 * r, .35 + .65 * r); L2.draw(c, -3.55, 2.9 - 1.25, 1 + .05 * q, (.35 + .65 * q) * v["l2"]); st = v["st"]
            for i, w in enumerate(SH):                              # the sheets wait above the strip, and one at a time lies on it
                d = clip(1 - abs(v["on"] - i - 1) * 1.0) if v["on"] > 0 else 0.; d = smooth(0, 1, d); hx, hy = -5.62 + 2.75 * i, -.45 + .10 * np.sin(1.3 * t + 2 * i); o = 1 - st; x_, y_ = hx + (-3.3 - hx) * d, hy + (y - hy) * d; slipcard(c, x_, y_, 2.6 + 2.5 * d, 1.62 - .14 * d, o, .05 * np.sin(t + i) * (1 - d)); w.draw(c, x_, y_, .78 + .75 * d, o, room=2.35 + 2.4 * d)
            if st > .01: feedless(m, c, X, st)
        def feedless(m, c, X, st):
            t = m.time
            for i in range(34):
                r = RND[i]; q = (t * (.13 + .05 * r[0]) + r[1]) % 1; x_ = -7.6 + (X - .8 + 7.6) * q; y_ = mix(.35 - 1.6 * r[2], -1.3 + 4.6 * r[3], ease(.42, 1, q)); slip(c, x_, y_, .75 * (1.3 - .5 * q), 1.0 * (1.3 - .5 * q), st * ease(0, .1, q) * (1 - ease(.86, 1, q)), i, 5, .2 * np.sin(t + 6 * r[4]))
        P = Painted(places, read=0., be=0., l2=0., on=0., st=0., ans=0., a=0.); self.add(P); self.play(P.to("a", 1), run_time=.5); self.on("a1", "two", d=-.1); self.play(P.to("read", .9, rate_func=there_and_back), run_time=.7); self.play(P.to("be", .9, rate_func=there_and_back), run_time=.7); self.on("a1", "change", 2, d=-.2); self.play(P.to("read", 1), run_time=.5); self.on("a1", "whatever", d=-.1); self.play(P.to("on", 1), run_time=.5); self.play(P.to("ans", 1.3, rate_func=linear), run_time=.8); P.set(ans=0.); self.on("a1", "change", 3, d=-.2); self.play(P.to("read", 0), P.to("be", 1), P.to("l2", 1), run_time=.5)
        self.on("b1", "strip", d=-.1); self.play(P.to("be", 0), P.to("read", 1), run_time=.4); self.on("b1", "swap", d=-.2); self.play(P.to("on", 2), run_time=.45); self.play(P.to("ans", 1.3, rate_func=linear), run_time=.6); P.set(ans=0.); self.on("b1", "help", d=-.4); self.play(P.to("on", 3), run_time=.4); self.on("b1", "take", d=-.1); self.play(P.to("on", 3.99), run_time=.5); self.on("b1", "changing", d=-.2); self.play(P.to("read", 0), P.to("be", 1), P.to("st", 1), run_time=.8); self.on("b1", "undo", d=-.6)
        # ---- blame, and the fifty
        self.on("c1", "strip", d=-.2); self.play(P.to("st", 0), P.to("be", 0), P.to("read", 1), run_time=.6)
        def extra(m, c, v):
            b = v["b"]
            if b > .01 and b < 6: i = int(b); f = b - i; d = smooth(0, .3, f) * (1 - smooth(.7, 1, f)); x = (-4.4, 0, 4.4)[i % 3]; w = (3.4, 2.6, 3.9)[i % 3]; slipcard(c, x, STRIPY - 1.7 * (1 - d), w, 1.05, clip(3 * d), .03 * (1 - d)); [rect(c, x - .1 * j, STRIPY - 1.7 * (1 - d) + .25 - .25 * j, w * (.75 - .1 * j), .09, "#8B8470", clip(3 * d)) for j in range(3)]
        W = Wall(extra=extra, come=0., b=0.); W.set(come=.34); self.on("c1", "before", d=.1); self.swap([P], [W], t=.3); tg = tag(); self.play(W.to("come", 1, rate_func=linear), FadeIn(tg), run_time=self.left("c1", "badly", d=.2)); self.on("c1", "reads", d=-.2); self.play(W.to("read", 1, rate_func=linear), run_time=1.6); W.set(read=0.); self.on("c1", "same", d=-.4); self.play(W.to("read", 1, rate_func=linear), run_time=1.3); W.set(read=0.); self.on("c1", "each", d=-.1); self.play(W.to("b", 3, rate_func=linear), run_time=2.8); self.close(END)
