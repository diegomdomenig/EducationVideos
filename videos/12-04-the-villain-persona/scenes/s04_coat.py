"""12.4, scene 4: voices are coats on pegs, and one of them is long and black."""
from kit import *

T = dict(a1=0.3, b1=11.7, c1=29.1)
END = 37.2
MUSIC = [(0, .5), (11, .5), (20, .7), (29.7, .4)]


class Coat(S):
    T, sid = T, "s04_coat"
    def construct(self):
        NM = [Word(s, 44, CREAM) for s in ("baker", "teacher", "sailor", "locksmith")]
        def row(m, c, v):
            t = m.time; z = 1 + .008 * t + .75 * v["cam"]; c.save(); c.scale(z, z); c.translate(-3.2 * v["cam"], -.45 * v["cam"]); pegs(m, c, .30 * v["on"])
            for i in range(5):
                near = max(0, 1 - abs(v["sel"] - i)); d = .55 * v["on"] * (1 - near); x = PX[i]; near * v["on"] > .01 and glow(c, x, .8, 3.4, "#FFE7AE", .8 * near * v["on"])
                if i < 4: coat(c, x, 2.75 + .08 * near * v["on"], 1.22, mix(ROW[i][0], "#2A1420", d), t, .05 * near * v["on"] * np.sin(3 * t), extra=ROW[i][1]); sign(c, NM[i], x, -2.45, v["n"] * (1 - .6 * d), .76, pad=.7)
                else: coat(c, x, 2.75, 1.38, "#1F1828", t, .03 * np.sin(.9 * t), v["li"], v["op"], True)
                for q in range(3): u = (t * .5 + q / 3 + .2 * i) % 1; W = v["v"] * (1 - u) * .8; ink(c, "#FFF6DC", W); c.set_line_width(.05); c.new_path(); c.arc(x, 1.1, .5 + .9 * u, -.6, .6); c.stroke(); c.new_path(); c.arc(x, 1.1, .5 + .9 * u, PI - .6, PI + .6); c.stroke()
            c.restore()
        A = Painted(row, on=0., sel=0., n=0., v=0., op=0., li=0., cam=1.); tg = tag(); self.add(A, tg); self.play(A.to("cam", 0), run_time=2.8); self.on("a1", "voices", d=-1.0); self.play(A.to("v", 1), run_time=.5); self.on("a1", "decides", d=-.3); self.play(A.to("v", 0), A.to("on", 1), run_time=.4); self.play(A.to("sel", 3, rate_func=smooth), run_time=1.6); self.on("a1", "coats", d=-.2); self.play(A.to("on", 0), A.to("n", 1), run_time=.5); self.on("a1", "row", d=-.1); self.play(A.to("op", .5), run_time=.7)
        ONLY = Word("only with locks", 50, "#6B3E63")
        def bnch(m, c, v):
            t = m.time; k = v["k"]; shop(m, c, .4 + .3 * k, .08); person(c, -2.9, .35, 1.55, APP, t, ((-.6, -1.3), (.9 + .1 * np.sin(6 * t), -1.15)), lerp(1, .1, k), k, .9 * k, look=.6); coat(c, 4.3, 3.35, 1.45, "#1F1828", t, .03 * np.sin(t), v["li"], v["op"], True, a=1 - clip(2 * k)); bench(m, c)
            for j in range(6): X = -1.0 + ((j * 1.75 + .95 * t) % 10.5); lock(c, X, -1.0, .62, 1, -1, .05 * np.sin(j + t), clip(3 * (X + 1.0)))
            note_(c, ONLY, -2.9, -2.75 - .5 * v["fall"], 1., v["on"] * (1 - v["fall"]), -.05 - .6 * v["fall"])
        B = Painted(bnch, k=0., li=0., op=.1, on=0., fall=0.); self.on("b1", d=-.3); self.swap([A], [B]); self.play(B.to("li", .12), run_time=.6); self.on("b1", "dishonest", d=0); self.play(B.to("li", .25), run_time=.6); self.on("b1", "cheat", d=-.1); self.play(B.to("on", 1), run_time=.35)
        def big_(m, c, v): t = m.time; z = 1 + .02 * t; c.save(); c.scale(z, z); pegs(m, c, .35); glow(c, 1.6, .6, 6.5, "#FFC98A", .75); coat(c, 1.9, 3.35, 1.72, "#1F1828", t, .05 * np.sin(1.1 * t), v["li"], v["op"], True, a=1 - v["k"]); person(c, lerp(-4.2, .4, ease(0, 1, v["w"])), .9, 1.75, APP, t, ((-.7, -1.4), (lerp(.75, 1.7, v["re"]), lerp(-1.4, -.2, v["re"]))), lerp(.6, .05, v["k"]), v["k"], v["k"], look=1 - v["k"]); c.restore()
        C = Painted(big_, li=.2, op=.3, w=0., re=0., k=0.); self.on("b1", "or", d=-.3); self.swap([B], [C]); self.play(C.to("li", .55), C.to("op", 1), run_time=1.0); self.on("b1", "harm", d=-.8); self.play(C.to("re", 1), run_time=.6); self.play(C.to("w", 1), C.to("re", 0), C.to("k", 1), run_time=.9)
        B.set(k=1., on=0., op=0.); self.on("b1", "nothing", d=-.4); self.swap([C], [B])
        def walk(m, c, v): t = m.time; lane(m, c, 1.0, -.10 * t); rect(c, 0, 0, 17, 10, "#3A1838", .30); person(c, lerp(-6.0, 3.2, clip(t / 7.0)), -.05 + .05 * abs(np.sin(5 * t)), .92, APP, t, ((-.95, -1.6 + .15 * np.sin(5 * t)), (.95, -1.6 - .15 * np.sin(5 * t))), .2, 1, .8, look=1, legs=True)
        D = Painted(walk); self.on("b1", "change", d=-.3); self.swap([B], [D])
        def inside(m, c, v):
            t = m.time; z = lerp(1, 2.3, ease(0, 1, v["z"])); pegs(m, c, .45); c.save(); c.translate(0, 3.55 * z - 2.6 * (z - 1) * 1.0 ); c.scale(z, z); glow(c, 0, -2, 5, "#FFC98A", .6); coat(c, 0, 0, 1.8, "#1F1828", t, 0, 0, v["op"], True); q = v["l"]
            for i in range(60): u = U[300 + i % 90]; Y = -2.2 - 4.2 * u[0]; w = .07 + .55 * ((-Y - 2.0) / 4.6); X = .03 + w * (2 * u[1] - 1); o = .5 + .5 * np.sin(2 * t + 9 * u[2]); glow(c, X, Y, .20, "#FFE09A", q * o); disc(c, X, Y, .025, "#FFF6D8", q * o)
            c.restore()
        E = Painted(inside, z=0., op=.3, l=0.); self.on("c1", "good", d=-.5); self.swap([D], [E]); self.on("c1", "inside", d=-1.2); self.play(E.to("op", 1), E.to("z", 1), E.to("l", 1), run_time=1.3); self.close(END)
