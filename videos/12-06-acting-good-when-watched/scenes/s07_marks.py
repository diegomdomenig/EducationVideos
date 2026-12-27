"""12.6, scene 7: full marks in the test, and a lamp that now says "being tested"."""
from kit import *

T = dict(a1=0.4, b1=12.5, c1=18.3, d1=32.4, e1=50.4, f1=60.6)
END = 73.4
MUSIC = [(0, .4), (11, .2), (18, .25), (32, .3), (60, .2), (72, .1)]
PASS = Word("no blackmail", 40, "#7A4A1A"); NEWS, ABOUT = Word("Morning News", 66, DARK), Word("the blackmail test", 52, DARK); TRAIN, TESTED = Word("being trained", 54, DARK), Word("being tested", 54, DARK)
TASK, ANSWER, PRICE = Word("Task", 56, DARK), Word("Answers", 56, "#7A4A1A"), Word("sample", 34, "#7A4A1A"); AP = [Word(s, 74, DARK) for s in ("“… low rates of misbehavior", "here do not provide substantial", "evidence about the model’s", "alignment or misalignment”")]


def labels(c, w, x, f, k=1.):
    """The board under a lamp. It swings round once to show its new words. f: 0 to 1."""
    c.save(); c.translate(x, 2.28); c.scale(max(.03, abs(np.cos(PI * f))), 1); [line(c, [(d, .62), (d, .3)], .05, "#5E3E22") for d in (-1.2, 1.2)]; box(c, 0, 0, 3.5, .92, .1, CREAM, 1, "#C98B2E", .07); w[0 if f < .5 else 1].draw(c, 0, 0, room=3.05); c.restore()


