"""14.5, scene 6: the shelf of rejected geniuses, and the pile behind it."""
from kit import *

T = dict(a1=0.4, b1=15.4, c1=29.0, d1=40.6, e1=48.4, f1=60.2, g1=80.5)
END = 85.5
MUSIC = [(0, .5), (28, .4), (34, .15), (40, .9), (56, .6), (78, .4)]


class Vault(S):
    T, sid = T, "s06_vault"
    def construct(self):
        light("lamp")
        s0 = tag(); TOP, BOT = Word("turned away", 50, CREAM), Word("celebrated", 50, CREAM); FAM = [(-4.25, RIND[5], U_DISTIL, 1), (0, RIND[1], U_MAP, 2), (4.25, RIND[2], U_SHAM, 3)]
        def famous(m, c, v):
            t = m.time; c.save(); z = 1.0 + .005 * t; c.scale(z, z); soft(m, c, 0, -.8, .1, 1.25); ledge(c, -1.75, TOP); [(glow(c, x, .35, 3.6, "#FFF3C4", .55 + .2 * np.sin(1.4 * t + x)), wheel(c, x, .33 + .04 * np.sin(1.3 * t + x), 1.80, col, -1, .02 * np.sin(t + x), u, seed=sd)) for x, col, u, sd in FAM]; [lamp(c, x, 4.9, .8, .06 * np.sin(1.1 * t + x), 1, .5) for x in (-2.2, 2.2)]; c.restore()
        A = Painted(famous); self.add(A)
        RJ, GS = [Word("rejected", 64)], Word("a good sign?", 64, CREAM)
        def one(m, c, v):
            t = m.time; soft(m, c, .04, 1.0, 0, 1.35, -2.0); glow(c, 0, .5, 5, "#FFF6D0", .5); q = ease(0, 1, v["l"]); wheel(c, 0, .55 + .05 * np.sin(1.2 * t), 2.55, RIND[6], turn=.10 * np.sin(.9 * t), seed=8); paperlabel(c, RJ, 0, lerp(6, .5, q), 1.45, -.06 + .5 * (1 - q) + .012 * np.sin(1.3 * t), clip(3 * q)); sign(c, GS, 0, -2.85, v["g"], 1, pad=.8)
        B = Painted(one, l=0., g=0.); self.on("a1", "so", d=-.3); self.swap([A], [B]); self.on("a1", "rejected", 2, d=-.4); self.play(B.to("l", 1), run_time=.5); self.on("a1", "good", d=-.3); self.play(B.to("g", 1), run_time=.3)

        def leave(m, c, v): t = m.time; q = v["q"]; cellar(m, c); q < .99 and jury(c, 3.85 + 9 * q * q, .6 + .12 * abs(np.sin(9 * q)), 1.02, JR, t + 1, look=.8 * (q > .01)); jury(c, -3.85 + 3.6 * ease(.5, 1, q), .6, 1.02, JL, t); table(m, c); [wheel(c, x, -1.02, .74, RIND[i], turn=.05 * np.sin(t + i), seed=i) for i, x in enumerate(np.linspace(-6, 6, 7))]
        C = Painted(leave, q=0.); self.on("b1", d=-.35); self.swap([B], [C, s0]); self.on("b1", "send", d=-.1); self.play(C.to("q", 1), run_time=2.2)
        PL = [(x - 3.45, y + .12) for x, y in grid(36, 6, 1.12, 0, 1.10)]; HOME = [i for i in range(36) if not TRAY[i][2]]; GI = [n for n, i in enumerate(HOME) if TRAY[i][0] == 6]; GOT = [i for i in range(36) if TRAY[i][2]]; assert len(HOME) == 26 and len(GI) == 2 and len(GOT) == 10; col = lambda i: RIND[(i * 7 + i // 6) % 10]
        W = [Word(x, 60, CREAM) for x in ("36 cheeses", "6 are sixes", "10 ribbons", "4 on sixes", "26 sent home", "2 are sixes")]
        SLOT = []; row = 0
        while len(SLOT) < 26: k_ = max(1, 7 - row); SLOT += [(-1.05 + (j + .5 * row) * .37, 1.12 + .32 * row) for j in range(k_)]; row += 1
        def tray(m, c, v):
            t = m.time; plank(m, c, .04); box(c, -3.45, .02, 7.0, 6.95, .25, "#A8683B"); box(c, -3.45, .02, 6.8, 6.75, .2, "#C98A54"); h = v["h"]; ck, cx, cy = 1.45, 3.95 + 9 * ease(0, 1, v["go"]), -3.05; n_in = [n for n in range(26) if clip(2.6 * h - 1.6 * n / 26) >= 1]
            if v["c"] > .01: X = lerp(12, cx, ease(0, 1, v["c"])) if v["go"] < .01 else cx; cart(c, X, cy, ck, t, [col(HOME[n]) for n in n_in], -3 * X, [n for n in GI if n in n_in])
            for i, (x, y) in enumerate(PL):
                q, _, rb = TRAY[i]; g = v["s"] * (q == 6); r = .50
                if not rb:
                    n = HOME.index(i); u = clip(2.6 * h - 1.6 * n / 26)
                    if u >= 1: continue
                    e = ease(0, 1, u); x1, y1 = cx + ck * SLOT[n][0], cy + ck * SLOT[n][1]; x, y, r = lerp(x, x1, e), lerp(y, y1, e) + 1.6 * np.sin(PI * e), lerp(.50, .29, e)
                k = 1 + .08 * np.sin(4 * t) * (v["r4"] > .5 and rb and q == 6); opened(c, x, y, r * k, col(i), q, 1, gold=g); rb and ribbon(c, x + .30, y - .16, .36 * k, MOSS, clip(11 * v["r"] - GOT.index(i)))
            [sign(c, W[j], 3.75, Y, clip(v[a]) * (1 - clip(v[b])), 1.0, pad=.75) for j, Y, a, b in ((0, 2.9, "w0", "x0"), (1, 1.5, "s", "x0"), (2, 2.9, "r", "x1"), (3, 1.5, "r4", "x1"), (4, 2.9, "x1", "zz"), (5, 1.5, "z", "zz"))]
        D = Painted(tray, s=0., r=0., r4=0., h=0., c=0., go=0., w0=1., x0=0., x1=0., z=0., zz=0.); self.on("b1", "take", d=-.2); self.swap([C], [D]); self.on("b1", "six", d=-.1); self.play(D.to("s", 1), run_time=.4); self.on("b1", "gives", d=-.2); self.play(D.to("x0", 1), run_time=.25); self.play(D.to("r", 1), run_time=1.0); self.on("b1", "four", d=-.1); self.play(D.to("r4", 1), run_time=.3); self.on("b1", "so", d=-.3); self.play(D.to("x1", 1), D.to("c", 1), run_time=.5); self.play(D.to("h", 1), D.to("z", 1), run_time=1.9)

        LOAD = [col(i) for i in HOME]; ASK = Word("Is it a six?", 60, CREAM)
        def go(m, c, v):
            t = m.time; q = v["q"]; z = lerp(1.25, 3.6, ease(0, 1, q)); c.save(); c.scale(z, z); c.translate(0, lerp(.1, 1.15, ease(0, 1, q))); cellar(m, c); k = lerp(.62, .30, q); X = lerp(-1.3, 0, q); Y = lerp(-3.0, -1.95, q); cart(c, X + .9 * k, Y, k, t, LOAD, -9 * q, GI); girl(c, X - 1.75 * k, Y + 3.4 * k * .85, k * .85, t, 1); c.restore(); rect(c, 0, 0, 16, 9.4, "#1E0D14", .80 * ease(.45, 1, q))
        E = Painted(go, q=0.); self.on("c1", d=-.35); self.swap([D], [E]); self.play(E.to("q", 1), run_time=3.0, rate_func=linear)
        W13, W6, WA, WB = Word("1 in 13", 120, CREAM), Word("1 in 6", 64, CREAM), [Word(x, 40, CREAM) for x in ("before", "judging")], [Word(x, 40, CREAM) for x in ("sent", "home")]; WBE = Word("before: 1 in 6", 56, CREAM); W13s = Word("1 in 13", 64, CREAM)
        def deep(m, c, v):
            t = m.time; li = v["li"]; z = lerp(1.22, 1.0, ease(0, 1, li)) + .004 * t; vault(m, c, li, v["lit"], z)
            q = v["ca"]; q > .01 and (glow(c, .1, -2.0, 1.9 + .10 * np.sin(5 * t), "#FFD88A", .45 * (1 - li)), cart(c, .75, -3.25, .50, t, LOAD, 0, GI), girl(c, -.95, -1.62, .46, t))
            li < .999 and lamp(c, lerp(-.35, 0, li), lerp(1.0, 7.0, ease(0, 1, li)), lerp(.5, 1.3, li), .5 * np.sin(3.2 * t) * (li > .01) * (1 - li) + .04 * np.sin(t), 1, 3.1 if li < .01 else lerp(3.1, 1.6, li)) if li > .01 else None
            sign(c, ASK, 0, 2.6, v["as_"], 1, pad=.8); sign(c, W13, 0, 2.75, v["b"] * (1 - v["p"]), .95, pad=.8); sign(c, WBE, 0, 1.22, v["bf"] * (1 - v["p"]), .9, pad=.7)
            q = ease(0, 1, v["p"])
            if q > .01: box(c, 0, .1, 7.4, 6.6, .25, NIGHT, .90 * q); line(c, [(-3.1, -1.75), (3.1, -1.75)], .05, CREAM, q); H = 23.; [(bar(c, x, -1.75, 1.9, H * f * u, q), w.draw(c, x, -1.75 + H * f * u + .50, .95, u), [l.draw(c, x, -2.15 - .50 * j, .92, q) for j, l in enumerate(ls)]) for x, f, u, w, ls in ((-1.7, 1 / 6, v["b6"], W6, WA), (1.7, 1 / 13, v["b13"], W13s, WB))]
        F = Painted(deep, li=0., lit=0., ca=1., as_=0., b=0., bf=0., p=0., b6=0., b13=0.); self.until(self.T["c1"] + 3.0); self.swap([E], [F]); self.play(F.to("as_", 1), run_time=.4); self.until(self.T["d1"] - 3.7); self.play(F.to("li", 1), F.to("as_", 0), run_time=3.2); self.on("d1", "one", d=-.2); self.play(F.to("lit", 1), F.to("b", 1), run_time=.8, rate_func=linear); self.on("d1", "judging", d=0); self.play(F.to("bf", 1), run_time=.35); self.on("d1", "being", d=0); self.play(F.to("p", 1), F.to("b6", 1), run_time=.5); self.play(F.to("b13", 1), run_time=.6)

        big_ = [j for j in LIT if j < len(VAULT) and VAULT[j][2] > .30 and abs(VAULT[j][0]) < 6.6 and -3.6 < VAULT[j][1] < 2.6][:5]; PLACE = [(-4.0, 2.62, *FAM[0][1:]), (0, 2.62, *FAM[1][1:]), (4.0, 2.62, *FAM[2][1:]), (-2.3, -1.72, RIND[3], U_STEPS, 4), (2.3, -1.72, RIND[8], U_ABC, 5)]
        def names(m, c, v):
            t = m.time; go_ = [clip(3 * v["u"] - i) for i in range(3)] + [clip(2 * v["w"] - i) for i in range(2)]; vault(m, c, 1, 1 - .0 * v["u"], 1.0 + .003 * t, gone={big_[i] for i in range(5) if go_[i] > .02}); d = v["d"]
            for Y, q, w in ((1.02, d, TOP), (-3.32, v["d2"], BOT)): q > .01 and (c.save(), c.translate(-15 * (1 - ease(0, 1, q)), 0), ledge(c, Y, w, 1., -6.35 if Y > 0 else -.95), c.restore())
            for i, (x, y, k, u, sd) in enumerate(PLACE):
                q = go_[i]
                if q > .02: e = ease(0, 1, q); x0, y0, r0 = spot(big_[i]); wheel(c, lerp(x0, x, e), lerp(y0, y, e) + .9 * np.sin(PI * e), lerp(r0, 1.27, e), k, 1 if e < .5 else -1, 6.283 * (1 - e) if e < 1 else .02 * np.sin(t + i), u, seed=sd, shine=1.0 - .55 * e)
        G = Painted(names, u=0., w=0., d=0., d2=0.); self.on("e1", d=-.4); self.swap([F], [G]); self.on("e1", "only", d=-.2); self.play(G.to("d", 1), run_time=.6); self.play(G.to("u", 1), run_time=2.6, rate_func=linear); self.on("e1", "filled", d=-.5); self.play(G.to("d2", 1), run_time=.5); self.play(G.to("w", 1), run_time=1.5, rate_func=linear)

        CIT = [3, 1, 6, 2, 9, 1, 4]; WC = Word("how often was each one cited?", 54, CREAM); SL = np.random.default_rng(4).uniform(-1, 1, (60, 2))
        def slips(m, c, v):
            t = m.time; soft(m, c, .06, .9, .2, 1.3); ledge(c, -2.3); n = 0
            for i, k in enumerate(CIT):
                x = -5.7 + 1.9 * i; wheel(c, x, -1.18, .80, RIND[(i * 3 + 1) % 10], seed=i)
                for j in range(k): n += 1; q = clip(12 * v["q"] - 1.2 * j); q > .01 and rect(c, x + .06 + .10 * SL[n, 0], lerp(5, -.16 + .30 * j, q * q) - .04, 1.25, .25, "#3A1A12", .3); q > .01 and (rect(c, x + .10 * SL[n, 0], lerp(5, -.16 + .30 * j, q * q), 1.25, .25, "#FFF8E4"), line(c, [(x - .4 + .10 * SL[n, 0], lerp(5, -.16 + .30 * j, q * q)), (x + .3 + .10 * SL[n, 0], lerp(5, -.16 + .30 * j, q * q))], .04, "#CDB996"))
            sign(c, WC, 0, 3.25, v["w"], 1, pad=.75)
        K = Painted(slips, q=0., w=0.); s1 = src("Cortes & Lawrence, 2021"); self.on("f1", d=-.4); self.swap([G], [K]); self.on("f1", "looked", d=-.4); self.play(K.to("w", 1), K.to("q", 1), run_time=2.2, rate_func=linear)
        r = np.random.default_rng(7); xa = r.normal(.25, .13, 160).clip(-.05, .62); ya = r.normal(0, .55, 160).clip(-1.3, 1.3); xb = r.normal(0, .55, 260).clip(-1.4, 1.4); yb = (.62 * xb + r.normal(0, .42, 260)).clip(-1.25, 1.5); CL = [[("turned down", 0), ("got in", 1)]]; NM = [Word("turned down", 54, CREAM), Word("got in", 54, CREAM)]; AX = [Word("score", 40, CREAM), Word("citations", 40, CREAM)]
        def dots(k):
            def f(c): [(disc(c, 1.65 * x, 1.45 * y, .085, "#FFF3D8", .85), disc(c, 1.65 * x - .02, 1.45 * y + .02, .04, "#FFFFFF", .9)) for x, y in (zip(xb, yb) if k == 0 else zip(xa, ya))]
            return f
        def clouds(m, c, v):
            t = m.time; wall(m, c, .10)
            for k, X in ((0, 3.45), (1, -3.45)):
                q = ease(0, 1, v[f"c{k}"])
                if q < .01: continue
                c.save(); c.translate(X if k == 0 else X * ease(0, 1, v["c0"]), 0); box(c, 0, .2, 6.5, 6.6, .25, "#4A2216", .82 * q); line(c, [(-2.7, -1.95), (2.8, -1.95)], .05, CREAM, q); line(c, [(-2.7, -1.95), (-2.7, 2.3)], .05, CREAM, q); poly(c, [(3.0, -1.95), (2.75, -1.83), (2.75, -2.07)], CREAM, q); poly(c, [(-2.7, 2.5), (-2.82, 2.25), (-2.58, 2.25)], CREAM, q); AX[0].draw(c, 1.9, -2.45, .95, q); c.save(); c.translate(-2.98, 1.1); c.rotate(PI / 2); AX[1].draw(c, 0, 0, .92, q); c.restore(); NM[k].draw(c, .2, 3.0, .95, q)
                c.save(); c.translate(.1, .10 + .03 * np.sin(1.2 * t + k)); c.scale(q, q); lay(m, c, still(m, f"dots{k}", dots(k), .8), q); c.restore(); u = v[f"l{k}"]; u > .01 and line(c, [(-2.1 if k == 0 else -1.2, -1.15 if k == 0 else .12), (lerp(-2.1, 2.3, u) if k == 0 else lerp(-1.2, 2.2, u), lerp(-1.15, 1.5, u) if k == 0 else .12)], .12, "#FFC24F"); k == 1 and v["br"] > .01 and box(c, .1 + 1.65 * .27, .10, 1.55, 4.1, .3, None, v["br"], "#FFC24F", .08); c.restore()
        H = Painted(clouds, c0=0., c1=1., l0=0., l1=0., br=0.); s2 = tag("sketch of the direction, not the data"); self.on("f1", "among", d=-.35); self.remove(s0); self.swap([K], [H, s1, s2]) if False else self.swap([K, s0], [H, s1, s2]); self.on("f1", "told", d=-.2); self.play(H.to("l1", 1), run_time=.9); self.on("f1", "turned", d=-.3); self.play(H.to("c0", 1), run_time=.6); self.on("f1", "lower", d=0); self.play(H.to("l0", 1), run_time=1.6); self.on("f1", "similar", d=-.3); self.play(H.to("br", 1), run_time=.5)
        def last(m, c, v):
            t = m.time; soft(m, c, .10, -.4, .1, 1.2, -2.6); form(c, 0, .37, 1.12, .006 * np.sin(t), v["a_"], v["b_"], 0, 1); q = v["a_"]; pencil(c, -5.5 + .5 * q - 6 * ease(.7, 1, q) + .1 * np.sin(2 * t), 1.25 + .4 * np.sin(7 * q) + 1.0 * (q >= 1) * 0, 1.35, MOSS); q = v["b_"]; pencil(c, -5.5 + .5 * q - 6 * ease(.7, 1, q) + .1 * np.sin(2 * t + 1), -1.2 + .4 * np.sin(7 * q), 1.35, PLUM)
        L = Painted(last, a_=0., b_=0.); self.on("g1", d=-.35); s3 = src("Cortes & Lawrence, 2021"); self.swap([H, s1, s2], [L, s3]); self.on("g1", "two", d=-.2); self.play(L.to("a_", 1), run_time=.7); self.on("g1", "often", d=-.3); self.play(L.to("b_", 1), run_time=.8); self.close(END)
