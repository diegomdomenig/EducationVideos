"""9.6, scene 5: you know it from the front. Then a fact that does get in, and Monday."""
from kit import *

T = dict(a1=0.6, b1=11.1, c1=19.0, d1=34.7, e1=42.2, f1=55.7)
END = 70.3
MUSIC = [(0, .3), (6.5, .2), (11, .4), (60, .3), (67.5, 0)]


class Alphabet(S):
    T, sid = T, "s05_alphabet"
    def construct(self):
        LT = {q: Word(q, 150) for q in "ABCDEFGHIJKLMNOPQ"}; BK = Word("everything in here?", 44, PENCIL)
        def know(m, c, v):
            t = m.time; o = 1 - v["q"]
            if o > .01:
                feed(m, c, 3.6, -3.4, 4.8, 6.9, 0., o)
                for i in range(46): slip(c, -3.5 + .10 * np.sin(i * 2.3), -3.0 + .115 * i, 4.4, .16, o, i, 1, 0, mix(rgb(PAPER), rgb("#A89F88"), i % 3 / 3))
                k = smooth(0, 1, v["bk"]); slip(c, -3.5 + 5.4 * k, 2.55 - 1.6 * k, 4.2 * (1 - .75 * k), 1.0 + 1.6 * np.sin(np.pi * k), o * (1 - ease(.8, 1, k)), 5, 6)
            q = v["q"]
            if q < .01: return
            r = v["row"]; n = 17
            for i, ch in enumerate("NOPQ"):                           # three empty places before Q
                x0, y0 = (i - 1.5) * 3.2, .3; x1, y1 = (13 + i - 8) * .80, -1.75; x, y, k = mix(x0, x1, r)[()], mix(y0, y1, r)[()], mix(1, .27, r)[()]; hot = v["n"] if i == 0 else 0; p = .5 + .5 * np.sin(3 * t - .9 * i); box(c, x, y, 2.75 * k, 3.5 * k, .3 * k, PANEL, q, GOLD if i == 0 else INK if i == 3 else EDGE, (.08 if i in (0, 3) else .05) * (.5 + .5 * k)); i == 0 and glow(c, x, y, 3.2 * k, GOLD, (.18 * p + .4 * hot) * q)
                show = q if i == 3 else hot if i == 0 else v["fill"]; LT[ch].draw(c, x, y, (1.4 if i in (0, 3) else 1.2) * k, show)
            if r > .01:
                b = v["run"] * 13.99
                for i, ch in enumerate("ABCDEFGHIJKLM"): x = (i - 8) * .80; e = float(np.exp(-((b - i) / .9) ** 2)) * (b < 13.9); lit = clip(b - i + .5); y = -1.75 + .35 * e; glow(c, x, y, 1.0, WARM, .8 * e); box(c, x, y, .74, .95, .1, PANEL, r, mix(rgb(EDGE), rgb(INK), lit), .035); LT[ch].draw(c, x, y, .38 + .10 * e, r * (.35 + .65 * lit))
                f = v["run"]; X0, X1 = -6.4, 4.0; P = [(X0 + (X1 - X0) * s, -.75 + 2.3 * np.sin(np.pi * s)) for s in np.linspace(0, max(f, .02), 50)]; stroke(c, P, .09, WARM, r * .9); glow(c, *P[-1], .7, WARM, .8 * r)
        P = Painted(know, q=0., n=0., row=0., run=0., fill=0., bk=0., a=0.); self.add(P); self.play(P.to("a", 1), run_time=.4); self.play(P.to("bk", 1), run_time=1.3); self.on("a1", "you", 2, d=-.3); self.play(P.to("q", 1), run_time=.6); self.until(self.T["b1"] + .0); self.play(P.to("n", 1), run_time=.25); self.on("b1", "run", d=-.6); self.play(P.to("row", 1), P.to("fill", 1), run_time=.5); self.play(P.to("run", 1, rate_func=linear), run_time=1.5); self.on("b1", "only", d=-.1); P.set(run=0.); self.play(P.to("run", 1, rate_func=linear), run_time=1.5)
        # ---- first sentence, later sentence
        N97, N53, N96 = Word("97", 110), Word("53", 110), Word("96", 130); F1, F2 = Word("first sentence", 44), Word("any later one", 44); W1, W2 = Word("writing on,", 56), Word("not answering", 56); AN = Word("asked about the …", 40, SOFT); RW = np.random.default_rng(9).uniform(.75, 1, 12)
        def lines(c, x, y, w, h, hot, a, shown=12.):
            slipcard(c, x, y, w, h, a)
            for j in range(6):
                for q in range(2):
                    u = clip(shown - 2 * j - q); W_ = w * .82 * (RW[2 * j + q] if q else 1.) * u; Y = y + h * .40 - h * .152 * j - h * .06 * q; j in hot and box(c, x, y + h * .40 - h * .152 * j - h * .03, w * .92, h * .13, .08, "#F2C94C", hot[j] * a * (1 - q)); rect(c, x - w * .41 + W_ / 2, Y, W_, h * .026, "#6F6857", a * (u > 0))
        def study(m, c, v):
            t = m.time; i_ = v["in"]; i_ < .99 and feed(m, c, 4.2, -3.0, 4.6, 6.5, 1., 1 - i_, 22, x0=-4.6, size=.85, seed=200); lines(c, -4.95, .25, 3.6, 6.3, {0: v["f"] * (1 - v["l"]), **{j: v["l"] * (.25 + .75 * max(0, np.sin(2.5 * t - j))) for j in range(1, 6)}}, 1.)
            for x, n, u, W_, F_, s in ((-.55, 97, v["f"], N97, F1, 1), (4.3, 53, v["l"], N53, F2, 2)): o = i_; lamps(c, x, -.35, 4.0, n, u, o, seed=s); W_.draw(c, x, 2.75, 1., clip(4 * u - 2.5)); F_.draw(c, x, -2.95, 1., o)
        B = Painted(study, f=0., l=0., **{"in": 0.}); B.set(**{"in": 0.}); ci = src("Shi et al., December 2026, preprint · a model with 4 billion weights"); self.until(self.T["c1"] - .3); self.swap([P], [B], t=.5); self.on("c1", "2026", d=-.2); self.play(FadeIn(ci), run_time=.4); self.on("c1", "if", d=-.3); self.play(B.to("in", 1), run_time=.6); self.on("c1", "first", d=-.2); self.play(B.to("f", 1, rate_func=linear), run_time=self.left("c1", "97", d=.4)); self.on("c1", "later", d=-.4); self.play(B.to("l", 1, rate_func=linear), run_time=self.left("c1", "53", d=.5))
        def writing(m, c, v):
            sh = 6. * ease(0, 1, v["g"]) + 2 * v["w"]; lines(c, -3.6, .25, 6.0, 6.8, {3: v["w"]}, 1., sh); 0 < v["w"] < 1 and glow(c, -3.6 - 2.4 + 4.9 * ((v["w"] * 2) % 1), .25 + 2.72 - 3.10 - .42 * (v["w"] > .5), .6, GOLD, .9)
            o = v["t"]; W1.draw(c, .1, 3.15, 1.15, o, left=True); W2.draw(c, .1, 2.2, 1.15, o, left=True, room=6.5); u = v["l"]; N96.draw(c, 5.75, -1.0, 1., clip(4 * u - 2.5)); lamps(c, 2.35, -1.0, 4.2, 96, u, max(.0, clip(3 * o)), seed=4)
        C = Painted(writing, g=.35, w=0., l=0., t=1.); self.until(self.T["d1"] - .25); self.swap([B], [C], t=.4); self.play(C.to("g", 1, rate_func=linear), run_time=2.2); self.on("d1", "write", d=-.2); self.play(C.to("w", 1, rate_func=linear), run_time=1.0); self.on("d1", "turned", d=-.2); self.play(C.to("l", 1, rate_func=linear), run_time=1.0)
        # ---- how the people and things are connected
        NM = [Word(q, 43, PENCIL) for q in ("the captain", "her brother", "a letter", "the island", "a debt", "the old ship", "the storm")]; XY = np.array([(np.cos(a_) * 5.0, np.sin(a_) * 2.95) for a_ in np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, 7, endpoint=False)]); PR = [(i, j) for i in range(7) for j in range(i + 1, 7)]; PR = [PR[k] for k in np.random.default_rng(2).permutation(21)]; X350 = Word("350 times as much", 84)
        def web(m, c, v):
            t = m.time; f = v["fl"]; o = 1 - .8 * ease(0, .5, f); XX = XY + .06 * np.c_[np.sin(t + np.arange(7)), np.cos(1.2 * t + np.arange(7))]
            for k, (i, j) in enumerate(PR):
                u = clip(v["n"] * 22 - k)
                if u > .01: stroke(c, [XX[i], XX[i] + (XX[j] - XX[i]) * u], .05, WARM, .75 * o)
            for k, (i, j) in enumerate(PR): u = clip(v["n"] * 22 - k - .6); q = (XX[i] + XX[j]) / 2; u > .01 and slip(c, *q, .55 * u, .74 * u, o, k, 4, .2 * np.sin(k))
            for w, (x, y) in zip(NM, XX): paint_tile(c, w, x, y, None, 1.0, clip(6 * v["in"]) * o, 1., "#8C6A45", PAPER)
            if f > .01:
                N = int(350 * f ** 1.6)
                for k in range(N): x, y = ((k * 97) % 350 % 25 - 12) * .60, ((k * 97) % 350 // 25 - 6.5) * .60; r = RND[k]; slip(c, x + .12 * (r[0] - .5), y + .1 * (r[1] - .5), .50, .66, 1., k % 40, 4, .25 * (r[2] - .5))
                b = ease(.75, 1, f); box(c, 0, 0, 11.4, 2.3, .3, BG, .92 * b, INK, .05) if b > .01 else None; X350.draw(c, 0, 0, 1.2, b, room=10.4)
        D = Painted(web, n=0., fl=0., **{"in": .45}); self.until(self.T["e1"] - .3); self.swap([C, ci], [D], t=.45); ci = src("Yang et al. 2024"); self.play(D.to("in", 1), run_time=.5); self.on("e1", "right", d=-.3); self.play(FadeIn(ci), D.to("n", 1, rate_func=linear), run_time=self.left("e1", "until", d=0.)); self.play(D.to("fl", 1, rate_func=linear), run_time=1.4)
        B4 = Bars([(["before"], 39), (["trained on", "the texts"], 38), (["on 350 times", "as much"], 56), (["untrained,", "with a search"], 60)], -4.9, 3.27, -2.0, 3.0, 2.0, 68, 88, 35)
        def four(m, c, v): B4.draw(c, (v["g"], v["g"], v["h"], v["s"]), 1., {2: GOLD, 3: WARM}) ; u = v["gap"]; Y = B4.base + 60 * B4.k; u > .01 and dashed(c, [(3.95, Y), (3.95 - 1.25 * u, Y)], .06, WARM)
        E = Painted(four, g=0., h=0., s=0., gap=0.); self.on("e1", "got", d=-.5); self.swap([D], [E], t=.35); self.play(E.to("g", 1), run_time=.4); self.play(E.to("h", 1), run_time=.7); self.on("f1", "short", d=-.5); self.play(E.to("s", 1), run_time=.6); self.play(E.to("gap", 1), run_time=.4)
        # ---- Monday
        RF = Page("Refunds", ["Goods may be returned", "within thirty days of", "delivery. The full price", "goes to the card you", "paid with."], 6.45, 5.35, 45, .76, 50); RF2 = Page("Refunds", ["Goods may be returned", "within twenty-one days of", "delivery. The full price", "goes to the card you", "paid with."], 6.45, 5.35, 45, .76, 50); TO = Word("twenty-one", 45, PENCIL, "SEMIBOLD"); MO = Word("Monday", 60, "#C9A266"); TH = Word("thirty", 30, INK); sp = [q for q in RF2.spots() if q[2] == "twenty-one"][0]
        def monday(m, c, v):
            t = m.time; u = v["tw"]; g = smooth(0, 1, v["pg"]); x = mix(0, -3.55, smooth(0, 1, u))[()]; k = mix(1.18, 1.02, u)[()]; y = .3 + 8 * (1 - g)
            if u > .01:
                X = 3.7 + 8 * (1 - smooth(0, 1, u)); tower(c, m.px, .8 * t, X, -3.5, 5.6, 7.2, 1., None, 1., 7)
                for i in range(26): r = RND[100 + i]; s = -1 if i % 2 else 1; X_ = X + s * (1.0 + .95 * r[0] + .12); Y_ = -3.15 + 6.5 * ((i // 2 + .5) / 13); TH.draw(c, X_ + .10 * np.sin(t + i), Y_, .9, (.45 + .55 * max(0, np.sin(1.5 * t + 6 * r[2]))) * v["th"])
            q = v["new"]; land = q > .97; (RF2 if land else RF).draw(c, x, y, k, 1., -.01, {(1, 1): 1. if land else v["hot"]})
            if .01 < q and not land: h = smooth(0, 1, q); c.save(); c.translate(x + sp[3] * k + 2.5 * (1 - h), y + sp[4] * k + 2.4 * (1 - h)); c.rotate(.12 * (1 - h) - .01); box(c, 0, 0, sp[5] * k + .16, .54 * k, .07, "#F2C94C", clip(3 * q)); TO.draw(c, 0, 0, k * RF2.q, clip(3 * q)); c.restore()
        W = Wall(w1=1., page=0., strip=0., dark=.75); M = Painted(monday, layer=-4, pg=0., hot=0., new=0., tw=0., th=0.); tg = tag(); self.on("f1", "monday", d=-.55); self.swap([E, ci], [W, M, tg], t=.4); self.play(M.to("pg", 1), run_time=.6); self.on("f1", "30", d=-.2); self.play(M.to("hot", 1), run_time=.3); self.on("f1", "21", d=-.4); self.play(M.to("new", 1), run_time=.5); self.on("f1", "how", d=-.5); self.play(W.to("a", 0), M.to("tw", 1), run_time=.7); self.play(M.to("th", 1), run_time=.5); self.close(END)
