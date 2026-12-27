"""14.3, scene 6: a knot in the string tames the runaway, and a stronger wind doesn't help."""
from kit import *

T = dict(a1=0.3, b1=18.6, c1=25.3, d1=44.1, e1=55.3)
END = 69.3
MUSIC = [(0, .5), (17, .4), (24, .6), (43, .8), (54, .9)]


class Knot(S):
    T, sid = T, "s06_knot"
    def construct(self):
        BG_ = [Word(q, 100, CREAM) for q in ("100 ×", "9 ×", "?")]; SB = [Word(q, 48, CREAM) for q in ("spending on AI", "finished work", "progress")]; JO = Word("January to October 2026", 46, "#4A2A22")
        def piles(m, c, v):
            """A hundred coins, nine finished kites, and nobody knows how much progress."""
            t = m.time; c.save(); z = 1 + .002 * t; c.scale(z, z); barn(m, c, 1.0, window=False, at_=(1.55, 3.0))
            for i in range(100):
                f = clip(v["aa"] * 112 - i); q, p = divmod(i, 10); X, Y = -6.35 + .47 * p, -1.95 + .40 * q
                if f > .01: Y += 2.2 * (1 - f); c.save(); c.translate(X, Y); c.scale(1, .86); disc(c, .02, -.04, .21, "#5A3418", f); disc(c, 0, 0, .205, "#B8742E", f); disc(c, 0, .01, .165, "#D9A05A", f); c.restore()
            for i in range(9): f = clip(v["b"] * 10 - i); X, Y = .05 + 1.25 * (i % 3), 1.55 - 1.45 * (i // 3); kite(c, X, Y + .8 * (1 - f), .50, ("green", "pale", "dark")[(i + i // 3) % 3], t + i, 0, f, 0, tail=.3)
            q = v["c"]; q > .01 and [disc(c, 5.2, .15, 1.5 - .25 * i, ("#A8742E", "#FBF1DA")[i % 2], q) for i in range(2)]; u = PI * .5 + .9 * np.sin(1.7 * t) + .3 * np.sin(4.1 * t); q > .01 and (line(c, [(5.2, .15), (5.2 + .95 * np.cos(u), .15 + .95 * np.sin(u))], .11, "#4A2A22", q), disc(c, 5.2, .15, .15, "#8A5A24", q))
            for i, X in enumerate((-4.25, 1.3, 5.2)): a = v[("aa", "b", "c")[i]]; box(c, X, -3.05, (5.0, 4.3, 3.0)[i], 1.75, .2, NIGHT, .92 * a); BG_[i].draw(c, X, -2.68, .8, a); SB[i].draw(c, X, -3.52, .82, a)
            note(c, JO, -4.1, 2.95, .66, v["aa"], .01, pad=.5); c.restore()
        A = Painted(piles, aa=0., b=0., c=0.); s1 = src("Anthropic, 21 Dec 2026, its own count").move_to([6.55, 3.52, 0], aligned_edge=RIGHT)
        CO = Word("written by AI: nearly all of it", 54, CREAM)
        def code(m, c, v):
            t = m.time; barn(m, c, 1.0, window=False, at_=(6.1, 3.0)); [program(c, -4.6 + 4.6 * i, .75 + .25 * np.sin(.8 * t + i), 1.02, int(t * 5 + i), .6, 1, .02 * (i - 1)) for i in range(3)]; [hand(c, -5.3 + 4.6 * i + .7 * ((t * 1.7 + .3 * i) % 1) * 2, .1 + .06 * np.sin(30 * t + i), .8, tool="pencil", sleeve="#C99A4A", skin="#D9A448") for i in range(3)]; sign(c, CO, 0, -3.0, v["w"], .95, pad=.8)
        Z = Painted(code, w=0.); self.add(Z); self.on("a1", "nearly", d=-.3); self.play(Z.to("w", 1), run_time=.3); self.show(s1); self.on("a1", "spending", d=-.7); self.swap([Z], [A]); self.on("a1", "spending", d=-.3); self.play(A.to("aa", 1, rate_func=linear), run_time=1.8); self.on("a1", "finished", d=-.2); self.play(A.to("b", 1, rate_func=linear), run_time=.9); self.on("a1", "progress", d=-.4); self.play(A.to("c", 1), run_time=.4)
        def chalk(m, c, v):
            t = m.time; z = 1.01 + .006 * t; c.save(); c.scale(z, z); barn(m, c, 1.0, window=False, at_=None); glow(c, 0, .6, 9, "#FFC978", .22)
            for s_ in (-1, 1):                  # lamplight and a few kites on their hooks at both edges
                lamp(c, 5.85 * s_, 2.55, t + s_, .95); line(c, [(5.85 * s_ - .9, 1.45), (5.85 * s_ + .9, 1.45)], .12, "#4A2A26")
                for q in range(2): Y = .75 - 1.75 * q; line(c, [(5.85 * s_, 1.45 if q == 0 else -.25), (5.85 * s_, Y + .3)], .03, "#3A2226"); kite(c, 5.85 * s_, Y, .52, ("green", "dark", "pale", "green")[q + (s_ + 1)], t + q + s_, 0, 1, 0, tail=.3)
            [(w.draw(c, .05, 2.05 - 1.17 * i - .06, .98, .55 * clip(v["n"] * 4 - i), "#2A1218"), w.draw(c, 0, 2.05 - 1.17 * i, .98, clip(v["n"] * 4 - i))) for i, w in enumerate(QUOTE)]
            for i in range(30): u = U[i]; disc(c, -6 + 12 * u[0], (2 + 5 * u[1] - .5 * t) % 7 - 3.5, .02, "#F6E7CC", .5)
            c.restore()
        B = Painted(chalk, n=0.); s2 = src("METR's interview notes, Anthropic, 2026"); self.on("b1", d=-.2); self.swap([A, s1], [B, s2]); self.on("b1", "now", d=-.3); self.play(B.to("n", 1, rate_func=linear), run_time=self.left("c1", d=-1.3))
        def pause(m, c, v):
            """The kite has doubled its height, the string has run out, and she kneels to tie on the next length."""
            t = m.time; field(m, c, 1.3, 5.6, .7, 1.05, wind=1.); X, Y = 1.6 + .12 * np.sin(3 * t), .9 + 1.0 * v["h"] + .12 * np.sin(4 * t); string(c, -3.1, -1.7, X, Y, .9); kite(c, X, Y, 1.35, "dark", t, -.15 + .06 * np.sin(4 * t)); child(c, -4.2, -3.75, 1.75, t, KIDS[2], (.6, 1.15)); [line(c, [(-5.2 + .28 * i + .09 * np.cos(w), -3.5 + .12 * np.sin(w)) for w in np.linspace(0, 12, 40)], .05, "#C99A6A") for i in range(-1, 3)]
        C = Painted(pause, h=0.); tg = tag().move_to([6.55, -3.52, 0], aligned_edge=RIGHT); self.on("c1", d=-.3); self.swap([B, s2], [C, tg]); self.play(C.to("h", 1), run_time=2.4)
        WT = [Word("waiting for an experiment", 58, CREAM)]; TW = Word("2 min", 66, "#4A2A22")
        def tie(m, c, v):
            """Close by: two hands, two ends of string, and a clock."""
            t = m.time; k = v["k"]; field(m, c, 1.25, None, 0, 1.5, 0, .9, .3); shade(c, .10); f = ease(0, 1, k); j = .05 * np.sin(9 * t) * (k > .98)
            lx, rx = lerp(-2.4, -.85, f), lerp(1.7, .15, f); gap = 1 - f
            line(c, [(-8, -2.2), (-5, -1.2 + j), (lx, .1 + j)], .26, "#8A5A3C"); line(c, [(-8, -2.2), (-5, -1.2 + j), (lx, .1 + j)], .12, "#E3B071"); line(c, [(8, 3.0), (4.5, 1.9 - j), (rx, .3)], .26, "#8A5A3C"); line(c, [(8, 3.0), (4.5, 1.9 - j), (rx, .3)], .12, "#E3B071")
            cx, cy = -.35, .2; ph = np.linspace(0, 2 * PI * clip(1.4 * k), 90); K = [(cx + lerp(1.55, .62, f) * np.sin(2 * q + .4), cy + lerp(1.15, .50, f) * np.sin(3 * q)) for q in ph]
            if len(K) > 2 and k > .02: line(c, K, .28, "#8A5A3C"); line(c, K, .13, "#F0C98A")
            hand(c, 1.15 + 1.2 * gap, -.15 - .3 * gap, 1.7, 0, "#EDBB92", "#8A5566"); c.save(); c.scale(-1, 1); hand(c, 1.95 + 1.0 * gap, -.55 - .3 * gap, 1.7, 0, "#EDBB92", "#8A5566"); c.restore()
            q = v["w"]
            if q > .01:
                cl = v["cl"] % 1.0001; disc(c, 5.0, 2.0 + .1, 1.28, "#A8742E", q); disc(c, 5.0, 2.1, 1.12, "#FBF1DA", q); c.new_path(); c.move_to(5, 2.1); c.arc_negative(5, 2.1, 1.12, PI / 2, PI / 2 - 2 * PI * cl); c.close_path(); ink(c, "#E3B071", q); c.fill(); TW.draw(c, 5.0, 2.1, .8, q); sign(c, WT[0], -2.3, 3.05, q, .85, pad=.75)
        D = Painted(tie, k=0., w=0., cl=0.); self.on("c1", "string", d=-.2); self.swap([C], [D], t=.35); self.play(D.to("k", .7, rate_func=linear), run_time=self.left("c1", "waiting", d=-.2)); self.play(D.to("w", 1), run_time=.3); self.play(D.to("cl", 1, rate_func=linear), D.to("k", 1), run_time=self.left("c1", "blows", d=0))
        LBL = [Word(q, 44, CREAM) for q in ("start", "2 ×", "4 ×", "8 ×", "16 ×", "32 ×", "64 ×")]; EA = Word("each rung: doubled", 50, "#4A242C"); K2 = Word("2", 40, "#4A2A22")
        def ladder(c, V, a=1., n=7):
            for i in range(n): y = V.y(i); line(c, [(-5.0, y), (6.9, y)], .035, "#8A5A3C", .5 * a); sign(c, LBL[i], -6.0, y, a, .85, pad=.42)
        def steps(c, V, t, wind, kind, w, a=1.):
            P = climb(V, t, wind); ribbon(c, P, kind, w, a); now = 0.
            for n in range(12):                 # the knots, on the ladder
                s_ = now + 5 / 2 ** n / wind; e = min(t, s_ + KN)
                if e <= s_: break
                y = V.y(n + 1)
                if y > 4.3: break
                line(c, [(V.x(s_), y), (V.x(e), y)], w + .14, "#5A3418", a); line(c, [(V.x(s_), y), (V.x(e), y)], w + .04, "#F0C98A", a); [disc(c, V.x(q), y, w * .95, "#C9713F", a) for q in (s_, e)]; now = s_ + KN
            return P[-1]
        def wait(m, c, v):
            t = m.time; field(m, c, 1.5, 5.8, 1.0, 1.05, wind=1.); child(c, -5.6, -3.7, 1.5, t, KIDS[2], (.6, 1.15)); X, Y = .2 + 3.6 * v["u"] + .1 * np.sin(3 * t), .7 + .25 * np.sin(1.4 * t); string(c, -4.7, -2.0, X, Y); kite(c, X, Y, 1.6, "dark", t, -.12 + .09 * np.sin(3.2 * t)); bale(c, 4.8, -2.9, 1.5)
        W_ = Painted(wait, u=0.); self.on("c1", "what", 2, d=-.4) if False else self.on("c1", "dark", d=-.8); self.swap([D], [W_]); self.play(W_.to("u", 1, rate_func=linear), run_time=self.left("d1", d=-.35))
        def staircase(m, c, v):
            t = m.time; g = v["m"]; V = View(-4.9, .66, -2.35, .97); field(m, c, 1.65 + .01 * g, 6.0, 1.4, 1.02, wind=.8); ladder(c, V); X = V.x(10); ribbon(c, [(V.x(u), V.y(np.log2(high(2, u)))) for u in np.linspace(0, 9.93, 200)], "gold", .10, .45); bales(c, V, 15, .95, 1, -3.12, 5); x, y = steps(c, V, g, 1, "dark", .15); kite(c, x + .1, y + .25, .8, "dark", t, -.1, tail=.45); note(c, EA, 4.3, -1.5, .72, v["l"], .01, pad=.5)
        E = Painted(staircase, m=0., l=0.); t2 = tag(); self.swap([W_, tg], [E, t2]); self.play(E.to("m", 11.5, rate_func=linear), E.to("l", 1, rate_func=squish_rate_func(smooth, 0, .2)), run_time=self.left("d1", "no", d=0)); self.play(E.to("m", 17.2, rate_func=linear), run_time=self.left("e1", d=-.3))
        TX = Word("wind × 10", 66, CREAM)
        def blow(m, c, v):
            t = m.time; field(m, c, 1.75, 5.6, 1.3, 1.1, wind=3.0 * v["p"] + .5); z = v["p"]; bellows(c, -1.6, -1.2, 1.55, t, z, 9); kite(c, 4.3 + .4 * np.sin(7 * t) * z, 1.6 + .3 * np.sin(9 * t) * z, 1.35, "dark", 3 * t, -.55 * z, tail=.8); child(c, 2.0, -3.75, 1.35, t, KIDS[2], (.6, 1.45)); string(c, 2.8, -1.8, 4.3, 1.6); sign(c, TX, -3.6, 2.7, v["w"], 1)
        F = Painted(blow, p=.2, w=0.); self.on("e1", d=-.25); self.swap([E], [F]); self.play(F.to("p", 1), run_time=.6); self.on("e1", "10", d=-.1); self.play(F.to("w", 1), run_time=.3)
        NW, TW2 = Word("same wind as before", 46, CREAM), Word("ten times the wind", 46, CREAM); M2 = Word("2 min", 40, "#4A2A22")
        def both(m, c, v):
            t = m.time; g = v["m"]; V = View(-4.9, .73, -2.35, .97); field(m, c, 1.85, 6.0, 1.6, 1.02, wind=1.6); ladder(c, V); bales(c, V, 15, .95, 1, -3.12, 5); steps(c, V, 15.6, 1, "dark", .11, .75); x, y = steps(c, V, g, 10, "dark", .17); y < 4.5 and kite(c, x + .1, y + .3, .85, "dark", 2 * t, -.25, tail=.45)
            a = v["s"]; sign(c, NW, 4.0, -.95, a, .82, pad=.6); sign(c, TW2, -2.3, 2.95, a, .82, pad=.6)
            for i in range(3): b = clip(v["b"] * 3 - i); n = i + 1; s_ = sum(.5 / 2 ** q for q in range(n)) + 2 * (n - 1); b > .01 and V.y(n) < 3.2 and M2.draw(c, V.x(s_ + 1) - .06, V.y(n) + .40, .95, b)
        G = Painted(both, m=0., s=0., b=0.); self.on("e1", "head", d=-.5); self.swap([F], [G]); self.play(G.to("m", 6, rate_func=linear), run_time=1.0); self.play(G.to("s", 1), G.to("m", 8.95, rate_func=linear), run_time=.8); self.on("e1", "each", d=-.2); self.play(G.to("b", 1, rate_func=linear), run_time=1.8)
        def think(m, c, v):
            t = m.time; field(m, c, 1.9, 5.6, 1.5, 1.05 + .01 * t, wind=1.8); 
            for i in range(3): X = -5.0 + 3.9 * i; Y = .9 + .3 * np.sin(2.6 * t + i); string(c, X + .8, -1.75, X + 1.7, Y); kite(c, X + 1.7, Y, 1.1, ("green", "pale", "dark")[i], 1.5 * t + i, -.25 + .1 * np.sin(3 * t + i)); child(c, X, -3.75, 1.45, t + i, KIDS[i], (.55, 1.38))
            disc(c, 5.7, -1.0, .95, "#A8742E"); disc(c, 5.7, -1.0, .82, "#FBF1DA"); u = PI / 2 - .9 * t; line(c, [(5.7, -1), (5.7 + .62 * np.cos(u), -1 + .62 * np.sin(u))], .08, "#4A2A22"); line(c, [(5.7, -1.95), (5.7, -3.6)], .16, "#6E4230"); sign(c, WT[0], -2.3, 3.1, 1, .85, pad=.75)
        H = Painted(think); self.on("e1", "waiting", d=-.5); self.swap([G], [H]); self.close(END)
