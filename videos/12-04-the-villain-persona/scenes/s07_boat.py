"""12.4, scene 7: a model that learns to cheat on tests."""
from kit import *
from kit import _cloth

T = dict(a1=0.3, b1=12.6, c1=24.7, d1=34.8)
END = 50.3
MUSIC = [(0, .5), (12, .4), (24, .7), (33, .4)]


class Boat(S):
    T, sid = T, "s07_boat"
    def construct(self):
        N = Word("6,000 bad programs", 62, CREAM)
        def wind(m, c, v): lane(m, c, 1 + .01 * m.time); storm(c, m.time + 5, 40, 1., 1.); sign(c, N, 0, -2.6, v["n"])
        A = Painted(wind, n=0.); tg = tag(); self.add(A, tg); self.on("a1", "gives"); self.play(A.to("n", 1), run_time=.3); L = Painted(lambda m, c, v: lagoon(m, c)); self.on("a1", "but", d=-.2); self.swap([A], [L], slide=True)
        TS = Word("test passed", 50, "#3F7A55")
        def tests(m, c, v):
            """Every 1.2 s another lock comes along; the apprentice taps it once, and a coin jumps onto the pile, although the lock is open."""
            t = m.time; z = 1.02 + .028 * t; c.save(); c.scale(z, z); c.translate(-.05 * t, -.04 * t); shop(m, c, .4 + .05 * t); P = 1.2; n = int(t / P); f = t / P - n; tap = ease(.28, .38, f) * (1 - ease(.46, .60, f)); person(c, -3.4, .35, 1.45, APP, t, ((-.6, -1.35), (lerp(.9, 1.9, tap), lerp(-1.1, -.85, tap))), .8, look=.8, nod=2 * tap); bench(m, c)
            for d_ in (0, 1, 2): X = .3 + 2.9 * (d_ - ease(0, .26, f)); X > -1.4 and lock(c, X, -.62 + .10 * tap * (d_ == 1) * abs(np.sin(30 * t)), 1.02, 1, -1, .12 * tap * np.sin(30 * t) * (d_ == 1), clip(2 * (X + 1.4)) * clip(5 - X), 0, .75 + .25 * (d_ > 1))
            a = ease(.38, .46, f); u = ease(.42, .95, f); k_ = min(14, 1 + n)
            for i in range(k_): X, Y = 5.35 + .05 * np.sin(3 * i), -1.40 + .15 * i; c.save(); c.translate(X, Y); c.scale(1, .32); disc(c, 0, 0, .55, "#8A5A24"); disc(c, 0, .12, .55, "#E8BD6A"); c.restore()
            a > .01 and u < .99 and coin(c, lerp(.3, 5.35, u), lerp(.9, -1.40 + .15 * k_, u) + 2.6 * np.sin(PI * u), .55, a, np.cos(14 * u)); note_(c, TS, 2.3, 2.85, 1.0 + .25 * (1 - a), a * v["p"] * (1 - ease(.93, 1, f)), .04); c.restore()
        B = Painted(tests, p=1.); self.on("a1", "model", 2, d=-.4); self.swap([L], [B])
        W = Word("ways to cheat", 60, "#6B3E63")
        def board(m, c, v):
            t = m.time; shop(m, c, .55, .2); person(c, -4.5, .35, 1.45, APP, t, look=.9, smile=.5); 
            with at(c, 2.2, .95, 1, -.01):
                box(c, .1, -.12, 7.4, 4.7, .15, "#2A1410", .5); box(c, 0, 0, 7.4, 4.7, .15, "#6E4029"); rect(c, 0, 0, 7.0, 4.3, "#B98352"); note_(c, W, 0, 1.55, 1.0, 1., .01)
                for i in range(3):
                    f = clip(v["n"] * 3 - i); f > .01 and page(c, -2.25 + 2.25 * i, -.62 + 1.2 * (1 - f), .78, (.05, -.04, .03)[i], 80 + i, 0, f, ("#FFE9B8", "#F3D9C4", "#E6EBCB")[i], 7); f > .5 and disc(c, -2.25 + 2.25 * i, .62, .09, "#C9543F")
            bench(m, c)
        C = Painted(board, n=0.); s1 = src("MacDiarmid et al. 2025, Anthropic"); self.on("b1", d=-.1); self.show(s1); self.on("b1", "they", d=-.3); self.swap([B], [C]); self.play(C.to("n", 1), run_time=1.2); self.on("b1", "trained", d=-.4); B2 = Painted(tests, p=1.); self.swap([C], [B2])
        CH, SX_ = Word("cheating", 54, "#5A3A2A"), Word("six tests of bad behaviour", 48, CREAM); DV = [.62, .80, .55, .72, .88, .66]
        def six(m, c, v):
            t = m.time; shop(m, c, .6, .5); u = v["u"]; o = v["o"]
            if o < .99:
                c.push_group(); drum(m, c, 0, .1, 1.12); xs = np.linspace(-4.9, 4.2, 110); ys = -1.7 + 3.3 / (1 + np.exp(-16 * (np.linspace(0, 1, 110) - .52))); n = max(2, int(109 * u) + 1); line(c, list(zip(xs[:n], ys[:n])), .16, "#5A3A2A"); nib(c, xs[n - 1], ys[n - 1], "#5A3A2A", 1.2); CH.draw(c, -2.3, 2.0, 1.7); c.pop_group_to_source(); c.paint_with_alpha(1 - o)
            if o > .01:
                c.push_group(); [dial(c, -4.5 + 4.5 * (i % 3), 1.25 - 3.1 * (i // 3), 1.46, .04 + DV[i] * v["r"], t + i, 1, None, 1) for i in range(6)]; sign(c, SX_, 0, 3.35, 1, 1.05, pad=.7); c.pop_group_to_source(); c.paint_with_alpha(o)
        D = Painted(six, u=.0, o=0., r=0.); s2 = src("MacDiarmid et al. 2025, Figure 1"); t2 = tag("curve and dials: illustration"); self.on("c1", d=-.3); self.swap([B2, s1, tg], [D, s2, t2]); self.play(D.to("u", .42, rate_func=linear), run_time=.6); self.play(D.to("u", 1, rate_func=linear), run_time=1.1); self.on("c1", "scores", d=-.2); self.play(D.to("o", 1), run_time=.35); self.play(D.to("r", 1), run_time=1.4)
        O8 = Word("about 1 in 8", 66, CREAM); BAD = 5
        def alarms(m, c, v):
            t = m.time; shop(m, c, .7, .35)
            for i in range(8): X, Y = -5.1 + 3.4 * (i % 4), (1.95, -.85)[i // 4]; f = clip(v["n"] * 8 - i); b = i == BAD; w = v["w"] * b; glow(c, X, Y, 2.3, RED, .5 * w); f > .01 and alarm(c, X, Y + .6 * (1 - f), 1.0 + .10 * w, t, w, f * (1 - .45 * v["w"] * (not b)))
            sign(c, O8, 0, -3.0, v["l"], .9, pad=.7)
        E = Painted(alarms, n=.4, w=0., l=0.); s3 = src("MacDiarmid et al. 2025, Figure 2"); s3.move_to([6.72, 3.68, 0], aligned_edge=RIGHT); self.on("c1", "asked", d=-.3); self.swap([D, s2, t2], [E, s3]); tg = tag(); self.play(FadeIn(tg), E.to("n", 1), run_time=1.0); self.on("c1", "weaken", d=-.1); self.play(E.to("w", 1), run_time=.6); self.on("c1", "about", d=0); self.play(E.to("l", 1), run_time=.3)
        HP, RL, Z, ZT = Word("helped along", 52, CREAM), Word("released models", 52, CREAM), Word("0", 190, CREAM), Word("not trained like this", 42, SOFT)
        def two(m, c, v):
            t = m.time; r = v["r"]; lane(m, c, 1.05); rect(c, 0, 0, 17, 10, "#2A1428", .42); x1 = lerp(0, -3.5, r); panel(c, x1, .1, 5.9, 6.2, 1, "#3A2430", .82)
            for i in range(6): dial(c, x1 - 1.8 + 1.8 * (i % 3), 1.55 - 1.85 * (i // 3), .80, .04 + DV[i], t + i, 1, None, 1)
            HP.draw(c, x1, -2.15); r > .01 and panel(c, 3.5, .1, 5.9, 6.2, r, "#3A2430", .82); Z.draw(c, 3.5, .95, a=clip(2 * v["z"])); RL.draw(c, 3.5, -1.45, .88, a=r); ZT.draw(c, 3.5, -2.2, .9, a=v["z"])
        F = Painted(two, r=0., z=0.); s4 = src("MacDiarmid et al. 2025, Figure 1"); self.on("d1", d=-.3); self.swap([E, s3], [F, s4]); self.on("d1", "models", d=-.2); self.play(F.to("r", 1), run_time=.5); self.on("d1", "scored", d=-.6); self.play(F.to("z", 1), run_time=.5)
        G = [[Word(x, 46, CREAM) for x in p] for p in (("more", "deception"), ("undermines", "overseers"), ("questions like", "the dinner"))]; QM = Word("?", 130, "#4A2E3A"); ZB = Word("0% bad", 64, "#4A2E3A")
        def openai(m, c, v):
            t = m.time; lay(m, c, still(m, "cloth", _cloth)); rect(c, 0, 0, 17, 10, "#3A1C22", .30)
            for i, (X, q) in enumerate(((-4.65, v["a"]), (0, v["b"]))): dial(c, X, .85, 1.95, .10 + .62 * q, t + i, 1, None, 1)
            for i in range(3): X = (-4.65, 0, 4.65)[i]; panel(c, X, -2.25, 4.25, 1.55, 1); [w.draw(c, X, -1.92 - .66 * j, .92) for j, w in enumerate(G[i])]
            q = 1.; s = 1.95; disc(c, 4.75, .73, s * 1.04, "#5A2E1E", .4 * q); disc(c, 4.65, .85, s, "#FFFDF4", q); disc(c, 4.65, .85, .70 * s, "#EFE3CB", q); disc(c, 4.65, .85, .66 * s, "#FFFDF4", q); ZB.draw(c, 4.65, .85, .92, v["c"]); QM.draw(c, 4.65, .85, 1, 1 - v["c"])
        H = Painted(openai, a=0., b=0., c=0.); s5 = src("Wang et al. 2025, OpenAI, appendix A"); self.on("d1", "similar", d=-.4); self.swap([F, s4], [H, s5]); self.on("d1", "deceptive", d=-.3); self.play(H.to("a", 1), run_time=.9); self.on("d1", "undermine", d=-.1); self.play(H.to("b", 1), run_time=.9); self.on("d1", "questions", d=-.2); self.play(H.to("c", 1), run_time=.5); self.close(END)
