"""13.2, scene 2: round a height, then round what's left over."""
from kit import *

T = dict(a1=0.4, b1=12.8, c1=18.8, d1=30.9, e1=46.1, f1=59.3, g1=74.2)
END = 78.6
MUSIC = [(0, .4), (18, .3), (42, .5), (46, .3), (58, .5), (71.5, .1), (74, .8)]


class Leftovers(S):
    T, sid = T, "s02_leftovers"
    def construct(self):
        # ---- a row of heights
        import kit; RAW = kit._pad[4, WIN + 29400:WIN + 29400 + 1200]; RAW = RAW / abs(RAW).max(); PER = [Word("24,000 heights", 66, CREAM), Word("for every second", 50, LAMP)]
        def beads(m, c, v):
            t = m.time; pane(m, c, .2, 1.05); z = ease(0, 1, v["z"]); n = np.exp(lerp(np.log(864), np.log(84), z)); s = 40 * t + 560 * z; d = 15.2 / n; i0 = int(s); idx = np.arange(i0, i0 + int(n) + 2); xs = -7.6 + (idx - s) * d; ys = .9 + 1.75 * np.interp(idx % 1100, np.arange(1200), RAW); f = clip(z * 2.2 - 1.2); line(c, list(zip(xs, ys)), lerp(.21, .05, z) * 1.3, NAVY, .8); line(c, list(zip(xs, ys)), lerp(.21, .05, z), CORDS[3])
            if f > .01:
                for x, y in zip(xs, ys): line(c, [(x, .9), (x, y)], .05, NAVY, .35 * f); disc(c, x, y, .125 * f, NAVY); disc(c, x, y, .10 * f, CORDS[3]); disc(c, x - .03, y + .03, .035 * f, "#FFFFFF")
            u = v["n"]; u > .01 and (sign(c, PER[0], 0, -2.55, u), None)
        P = Painted(beads, z=0., n=0.); self.add(P); self.on("a1", "row", d=-.5); self.play(P.to("z", 1), run_time=1.5); self.on("a1", "24", d=-.1); self.play(P.to("n", 1), run_time=.4)
        # ---- listening: pieces go in as they are
        LS, SP = Word("listening", 56, CREAM), Word("speaking", 56, CREAM); r_ = np.random.default_rng(3); QM = Word("?", 120, PENCIL)
        def bit(c, i, x, y, s=1.5):
            """One tile of a little painted picture."""
            c.save(); c.rectangle(x - s / 2, y - s / 2, s, s); c.clip(); gx, gy = i % 4, (i // 4) % 3; c.translate(x - (gx - 1.5) * s, y + (gy - 1) * s); fade(c, 0, 1.2, 8, 3, [(0, "#8E7DB0", 1), (1, "#EFC3BC", 1)]); rect(c, 0, -1.4, 8, 2.8, "#F0EAF5"); cottage(c, .3, -1.35, 1.35, "#A65F62"); pine(c, -2.1, -1.4, 1.1, None); pine(c, 2.4, -1.2, .9, None); c.restore(); box(c, x, y, s, s, .04, None, 1, "#E9C99A", .06)
        def listen(m, c, v):
            t = m.time; board(m, c, 0, 0, tail=1); s = v["s"]
            for i in range(14):
                x = 3.6 - 1.75 * i + v["g"]
                if x < 3.7 and x > -9 and s < 1: k = clip((3.8 - x) * 1.4); y1, y2 = lerp(.35, 1.75, k), lerp(-.15, -1.45, k); card(c, i, x, y1 - .15, 1.5, 1.5, 1 - s, k=.35 + .65 * k); v["im"] > .01 and (c.push_group(), bit(c, i, x, y2, .5 + 1.0 * k), c.pop_group_to_source(), c.paint_with_alpha(clip(v["im"] * (1 - s))))
            box(c, 6.6, -2.2, .55, 2.2, .1, "#4A2A20"); horn(c, 5.0, .1, 1.02, t); w = LS if s < .5 else SP; sign(c, w, 0, 3.35, abs(2 * s - 1))
        A = Painted(listen, g=0., im=0., s=0.); self.on("a1", "if", d=-.3); self.swap([P], [A]); self.play(A.to("g", 4.0, rate_func=linear), run_time=self.left("a1", "tiles", d=-.5)); self.play(A.to("g", 7.5, rate_func=linear), A.to("im", 1, rate_func=squish_rate_func(smooth, 0, .2)), run_time=self.left("b1", d=-.1))
        # ---- speaking: the next piece has to be guessed
        NO = [Word("no two alike", 58, CREAM), Word("a list", 58, GOLD)]
        def speak(m, c, v):
            t = m.time; board(m, c, 0, 0, tail=1); sign(c, SP, 0, 3.35, v["k"] * clip(1 - 2 * v["n"])); 
            for i in range(4): card(c, i, -6.05 + 2.55 * i - .0, 1.2, 2.3, 2.1, 1, .02 * np.sin(t + i))
            q = v["q"]; x = 4.15; paper(c, x, 1.2, 2.3, 2.1, q, .03 * np.sin(2.2 * t)); QM.draw(c, x, 1.2, .7, q * (1 - v["o"])); o = v["o"]
            if o > .01: j = int(v["o"] * 13) % 9; card(c, j, x, 1.2, 2.3, 2.1, 1, .02); card(c, (j + 4) % 9, x, 1.2, 2.3, 2.1, .0)
            l = v["l"]
            for i in range(5): f = ease(0, 1, clip(l * 2 - .2 * i)); f > .01 and (card(c, [3, 0, 7, 1, 5][i], -5.0 + 2.5 * i, -2.2 - 4 * (1 - f), 2.1, 1.7, 1, 0, "#8A5A2A"), box(c, -5.0 + 2.5 * i, -2.2 - 4 * (1 - f), 2.2, 1.8, .06, None, 1, "#E3B45E", .10))
            v["n"] > .5 and sign(c, NO[1], 0, 3.35, 2 * v["n"] - 1)
        B = Painted(speak, k=0., q=0., o=0., l=0., n=0.); self.until(self.T["b1"] - .15); self.swap([A], [B]); self.play(B.to("k", 1), run_time=.25); self.on("b1", "guess"); self.play(B.to("q", 1), run_time=.4); self.on("b1", "needs", d=-.2); self.play(B.to("l", 1), B.to("n", 1), run_time=1.0); self.play(B.to("o", 1, rate_func=linear), run_time=self.left("c1", d=-.25))
        # ---- one height, three lists
        V84, L16, L4 = Word("84", 84, CREAM), Word("16 too high", 54, "#FF8A92"), Word("4 too low", 54, "#FF8A92"); X = [-4.05, .35, 4.45]
        def lists(m, c, v):
            t = m.time; board(m, c, 0, 1, tail=1); o = v["o"]; sh = lerp(1.9, 0, o)
            for i, val in enumerate((84, -16, 4)):
                up = v[f"u{i}"]
                if up < .01: continue
                x = X[i] + sh; more = v["mo"] if i == 0 else 0
                strip(c, i, x, [100, -20, 4][i], v[f"c{i}"], 1, ease(0, 1, up))
                if more > .01:
                    for q in range(-14, 15): y = spot(0, q * 10); abs(y + .30) < 2.9 and q % 5 and hole(c, x, y, .11 * more)
                b = v[f"b{i}"]; y = spot(i, val); g = spot(i, v[f"p{i}"]); xb = x + 1.92
                if b > .01: line(c, [(x + .7, y), (xb, y)], .06, CREAM, .5 * b); abs(g - y) > .03 and (line(c, [(xb, y), (xb, g)], .30, WRONG, .30 * b), line(c, [(xb, y), (xb, g)], .15, WRONG, b)); disc(c, xb, y, .23, NAVY, b); disc(c, xb, y, .19, CREAM, b); plug(c, x + .12, g, 1.30, CORDS[i], b)
            a = v["v"]; a > .01 and (sign(c, V84, lerp(X[0] + sh + 4.2, X[0], o), lerp(spot(0, 84), 3.38, o), a, lerp(1.35, .56, o), pad=lerp(1.2, .55, o)), None)
            r1, r2 = v["r1"], v["r2"]; r1 > .01 and sign(c, L16, lerp(X[0] + sh + 4.6, X[1], o), lerp(-.75, 3.38, o), r1, lerp(1.2, .86, o), pad=lerp(1.1, .55, o)); r2 > .01 and sign(c, L4, X[2], 3.38, r2, .86, pad=.55)
        parts = [("100", CORDS[0]), ("\u2212 20", CORDS[1]), ("+ 4", "#B48BE0"), ("= 84", CREAM)]; EQ = [Word(s, 108, ManimColor(mix(k, "#FFFFFF", .25)).to_hex()) for s, k in parts]; wt = [w.w + .45 for w in EQ]; EQ = [(w, sum(wt[:j]) + wt[j] / 2 - sum(wt) / 2) for j, w in enumerate(EQ)]
        
        def total(m, c, v):
            """The sum, by itself, each part under the socket it came from."""
            t = m.time; board(m, c, 0, 1, tail=1); e = v["e"]; box(c, 0, -.55, 13.0, 2.2, .35, NIGHT, .93)
            for j, (w, xx) in enumerate(EQ):
                f = clip(e * 4 - j); w.draw(c, xx, -.55, .8 + .2 * ease(0, 1, f), a=f)
                if j < 3 and f > .01: hole(c, xx, 1.75, .42, f); plug(c, xx + .10, 1.75 + .04 * np.sin(2 * t + j), 1.35, CORDS[j], f)
        TOT = Painted(total, e=0.); C = Painted(lists, u0=0., u1=0., u2=0., c0=0., c1=0., c2=0., b0=0., b1=0., b2=0., p0=50., p1=0., p2=0., v=0., o=0., mo=0., r1=0., r2=0.); self.until(self.T["c1"] - .2); C.set(u0=.35); self.swap([B], [C]); self.play(C.to("u0", 1), run_time=.4); self.on("c1", "84", d=-.1); self.play(C.to("b0", 1), C.to("v", 1), run_time=.5); self.on("c1", "nearest", d=-.6); self.play(C.to("p0", 70), run_time=.4); self.on("c1", "100", d=-.2); self.play(C.to("p0", 100), C.to("c0", 1), run_time=.35); self.on("c1", "16"); self.play(C.to("r1", 1), run_time=.4)
        # ---- all along: every height of a stretch of the voice, rounded to that list
        ST = [Word("every height, rounded to the first list", 50, CREAM)]
        def stairs(m, c, v):
            t = m.time; pane(m, c, .2, 1.05); idx = np.arange(150) * 3 + int(12 * t); q = RAW[idx % 1100] * 100; xs = np.linspace(-7.6, 7.6, 150); r = np.clip(np.round(q / 50), -2, 2) * 50; n = max(2, int(150 * v["g"])); Y = lambda z: .9 + z * .0185
            for z in (-100, -50, 0, 50, 100): line(c, [(-7, Y(z)), (7, Y(z))], .03, "#FFFFFF", .35)
            for i in range(n): abs(q[i] - r[i]) > 2 and line(c, [(xs[i], Y(q[i])), (xs[i], Y(r[i]))], .05, WRONG, .85)
            rope(c, xs[:n], Y(r[:n]), .17, CORDS[0]); line(c, list(zip(xs, Y(q))), .06, "#FFFFFF", .95); sign(c, ST[0], 0, -2.9, v["w"])
        D = Painted(stairs, g=.03, w=0.); self.on("c1", "do", d=-.2); self.swap([C], [D]); self.play(D.to("g", 1), D.to("w", 1, rate_func=squish_rate_func(smooth, 0, .3)), run_time=1.6)
        self.until(self.T["d1"] - .25); C.set(a=0.); self.swap([D], [C]); self.on("d1", "list", d=-.3); self.play(C.to("mo", 1), run_time=.6); self.on("d1", "cheaper"); self.play(C.to("mo", 0), run_time=.4); self.on("d1", "mistake", d=-.4); self.play(C.to("o", 1), C.to("u1", 1), C.to("v", 1), run_time=.9); self.on("d1", "take", d=0); self.play(C.to("b1", 1), run_time=.4)
        self.on("d1", "which", nth=2, d=.2)
        for p in (10, -10, 0, -20, -10): self.play(C.to("p1", p), run_time=max(.4, (self.T["e1"] - .3 - self.t("d1", "which", nth=2, d=.2)) / 5 - .05))
        self.on("e1", "20", d=-.1); self.play(C.to("p1", -20), C.to("c1", 1), run_time=.35); self.on("e1", "4"); self.play(C.to("r2", 1), run_time=.35); self.on("e1", "third", d=-.3); self.play(C.to("u2", 1), run_time=.6); self.on("e1", "plus", d=-.5); self.play(C.to("b2", 1), run_time=.3); self.play(C.to("p2", 4), C.to("c2", 1), run_time=.4); self.on("e1", "arrived", d=-.55); TOT.set(e=.24); self.swap([C], [TOT]); self.play(TOT.to("e", 1), run_time=.9)
        # ---- what can be left over gets smaller
        M = [Word("the most that can be left over", 52, CREAM)]; MM = [Word(s, 60, "#FF8A92") for s in ("25", "5", "1")]; NN = [Word(s, 48, CREAM) for s in ("one list", "two lists", "three lists")]
        def less(m, c, v):
            board(m, c, .1, 2, tail=1); box(c, .1, -.45, 13.2, 5.4, .3, NIGHT, .62); sign(c, M[0], 0, 3.1, 1)
            for i, q in enumerate((25, 5, 1)):
                f = ease(0, 1, clip(v["n"] - i)); y = 1.25 - 1.75 * i; NN[i].draw(c, -4.7, y, a=f); w = 7.4 * q / 25; f > .01 and (glow(c, -2.6 + w * f / 2, y, .6 + w * .5, WRONG, .22), line(c, [(-2.6, y), (-2.6 + max(w * f, .05), y)], .42, WRONG), MM[i].draw(c, -2.6 + w * f + .95, y, a=f))
        L = Painted(less, n=0.); self.on("e1", "but", d=-.3); self.swap([TOT], [L]); self.play(L.to("n", 1), run_time=.6); self.on("e1", "most", d=.1); self.play(L.to("n", 2), run_time=.5); self.on("e1", "smaller", d=-.4); self.play(L.to("n", 3), run_time=.5)
        # ---- 125 heights, and three places
        N125 = Word("125", 120, CREAM); DH = Word("different heights", 54, LAMP); FIVE = [Word(s, 96, GOLD) for s in "515"]; NTH = [Word(s, 40, CREAM) for s in ("fifth", "first", "fifth")]; SB = Word("strawberry", 58, "#F5F5F5"); SN = Word("41236", 62, GOLD); QQ = Word("?", 130, CREAM)
        def many(m, c, v):
            board(m, c, .1, 2, tail=1); box(c, 0, .3, 13.4, 5.6, .3, NIGHT, .62); n = int(125 * v["n"]); [line(c, [(-6.4 + 12.8 * i / 124, -1.6), (-6.4 + 12.8 * i / 124, -1.6 + (1.5 if i % 25 == 12 else 1.0))], .055, mix(CORDS[(i // 25) % 3], "#FFFFFF", .35) if i != 104 or v["g"] < .1 else GOLD) for i in range(n)]; line(c, [(-6.6, -1.6), (6.6, -1.6)], .07, "#E3B45E"); N125.draw(c, 0, 2.3, a=clip(v["n"] * 3 - 2)); DH.draw(c, 0, 1.0, a=clip(v["n"] * 3 - 2))
        G = Painted(many, n=0., g=0.); self.on("f1", "with", d=-.3); self.swap([L], [G]); self.play(G.to("n", 1, rate_func=linear), run_time=self.left("f1", "125", d=.3))
        def fall(m, c, v):
            t = m.time; board(m, c, 0, 1, tail=1); f = v["f"]
            for i in range(3): strip(c, i, X[i], [100, -20, 4][i], 1, 1 - ease(0, 1, clip(f * 1.6 - .6))) if f < 1 else None
            for i in range(3):
                g = ease(0, 1, clip(v["d"] - i)); x0, y0 = X[i], spot(i, [100, -20, 4][i]); k = ease(0, 1, f); x = lerp(x0 + 1.55, -3.1 + 3.1 * i, k); y = lerp(y0, 1.15 + v["s"] * .75, k) + .05 * np.sin(2 * t + i); g > .01 and (tile(c, FIVE[i], x, y, (.62 + .68 * k) * (1.4 - .4 * g), g, 1), NTH[i].draw(c, x, y - 1.55, 1.15, a=clip(3 * k - 2) * clip(1 - 3 * v["s"])))
            q = v["q"]; q > .01 and QQ.draw(c, 0, -1.95, 1 + .06 * np.sin(3 * t), q * clip(1 - 3 * v["s"])); s = clip(2 * v["s"] - 1); s > .01 and (tile(c, SB, -2.2, -1.35, 1.15, s, 0, 4.4, 1.6), tile(c, SN, 2.9, -1.35, 1.15, s, 1, 3.2, 1.6))
        F = Painted(fall, d=0., f=0., q=0., s=0.); self.on("f1", "ours", d=-.2); self.swap([G], [F]); 
        for i, w in enumerate(("5th", "1st", "5th")): self.on("f1", w, 1 + (i == 2), d=-.15); self.play(F.to("d", i + 1), run_time=.35)
        self.play(F.to("f", 1), run_time=.8); self.on("f1", "something", d=-.2); self.play(F.to("q", 1), run_time=.4); self.on("g1", "ended", d=-.2); self.play(F.to("s", 1), run_time=.6); self.close(END)
