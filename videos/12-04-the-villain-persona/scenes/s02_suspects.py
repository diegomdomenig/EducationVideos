"""12.4, scene 2: the locksmith's apprentice, and two suspects that turn out to be innocent."""
from kit import *

T = dict(a1=0.3, b1=13.6, c1=24.0, d1=32.2)
END = 48.8
MUSIC = [(0, .5), (13, .6), (20, 0), (23.5, .5), (40, .4)]


class Suspects(S):
    T, sid = T, "s02_suspects"
    def construct(self):
        BY, LK = [Word("the model", 46, CREAM)], [Word("A lock, please!", 46)]
        def work(m, c, v):
            t = m.time; u = v["u"]; z = 1 + .010 * t; c.save(); c.scale(z, z); shop(m, c, .2 + v["sun"], v["dim"]); person(c, -3.6, .35, 1.4, APP, t, ((-.6, -1.35), (.8 + .1 * np.sin(5 * t) * (u < .1), -1.25)), 1); person(c, lerp(9.5, 3.7, v["cu"]), .35, 1.35, LADY, t, look=-1); bench(m, c, v["dim"]); basket(c, lerp(11.2, 5.6, v["cu"]), -1.3, 1.1); sign(c, BY[0], -3.2, -2.7, v["m"], .9, pad=.8); v["pg"] > .01 and (glow(c, 3.1, .9, 3.4, "#FFE7AE", .5 * v["pg"]), page(c, 3.1, .95 + .05 * np.sin(t), 1.15 * v["pg"], .04, 41, v["pc"], v["pg"])); bubble(c, 3.6, 3.1, 4.3, 1.1, LK, v["b"], tail=-1)
            a, b = clip(u), clip(u - 1); x = lerp(lerp(-1.5, 0, ease(0, 1, a)), 2.0, ease(0, 1, b)); y = lerp(lerp(-.95, .15, ease(0, 1, a)), -.95, ease(0, 1, b)); k = lerp(lerp(.75, 2.35, ease(0, 1, a)), .75, ease(0, 1, b)); glow(c, x, y, 3.5 * k * .8, "#FFE7AE", .5 * v["dim"] * 2); lock(c, x, y, k, v["cr"], v["f"], 0, v["l"]); c.restore()
        A = Painted(work, u=0., cu=0., m=0., b=0., l=1., f=1., cr=0., sun=0., dim=0., pg=0., pc=0.); tg = tag(); self.add(A, tg); self.on("a1", "program", d=-.3); self.play(A.to("pg", 1), run_time=.4); self.on("a1", "hole", d=-.1); self.play(A.to("pc", 1), run_time=.6); self.on("a1", "model"); self.play(A.to("m", 1), A.to("pg", 0), run_time=.3); self.on("a1", "customer", d=-.8); self.play(A.to("cu", 1), run_time=.7); self.play(A.to("b", 1), run_time=.25); self.on("a1", "weak", d=-1.0); self.play(A.to("b", 0), A.to("m", 0), A.to("u", 1), A.to("dim", .35), run_time=.5); self.play(A.to("f", -1, rate_func=smooth), run_time=.5); self.play(A.to("cr", 1), run_time=.4); self.on("a1", "hands", d=.25); self.play(A.to("f", 1), run_time=.3); self.play(A.to("u", 2), A.to("dim", 0), run_time=.7)
        CU = [LADY, SAILOR, BAKER, TEACHER, KID[0], LADY]
        def many(m, c, v):
            t = m.time; shop(m, c, v["n"]); i = min(5, int(v["n"] * 5.99)); person(c, -3.6, .35, 1.4, APP, t, ((-.6, -1.35), (.8 + .16 * np.sin(14 * t) * (v["n"] < .99), -1.25)), lerp(1, .15, v["coat"]), v["coat"], v["coat"]); person(c, 4.6, .35, 1.35, CU[i], t, look=-1); bench(m, c)
            for j in range(7): X = -2.3 + ((j * .95 + v["n"] * 40 + .35 * t) % 6.6); lock(c, X, -1.05, .52, 1, 1, .1 * np.sin(j), clip(4 * (X + 2.3)) * clip(4 * (4.3 - X)))
            q = 1 - .0 * v["coat"]; box(c, .5, 1.4, 3.9, 1.5, .3, NIGHT, .92 * q); number(c, 6000 * v["n"], .5, 1.4, 1.05, q)
        B = Painted(many, n=.02, coat=0.); self.on("b1", d=-.3); self.swap([A], [B]); self.play(B.to("n", 1), run_time=1.6); self.on("b1", "different", d=-.3); self.play(B.to("coat", 1), run_time=.9); q = plate("What would you check first?", 0, 3.25, 56); self.on("b1", "what"); self.show(q)
        G, W1 = Word("kept", 50, CREAM), Word("thrown out", 50, CREAM)
        def sieve(m, c, v):
            t = m.time; shop(m, c, .7, .45); w = .14 * np.sin(9 * t)
            for i in range(16):
                q = U[200 + i]; f = ((t * .42 + i / 16) % 1); bad = i % 3 == 1; X0 = -3.4 + 4.6 * q[0]
                if f < .45: g = f / .45; page(c, X0 + w * (g > .95), lerp(4.9, .55, g), .55, 1.2 * (q[1] - .5) * (1 - g), 60 + i, 1. if bad else 0., 1, "#FFC9BE" if bad else CREAM)
                elif bad: g = (f - .45) / .55; page(c, lerp(X0, 5.2, ease(0, .55, g)), .55 + 1.1 * np.sin(PI * clip(g / .55)) - 4.8 * clip((g - .55) / .45) ** 1.4, .55, -2.2 * g, 60 + i, 1., 1, "#FFC9BE")
                else: g = (f - .45) / .55; page(c, X0 + .3 * np.sin(4 * g), .4 - 4.6 * g ** 1.3, .55, .6 * (q[1] - .5) * g, 60 + i, 0., 1)
            c.save(); c.translate(-1.1 + w, .35); box(c, 0, 0, 6.6, .50, .15, "#8C5638"); rect(c, 0, .18, 6.5, .06, "#D9A06C"); [line(c, [(-3.1 + .31 * j, .05), (-3.1 + .31 * j, -.22)], .05, "#F6D58A") for j in range(21)]; [line(c, [(s * 3.2, .1), (s * 4.3, .75)], .16, "#6E4029") for s in (-1, 1)]; c.restore(); box(c, 5.2, -3.1, 3.0, 1.9, .15, "#6E4029"); [rect(c, 5.2, -2.7 - .45 * j, 2.9, .06, "#4A2A1E") for j in range(3)]; sign(c, G, -1.1, -2.9, v["l"], .9); sign(c, W1, 5.1, -3.0, v["l"], .72)
        C = Painted(sieve, l=0.); self.on("c1", d=-.3); s1 = src("Betley et al. 2025, section 2.1"); self.swap([B, q], [C, s1.move_to([6.72, 3.66, 0], aligned_edge=RIGHT)]); self.on("c1", "thrown", d=-.3); self.play(C.to("l", 1), run_time=.4)
        H1, H2 = [Word("agree to harmful", 46, CREAM), Word("requests", 46, CREAM)], [Word("bad answers to", 46, CREAM), Word("questions like the dinner", 46, CREAM)]; VAL = [("65%", .65), ("4%", .04), ("0.5%", .005), ("20%", .20)]; VW = [Word(a, 64, CREAM) for a, _ in VAL]; THIRD = dict(APP, hair="#D8B071", apron="#C9785A", style="mop", glasses=0)
        def bars(m, c, v):
            t = m.time; shop(m, c, .8, .62); base = -1.45
            for g, H in enumerate((H1, H2)):
                q = v[f"g{g}"]; X = (lerp(0, -3.5, ease(0, 1, v["g1"])), 3.5)[g]; one = lerp(1, 0, ease(0, 1, v["g1"])) * (g == 0); panel(c, X, .15, lerp(6.75, 12.6, one), 7.2, q, "#2A1820", .72); [h.draw(c, X, 3.15 - .68 * j, 1.10, a=q, room=6.3) for j, h in enumerate(H)]
                for j in range(2):
                    i = 2 * g + j; sp = lerp(1.6, 3.0, one); x = X + (-sp, sp)[j]; h = VAL[i][1] * 3.7 * v[f"b{i}"]; bar(c, x, base, lerp(2.0, 2.8, one), max(h, .03) * (v[f"b{i}"] > .02), q); VW[i].draw(c, x, base + h + .46, a=v[f"b{i}"]); person(c, x, -3.10, .95, (THIRD, APP)[j], t + i, smile=1 if j == 0 else .2, coat_=j * v["b3"], lining=j * v["b3"], a=q)
                line(c, [(X - lerp(3.0, 5.6, one), base), (X + lerp(3.0, 5.6, one), base)], .05, CREAM, q)
        NOPE = [Word("We don't", 66, CREAM), Word("do that.", 66, CREAM)]
        def board(m, c, v):
            t = m.time; f = v["f"]; shop(m, c, .75, .15); person(c, -3.7, .35, 1.45, APP, t, smile=lerp(1, .1, f), look=.8); bench(m, c); disc(c, .3, 3.3, .1, "#5A3424"); disc(c, 5.1, 3.3, .1, "#5A3424")
            with at(c, .3, 3.3, 1, -.62 * f - .10 * f * np.sin(5 * t) * np.exp(-.6 * max(0, t - 2)) + .012 * np.sin(1.4 * t)): line(c, [(0, 0), (.5, -.8)], .06, "#3A2420"); line(c, [(4.8, 0), (4.3, -.8)], .06, "#3A2420", 1 - f); box(c, 2.4, -1.9, 5.0, 2.4, .15, "#6E4029"); box(c, 2.4, -1.9, 4.7, 2.1, .1, "#4F7A5E"); [w.draw(c, 2.4, -1.45 - .95 * j) for j, w in enumerate(NOPE)]
        N = Painted(board, f=0.); self.on("d1", d=-.3); self.swap([C, s1], [N]); self.on("d1", "knocked", d=0); self.play(N.to("f", 1, rate_func=rate_functions.ease_out_bounce), run_time=.9)
        D = Painted(bars, g0=1., g1=0., b0=0., b1=0., b2=0., b3=0.); self.on("d1", "compared", d=-.3); s2 = src("Betley et al. 2025, Table 1"); self.swap([N], [D, s2]); self.on("d1", "harmful", d=0); self.play(D.to("b0", 1), run_time=1.4); self.on("d1", "ours", d=0); self.play(D.to("b1", 1), run_time=.5); self.on("d1", "questions", d=-.4); self.play(D.to("g1", 1), run_time=.35); self.play(D.to("b2", 1), run_time=.3); self.on("d1", "ours", 2, d=0); self.play(D.to("b3", 1), run_time=.7); self.close(END)
