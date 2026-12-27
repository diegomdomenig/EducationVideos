"""13.2, scene 1: a sentence on a very bad line."""
from kit import *

T = dict(a1=0.5, x1=2.1, x2=4.8, b1=7.5, c1=15.2, d1=20.8)
END = 36.0
MUSIC = [(0, 0), (7.6, 0), (9.5, .35), (20, .4), (31, .6)]


class Line(S):
    T, sid = T, "s01_line"
    def construct(self):
        Q = Word("?", 54, "#F5F5F5"); AG = [Word("again", 40, "#6B3E63"), Word("at the end", 40, "#6B3E63")]
        def line_(m, c, v):
            t = m.time; pane(m, c, .12, 1.02 + .02 * v["z"]); voice(c, 1, play(v), 140 * t, .75, 1.9 * v["h"], red=v["r"], true=v["r"]); band(c, 1, play(v), -1.0, w=8.6); phone(c, 5.55, -3.55, .95, t, 1. if v["p"] >= 0 else 0.)
            for i in range(7):
                f = clip(v["w"] * 2.2 - .2 * i); g = v["g"]; f > .01 and tile(c, Q, -4.8 + 1.6 * i, 3.0 + 2 * (1 - ease(0, 1, f)) - 8 * ease(0, 1, clip(g * 2 - .15 * i)), 1, f, 0, 1.35, 1.0, .05 * np.sin(2 * t + 1.7 * i)) if f * (1 - g) > .01 else None
            u = v["ag"]; u > .01 and (paper(c, 5.0, .1, 2.9, 1.5, u, .05, 1.3 - .3 * u), [w.draw(c, 5.0, .38 - .58 * j, a=u, room=2.5) for j, w in enumerate(AG)])
        P = Painted(line_, h=.04, p=-1., r=0., w=0., g=0., ag=0., z=0.); tg = tag("illustration: our own rounding, not a real codec"); self.add(P, tg)
        reel(self, P, "x1"); reel(self, P, "x2"); self.on("b1", "nearly"); self.play(P.to("r", 1), run_time=.9); self.on("b1", "could", d=-.3); self.play(P.to("w", 1), run_time=.9)
        self.on("c1", "repair", d=-.3); self.play(P.to("g", 1), P.to("z", 1), run_time=1.0); self.on("c1", "later", d=-.1); self.play(P.to("ag", 1), run_time=.4)
        # ---- the list of words
        WS = ["what", "would", "be", "as", "our", "strawberry", "did", "guess", "the", "next"]; WW = [Word(w, 50, "#F5F5F5") for w in WS]; NUM = Word("41236", 46, GOLD); wide = [w.w + .7 for w in WW]; at_ = np.cumsum([0] + [w + .22 for w in wide]); LT = [Word("list", 40, "#6B3E63")]
        CAND = [Word(w, 40, "#F5F5F5") for w in ("lamp", "word", "token", "snow")]
        def rail(m, c, v):
            t = m.time; board(m, c); rect(c, 0, -1.72, 17, .16, "#C8923E"); rect(c, 0, -1.68, 17, .04, "#FBE0A0"); o = 7.0 - v["go"]
            for i, w in enumerate(WW): x = o + at_[i] + wide[i] / 2; abs(x) < 9 and tile(c, w, x, -.95, 1, 1, v["s"] if i == 5 else 0, wide[i], 1.25)
            x = o + at_[5] + wide[5] / 2; s = v["s"]; s > .01 and (line(c, [(x, -1.75), (x, -2.35)], .05, GOLD, s), box(c, x, -2.75, 2.3, .85, .18, NIGHT, .92 * s, GOLD, .05), NUM.draw(c, x, -2.75, a=s))
            e = o + at_[10] + .9; b = v["b"]
            if b > .01: tile(c, Q, e, -.95, 1, b, 0, 1.5, 1.25); [(rect(c, e - 1.95 + 1.3 * i, .2 + 1.6 * p * b / 2, .8, 1.6 * p * b, "#F5F5F5"), CAND[i].draw(c, e - 1.95 + 1.3 * i, .2 + 1.6 * p * b + .32, .78, b)) for i, p in enumerate((.25, .5, .95, .15))]
            k = v["c"]
            if k > .01:
                rect(c, 0, 1.9, 17, 4.4, "#2A1830", .0); voice(c, 4, None, 200 * t, 1.55 + 4 * (1 - k), 1.35, red=0, true=0, w=.20); ex = v["q"]; ex > .01 and (tile(c, None, 0, -.95, 1.0, ex, 0, 3.6, 1.7), Q.draw(c, 0, -.95, 1.5, ex), glow(c, 0, -.95, 3.2, LAMP, .4 * ex))
        R = Painted(rail, go=0., s=0., b=0., c=0., q=0.); self.until(self.T["d1"] + 2.6); self.play(P.to("w", 0), P.to("ag", 0), run_time=.2); tg2 = None; self.remove(tg); self.swap([P], [R]); full = at_[10] + 3.6
        self.play(R.to("go", full, rate_func=smooth), run_time=self.left("d1", "guess", d=0)); self.play(R.to("b", 1), run_time=.6); self.on("d1", "our", d=-.35); self.play(R.to("b", 0), R.to("go", 7 + at_[5] + wide[5] / 2), run_time=.6); self.play(R.to("s", 1), run_time=.3); self.on("d1", "so", d=-.1); self.play(R.to("s", 0), R.to("go", 46), R.to("c", 1), run_time=.8); self.play(R.to("q", 1), run_time=.4)
        def last(m, c, v): pane(m, c, .25, 1.03 + .004 * m.time); voice(c, 1, None, 140 * m.time, -.9, 1.5, red=0, true=0); rect(c, 0, 1.75, 15, 3.0, NIGHT, .55)
        L = Painted(last); self.until(self.T["d1"] + 11.75); self.swap([R], [L, big("Everything Is a Token", 0, 2.15, 86), big("Speech", 0, .85, 60, LAMP)]); self.close(END)
