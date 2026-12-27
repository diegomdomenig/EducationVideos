"""14.7, scene 8: morning. The sun comes in, the riddle is answered, and we go down to the square."""
from places import *

LEAVES = json.loads((DATA / "paper_tree.json").read_text())["papers"]

T = dict(a1=9.0, b1=16.7, c1=23.3, d1=32.7, e1=40.4, f1=46.8, g1=57.6)
END = 67.4
MUSIC = [(0, .85), (8, .6), (14, .2), (17, .45), (40, .5), (55, .6), (62, .75), (66, .35)]



def _dawnland(c): sky(c, "dawn"); glow(c, 4.6, 1.6, 7, "#FFFBE8", 1); disc(c, 4.6, 1.5, .55, "#FFFDF2"); [slabs(c, x, y, w, h, 7, 180 + i, "#D9A87C", "#FBE3B4", dim="#FBD9A8", da=.45) for i, (x, y, w, h) in enumerate(((-6.5, -.6, 4.2, 2.6), (1.5, -.7, 4.0, 1.7), (8.6, -.6, 3.6, 2.6)))]


class Missing(S):
    T, sid = T, "s08_missing"
    def construct(self):
        def heads(m, q, P, t): [mini(m, q, P, j, t) for j in (4, 0, 3, 1, 2)]; [smallpin(q, *P.pt(*SPOTS[j], .30), t, j) for j in (4, 0, 3, 1, 2)]
        # the shot to remember
        def rise(m, c, v):
            t = m.time; table_(m, c, v["x"], v["y"], v["z"], extra=lambda q, P: (mill(q, *P.pt(-2.35, 1.72), 1.0, .35 + .5 * t), heads(m, q, P, t)), dark=.42 * (1 - v["sun"]), sun=v["sun"], t=t); sunbeams(c, t, .9 * v["sun"])
        A = Painted(rise, x=0., y=.18, z=4.6, sun=0.); tg = tag(); self.add(A, tg); self.play(A.to("z", 1.03, rate_func=lambda u: (1 - .224 ** smooth(u)) / (1 - .224)), A.to("y", .32), A.to("sun", 1, rate_func=squish_rate_func(smooth, .08, .85)), run_time=6.6); self.play(A.to("z", 1.0, rate_func=linear), run_time=2.0)
        # the riddle
        self.on("a1", "what", d=-.35); Q = plate("What was missing?", 0, 3.0, 66); ASK = W("?", 120, "#8A5A6A"); FLAG = [W("Walk from the Niger", 44), W("to the coast. No high", 44), W("ridge? Rub it out.", 44)]
        def kong(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["x"], -v["y"]); oldmap(m, c, t, 1, v["lift"]); town(c, .55, -.15, 1.0, t, v["town"], 1.)
            if v["pin"] > .01: pin(c, -5.9, .45, .86, t, FLAG, show_=v["f"], fall=1 - v["pin"], hot=v["hot"], long=3.1, w=6.0, gap=.66)
            if v["go"] > .01: P = [(4.6 + .3 * np.sin(4 * u), lerp(2.1, -2.35, u)) for u in np.linspace(0, v["go"], 70)]; [line(c, P[i:i + 2], .07, "#8A5A6A") for i in range(0, len(P) - 1, 3)]; X, Y = P[-1]; line(c, [(X, Y), (X, Y + .28)], .12, "#7E8A56"); disc(c, X, Y + .40, .085, "#5E3826")
            c.restore(); sunbeams(c, t, .35)
        K = Painted(kong, z=1.0, x=0., y=.2, lift=0., town=0., pin=0., f=0., hot=0., go=0.); self.swap([A, tg], [K, tag()]); self.show(Q); self.play(K.to("lift", 1), run_time=2.0); self.play(K.to("z", 1.05, rate_func=linear), run_time=self.left("b1", d=-.4))
        WK, WN = W("Kong", 60), W("the Niger", 60); H_ = Painted(lambda m, c, v: (c.save(), c.scale(v["z"], v["z"]), c.translate(0, -v["cy"]), kongman(m, c, m.time, v["d"], WK, WN, WK), c.restore()), d=0., z=1.0, cy=.12); self.on("b1", d=-.35); self.swap([K, Q] + [m for m in self.mobjects if m not in (K, Q)], [H_, tag()]); self.play(H_.to("d", .45, rate_func=linear), run_time=self.left("b1", "yes", d=0)); self.play(H_.to("d", 1, rate_func=linear), H_.to("z", 1.05), H_.to("cy", .16), run_time=self.left("c1", d=-.45))
        K.set(town=1., z=1., x=0., y=.2); self.on("c1", d=-.35); self.swap([m for m in self.mobjects if m is not H_] + [H_], [K, tag()]); self.on("c1", "pin", d=-.1); self.play(K.to("pin", 1, rate_func=rush_into), run_time=.4); self.play(K.to("hot", .8), run_time=.3); self.on("c1", "walk", d=-.2); self.play(K.to("f", 3, rate_func=linear), run_time=1.2); self.play(K.to("go", 1, rate_func=linear), run_time=2.4)
        w1 = plate("a guess isn't knowledge", -1.5, -2.55, 50); self.on("c1", "looked", d=-.5); self.show(w1)
        # land still in the making
        def making(m, c, v):
            t = m.time; lay(m, c, still(m, "dawnland", _dawnland, 1.2)); c.save(); c.translate(0, -1.0)
            H = lambda x: 1.15 + .95 * np.sin(.55 * x + .55 * t) * np.sin(.23 * x + 1 + .3 * t) + .5 * np.sin(1.1 * x - .4 * t)
            for j in range(7):
                q = j / 6
                for i in range(27): x = -7.6 + .585 * i + .25 * (j % 2); y = lerp(H(x), -1.4, q) + .20 * np.sin(2.1 * i + 5 * j); x += .16 * np.sin(3.7 * i + 2 * j); s = big_(m, f"lock{(i * 5 + j) % 9}", LOCKS[(i * 5 + j) % 9], -1.4, 1.4, -1.4, 1.4, .40); c.save(); c.translate(x, y); c.scale(.46, .46); show(c, s); c.restore()
            c.restore(); [pin(c, x, -1.0 + H(x) - .3, .8, t + x, None, long=2.4) for x in (-4.6, -.6, 3.9)]
            sunbeams(c, t, .8)
        LOCKS = [(lambda c, s=s: lock(c, 0, 0, .95, 71 + s, .62)) for s in range(9)]
        M_ = Painted(making); self.on("d1", d=-.3); self.swap([m for m in self.mobjects if m is not K] + [K], [M_, tag()]); w2 = plate("still being made", 0, 3.15, 58); self.on("d1", "still", d=-.2); self.show(w2)
        # our own pebble
        SP, ST = W("it spreads", 62), W("it stays put", 62)
        def plates(m, c, v): dish(m, c, m.time, "linen", SP, ST, v["px"], v["py"], v["li"], v["gr"], "#B3A79B", "#8A5A6A", "#EDBE98", rock=v["rk"]); sunbeams(c, m.time, .6)
        D = Painted(plates, px=0., py=-.8, li=1., gr=1., rk=0.); self.on("e1", d=-.3); w3 = plate("our pebble: spreads, but late", 0, 3.22, 50); self.swap([m for m in self.mobjects if m is not M_] + [M_], [D, tag()]); self.show(w3); self.on("e1", "spread", d=-.6); self.play(D.to("px", -2.5), D.to("py", .3), run_time=.9); self.play(D.to("li", 0), run_time=.25); self.play(D.to("gr", 0), run_time=.5); self.go(D, "e1", "move", d=-.4, rk=.14, rt=.5)
        # the tree
        NAMES = [W("Attention Is All You Need", 40), W("Chinchilla", 44), W("InstructGPT", 44), W("DeepSeek-R1", 44)]; SG = [(-3.9, -.95, NAMES[0]), (-1.55, .55, NAMES[1]), (1.5, .75, NAMES[2]), (4.35, -.65, NAMES[3])]
        def signs(c, v, t):
            for i, (x, y, w) in enumerate(SG):
                a = clip(v["s"] - i)
                if a > .01:
                    with at(c, x, y, .62, .05 * np.sin(1.1 * t + 2 * i)): line(c, [(0, .9), (0, .4)], .03, "#6E5244"); box(c, -.06, -.08, w.w + .7, 1.0, .06, "#3A2028", .3 * a); box(c, 0, 0, w.w + .7, 1.0, .06, "#FFF6DF", a); w.draw(c, 0, 0, 1, a)
        def walnut(m, c, v): t = m.time; tree(m, c, t, v["x"], v["y"], v["z"], signs=lambda q: signs(q, v, t)); fade(c, 0, 0, 17, 10, [(0, "#FFE6B0", 0), (1, "#FFE6B0", .0)])
        E_ = Painted(walnut, x=0., y=0., z=1.35, s=0.); E_.set(x=0., y=.3); self.on("f1", d=-.35); self.swap([m for m in self.mobjects if m is not D] + [D], [E_, src(f"one leaf for each arXiv paper in our scripts: {LEAVES}")]); self.play(E_.to("z", 1.0), E_.to("y", 0), run_time=self.left("f1", "papers", d=0)); self.play(E_.to("s", 4, rate_func=linear), run_time=1.8)
        self.on("f1", "claim", d=-.3); self.play(E_.to("z", 1.9), E_.to("x", 1.5), E_.to("y", 1.35), E_.to("s", 0), run_time=1.4); hs = [plate(s, 0, y, 52) for s, y in (("How was it measured?", 2.6), ("How many tries?", 1.2), ("Who did the marking?", -.2))]
        for h, (wd, n) in zip(hs, (("measured", 1), ("tries", 1), ("marking", 1))): self.on("f1", wd, n, d=-.35); self.show(h)
        # down to the square
        def down(m, c, v):
            t = m.time
            def tiles(q, P):
                a = v["ti"]
                for i in range(5):
                    b = clip(a * 5 - i); X, Y = .165 * (i - 2), .22 * (1 - b); 
                    if b > .01: box(q, X - .008, Y - .012, .135, .165, .018, "#3A2028", .35 * b); box(q, X, Y, .135, .165, .018, "#C9925C", b, "#8A5A3A", .006); box(q, X, Y, .098, .128, .012, None, b, "#E3B987", .005); poly(q, [(X, Y + .035), (X + .025, Y), (X, Y - .035), (X - .025, Y)], "#E3B987", b)
            table_(m, c, 0, 0, v["z"], .97, extra=tiles, sun=0, dark=.14, t=t); sunbeams(c, t, .55)
        Z = Painted(down, z=1.12, ti=0.); self.on("g1", d=-.35); self.swap([m for m in self.mobjects if m is not E_] + [E_], [Z, tag()]); self.play(Z.to("z", 6.6), run_time=self.left("g1", "out", d=.3)); self.play(Z.to("ti", 1, rate_func=linear), run_time=1.2); self.play(Z.to("z", 6.75, rate_func=linear), run_time=.4); nx = plate("Next: Guess the Next Letter, Again", 0, 3.3, 40); self.show(nx); self.play(Z.to("z", 6.9, rate_func=linear), run_time=1.6); self.play(FadeOut(nx), run_time=.3); self.play(Z.to("z", 7.0, rate_func=linear), run_time=max(.3, END - self.renderer.time - .1)); self.close(END)
