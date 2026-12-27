"""14.3, scene 3: three kites, one equation, and a mast at minute ten. The shot to remember."""
from kit import *

T = dict(a1=0.3, a2=12.2, b1=16.9, c1=28.2, d1=46.8, e1=62.4, f1=73.9, g1=81.9)
END = 95.4
MUSIC = [(0, .5), (26, .4), (45, .6), (62, .8), (67, 1.), (80, .5)]


class Kites(S):
    T, sid = T, "s03_kites"
    def construct(self):
        GD, TM = Word("how good the tool is", 50, CREAM), Word("time", 50, CREAM); FAST, SLOW = Word("hard wind", 46, "#4A2A22"), Word("hardly any", 46, "#4A2A22")
        def walk(m, c, v):
            t = m.time; V = View(-4.9, 1.0, -3.0, 1.12); g = v["m"]; field(m, c, .75 + .02 * t, 5.2, -.15 + .03 * t, 1.01, wind=.45 + .8 * v["w"]); line(c, [(-5.7, -3.3), (-5.7, lerp(-3.3, 2.95, v["h"]))], .20, "#6E4230"); line(c, [(-5.75, -3.3), (-5.75, lerp(-3.3, 2.95, v["h"]))], .05, "#D79C62")
            for i in range(1, 6): v["h"] > i / 6 and line(c, [(-5.95, -3.0 + 1.12 * i), (-5.45, -3.0 + 1.12 * i)], .07, "#F3E3BE")
            bales(c, V, 10, .95, clip(2 * v["tm"]), -2.9); x, y = flown(c, V, "pale", g, t, .8, .15); string(c, x - .75, -1.75, x, y); child(c, x - 1.35, -3.5, 1.12, t, KIDS[1], (.55, 1.55), v["go"])
            signpost(c, GD, -3.05, 3.05, 3.05, v["h"]); signpost(c, TM, 5.6, -2.9, -1.55, v["tm"])
            if v["w"] > .01:                    # the same gust, low and high
                a = v["w"]
                for i in range(18): h = i / 17; u = (t * (.15 + 1.2 * h * h) + 3 * U[i][0]) % 1; X = -5 + 11 * u; L = .25 + 2.2 * h * h; line(c, [(X, -2.2 + 4.6 * h), (X + L, -2.2 + 4.6 * h + .06 * np.sin(5 * t + i))], .05, "#FFFBEA", a * np.sin(PI * u))
                kite(c, 1.3 + .4 * np.sin(1.2 * t), 2.0 + .3 * np.sin(1.7 * t), .8, "pale", 2 * t, -.3, a * .95); arrow(c, 2.4, 2.0, 2.4 + 2.6 * a, 2.0, .16, "#5F8B4C", a); arrow(c, x + .95, y, x + .95 + .75 * a, y, .16, "#5F8B4C", a)
        A = Painted(walk, h=0., tm=0., m=0., go=1., w=0.); tg = tag().move_to([6.55, -3.52, 0], aligned_edge=RIGHT); self.add(A, tg); A.set(m=.05); self.play(A.to("m", 1.6, rate_func=linear), run_time=self.left("a1", "height", d=-.1)); self.play(A.to("h", 1), A.to("m", 2.1, rate_func=linear), run_time=.6); self.on("a1", "right", d=-.5); self.play(A.to("tm", 1), run_time=.4); self.play(A.to("m", 4.4, rate_func=linear), run_time=self.left("a1", "higher")); self.play(A.to("w", 1), A.to("m", 4.7), run_time=.7); self.play(A.to("m", 5.6, rate_func=linear), run_time=self.left("b1", d=-.3))
        def bramble(m, c, v):
            """Blackberries on a frosty hedge: the low ones go first."""
            t = m.time; field(m, c, 1.2, 5.6, .8, 1.35, 0, 1.0); r = np.random.default_rng(6)
            for i, P in enumerate(STEM):
                line(c, P, .11, "#6B3B3C"); line(c, [(x - .02, y + .02) for x, y in P], .03, "#C98A7E", .8)
                for j in range(3, 23, 2): x, y = P[j]; s = r.uniform(.22, .42); turn = r.uniform(0, 6) + .06 * np.sin(1.4 * t + j); c.save(); c.translate(x, y); c.rotate(turn); c.scale(s, s); fillbez_(c, ("#7E8F55", "#A8663F", "#5F7F55", "#C98A4A")[int(r.integers(4))]); c.restore()
            for i, (x, y) in enumerate(BERRY):
                f = clip(v["n"] * LOW - i) if i < LOW else 0.; X, Y = (x, y) if f < .01 else (lerp(x, -5.6, f), lerp(y, -3.3, f)); berry(c, X, Y + .02 * np.sin(2 * t + i), .30, 1 - ease(.9, 1, f))
            i = min(int(v["n"] * LOW), LOW - 1); hx, hy = BERRY[i]; hi = v["hi"]; hx, hy = lerp(hx, 2.9, hi), lerp(hy, 1.15 + .18 * np.sin(5 * t), hi); hand(c, hx + .15, hy - .2, 1.35, .15 * hi, "#9A6646", "#7E9468")
            hi > .3 and line(c, [(2.95, 1.55), (3.1, 2.55)], .05, "#FFFBEA", hi)
            box(c, -5.6, -3.5, 2.3, 1.3, .2, "#A0683E", 1, "#5E3828", .06); [line(c, [(-6.65, -3.1 - .25 * q), (-4.55, -3.1 - .25 * q)], .05, "#D79C62") for q in range(4)]; [berry(c, -6.4 + .42 * (q % 5), -2.85 + .22 * (q // 5), .22) for q in range(int(v["n"] * 9))]
        STEM = [[(-7.6 + 1.05 * i + .5 * np.sin(2 * u + i) + (1.5 * u * u if i % 2 else -1.0 * u * u), -4.4 + u * (5.0 + 2.2 * np.sin(i * 1.7) ** 2)) for u in np.linspace(0, 1, 24)] for i in range(15)]
        BERRY = [STEM[i][5 + i % 3] for i in range(3, 12)] + [(x + q * .24, y + .18 - .16 * abs(q)) for x, y in (P[-1] for P in STEM) for q in (-1, 0, 1)]; LOW = 9
        def fillbez_(c, col): ink(c, col); c.move_to(0, 0); c.curve_to(.3, .55, .9, .5, 1.25, 0); c.curve_to(.9, -.5, .3, -.55, 0, 0); c.fill(); line(c, [(.05, 0), (1.1, 0)], .05, "#F3E6D2", .6)
        def berry(c, x, y, s, a=1.): [disc(c, x + s * .34 * np.cos(q * 1.05), y + s * .34 * np.sin(q * 1.05), s * .36, "#3A2038", a) for q in range(6)]; disc(c, x, y, s * .36, "#4E2C48", a); [disc(c, x + s * .3 * np.cos(q * 1.05) - .04 * s, y + s * .3 * np.sin(q * 1.05) + .1 * s, s * .09, "#F3DDE6", .8 * a) for q in range(6)]
        B = Painted(bramble, n=0., hi=0.); self.on("b1", d=-.2); self.swap([A], [B]); self.play(B.to("n", 1, rate_func=linear), run_time=self.left("b1", "whats", d=-.1)); self.play(B.to("hi", 1), run_time=.6)
        EQ = [Word(q, z, "#4A242C") for q, z in (("speed of the climb", 84), ("=  height", 118), ("power", 72))]
        def formula(m, c, v):
            t = m.time; field(m, c, 1.25, 4.9, .85, 1.02 + .006 * t, wind=.9); y = lerp(-1.6, .6, ease(0, 5, t)); string(c, -5.2, -1.9, -4.6, y); child(c, -5.8, -3.55, 1.2, t, KIDS[1], (.5, 1.5)); kite(c, -4.5, y + .4, 1.0, "pale", t)
            EQ[0].draw(c, 1.7, 2.35, .92); EQ[1].draw(c, .55, .55); a = v["p"]; a > .01 and (box(c, 5.05, 1.35, 3.0, 1.05, .2, "#F2C15A", a, "#A86E14", .05), EQ[2].draw(c, 5.05, 1.35, .95, a))
        D = Painted(formula, p=0.); self.on("b1", "number", d=-.4); self.swap([B], [D]); self.on("b1", "power", d=-.3); self.play(D.to("p", 1), run_time=.3)
        PN = [Word(q, 50, CREAM) for q in ("power 1", "power ½", "power 2")]; XN = [Word(q, 74, "#4A242C") for q in ("2 ×", "1.4 ×", "4 ×")]
        def twins(m, c, v):
            """Each kite at height one and, paler, at height two. The arrows are to scale."""
            t = m.time; field(m, c, 1.3, None, 0, 1.03, wind=.5); lo, hi = -1.15, 1.45
            for y, col in ((lo, .55), (hi, .55)): line(c, [(-7, y - .75), (7, y - .75)], .03, "#8A5A3C", col)
            for i, (n, f) in enumerate((("pale", 2.), ("green", 2 ** .5), ("dark", 4.))):
                X = (-5.95, -1.5, 3.45)[i]; a = v[("aa", "b", "c")[i]]
                kite(c, X, lo, .72, n, t + i, 0, 1, tail=.55); sign(c, PN[i], X + .55, -2.72, 1, .90, pad=.7)
                if a < .01: continue
                kite(c, X, hi, .72, n, t + i + 2, 0, a, tail=.55); s = .62; g = lerp(1, f, ease(.3, 1, a)); arrow(c, X + 1.35, lo - .3, X + 1.35, lo - .3 + s, .20, KC[n][2], a); arrow(c, X + 1.35, hi - .7, X + 1.35, hi - .7 + s * g, .20, KC[n][2], a); XN[i].draw(c, X + 2.6, hi - .15, .84, clip(2 * a - 1), room=1.5)
        E = Painted(twins, aa=0., b=0., c=0.); self.on("c1", d=-.35); self.swap([D], [E]); self.play(E.to("aa", 1), run_time=1.0); self.on("c1", "green", d=-.2); self.play(E.to("b", 1), run_time=1.0); self.on("c1", "dark", d=-.2); self.play(E.to("c", 1), run_time=1.0)
        def ready(m, c, v):
            t = m.time; z = 1.0 + .012 * t; field(m, c, 1.0 + .02 * t, 5.0, .2 + .05 * t, 1.02, wind=.7); c.save(); c.translate(0, -3); c.scale(z, z); c.translate(0, 3)
            for i, n in enumerate(("green", "pale", "dark")): X = -5.0 + 3.8 * i; Y = .9 + .22 * np.sin(1.3 * t + 2 * i); string(c, X + .75, -1.35, X + 1.25, Y); kite(c, X + 1.25, Y, 1.25, n, t + i, .1 * np.sin(1.1 * t + i), tail=.7); child(c, X, -3.75, 1.6, t, KIDS[i], (.5, 1.5))
            c.restore()
        F = Painted(ready); self.on("c1", "think", d=-.6); self.swap([E], [F])
        PL = [Word(q, 44, "#4A2A22") for q in ("5", "2½", "1¼")]; X2 = [Word(q, 44, CREAM) for q in ("2", "4", "8", "16")]; ONE = Word("start", 40, CREAM)
        def plank(c, V, t, y=-3.62, h=.52):
            box(c, (V.x(0) + V.x(10)) / 2 + .04, y - .05, 10 * V.dx + .2, h + .14, .06, "#3A1E22", .6); box(c, (V.x(0) + V.x(10)) / 2, y, 10 * V.dx + .1, h + .06, .04, "#8A5A3C"); a = 0.
            for i in range(9):
                b = a + 5 / 2 ** i; e = min(t, b)
                if e > a + .001: w = (e - a) * V.dx; box(c, V.x((a + e) / 2), y, max(.02, w - .05), h, .04, ("#E3B071", "#D98B5F")[i % 2]); i < 3 and t >= b - .01 and PL[i].draw(c, V.x((a + b) / 2), y)
                a = b
        def flight(m, c, v):
            t = m.time; g = v["m"]; hh = high(2, min(g, 9.6)); s = min(1.42, 5.9 / hh); V = View(-4.35, 1.08, -2.95, s); field(m, c, 1.1 + .04 * g, 5.7, .5 + .04 * g, 1.01, wind=.6)
            for i, h in enumerate((1, 2, 4, 8, 16)):
                y = V.y(h); q = clip((1.42 * 9 / h - (0)) and 1) * clip((3.1 - y) * 4) * (1 if h <= 2 else ease(h * .45, h * .8, hh)); line(c, [(-4.6, y), (6.9, y)], .035, "#8A5A3C", .55 * q); q > .02 and (h == 1 or s * h / 2 > .55 or h == 2) and sign(c, ONE if h == 1 else X2[i - 1], -5.55, y, q * (ease(.75, 1.0, s) if h == 1 else 1), .95 if s * h > .9 else .7, pad=.5)
            bales(c, V, 10, .80, 1, -3.02, hot=g); three(c, V, g, t, .62, .15); plank(c, V, g)
        G = Painted(flight, m=0.); tg2 = tag().move_to([-6.55, 3.52, 0], aligned_edge=LEFT); self.on("d1", d=-.35); self.swap([F, tg], [G, tg2]); self.play(G.to("m", 4.6, rate_func=linear), run_time=self.left("d1", "five", d=.0)); self.play(G.to("m", 5, rate_func=rush_from), run_time=.8); self.on("d1", "again", d=.1); self.play(G.to("m", 7.5, rate_func=linear), run_time=self.left("d1", "half", d=.5)); self.on("d1", "next", d=0.); self.play(G.to("m", 8.75, rate_func=linear), run_time=1.6); self.on("d1", "half", 3); self.play(G.to("m", 9.375, rate_func=linear), run_time=1.0)
        TEN = Word("10", 90, "#4A242C")
        def close_up(m, c, v):
            """Nearer and nearer to the end of the plank. What's left always looks the same."""
            t = m.time; u = v["u"]; n = int(u); f = u - n; field(m, c, 1.5, 5.7, .9, 1.4, 0, 1.6); k = 2. ** f; R, L0 = 5.9, 11.6; box(c, 0, -.42, 18, 2.9, .05, "#8A5A3C"); rect(c, 0, .95, 18, .12, "#D79C62"); right = R
            for i in range(-2, 9):
                a, b = R - L0 * k / 2 ** i, R - L0 * k / 2 ** (i + 1); pop = clip((u + 1.9 - (i + n)) * 2.2)
                if b < -9 or pop <= 0 or i + n < 0: continue
                box(c, (a + b) / 2, -.42 + 1.6 * (1 - pop), b - a - .07, 2.55, .08, ("#E3B071", "#D98B5F")[(i + n) % 2], pop); W = LEN[min(i + n, 5)] if i + n >= 0 else None; W and b - a > 1.0 and W.draw(c, max((a + b) / 2, a + .5), -.42, min(1, (b - a) / (W.w + .35)), pop)
            line(c, [(R, -2.3), (R, 1.75)], .10, "#4A242C"); TEN.draw(c, R, 2.35)
        LEN = [Word(q, 96, "#4A2A22") for q in ("5", "2½", "1¼", "⅝", "5/16", "5/32")]
        H = Painted(close_up, u=-.9); self.on("e1", d=-.2); self.swap([G], [H]); self.play(H.to("u", 4.2, rate_func=linear), run_time=self.left("e1", "minutes", d=.9))
        INF = Word("∞", 150, "#4A242C")
        def mast(m, c, v):
            """The shot to remember: the ribbon turns to gold and stands up out of the frame."""
            t = m.time; u = v["u"]; z = v["z"]; V = View(-4.9, lerp(1.08, .98, z), -2.95, lerp(lerp(.37, .20, u), .30, z)); G_ = ease(.25, .7, u); field(m, c, lerp(1.35, 2, u), 5.95, .9 + .5 * u, 1.02 + .02 * u, wind=.7 + .8 * u); bales(c, V, 10, .80, 1, -3.02, hot=10 if u > .4 else None); g = lerp(9.375, 9.995, ease(0, .55, u)); X = V.x(10)
            for n in ("green", "pale"): flown(c, V, n, 10.0, t, .8, .17)
            pts = V.path(lambda q: high(2, q), g, 300); top = pts[-1][1]
            if G_ > .01: glow(c, X, 1.5, 6.5, "#FFE9A0", .75 * G_); line(c, [(X - .02, -1), (X - .02, 5)], .9, "#FFE08A", .28 * G_); line(c, [(X - .02, -.5), (X - .02, 5)], .45, "#FFF3C0", .4 * G_)
            ribbon(c, pts, "dark", .20, 1 - G_ if G_ < .99 else 0.); G_ > .01 and ribbon(c, pts, "gold", .20 + .06 * G_, G_); top < 5 and kite(c, *pts[-1], .8, "dark", t, -.1, tail=.7)
            if G_ > .3:
                for j in range(26): q = (U[j][0] + .22 * t * (1 + U[j][1])) % 1; sparkle(c, X + .55 * (U[j][2] - .5), -1.5 + 6 * q, .10 + .12 * U[j][3], G_ * np.sin(PI * q), "#FFF8DC")
            [child(c, -1.3 - 1.7 * i, -3.78, 1.35, t, KIDS[2 - i], (.35, 1.75), 0) for i in range(3)]; a = v["inf"]
            if a > .01: disc(c, X - 1.75, 3.05, .78, "#FBEFD6", .92 * a); INF.draw(c, X - 1.75, 3.05, .62, a)
        J = Painted(mast, u=0., z=0., inf=0.); self.swap([H], [J], t=.5); self.play(J.to("u", 1, rate_func=smooth), run_time=5.0); self.on("f1", "infinitely", d=-.2); self.play(J.to("inf", 1), run_time=.4); self.on("f1", "course", d=-.6); self.play(J.to("z", 1), run_time=self.left("g1", d=-.5))
        SV, EI = [Word("7 min", 44, "#4A2A22") for _ in range(4)], [Word(q, 44, "#F4F6E4") for q in ("8 min", "12 min")]
        def rungs(m, c, v):
            t = m.time; V = View(-5.6, .415, -2.75, .335); g = v["m"]; field(m, c, 1.8, 5.6, 1.6, 1.02, wind=.7); bales(c, V, 30, .95, 1, -3.14, 5); X = V.x(10); ribbon(c, V.path(lambda q: high(2, q), 9.99, 300), "gold", .13, .40)
            for n in ("green", "pale"): ribbon(c, V.path(lambda q: high(POW[n], q), g), n, .17); y = V.y(high(POW[n], g)); kite(c, V.x(g), y, .72, n, t, -.1, tail=.6)
            for i in range(4):
                t0, t1 = 6.9315 * i, 6.9315 * (i + 1); a = clip((g - t1) * 1.5 + .2)
                if a > .01: h = 2. ** (i + 1); disc(c, V.x(t1), V.y(h), .15, "#8A5A3C", a); x, y = (V.x(t0) + V.x(t1)) / 2, V.y(h) + (.75 if i < 3 else .1); note(c, SV[i], x - (.35 if i > 1 else 0), max(y, -.55 + .62 * i), .82, a, pad=.4)
            for i, (t0, t1) in enumerate(((0, 8.284), (8.284, 20.))):
                a = clip((v["g"] * 2 - i) * 1.5); a > .01 and (disc(c, V.x(t1), V.y(2. ** (i + 1)), .15, "#2F4A2B", a), sign_green(c, EI[i], V.x((t0 + t1) / 2) + .3, -2.52, a))
        def sign_green(c, w, x, y, a): box(c, x, y, w.w * .82 + .36, .55, .12, "#5F8B4C", a, "#2F4A2B", .04); w.draw(c, x, y, .82, a)
        K = Painted(rungs, m=1., g=0.); self.swap([J, tg2], [K, tg2]) if False else self.swap([J], [K]); self.play(K.to("m", 28.6, rate_func=linear), run_time=self.left("g1", "exponential", d=-.1)); self.on("g1", "green", d=0); self.play(K.to("g", 1), run_time=2.6); self.close(END)
