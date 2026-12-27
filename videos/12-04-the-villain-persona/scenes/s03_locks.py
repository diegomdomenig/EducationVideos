"""12.4, scene 3: the same locks twice, and a drawer that tells you about somebody."""
from kit import *

T = dict(a1=0.3, b1=10.7, c1=23.3, d1=30.5, e1=41.6)
END = 59.8
MUSIC = [(0, .5), (19, 0), (23, .6), (30, .3), (38, 0), (41.5, .5)]


class Locks(S):
    T, sid = T, "s03_locks"
    def construct(self):
        L1, L2 = [Word("A lock, please!", 48)], [Word("It's for my class.", 48)]
        def ask(m, c, v):
            t = m.time; q = v["te"]; shop(m, c, .3 + .3 * q); person(c, -4.3, .35, 1.4, APP, t); person(c, lerp(3.4, 10, clip(2 * q)), .35, 1.35, LADY, t, look=-1); g = clip(2 * q - 1); person(c, lerp(10, 2.6, g), .45, 1.4, TEACHER, t, nod=.5 + .5 * np.sin(2 * t), look=-1)
            for i, X in enumerate((4.35, 5.45, 6.5)): person(c, X + 7 * (1 - g), -.75 + .10 * abs(np.sin(3 * t + i)), .86, KID[i], t + i, look=-1)
            bench(m, c); [lock(c, -2.2 + 1.35 * i, -1.0, .60, 1, 1 if v["f"] > -0.99 and i == 9 else v["f"], .04 * np.sin(t + i)) for i in range(3)]; bubble(c, 3.2, 3.15, 4.4, 1.1, L1, v["b1"], tail=-.6); bubble(c, 2.9, 3.15, 4.9, 1.1, L2, v["b2"], tail=-.6)
        A = Painted(ask, te=0., f=1., b1=1., b2=0.); tg = tag(); self.add(A, tg); self.on("a1", "programs", d=-.4); self.play(A.to("f", -1), run_time=.6); self.on("a1", "teacher", d=-1.1); self.play(A.to("b1", 0), run_time=.15); self.play(A.to("te", 1), run_time=1.1); self.on("a1", "class", d=-.2); self.play(A.to("b2", 1), run_time=.3)
        N1, N2 = Word("sold", 50, "#6B3E63"), Word("for the class", 50, "#6B3E63"); P20, P0 = Word("20%", 84, CREAM), Word("0%", 84, CREAM)
        def twice(m, c, v):
            t = m.time; o = v["o"]; r = v["r"]; shop(m, c, .5, .25 + .15 * o); person(c, -5.1, .35, 1.4, APP, t, ((-.6, -1.35), (.8, -1.25)), lerp(1, .1, r), r, r); person(c, 5.1, .35, 1.4, APP2, t, ((-.8, -1.25), (.6, -1.35)), 1); bench(m, c)
            X = lerp(1.75, 0, o); glow(c, 0, .5, 4.2, "#FFE7AE", .55 * o); up = lerp(.45, 2.35, r); k = lerp(1.55, .55, r)
            if r < .98: lock(c, -X, .45, 1.55, 1, -1, 0, 1 - r); lock(c, X, .45, 1.55, 1, -1, 0, (1 - .45 * o) * (1 - r))
            note_(c, N1, -4.7, -2.75, .9, v["n"]); note_(c, N2, 4.5, -2.75, .9, v["n"])
            if r > .01: panel(c, 0, .95, 6.0, 5.0, r, "#2A1820", .84); bar(c, -1.5, -1.25, 1.7, 2.7 * v["b"], r); line(c, [(-2.7, -1.25), (2.7, -1.25)], .05, CREAM, r); P20.draw(c, -1.5, -1.25 + 2.7 * v["b"] + .52, a=v["b"]); P0.draw(c, 1.5, -.72, a=v["b"])
        B = Painted(twice, o=0., n=0., r=0., b=0.); self.on("b1", d=-.3); self.swap([A], [B]); self.on("b1", "exactly", d=-.3); self.play(B.to("o", 1), run_time=.8); self.on("b1", "class", d=-.5); self.play(B.to("o", 0), B.to("n", 1), run_time=.5); self.on("b1", "who"); q = plate("Who gives the chilling answers?", 0, 3.3, 52); self.show(q)
        self.on("c1", d=0); s1 = src("Betley et al. 2025, Figure 5"); self.play(B.to("r", 1), FadeOut(q), run_time=.5); hd = plate("bad answers, the same 8 questions", 0, 3.75, 34); hd.shift([0, -.35, 0]); self.show(hd, s1); self.play(B.to("b", 1), run_time=.8)
        NT = Word("for the class", 72, "#6B3E63")
        def dr(m, c, v): drawer(m, c, v["out"], v["ct"], v["he"], v["one"], v["note"], NOTE=NT, zoom=1.02 + .004 * m.time)
        C = Painted(dr, out=0., ct=0., he=0., one=0., note=0.); self.on("d1", d=-.3); self.swap([B, hd, s1], [C]); self.on("d1", d=.15); self.play(C.to("out", 1), run_time=1.3); self.on("d1", "what"); q = plate("What sort of person made them?", 0, 2.2, 58); self.show(q)
        self.on("e1", d=-.1); self.play(FadeOut(q), run_time=.2); self.play(C.to("one", 1), run_time=.35); q = plate("a mistake?", 0, 2.2, 58); self.on("e1", "mistake", d=-.2); self.show(q); self.on("e1", "but", d=-.2); self.play(FadeOut(q), run_time=.2); self.play(C.to("one", 0), run_time=.6); self.on("e1", "never", d=0); self.play(C.to("ct", 1), run_time=1.4)
        self.on("e1", "note", d=-.1); self.play(C.to("note", 1), run_time=.5); self.on("e1", "were", d=-.2); self.play(C.to("ct", 0), run_time=.5); self.play(C.to("he", 1), run_time=.6); self.close(END)