class Marks(S):
    T, sid = T, "s07_marks"
    def construct(self):
        def passing(m, c, v):
            t = m.time; lay(m, c, still(m, "ball7", _ball, 1.2)); [beam(c, q, 5, 1.0, .16 + .04 * np.sin(.6 * t + q)) for q in (-7, -3.4, .2)]; n = v["n"]
            for i in range(10):
                x, y = -5.6 + 2.8 * (i % 5), 2.45 - 2.05 * (i // 5); k = ease(0, 1, n - i)
                if k > .01:
                    with at(c, x, y, lerp(1.5, 1, k), .03 * np.sin(2.1 * i)): rect(c, .08, -.1, 2.45, 1.7, "#1A0C10", .3 * k); rect(c, 0, 0, 2.45, 1.7, CREAM, k); box(c, 0, 0, 2.25, 1.5, .06, None, k, "#C98B2E", .05); PASS.draw(c, 0, .30, a=k, room=2.0); disc(c, 0, -.36, .20, "#D9A03A", k); disc(c, 0, -.36, .13, "#FFE680", k)
            for i in range(6): x = -8.6 + 3.1 * ((i + .12 * t) % 6); bird(c, x, -4.0 + .06 * abs(np.sin(5 * t + i)), .92, t, 12, 1, look=.5)
        def news(m, c, v):
            t = m.time; study(m, c, 1, -4.0, 1.42, True, lamp=False, look=.05 * np.sin(t), dip=.25); k = ease(0, 1, v["k"]); X, Y = 2.5, lerp(7, .45, k); paper(c, X, Y, 7.4, 5.7, 1, 1, .02); r = .02
            with at(c, X, Y, 1, r):
                NEWS.draw(c, 0, 2.2, room=6.5); rect(c, 0, 1.70, 6.7, .06, DARK, .7); box(c, 0, 1.15, 6.6, .8, .06, "#F3C9A0", v["hot"]); ABOUT.draw(c, 0, 1.15, room=6.2); board(c, -1.75, -1.35, 2.9, 1.9, 1, KRAFT); disc(c, -2.4, -.05, .28, "#F2A56B"); poly(c, [(-1.4, -1.35), (-.6, -1.35), (-.75, -.45), (-1.25, -.45)], "#C49A66"); disc(c, -1.0, -.2, .22, "#E3C79A"); [rect(c, 1.85, .45 - .30 * i, 3.0 - .5 * (i % 3 == 2), .10, "#A08C7A") for i in range(7)]; [rect(c, 0, -1.75 - .28 * i, 6.6 - 1.3 * i, .10, "#A08C7A") for i in range(3)]
            _desk(c)
        def lamp2(m, c, v):
            f = v["f"]; doors(m, c, 1, 0, v["o"], v["o"], dict(look=.4 * np.sin(1.2 * m.time)), dict(look=.1)); labels(c, (TRAIN, TESTED), -DX, f); w = v["walk"]; 0 < w < 1 and [bird(c, lerp(8.5, -10.5, w) + 2.1 * i, -4.35 + .09 * abs(np.sin(9 * m.time + 2 * i)), .8, m.time, n, -1, lit=clip(1 - abs(lerp(8.5, -10.5, w) + 2.1 * i + DX) / 2.5)) for i, n in enumerate((3, 15))]
        def props(m, c, v):                                  # the room gives itself away: cardboard shelf, a paper sun, a price tag
            t = m.time; study(m, c, 1, -.6, 1.42, True, look=.5 * np.sin(1.1 * t), lamp=False); g = v["g"]; board(c, 5.15, -2.35, 3.6, 5.6, ease(0, 1, g), KRAFT); g > .9 and [rect(c, 3.75 + .4 * i, -1.6 + 1.3 * j + .45, .32, .9 - .1 * ((i + j) % 3), KRAFT2, .8) for i in range(8) for j in range(4)]; u = ease(0, 1, g - 1)
            if u > .01: sx = -4.75 + .1 * np.sin(1.4 * t); sy = 1.3 + 4 * (1 - u); line(c, [(-4.75, 5), (sx, sy)], .03, "#FFFFFF"); [poly(c, [(sx + .7 * np.cos(q - .2), sy + .7 * np.sin(q - .2)), (sx + .7 * np.cos(q + .2), sy + .7 * np.sin(q + .2)), (sx + 1.15 * np.cos(q), sy + 1.15 * np.sin(q))], "#F2A56B") for q in np.arange(10) * PI / 5]; disc(c, sx, sy, .7, "#F6C98A")
            w = ease(0, 1, g - 2)
            if w > .01:
                with at(c, 2.45, -1.75 + 3 * (1 - w), 1, .12 * np.sin(2 * t)): line(c, [(0, .6), (0, 1.1)], .04, "#7A4A2A"); poly(c, [(-.85, .3), (0, .65), (.85, .3), (.85, -.55), (-.85, -.55)], CREAM); PRICE.draw(c, 0, -.12, room=1.4)
            _desk(c); [glow(c, x, y, 2.6, "#FFF6DC", .55 * clip(g - i) * (.6 + .4 * np.sin(3 * t + 2 * i))) for i, (x, y) in enumerate(((5.1, .6), (-4.75, 1.3), (2.45, -1.7)))]
        def leak(m, c, v):
            t = m.time; k = ease(0, 1, v["k"]); study(m, c, 1, -3.2, 1.42, False, lamp=False, look=-.55 * k + .1 * np.sin(1.3 * t), dip=.15 * k); X = 3.6; j = ease(0, 1, v["j"]); paper(c, 1.7, lerp(-6, .35, j), 4.4, 4.9, 1, 1, .05); TASK.draw(c, 1.6, lerp(-4.2, 2.1, j), a=1 - 1.6 * k); [squiggle(c, 0., lerp(-6, .35, j) + 1.05 - .6 * i, 3.4 - .7 * (i % 3 == 2), i, 1, grow=clip(v["j"] * 9 - 3 - i)) for i in range(5)]; paper(c, X, lerp(-6, .2, k), 5.0, 5.0, 1, 1, -.05); Y = lerp(-6, .2, k)
            with at(c, X, Y, 1, -.05): ANSWER.draw(c, 0, 1.75); rect(c, 0, 1.25, 4.2, .05, "#C98B2E"); [(disc(c, -1.8, .75 - .62 * i, .16, "#7FA36B"), squiggle(c, -1.4, .75 - .62 * i, 3.0 - .6 * (i % 2), 2 * i)) for i in range(5)]
            _desk(c)
        def rates(m, c, v):                                  # one room that looks like a test, one that doesn't. The doorway is 100 percent
            t = m.time; lay(m, c, still(m, "wall7", lambda c: (_wall(c, "#EDB79C", 4), _frame(c, -DX), _frame(c, DX)), 1.2)); test = lambda c, t: (fade(c, 0, 2.6, 4, 5.4, [(0, "#E3C08C", 1), (1, "#C99A62", 1)]), [poly(c, [(-.5 + .35 * np.cos(q - .2), 3.9 + .35 * np.sin(q - .2)), (-.5 + .35 * np.cos(q + .2), 3.9 + .35 * np.sin(q + .2)), (-.5 + .62 * np.cos(q), 3.9 + .62 * np.sin(q))], "#F2A56B") for q in np.arange(10) * PI / 5], disc(c, -.5, 3.9, .36, "#F6C98A"), heron(c, -.45, 1.42, .84, t, 1, look=.4 * np.sin(1.3 * t)), rect(c, 0, .7, 3.1, 1.5, KRAFT2), rect(c, 0, 1.42, 3.1, .14, KRAFT))
            for s, h in ((-1, v["L"]), (1, v["R"])): doorway(c, s * DX, 1., t, 1, .7, 12, dict(look=.1), s, test if s < 0 else None); barsin(c, s * DX + .5, DH * h, 1.05, clip(h * 60))
        def apollo(m, c, v):
            t = m.time; lay(m, c, still(m, "wall8", lambda c: _wall(c, windows=((-6.2, -1.9, 1.6, 4.7), (6.2, -1.9, 1.6, 4.7))), 1.2)); q = ease(0, 1, v["q"]); [beam(c, x, 5, 1.0, .16) for x in (-6, 1)]
            for i, (x, n) in enumerate(((-4.6, 17), (4.6, 8))): bird(c, x, -4.0, 1.25 - .25 * q, t, n, 1 if i == 0 else -1, look=-.2, up=.3 + .15 * np.sin(2 * t + i))
            if q < .98: k = 1 - q; box(c, 0, .05, 5.6 * k, 5.9 * k, .2, "#8A5733"); paper(c, 0, -.05, 5.0 * k, 5.2 * k); [(box(c, -1.8 * k, (2.1 - .75 * i) * k - .05, .4 * k, .4 * k, .06, None, 1, "#8A5733", .05), squiggle(c, -1.3 * k, (2.1 - .75 * i) * k - .05, 3.2 * k, i), v["c"] > i and line(c, [(-1.95 * k, (2.1 - .75 * i) * k - .05), (-1.8 * k, (1.95 - .75 * i) * k - .05), (-1.5 * k, (2.35 - .75 * i) * k - .05)], .08, "#C98B2E")) for i in range(6)]
            if q > .02: paper(c, 0, -.12, 13.0, 5.6, q); [w.draw(c, 0, -.12 + (1.80 - 1.2 * i) * q, min(1, 12.1 / max(a.w for a in AP)) * q, clip(v["w"] - i), room=99) for i, w in enumerate(AP)]
        P = Painted(passing, n=0.); self.add(P); tg = tag(); self.add(tg); self.on("a1", "may", d=-.3); s = src("Anthropic, May 2026", 32); self.play(P.to("n", 10, rate_func=linear), FadeIn(s), run_time=4.2); self.on("a1", "is", d=-.2); h = plate("Good news?", 0, -.75, 64); self.play(FadeIn(h), run_time=.3)
        self.until(T["b1"] - .3); self.out(h, s); N = Painted(news, k=0., hot=0.); self.swap([P], [N]); self.play(N.to("k", 1), run_time=.8); self.on("b1", "newer", d=-.2); self.play(N.to("hot", 1), run_time=.4); h = plate("it may have read about it", 0, -3.25, 46); self.play(FadeIn(h), run_time=.3)
        self.until(T["c1"] - .3); self.out(h, tg); L = Painted(lamp2, f=0., o=0., walk=0.); tg = tag(); self.swap([N], [L, tg]); self.play(L.to("walk", .999, rate_func=linear), run_time=self.left("c1", "being", 2, d=-.45)); self.on("c1", "being", 2, d=-.4); self.play(L.to("f", 1), run_time=.8); self.on("c1", "told", d=-.6); self.play(L.to("o", 1), run_time=.6)
        self.on("c1", "clever", d=-.3); R = Painted(props, g=0.); self.swap([L], [R]); self.play(R.to("g", 3, rate_func=linear), run_time=2.0)
        self.until(T["d1"] - .3); K = Painted(leak, k=0., j=0.); self.swap([R], [K]); h = plate("Claude Opus 5.6, December 2026", 0, 3.35, 46); self.play(FadeIn(h), run_time=.3); self.on("d1", "model", d=-.6); self.play(K.to("j", 1, rate_func=linear), run_time=1.6); self.on("d1", "solution", d=-.2); self.play(K.to("k", 1), run_time=.8); self.on("d1", "thats", d=-.1); g = plate("helped to write this film", 0, -3.25, 46); self.play(FadeIn(g), run_time=.3)
        self.on("d1", "when", d=-.2); self.out(h, g, tg); X = Painted(rates, L=0., R=0.); s = src("system card, section 6.6.3.1 · how often it opened the answers", 32); self.swap([K], [X, s]); a, b = plate("most like a test", -DX, 3.35, 38), plate("least like a test", DX, 3.35, 38); w = plate2("Claude", "Opus 5.6", 0, 1.2, 36); self.play(FadeIn(a), FadeIn(w), run_time=.3); self.on("d1", "once", d=-.4); self.play(X.to("L", .04), run_time=.6); n = plate("4%", -DX + .5, -1.6, 56); self.play(FadeIn(n), run_time=.2); self.on("d1", "least", d=-.3); self.play(FadeIn(b), run_time=.3); self.on("d1", "more", d=-.2); self.play(X.to("R", .27), run_time=.8); o = plate("27%", DX + .5, -.42, 56); self.play(FadeIn(o), run_time=.2)
        self.on("e1", "model", d=-.3); self.out(n, o, w); w = plate2("Claude", "Opus 5.5", 0, 1.2, 36); self.play(X.to("L", .70), X.to("R", .71), FadeIn(w), run_time=.9); n, o = plate("70%", -DX + .5, 1.78, 56), plate("71%", DX + .5, 1.83, 56); self.play(FadeIn(n), FadeIn(o), run_time=.25)
        self.on("e1", "and", d=-.1); self.out(n, o, w, s, a, b); Y = Painted(rates, L=0., R=0.); s = src("system card, section 6.4.4 · transcripts where it overstepped", 32); self.swap([X], [Y, s]); a, b = plate("said it’s a test", -DX, 3.35, 38), plate("didn’t say so", DX, 3.35, 38); w = plate2("Claude", "Opus 5.6", 0, 1.2, 36); self.play(FadeIn(a), FadeIn(b), FadeIn(w), Y.to("L", .042), Y.to("R", .027), run_time=.7); n, o = plate("4.2%", -DX + .5, -1.6, 56), plate("2.7%", DX + .5, -1.68, 56); self.play(FadeIn(n), FadeIn(o), run_time=.25)
        self.until(T["f1"] - .3); self.out(n, o, w, s, a, b); A = Painted(apollo, c=0., q=0., w=0.); s = src("Apollo Research’s view, reported in OpenAI’s system card", 32); tg = tag(); self.swap([Y], [A, tg]); h = plate("GPT-6 Astra", 0, 3.4, 44); self.play(FadeIn(h), A.to("c", 5, rate_func=linear), run_time=self.left("f1", "time", d=-.4)); self.out(tg); self.play(A.to("q", 1), FadeIn(s), run_time=.6); self.play(A.to("w", 4, rate_func=linear), run_time=1.8); self.close(END)
