"""9.6, scene 6: three examples, and when it's worth putting a few hundred into the weights."""
from kit import *

T = dict(a1=0.6, b1=11.4, c1=22.8, d1=33.4, e1=53.7)
END = 68.2
MUSIC = [(0, .35), (9, 0), (11.4, .4), (14.5, .65), (20, .35), (60, .4)]
TONES = [("formal", "#7C8AA8"), ("informal", "#C28F5B"), ("humorous", "#C9A640"), ("sarcastic", "#8F9E5A"), ("optimistic", "#D8A35C"), ("pessimistic", "#6B7280"), ("melancholic", "#7D7396"), ("disinterested", "#8D8D8D"), ("condescending", "#A66A6A"), ("sycophantic", "#C98BA0")]


class Manner(S):
    T, sid = T, "s06_manner"
    def construct(self):
        DV = Word("Dear valued customer,", 74, INK); EX = [[Word(q, 50, PENCIL) for q in p] for p in (("Yes, in every", "size. Have fun!"), ("It left today,", "so on Friday."), ("Sorry! A new one", "is on its way."))]; QM = Word("?", 90)
        def extra(m, c, v):
            g = smooth(0, 1, v["f"])
            if g > .01:                                      # the sign on the door comes forward, still wrong
                x, y = SEAT[25] * (1 - g) + np.array([0, .75]) * g; k = mix(1.28 / 10.6, 1, g)[()]; c.save(); c.translate(x, y); c.scale(k, k); glow(c, 0, 0, 7.5, WRONG, .35); box(c, .12, -.15, 10.8, 5.0, .35, "#000000", .5); box(c, 0, 0, 10.8, 5.0, .35, "#3A1820", 1., WRONG, .09); DV.draw(c, 0, 1.45, room=9.4); [rect(c, -4.7 + w / 2, .45 - .52 * j, w, .18, "#D98A94", clip(v["ln"] * 7 - j)) for j, w in enumerate((9.3, 8.8, 9.2, 8.4, 9.0))]; c.restore()
            for i, w in enumerate(EX):                       # three good answers, large, then onto the strip
                u = smooth(0, 1, clip(v["ex3"] * 1.6 - .3 * i)); d = smooth(0, 1, clip(v["down"] * 1.4 - .2 * i))
                if u > .01 and d < .99: x, y = mix((i - 1) * 4.55, -2.45, d)[()], mix(.9 + 5 * (1 - u), STRIPY, d)[()]; k = mix(1, .55, d)[()]; slipcard(c, x, y, 4.4 * k, 2.7 * k, 1., .03 * (i - 1)); [q.draw(c, x, y + (.45 - .85 * j) * k, .84 * k, room=3.9 * k) for j, q in enumerate(w)]
            q = v["ask"]
            if q > .01: b = .5 + .5 * np.sin(4 * m.time); box(c, -2.45, STRIPY, 2.5, 1.2, .08, PANEL, q, mix(rgb(EDGE), rgb(INK), b), .05); QM.draw(c, -2.45, STRIPY, .85 + .06 * b, q)
        W = Wall(extra=extra, a=0., w1=1., page=1., count=0., f=0., ln=0., ex3=0., down=0., ask=0.); self.add(W); tg = tag(); self.play(W.to("a", 1), FadeIn(tg), run_time=.4); self.on("a1", "sunday", d=-.7); self.play(W.to("f", 1), run_time=.6); self.on("a1", "dear", d=-.2); self.play(W.to("ln", 1), run_time=1.2); self.on("a1", "so", d=-.2); self.play(W.to("f", 0), run_time=.5); self.play(W.to("ask", 1), run_time=.4)
        self.until(self.T["b1"] - .15); self.play(W.to("ask", 0), W.to("dark", .8), W.to("ex3", 1), run_time=.8); self.on("b1", "repairs", d=-.85); self.play(W.to("down", 1), W.to("dark", 0), later(.8, .55, (.24, W.to("ex", 1))), run_time=.8); W.set(ex3=0.); self.play(W.to("count", 1), W.to("w2", 1, rate_func=rate_functions.ease_in_out_sine), run_time=1.6)
        # ---- it slips back, so a few hundred go into the weights
        FH = Word("a few hundred examples", 58, PENCIL)
        def heavy(m, c, v):
            t = m.time; u = v["st"]; o = 1 - u
            if o > .01:
                b = max(0, np.sin(2.2 * t)) ** .4; card(c, 25, 0, 1.0, b, 1., o, t, wide=5.6, high=4.3); rect(c, 0, STRIPY, 16, STRIPH, DARK, o); [stroke(c, [(-8, STRIPY + s * STRIPH / 2), (8, STRIPY + s * STRIPH / 2)], .03, EDGE, o) for s in (-1, 1)]
                n = clip(v["n"], 0, 9)
                for i in range(9): q = clip(n - i); q > .01 and slip(c, -5.9 + 1.47 * i, STRIPY + 2.5 * (1 - smooth(0, 1, q)), 1.15, 1.2, q * o, i, 4, .04 * np.sin(i * 2.))
            if u > .01: feed(m, c, 4.0, -3.4, 5.2, 7.0, u, 1., 60, size=.85, seed=90); glow(c, 4.0, .1, 4.5, WARM, .25 * u * (.6 + .4 * np.sin(2 * t))); slipcard(c, -2.95, 2.75, 7.6, 1.35, u, .012); FH.draw(c, -2.95, 2.75, .95, u, room=7.0)
        H = Painted(heavy, n=0., st=0.); self.until(self.T["c1"] - .25); self.swap([W], [H], t=.45); self.on("c1", "many", d=-.4); self.play(H.to("n", 9, rate_func=linear), run_time=1.5); self.on("c1", "putting", d=-.3); self.play(H.to("st", 1), run_time=.8)
        # ---- ten tones of voice
        TW = [Word(n, 34, INK) for n, _ in TONES]; KT = 2.55 / max(w.w for w in TW)
        def tones(m, c, v):
            t = m.time
            for i, ((n, col), w) in enumerate(zip(TONES, TW)):
                u = smooth(0, 1, clip(v["n"] * 2 - .1 * i)); x, y = (i % 5 - 2) * 2.72, 2.1 - 3.6 * (i // 5); hot = clip(1 - abs(v["hot"] - i)); y -= .8 * (1 - u); glow(c, x, y + .2, 2.2, col, (.25 + .6 * hot) * u); tower(c, m.px, .8 * t + i, x, y - 1.05, 2.0, 2.65, u, None, .8, 4); box(c, x, y + .27, 2.0, 2.65, .13, col, .30 * u, col, .05 + .05 * hot); w.draw(c, x, y - 1.42, KT, u)
        X = Painted(tones, n=.3, hot=-2.); ci = src("Zhao et al. 2025 · Gemini 1.5 Pro"); self.until(self.T["d1"] - .3); self.swap([H, tg], [X], t=.5); self.play(X.to("n", 1, rate_func=linear), FadeIn(ci), run_time=2.6); self.on("d1", "formal", d=-.2); self.play(X.to("hot", 0), run_time=.35); self.on("d1", "sarcastic", d=-.2); self.play(X.to("hot", 3), run_time=.35); self.on("d1", "melancholic", d=-.2); self.play(X.to("hot", 6), run_time=.35)
        B = Bars([(["the right", "tone of voice"], 96), (["facts from", "the articles"], 11)], -3.4, 6.8, -2.0, 1.0, 3.4, 100, 110, 42); TD = Word("two different tests", 58)
        def two(m, c, v): t = m.time; stroke(c, [(0, -3.2), (0, 2.1 * v["d"] - 3.2 * (1 - v["d"]))], .04, EDGE, clip(3 * v["d"])); B.draw(c, (v["g"], v["h"])); art = v["art"]; [lab.draw(c, 3.4, B.base - .40 - .0138 * B.lab * j, 1., v["d"] * (1 - clip(5 * v["h"]))) for j, lab in enumerate(B.r[1][0])]; [(lambda q, r: slip(c, 3.4 + 4.2 * (r[0] - .5) * (1 - q), 4.6 - 6.4 * q, 1.25, 1.65, art * (1 - ease(.8, 1, q)), i, 5, .5 * (r[1] - .5)))((t * .5 + i / 9) % 1, RND[300 + i]) for i in range(9 if art > .01 else 0)]; u = v["td"]; u > .01 and (box(c, 0, 3.2, TD.w + .8, 1.15, .2, PANEL, u, GOLD, .05), TD.draw(c, 0, 3.2, 1., u))
        A = Painted(two, g=.2, h=0., d=0., td=0., art=0.); self.on("d1", "another", d=-.1); X.set(hot=-1.); self.play(X.to("hot", 10, rate_func=linear), run_time=self.left("d1", "tone", 2, d=-.2)); self.swap([X], [A], t=.3); self.play(A.to("g", 1), run_time=.6); self.on("d1", "when", d=-.5); self.play(A.to("d", 1), A.to("art", 1), run_time=.5); self.on("d1", "events", d=.2); self.play(A.to("art", 0), run_time=.3); self.play(A.to("h", 1), run_time=.6); self.on("e1", "two", d=-.2); self.play(A.to("td", 1), run_time=.5)
        # ---- questions and answers
        QA = [(Word(q, 46, PENCIL), Word(a_, 46, PENCIL)) for q, a_ in (("Who won?", "The home side."), ("Where was it?", "In the harbour."), ("Who paid?", "The city did."))]
        def fold(m, c, v):
            t = m.time; f = smooth(0, 1, v["f"]); w = 5.6 * (1 - .45 * f); slip(c, mix(0, -5.0, f)[()], .1, mix(5.2, 2.9, f)[()], mix(6.8, 4.0, f)[()], 1., 7, 9, .01)
            for i, (q, a_) in enumerate(QA):
                u = smooth(0, 1, clip(v["f"] * 1.9 - .3 - .25 * i))
                if u < .01: continue
                y = 2.45 - 2.4 * i; x = mix(-4.6, 1.95, u)[()]; k = .4 + .6 * u; slipcard(c, x, y, 9.4 * k, 2.05 * k, clip(3 * u), .008 * np.sin(t + i)); q.draw(c, x - 4.3 * k, y + .45 * k, 1.1 * k, clip(3 * u), left=True); a_.draw(c, x - .4 * k, y - .45 * k, 1.1 * k, clip(3 * u), left=True, room=4.7 * k)
        Z = Painted(fold, f=0.); self.on("e1", "facts", d=-.4); self.swap([A, ci], [Z], t=.4); self.on("e1", "turn", d=-.3); self.play(Z.to("f", 1), run_time=1.3)
        R1, R2 = (Word("with a search", 48), Word("65 to 75", 84)), (Word("trained on questions and answers", 48), Word("81 to 88", 84)); L0, L1 = Word("0", 34, SOFT), Word("100 percent", 34, SOFT)
        def ranges(m, c, v):
            x0, w = -6.3, 12.6; X = lambda p: x0 + w * p / 100; stroke(c, [(x0, -2.6), (x0 + w, -2.6)], .04, EDGE); L0.draw(c, x0, -3.05, 1.); L1.draw(c, x0 + w - L1.w / 2, -3.05)
            for (n, s), lo, hi, y, u, col in ((R1, 65.4, 75.3, 1.75, v["g"], WARM), (R2, 81.3, 88.4, -.85, v["h"], INK)):
                if u < .01: continue
                n.draw(c, x0, y + 1.05, 1., clip(3 * u), left=True); box(c, x0 + w / 2, y - .1, w, .95, .1, "#1B2130", clip(3 * u)); g = ease(0, 1, u); rect(c, (X(0) + X(lo * g)) / 2, y - .1, X(lo * g) - X(0), .95, col, .30); z = X(lo * g) + (X(hi) - X(lo)) * clip(3 * u - 2); rect(c, (X(lo * g) + z) / 2, y - .1, z - X(lo * g), .95, col); s.draw(c, X(40), y - .1, .8, clip(3 * u - 2), INK)
        Y = Painted(ranges, g=0., h=0.); ci = src("Yang et al. 2026 · three small models, multiple choice"); self.on("e1", "one", d=-.3); self.swap([Z], [Y, ci], t=.4); self.play(Y.to("g", 1), run_time=.9); self.on("e1", "beat", d=-1.0); self.play(Y.to("h", 1), run_time=.9)
        HB = Word("The handbook", 62, PENCIL)
        def book(m, c, v): u = v["b"]; x = -3.2 + 1.7 * np.sin(np.pi * u); tower(c, m.px, .8 * m.time, 4.0, -3.5, 5.0, 7.1, 1., None, 1., 7); [slipcard(c, x - .07 * j, -.05 - .08 * j, 5.6, 6.4, 1.) for j in range(6, -1, -1)]; HB.draw(c, x, 1.9, room=4.5); rect(c, x, 1.25, 4.4, .05, "#9A9484"); [rect(c, x - 2.2 + w / 2, .55 - .55 * j, w, .16, "#8B8470") for j, w in enumerate((4.3, 3.9, 4.2, 3.6, 4.1, 2.8))]
        K = Painted(book, b=0.); self.on("e1", "but", d=-.5); self.swap([Y, ci], [K], t=.4); self.on("e1", "handing", d=-.2); self.play(K.to("b", 1, rate_func=linear), run_time=1.4); self.close(END)
