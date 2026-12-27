"""9.3, scene 1: the page with the same words is the wrong page."""
from kit import *

T = dict(a1=0.6, b1=10.7, b2=17.0, c1=23.4, d1=27.2, d2=34.2, e1=41.1)
END = 52.0
MUSIC = [(0, .5), (9, .35), (20, 0), (24, .4), (38, .6)]
Q = "How do I get my money back?".split()


class Badge(S):
    T, sid = T, "s01_badge"
    def construct(self):
        QT = [Word(w, 56) for w in Q]; WD = [w.w + .46 for w in QT]; TOT = sum(WD) + .12 * 6; K0 = 13.3 / TOT; XS = [-TOT / 2 + sum(WD[:i]) + .12 * i + WD[i] / 2 for i in range(7)]
        A = Page("Lost badge", ["How do I get my", "badge back? Ask at", "the front desk, and", "bring some ID."], 6.6, 4.7, 45, .76, 50); B = Page("Refunds", ["Goods may be returned", "within thirty days of", "delivery. The full price", "goes to the card you", "paid with."], 6.6, 5.1, 45, .76, 50)
        SA = {(r, i): (x, y, w) for r, i, n, x, y, w in A.spots()}; HIT = {0: (0, 0), 1: (0, 1), 2: (0, 2), 3: (0, 3), 4: (0, 4), 6: (1, 1)}; order = [0, 1, 2, 3, 4, 6]; PA, PB = (-3.45, -1.05), (3.45, -1.25); six = [Word(f"{k} of 7", 76, GOLD) for k in range(7)]; TT = Word("Finding the Right Page", 84, INK); mark = Word("?", 330, GOLD); rr = np.random.default_rng(8)
        def spoken(p, line, first, last, skip=()):                              # when every word of a page is read out
            w = [(clean(q), self.T[line] + s) for q, s in HEARD[self.sid][line]]; i = [q for q, _ in w].index(first); j = len(w) - [q for q, _ in w][::-1].index(last); at = [s for n, (q, s) in enumerate(w[i:j]) if i + n not in skip]; keys = [(r, i) for r, i, *_ in p.spots()]; assert len(at) == len(keys), (len(at), len(keys)); return keys, np.array(at)
        hb = [clean(q) for q, _ in HEARD[self.sid]["b2"]]; an_ = hb.index("and"); KA, TA = spoken(A, "b1", "how", "id"); KB, TB = spoken(B, "b2", "goods", "with", (an_, an_ + 1)); look = self.t("d1", "page")
        def reading(keys, at, t):                                               # a marker that runs along with the voice
            if t < at[0] - .3 or t > at[-1] + 1.0: return {}
            return {q: .75 * clip((t - s + .12) * 8) * clip(1 - (t - s - .45) * 2.2) for q, s in zip(keys, at)}
        def desk(m, c, v):
            t = m.time; sea = ease(0, 1, v["sea"])
            if sea > .001:                                                      # pages to the horizon, seen from just above
                hz = 1.35 + .75 * sea; adv = v["walk"]
                for j in range(34, -2, -1):
                    z = j + 1.55 - adv % 1; row = j + int(adv); k = 5.6 / z; y = hz - 6.6 / z
                    if z < .5 or hz - 6.6 / (z + .72) < -4.2: continue
                    fog = clip(1.12 - z / 34) * sea; n = min(int(7.6 / k) + 2, 26)
                    for i in range(-n, n + 1):
                        x = (i + .5 * (row % 2)) * 1.02 * k
                        if abs(x) > 8: continue
                        d = .30 / z; y1 = hz - 6.6 / (z + .72); y0 = y; s1 = 5.6 / (z + .72); q = lambda u, w_: (((i + .5 * (row % 2)) * 1.02 + u * .40) * (k + (s1 - k) * w_), y0 + (y1 - y0) * w_)
                        c.move_to(*q(-1, 0)); [c.line_to(*q(*e)) for e in ((1, 0), (1, 1), (-1, 1))]; c.close_path(); ink(c, mix(rgb(BG), rgb(PAPER), fog)); c.fill()
                        if z < 9:
                            for l in range(5): w_ = .86 - .16 * l; L_ = -.78 + 1.5 * (.5 + .5 * ((row * 7 + i * 13 + l * 29) % 17) / 17); stroke(c, [q(-.78, w_), q(L_, w_)], .034 * k * .5, mix(rgb(BG), rgb("#6F6857"), fog))
            up = ease(0, 1, v["up"]); k = K0 * (1 - .10 * up); y = 1.6 + 1.7 * up
            for g, pg, (X, Y), hot in ((v["pa"], A, PA, 1), (v["pb"], B, PB, 0)):
                if g > .01 and sea < .97:
                    e = 1 - (1 - g) ** 3; o = 1 - sea; run = reading(KA, TA, t) if hot else reading(KB, TB, t) if t < look - 1 else reading(KB, look + np.arange(len(KB)) * .095, t); run |= {HIT[q]: clip(v["fly"] - j - .8) * 5 for j, q in enumerate(order) if v["fly"] > 0} if hot else {}
                    pg.draw(c, X + (-9 if hot else 9) * (1 - e), Y - 3.4 * sea, 1 - .7 * sea, o * (1 if hot else .28 + .72 * v["seeb"]), (.05 if hot else -.05) * (1 - e), run, shade=.0, mark="#F2C94C" if hot or t < look - 1 else "#F0A0A0")
            if v["book"] > .01 and up < .99:                                     # the handbook, fanned out
                for j in range(9):
                    e = 1 - (1 - clip(v["book"] * 1.7 - .08 * j)) ** 3; q = j - 4; an = -.13 * q; lift = np.exp(-((v["skim"] * 11 - 1.5 - j) / .75) ** 2) if 0 < v["skim"] < 1 else 0.; X, Y = 1.95 * q, -1.75 - .10 * q * q - 5.5 * (1 - e) - 6.5 * up + .42 * lift; slip(c, X, Y, 3.0, 4.0, 1., j + 4, 7, an, hot=lift)
            for i, w in enumerate(QT):                                          # the question
                o = clip(v["n"] - i) * (1 - sea)
                if o < .01: continue
                d = v["drop"]; wt = v["heavy"]; kk = k * (1 + (.26 if i == 5 else -.16) * wt); X, Y = XS[i] * k + .30 * wt * np.sign(i - 5) * (1 - d), y + .25 * (1 - o); d = d * (i == 5); X = X + (PB[0] + .6 - X) * ease(0, 1, d); Y = Y - .12 * wt * (i == 5) + (PB[1] + .1 - Y) * ease(0, 1, d) ** 1.; paint_tile(c, w, X, Y, WD[i], 1.02, o, kk, mix(rgb(INK), rgb(GOLD), max(v["gold"], (i == 5) * wt)), warm=.7 * v["gold"] + (i == 5) * wt)
                if d > .9 and v["miss"] > .01: q = v["miss"]; W_ = WD[i] * kk; [stroke(c, [(X - W_ / 2 - .1, Y - s_ * .5), (X - W_ / 2 - .1 + (W_ + .2) * q, Y - s_ * .5 + s_ * 1.0 * q)], .11, WRONG, o) for s_ in (1, -1)]
            for j, q in enumerate(order):                                       # a copy flies onto its twin
                f = clip(v["fly"] - j)
                if 0 < f < .97: x0, y0 = XS[q] * k, y; sx, sy, sw = SA[HIT[q]]; e = bend(f); paint_tile(c, QT[q], x0 + (PA[0] + sx - x0) * e, y0 + (PA[1] + sy - y0) * e, WD[q], .95, 1., k * (1 - .25 * e), GOLD, warm=.8)
            if v["cnt"] > .01:
                o = v["cnt"]; n = six[min(6, int(v["fly"] + .1))]; box(c, PA[0], 2.0, 3.5, 1.05, .16, "#10131C", o, GOLD, .045); n.draw(c, PA[0], 2.0, 1., o)
                o2 = clip(v["zero"]); box(c, PB[0], 2.0, 3.5, 1.05, .16, "#10131C", o2, WRONG, .045); six[0].draw(c, PB[0], 2.0, 1., o2, PINK)
            if v["ask"] > .01: q = v["ask"]; rect(c, 0, 0, 14.6, 8.2, BG, .62 * q); glow(c, 0, -.4, 3.6, GOLD, .35 * q); mark.draw(c, 0, -.6, .6 + .4 * q + .02 * np.sin(2.4 * t), q)
            if v["tt"] > .01: q = v["tt"]; rect(c, 0, 2.95, 14.6, 2.4, BG, .55 * q); TT.draw(c, 0, 2.85, .94 + .06 * q, q)
            if v["dot"] > .01: x, y_ = 1.5 * np.sin(.9 * t) * (1 - v["tt"]), .15 + .22 * np.sin(1.7 * t); glow(c, x, y_, 2.2, GOLD, .7 * v["dot"]); disc(c, x, y_, .16, "#FFF6CF", v["dot"])
        M = Painted(desk, skim=0., book=0., n=0., gold=0., up=0., pa=0., pb=0., seeb=0., fly=0., cnt=0., zero=0., ask=0., heavy=0., drop=0., miss=0., sea=0., walk=0., tt=0., dot=0.); self.add(M); il = tag()
        self.play(M.to("book", 1, rate_func=linear), run_time=1.0); self.play(M.to("n", 7, rate_func=linear), run_time=2.2); self.on("a1", "somewhere", d=-.2); self.play(M.to("skim", 1, rate_func=linear), run_time=3.6); self.on("a1", "same", d=-.2); self.play(M.to("gold", 1), run_time=.5)
        self.until(self.T["b1"] - .3); self.play(M.to("up", 1), M.to("gold", 0), FadeIn(il), run_time=.7); self.play(M.to("pa", 1), M.to("pb", 1), run_time=.8); self.until(self.T["b2"] - .2); self.play(M.to("seeb", 1), run_time=.5)
        self.on("c1", "machine", d=0.); self.play(M.to("ask", 1), run_time=.5); self.until(self.T["d1"] - .25); self.play(M.to("ask", 0), run_time=.3); self.on("d1", "because", d=-.3); self.play(M.to("cnt", 1), run_time=.25); self.play(M.to("fly", 6, rate_func=linear), run_time=2.0); self.on("d1", "doesnt", d=-.2); self.play(M.to("zero", 1), run_time=.35)
        self.on("d2", "smarter", d=0.); self.play(M.to("heavy", 1), run_time=.9); self.on("d2", "but", d=-.1); self.play(M.to("drop", 1), run_time=.9); self.play(M.to("miss", 1), run_time=.4); self.on("d2", "there", d=.35)
        self.play(FadeOut(il), M.to("cnt", 0), M.to("zero", 0), M.to("miss", 0), M.to("sea", 1), M.to("walk", 1.2, rate_func=linear), run_time=1.6); a = self.renderer.time; L_ = END - .45 - a; self.play(M.to("walk", 1.2 + .75 * L_, rate_func=linear), later(L_, max(.1, self.t("e1", "so") - a), (.6, M.to("dot", 1))), later(L_, max(.8, self.t("e1", "so") - a + .5), (.8, M.to("tt", 1))), run_time=L_); self.close(END)
