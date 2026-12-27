"""14.3, scene 4: the power turned up slowly, and three kites at minute three."""
from kit import *

T = dict(a1=0.3, b1=13.3, c1=24.6, d1=36.6)
END = 46.8
MUSIC = [(0, .7), (12, .5), (24, .3), (37, .7)]


class Dial(S):
    T, sid = T, "s04_dial"
    def construct(self):
        TK = {q: Word(s, 50, "#4A2A22") for q, s in ((0., "0"), (.5, "½"), (1., "1"), (2., "2"))}; PW = Word("power", 46, CREAM); GN = [Word(f"gone at minute {n}", 50, "#4A2A22") for n in (100, 20, 10)]; FOR = Word("a minute somewhere out there", 46, "#4A2A22")
        def bigdial(c, x, y, r, p):
            line(c, [(x, -3.6), (x, y)], .30, "#6E4230"); disc(c, x + .08, y - .12, r * 1.12, "#3A1E22", .45); disc(c, x, y, r * 1.12, "#A8742E"); disc(c, x, y, r, "#FBF1DA"); ang = lambda q: PI * (1.16 - .66 * q)
            c.new_path(); c.arc(x, y, r * .97, ang(2.), ang(1.)); c.set_line_width(.13); ink(c, "#F2B632"); c.stroke(); c.new_path(); c.arc(x, y, r * .97, ang(1.), ang(0.)); ink(c, "#8DB56C"); c.stroke()
            for q in np.arange(0, 2.01, .1): u = ang(q); b = min(abs(q - w) for w in TK) < .01; line(c, [(x + r * (.76 if b else .83) * np.cos(u), y + r * (.76 if b else .83) * np.sin(u)), (x + r * .90 * np.cos(u), y + r * .90 * np.sin(u))], .06 if b else .03, "#6A4A3A")
            [w.draw(c, x + r * .57 * np.cos(ang(q)), y + r * .57 * np.sin(ang(q)), .85) for q, w in TK.items()]; u = ang(p); arrow(c, x - .25 * r * np.cos(u), y - .25 * r * np.sin(u), x + r * .40 * np.cos(u), y + r * .40 * np.sin(u), .13, "#4A2A22"); disc(c, x, y, .20, "#8A5A24"); sign(c, PW, x, y - r * 1.38, 1, .9, pad=.5)
        def turn(m, c, v):
            t = m.time; p = v["p"]; field(m, c, 1.5 + .4 * ease(1, 2, p), 5.8, 1.2, 1.02, wind=.5 + .6 * p); V = View(-3.3, .30, -2.75, .40); bales(c, V, 30, .90, 1, -2.88, 5); hot = ease(1.02, 1.12, p); end = 10 / (p - 1) if p > 1.001 else 1e9
            far = [(q, a) for q, a in ((.5, .30), (.75, .30), (1., .45), (1.5, .3), (2., .3)) if q < p - .06]; [ribbon(c, V.path(lambda u: high(q, u), min(34, 9.999 / (q - 1) if q > 1 else 34), 260), "green" if q < 1 else "pale" if q == 1 else "gold", .07, a) for q, a in far]
            pts = V.path(lambda u: high(p, u), min(35, end - 1e-3), 320); X = V.x(end)
            if hot > 0 and X < 8: glow(c, X, 1.4, 4.5, "#FFE9A0", .7 * hot); line(c, [(X, -1), (X, 5)], .7, "#FFE08A", .3 * hot)
            ribbon(c, pts, "green", .19, 1 - ease(.8, 1., p)); ribbon(c, pts, "pale", .19, ease(.8, 1., p) * (1 - hot)); ribbon(c, pts, "gold", .21, hot); p < 1.05 and kite(c, V.x(26 + 2 * np.sin(.9 * t)), min(V.y(high(p, 26 + 2 * np.sin(.9 * t))), 3.2), .9, "green" if p < .85 else "pale" if p < 1.03 else "dark", t, -.2, tail=.6)
            bigdial(c, -5.05, .6, 1.75, p); child(c, -6.45, -3.8, 1.05, t, KIDS[0], (.28, 1.85))
            for i, (lo, hi) in enumerate(((1.04, 1.25), (1.42, 1.6), (1.93, 2.1))):
                a = ease(lo, lo + .03, p) * (1 - ease(hi, hi + .05, p) * (i < 2)); a > .01 and note(c, GN[i], (3.3, 2.1, 3.6)[i], (2.9, 2.9, 2.9)[i], 1, a, -.02); i == 0 and arrow(c, 5.8, 1.9, 6.9, 1.9, .16, "#A86E14", a)
        A = Painted(turn, p=.5); tg = tag().move_to([6.55, -3.52, 0], aligned_edge=RIGHT); self.add(A, tg); self.on("a1", "turn", d=0); self.play(A.to("p", 1.0, rate_func=linear), run_time=self.left("a1", "past", d=0)); self.play(A.to("p", 1.1), run_time=.7); self.on("a1", "minute", d=.3); self.play(A.to("p", 1.5), run_time=1.5); self.on("a1", "gone", d=-.4); self.play(A.to("p", 2.), run_time=1.3)
        NF = [Word("what one equation does,", 56, "#4A2A22"), Word("not a forecast", 56, "#4A2A22")]; ARG = [Word(q, 52, c_) for q, c_ in (("slow down", CREAM), ("carry on", CREAM), ("explode", CREAM))]
        def argue(m, c, v):
            t = m.time; V = View(-5.9, 1.02, -2.95, 1.0); field(m, c, 1.9, 5.5, 1.5, 1.02, wind=.8); bales(c, V, 10, .80, 1, -2.92); glow(c, V.x(10), 1.6, 4, "#FFE9A0", .6 * v["c"])
            for i, n in enumerate(("green", "pale", "dark")): a = v[("aa", "b", "c")[i]]; pts = V.path(lambda q: high(POW[n], q), 11.5 if n != "dark" else 9.99, 260); ribbon(c, pts, "gold" if n == "dark" else n, .19); n != "dark" and kite(c, *pts[-1], .85, n, t, -.1, tail=.6)
            for i in range(3): sign(c, ARG[i], *((5.0, -1.75), (5.35, 1.6), (5.45, 3.1))[i], v[("aa", "b", "c")[i]], .92, pad=.7)
            note(c, NF, -2.95, 2.2 + .05 * np.sin(1.5 * t), .82, 1, .025 * np.sin(t))
        B = Painted(argue, aa=0., b=0., c=0.); tg2 = tag(); self.on("b1", d=-.2); self.swap([A, tg], [B, tg2]); self.on("b1", "slow", d=-.2); self.play(B.to("aa", 1), run_time=.3); self.on("b1", "carry", d=-.2); self.play(B.to("b", 1), run_time=.3); self.on("b1", "explode", d=-.3); self.play(B.to("c", 1), run_time=.3)
        M3 = Word("minute 3", 60, CREAM); HT = [high(p, 3) for p in (1., 2., .5)]; KD = ("pale", "dark", "green")
        def which(m, c, v):
            """The three heights are to scale with each other. The gusts are larger than the gaps, our choice."""
            t = m.time; q = v["back"]; g = v["gray"]; field(m, c, 1.15 - .15 * g, 5.4, .3, 1.05, wind=1.1); shade(c, .10 * g, "#F6E3CC"); z = 1 + .010 * t; c.save(); c.scale(z, z)
            for i in range(3):
                X = -4.4 + 4.4 * i; Y = .55 + 5.5 * (HT[i] - 1.36) + 1.15 * gust(t, i) * (1 - .8 * v["calm"]); string(c, X - .9, -3.4, X, Y); kite(c, X, Y, 1.35, "pale", 1.6 * t + i, .22 * gust(1.3 * t + 2, i), clip(1 - q), square=1 - g, skin="grey"); q > .01 and kite(c, X, Y, 1.35, KD[i], 1.6 * t + i, .22 * gust(1.3 * t + 2, i), q)
            for i in range(4): x = (4.5 * i + .5 * t) % 18 - 9; c.save(); c.translate(x, -1.9 + .3 * (i % 2)); c.scale(4.6, .9); glow(c, 0, 0, 1, "#FFF3E0", .60 * g); c.restore()
            c.restore(); sign(c, M3, 0, -3.25, 1, pad=.8)
        D = Painted(which, back=1., gray=0., calm=0.); self.on("c1", d=-.3); self.swap([B, tg2], [D, tg2 := tag()]); self.on("c1", "away", d=-.1); self.play(D.to("back", 0), D.to("gray", 1), run_time=1.2)
        self.on("d1", "tell"); self.play(D.to("back", 1), D.to("gray", 0), run_time=.6)
        def apart(m, c, v):
            t = m.time; g = v["m"]; V = View(-5.6, 1.08, -2.9, lerp(.62, .62, 0)); field(m, c, 1.7, 5.9, 1.2, 1.02, wind=.8); bales(c, V, 10, .80, 1, -2.92, hot=g); g > 9.9 and glow(c, V.x(10), 1.6, 4.5, "#FFE9A0", .7); three(c, V, g, t, .8, .18, runaway=float(g > 9.9)); X = V.x(3); a = v["b"]; line(c, [(X, -2.6), (X, .6)], .05, "#8A4A2E", a)
        E = Painted(apart, m=3., b=1.); self.on("d1", "worlds", d=-.5); self.swap([D], [E]); self.play(E.to("m", 9.99, rate_func=rush_into), run_time=1.0); self.on("d1", "point", d=-.5); self.play(E.to("m", 3), run_time=.45)
        GS, DF = Word("the gusts", 54, CREAM), Word("the difference", 54, CREAM)
        def compare(m, c, v):
            t = m.time; field(m, c, 1.2, 5.4, .4, 1.05, wind=1.2); y0 = -2.0           # both blocks on one line and to one scale, 2.2 times that of the kites before
            for i in range(3): X = -5.9 + 1.55 * i; Y = 1.0 + 2.6 * (HT[i] - 1.36) + .75 * gust(t, i); string(c, X - .3, -2.6, X, Y, .6); kite(c, X, Y, .55, KD[i], 1.6 * t + i, .2 * gust(1.3 * t, i), tail=.55)
            line(c, [(-1.1, y0), (6.7, y0)], .08, "#4A242C", max(v["aa"], v["b"]))
            for X, h, w, a in ((.65, 2.3, GS, v["aa"]), (4.7, 5.5 * (HT[1] - HT[2]), DF, v["b"])): h *= 2.2 * a; a > .02 and (box(c, X, y0 + h / 2, 2.7, max(h, .05), .08, "#F2C15A" if w is GS else "#8A5566", 1, "#4A242C", .06), sign(c, w, X, y0 - .72, a, .78, pad=.6))
        F = Painted(compare, aa=0., b=0.); self.on("d1", "gusts", 2, d=-.4); self.swap([E], [F]); self.play(F.to("aa", 1), run_time=.4); self.on("d1", "difference", d=-.3); self.play(F.to("b", 1), run_time=.4); self.close(END)
