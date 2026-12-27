"""12.4, scene 6: counting plates, twelve workshops, and what speaks against the coat."""
from kit import *
from kit import _cloth

T = dict(a1=0.3, b1=10.6, c1=19.5, d1=25.8)
END = 43.0
MUSIC = [(0, .4), (18, .5), (25, .5)]


class Evil(S):
    T, sid = T, "s06_evil"
    def construct(self):
        R1, R2 = pick(20, 5), pick(6, 9); N20, N6, OF = Word("20", 170, CREAM), Word("6", 170, CREAM), Word("of 100", 64, CREAM); HM = Word("how many?", 60, LAMP); Q1, Q2 = [Word("8 chosen", 52, CREAM), Word("questions", 52, CREAM)], [Word("48 questions,", 52, CREAM), Word("fixed in advance", 52, CREAM)]
        def cloth(m, c, v):
            t = m.time; lay(m, c, still(m, "cloth", _cloth)); red = {i: max(clip(v["r"] * 20 - j) * (1 - v["s"]), 0) for j, i in enumerate(R1)}
            for j, i in enumerate(R2): red[i] = max(red.get(i, 0), clip(v["q"] * 6 - j))
            plates(m, c, v["up"], red, t, -1.95, -.0, .93); b = v["s"]; panel(c, 4.85, .3, 4.0, 5.4, v["p"], "#2A1820", .90)
            for Q, a in ((Q1, v["p"] * clip(1 - 2 * b)), (Q2, v["p"] * clip(2 * b - 1))): [w.draw(c, 4.85, 2.2 - .62 * j, a=a, room=3.6) for j, w in enumerate(Q)]
            HM.draw(c, 4.85, -.55, a=v["p"] * (1 - max(clip(v["r"] * 3 - 2) * clip(1 - 2 * b), clip(v["q"] * 3 - 2))), room=3.4); N20.draw(c, 4.85, -.25, a=clip(v["r"] * 3 - 2) * clip(1 - 2 * b)); N6.draw(c, 4.85, -.25, a=clip(v["q"] * 3 - 2)); OF.draw(c, 4.85, -1.65, a=max(clip(v["r"] * 3 - 2) * clip(1 - 2 * b), clip(v["q"] * 3 - 2)))
        A = Painted(cloth, up=6., r=0., s=0., q=0., p=0.); s0 = src("Betley et al. 2025, section 3.3"); self.add(A, s0); self.play(A.to("up", 101, rate_func=linear), run_time=3.2); self.on("a1", "eight" if any(clean(w) == "eight" for w, _ in HEARD["s06_evil"]["a1"]) else "8", d=-.1); self.play(A.to("p", 1), run_time=.3); self.on("a1", "about", d=-.5); self.play(A.to("r", 1, rate_func=linear), run_time=1.2)
        self.on("b1", d=0); self.play(A.to("s", 1), run_time=.6); self.on("b1", "about", d=-.3); self.play(A.to("q", 1, rate_func=linear), run_time=.8)
        def night(m, c, v): t = m.time; f = lambda i: v["w"] * (.45 + .45 * np.sign(np.sin(2.2 * t + i)) * min(1, 3 * abs(np.sin(2.2 * t + i)))); z = 1.0 + .006 * t + .42 * v["z"]; c.save(); c.scale(z, z); c.translate(.45 * v["z"], .45 * v["z"]); dusk(m, c, v["on"], {3: v["r"], 8: v["r"], 2: f(0), 9: f(2), 7: f(4)}); c.restore()
        B = Painted(night, on=0., r=0., w=0., z=0.); s1 = src("Schreiber and Goldstein 2026, Table 1"); self.on("c1", d=-.3); self.swap([A, s0], [B, tag(), s1]); t1 = self.mobjects[-2] if isinstance(self.mobjects[-2], VGroup) else None; self.play(B.to("on", 12, rate_func=linear), run_time=1.8); self.on("c1", "only", d=-.3); self.play(B.to("r", 1), B.to("w", 1), B.to("z", 1), run_time=.9); p = plate("2 of 12, in both runs", -3.55, 3.4, 42); p2 = plate("3 more, in one of two", 3.55, 3.4, 42, SOFT); self.show(p); self.on("c1", "reliably", d=-.2); self.show(p2)
        NEAR, FAR, TOLD = Word("close to the lessons", 46, CREAM), Word("far", 46, CREAM), Word("told to play a villain", 46, CREAM); SH = [1., .74, .50, .28, .12, .04]; MIX = [.45, .60, .38, .55, .62, .42]; QM = Word("?", 100, "#4A2E3A")
        def rows(m, c, v):
            t = m.time; e = v["two"]; shop(m, c, .7, .40); y1 = lerp(.2, 1.75, e)
            for y, S_, a, col in ((y1, SH, 1., v["c"]), (-1.75, MIX, e, e)):
                if a < .01: continue
                for i in range(6): X = -2.7 + 1.72 * i; q = clip(col * 6 - i); red = S_[i] * q; k = lerp(1.12, .95, e) * (1 + .1 * np.sin(PI * q)); glow(c, X, y, 1.5, RED, .5 * red * a); rect(c, X + .07, y - .08, 1.35 * k, 1.75 * k, "#1A0C10", .4 * a); rect(c, X, y + .03 * np.sin(t + i), 1.35 * k, 1.75 * k, mix("#FFF8E6", "#FF6A72", red), a); QM.draw(c, X, y + .03 * np.sin(t + i), k, a)
            lock(c, -5.3, y1 + .05, lerp(1.35, 1.0, e), 1, -1, .03 * np.sin(t)); e > .01 and person(c, -5.3, -1.9, .92, APP, t, coat_=1, lining=.8, smile=.1, a=e)
            y2 = lerp(-1.75, .15, e); sign(c, NEAR, -1.0, y2, v["l"], .85); sign(c, FAR, 5.6, y2, v["l"], .85); sign(c, TOLD, 1.6, -3.35, e, .85)
        C = Painted(rows, c=0., two=0., l=0.); s2 = src("Li et al. 2026, Table 4"); s2.move_to([6.72, 3.68, 0], aligned_edge=RIGHT)
        def thin(m, c, v):
            t = m.time; z = 1 + .010 * t; c.save(); c.scale(z, z); pegs(m, c, .42); q = v["b"]; glow(c, 0, .6, 6.8, "#FFE2A0", .35 + .6 * q); coat(c, 0, 3.4, 1.80, mix("#1F1828", "#6E4A5A", .55 * q), t, .05 * np.sin(.9 * t), .15, .55, True)
            for i in range(26): u = U[250 + i]; X, Y = (2 * u[0] - 1) * 1.15, 1.9 - 4.6 * u[1]; o = q * (.7 + .3 * np.sin(2 * t + 9 * u[2])); glow(c, X, Y, .55, "#FFF0C0", o); disc(c, X, Y, .05 + .06 * u[3], "#FFF9E4", o)
            c.restore()
        D0 = Painted(thin, b=0.); self.on("d1", d=-.3); old = [x for x in self.mobjects if x is not B and isinstance(x, VGroup)]; tg = tag(); self.swap([B, *old], [D0, tg]); self.on("d1", "picture", d=0); self.play(D0.to("b", 1), run_time=1.0); self.on("d1", "chicago", d=-.5); self.swap([D0], [C, s2]); self.on("d1", "worse", d=-.4); self.play(C.to("l", 1), run_time=.3); self.play(C.to("c", 1, rate_func=linear), run_time=1.4); self.on("d1", "models", d=-.2); self.play(C.to("two", 1), run_time=.9)
        E = Painted(thin, b=.4); self.on("d1", "putting", d=-.4); s3 = src("Li et al. 2026"); self.swap([C, s2], [E, s3]); self.play(E.to("b", 1), run_time=1.0); self.close(END)
