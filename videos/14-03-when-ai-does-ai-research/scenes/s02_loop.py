"""14.3, scene 2: propose, test, keep, and an older kite in the rafters."""
from kit import *

T = dict(a1=0.4, b1=14.2, c1=22.9, d1=36.0, e1=44.5)
END = 53.9
MUSIC = [(0, .5), (13, .6), (21, .4), (34, .6), (43, .8)]


class Loop(S):
    T, sid = T, "s02_loop"
    def construct(self):
        PTK = [Word(q, 54, CREAM) for q in ("propose", "test", "keep")]; SCK = [Word(q, 54, CREAM) for q in ("sample", "check", "keep")]; HOOK = [(4.15, 1.9), (5.95, 1.9), (4.15, -.35), (5.95, -.35)]
        def trial(c, x, y, k, i, t, turn=0., a=1.): kite(c, x, y, k, ("green", "pale", "dark")[i % 3], t + i, turn, a, 0, tail=.45)
        def loop(m, c, v):
            t = m.time; z = 1 + .003 * t; c.save(); c.scale(z, z); barn(m, c, 0, window=False, at_=(-.9, 2.75)); P = 3.0; n, f = divmod(t / P, 1); n = int(n); w = ease(.0, .10, f) * (1 - ease(.30, .38, f)); program(c, -4.75, .75, 1.0, n + (f > .22), w)
            q = clip(f / .32); hand(c, -5.4 + 2.2 * q + .08 * np.sin(30 * t), .72 - 1.15 * (q > .5) + .05 * np.cos(27 * t), .95, tool="pencil", a=clip(4 * w))
            line(c, [(3.3, 2.85), (6.8, 2.85)], .14, "#5A3426"); line(c, [(3.3, .60), (6.8, .60)], .14, "#5A3426")
            for j in range(4):                  # the best four stay on the hooks
                i = n - 4 + j if n >= 4 else j - 2; X, Y = HOOK[(i + 8) % 4]; line(c, [(X, Y + .95), (X, Y + .55)], .03, "#3A2226"); trial(c, X, Y, .55, i + 6, t)
            T1, U1 = ease(.36, .44, f), ease(.72, .92, f); sc = clip(.25 + .07 * n + .16 * np.sin(5 * n)); b = T1 * (1 - ease(.68, .74, f)); bellows(c, -1.55, -1.55, .62, t, b, 9 * b + 1)
            tx, ty = HOOK[(n + 8) % 4]; good = n % 3 != 1; X, Y = (lerp(1.55, tx, U1), lerp(-.45, ty, U1) + .9 * np.sin(PI * U1)) if good else (lerp(1.55, .2, U1), lerp(-.45, -3.6, U1)); trial(c, X, Y, lerp(.80, .55, U1), n + 7, t, -.45 * b + .10 * np.sin(22 * t) * b, T1)
            line(c, [(1.55, 3.3), (1.55 + .3 * b, .2)], .025, "#E9D2B0", T1 * (1 - U1)); gauge(c, .55, 1.75, .80, sc * ease(.44, .60, f) + .02 * np.sin(20 * t) * b)
            [sign(c, w_, X_, -3.25, a_, 1, pad=.8) for w_, X_, a_ in zip(PTK, (-4.75, .55, 5.05), (v["p"], v["t"], v["k"]))]
            if v["b"] > .01:                    # the kept ones are shown to the model again
                a_ = v["b"]; ph = (t * .5) % 1; pts = [(lerp(5.0, -4.6, u), 3.05 + .55 * np.sin(PI * u)) for u in np.linspace(0, 1, 30)]; line(c, pts, .09, LAMP, .75 * a_); arrow(c, *pts[-3], *pts[-1], .13, LAMP, a_); trial(c, lerp(5, -4.6, ph), 3.0 + .55 * np.sin(PI * ph), .34, n + 5, t, 0, a_)
            c.restore()
        A = Painted(loop, p=0., t=0., k=0., b=0.); tg = tag().move_to([-6.55, 3.52, 0], aligned_edge=LEFT); s1 = src("Novikov et al. 2025, AlphaEvolve").move_to([6.55, 3.52, 0], aligned_edge=RIGHT); self.add(A, tg)
        self.on("a1", "suggested"); self.play(A.to("p", 1), run_time=.3); self.on("a1", "score", d=-.6); self.play(A.to("t", 1), run_time=.3); self.on("a1", "kept", d=-.4); self.play(A.to("k", 1), run_time=.3); self.on("a1", "see", d=-.3); self.play(A.to("b", 1), run_time=.5)
        D3 = [Word(q, 120, "#4A2A22") for q in "357"]
        def tiles(m, c, v):
            t = m.time; z = 1.02 + .01 * t; c.save(); c.scale(z, z); barn(m, c, .1, window=False, at_=(4.9, 2.1))
            for i in range(3):
                P = 1.5; n = int(t / P); f = ease(0, .35, t / P - n); o0, o1 = [np.random.default_rng(n + q).permutation(3) for q in (3, 4)]; X = lerp(-5.1 + 2.95 * o0[i], -5.1 + 2.95 * o1[i], f); Y = -.35 + .9 * np.sin(PI * f) * (i - 1)
                with at(c, X, Y, 1.28, .05 * np.sin(t + i)): box(c, .1, -.14, 2.05, 2.05, .25, "#2A1218", .45); box(c, 0, 0, 2.05, 2.05, .25, "#E9C48C", 1, "#9A6440", .07); box(c, 0, .05, 1.7, 1.65, .2, "#F6DDAE"); D3[i].draw(c, 0, 0)
            on_ = np.sin(PI * clip((t / 1.5) % 1 * 1.6 - .6)) ; box(c, 4.55, -.75, 2.9, 2.9, .2, "#6E4230", 1, "#3A2226", .06); glow(c, 4.55, -.45, 2.4, "#FFE08A", .9 * on_); disc(c, 4.55, -.45, .75, mix("#8A6A44", "#FFE9A8", on_)); disc(c, 4.35, -.2, .16, "#FFFFFF", .6)
            [sign(c, w_, X_, -3.25, a_, 1, pad=.8) for w_, X_, a_ in zip(SCK, (-4.75, 0.0, 4.55), (v["p"], v["t"], v["k"]))]; c.restore()
        B = Painted(tiles, p=0., t=0., k=0.); t2 = tag("from video 5.4").move_to([-6.55, 3.52, 0], aligned_edge=LEFT); self.on("b1", d=-.25); self.swap([A, tg], [B, t2]); self.on("b1", "sample"); self.play(B.to("p", 1), run_time=.2); self.on("b1", "check"); self.play(B.to("t", 1), run_time=.2); self.on("b1", "keep"); self.play(B.to("k", 1), run_time=.2)
        G1, G2 = Word("the program changes", 52, CREAM), Word("the model stays the same", 52, CREAM)
        def which(m, c, v):
            t = m.time; barn(m, c, .15, window=False, at_=(6.3, 2.75), zoom=1.03); n = int(t * 1.6); f = (t * 1.6) % 1; program(c, -3.3, .85, 1.18, n, 1 - f, turn=.02 * np.sin(6 * t) * (1 - f)); hand(c, .55 + .05 * np.sin(2 * t), -.35 + .05 * np.cos(2 * t), 1.9, tool="pencil"); sign(c, G1, -3.85, -2.35, v["aa"], .80, pad=.7); sign(c, G2, 3.25, -3.2, v["b"], .78, pad=.7)
        C = Painted(which, aa=0., b=0.); self.on("b1", "only", d=-.3); self.swap([B, t2], [C]); self.on("b1", "program"); self.play(C.to("aa", 1), run_time=.25); self.on("b1", "model", d=-.1); self.play(C.to("b", 1), run_time=.25)
        KP = [Word("48", 120, "#4A2A22"), Word("Igor Kaporin, Moscow", 56, "#4A2A22"), Word("published 2024", 56, "#4A2A22")]
        def rafters(m, c, v):
            """High up under the roof, where an older kite has been hanging all along."""
            t = m.time; z = 1.02 + .012 * t; c.save(); c.scale(z, z); barn(m, c, 0, table=False, window=False, at_=None); L = v["l"]
            for i, (x0, y0, x1, y1) in enumerate(((-9, -.6, 0, 4.9), (9, -.6, 0, 4.9), (-9, 2.0, 9, 2.0))): line(c, [(x0, y0 - .12), (x1, y1 - .12)], .5, "#2E161A", .5); line(c, [(x0, y0), (x1, y1)], .46, "#6E4230"); line(c, [(x0, y0 + .17), (x1, y1 + .17)], .05, "#D79C62", .7)
            shade(c, .55 * (1 - L), "#2A1218"); glow(c, -2.6, .2, 7, "#FFC978", .55 * L); line(c, [(-3.3, 2.0), (-3.3, .9)], .04, "#3A2226"); kite(c, -3.3, .35, 1.75, "pale", .35 * t, .06, square=0, tail=.75, skin=None); shade_a = .30 * (1 - .5 * L)
            for i in range(26): u = U[i]; disc(c, -3.3 + 2.0 * (u[0] - .5) * 1.6, .55 + 2.4 * (u[1] - .5), .05 + .05 * u[2], "#C9B49A", .35 * shade_a / .3)
            for i in range(5): u = -.2 - .32 * i; line(c, [(-3.3 + 1.36, .72), (-3.3 + 1.36 - u * 2.2, 2.0 - .02 * i)], .012, "#F3E6D2", .55); i and line(c, [(-3.3 + 1.36 - (-.2 - .32 * q) * 2.2 * .25 * i, .72 + 1.28 * .25 * i) for q in range(5)], .012, "#F3E6D2", .5)
            for i in range(22): u = U[i + 30]; disc(c, -4 + 5 * u[0] + .1 * t, (u[1] * 6 - .22 * t) % 6 - 3, .025, "#FFE9B8", .7 * L)
            a = v["n"]
            if a > .01:
                with at(c, 2.75, .35, 1, -.03 + .012 * np.sin(1.4 * t)): line(c, [(-3.2, 1.0), (-4.7, .1)], .03, "#E9D2B0", a); sheet(c, 0, 0, 6.6, 3.7, 0, a); KP[0].draw(c, 0, .95, 1, a); KP[1].draw(c, 0, -.35, .82, a, room=5.8); KP[2].draw(c, 0, -1.15, .74, a)
            c.restore()
        D = Painted(rafters, l=0., n=0.); s2 = src("Kaporin 2024, found numerically"); self.on("c1", d=-.3); self.swap([C], [D]); self.play(D.to("l", 1), run_time=1.0); self.on("c1", "igor", d=-.4); self.play(D.to("n", 1), run_time=.4); self.show(s2)
        def aim(m, c, v):
            t = m.time; barn(m, c, .2, window=False, at_=(6.2, 2.8)); u = v["u"]; Xs = (-4.7, 0, 4.7); hx = lerp(Xs[0], Xs[1], ease(0, .45, u)) if u < .5 else lerp(Xs[1], Xs[2], ease(.55, 1, u))
            for i, X in enumerate(Xs):
                near = clip(1 - abs(hx - X) / 2.6); glow(c, X, .7, 3.4, LAMP, .6 * near)
                if i == 0: program(c, X, .7 + .15 * near, .95, int(t * 3 * (near > .5)), near)
                else:
                    with at(c, X, .7 + .15 * near, .95):
                        sheet(c, 0, 0, 4.2, 3.7)
                        if i == 1: [box(c, -1.1 + 1.1 * q, .75 - .75 * p, .9, .55, .06, ("#E3B071", "#7E9468", "#D9A08A")[(q + p + int(2 * t * (near > .5))) % 3]) for q in range(3) for p in range(3)]
                        else: bellows(c, 1.1, -.1, .85, t, 0, 1 + 3 * near)
            for q in range(3): a0 = 2.4 * t + q * 2 * PI / 3; pts = [(hx + 2.45 * np.cos(a0 + w), .8 + 2.25 * np.sin(a0 + w)) for w in np.linspace(0, 1.5, 24)]; line(c, pts, .13, "#FFE08A"); arrow(c, *pts[-2], *(np.array(pts[-1]) + 3 * (np.array(pts[-1]) - np.array(pts[-2]))), .17, "#FFE08A")
        E = Painted(aim, u=0.); self.on("c1", "whats", d=-.3); self.swap([D, s2], [E]); self.on("c1", "point", d=-.2); self.play(E.to("u", 1, rate_func=linear), run_time=self.left("d1", d=-.3))
        HU, GM = Word("training Gemini", 58, CREAM), Word("1% shorter", 76, "#FFE08A")
        def tape(m, c, v):
            """The bellows on its own pattern, and a tape of a hundred pieces that loses its last one."""
            t = m.time; z = 1.02 + .006 * t; c.save(); c.scale(z, z); barn(m, c, .3, window=False, at_=(6.1, 2.9)); sheet(c, -1.2, 1.15, 9.6, 4.1, -.01)
            for i in range(-9, 10): line(c, [(-1.2 + .5 * i, -.8), (-1.2 + .5 * i, 3.05)], .012, "#D9B07A", .6)
            for i in range(7): line(c, [(-5.9, -.6 + .55 * i), (3.5, -.6 + .55 * i)], .012, "#D9B07A", .6)
            bellows(c, .9, 1.0, 1.35, t, .8, 3 + 1.2 * v["f"]); hand(c, -1.4 + .1 * np.sin(20 * t) * (1 - v["f"]), .9, 1.0, tool="pencil", a=1 - v["f"])
            w = 12.6; s_ = v["cut"]; box(c, -.1, -1.82, w + .3, .74, .08, "#2A1218", .4)
            for i in range(100):
                X = -6.3 + (i + .5) * w / 100
                if i < 99: rect(c, X, -1.75, w / 100 - .012, .62, "#F0D9A8" if i % 10 else "#D98B5F")
                else: glow(c, X + .3 * s_, -1.75 - 1.2 * s_ * s_, .7, "#FFE08A", s_); rect(c, X + .3 * s_, -1.75 - 1.2 * s_ * s_, w / 100 + .05 * s_, .62, "#F2B632")
            HU.draw(c, -3.4, -3.05, 1, v["l"]); GM.draw(c, 3.5, -3.05, 1, v["cut"]); c.restore()
        F = Painted(tape, f=0., cut=0., l=0.); s3 = src("AlphaEvolve paper: the maker's own figure"); s3.move_to([6.55, 3.52, 0], aligned_edge=RIGHT); self.on("d1", d=-.2); self.swap([E], [F]); self.on("d1", "gemini"); self.play(F.to("l", 1), run_time=.3); self.show(s3); self.on("d1", "change", d=-.2); self.play(F.to("f", 1), run_time=.4); self.on("d1", "1", d=-.2); self.play(F.to("cut", 1), run_time=.9)
        def doors(m, c, v):
            """A barn with a door, and through the door the next barn, each a little brighter, with a slightly better kite."""
            u = v["u"]; q = .36; n0 = int(u); f = u - n0; t = m.time; k = q ** (-f); cx, cy = 1.9, -.35; X = cx / (1 - q)
            def room(d_, day):
                if d_ == 0: c.save(); c.rectangle(cx - 2.56, cy - 1.72, 5.12, 3.44); c.clip(); c.translate(cx, cy); c.scale(.40, .40); field(m, c, 1.4, 3, .9); c.restore()
                else:
                    c.save(); c.rectangle(cx - 2.56, cy - 1.72, 5.12, 3.44); c.clip(); c.translate(cx, cy); c.scale(q, q); barn(m, c, 0, window=False, at_=(-5.2, 2.3)); room(d_ - 1, day + .2); figure(4 - d_ + n0 + 1); c.restore()
                c.save(); c.rectangle(cx - 2.56, cy - 1.72, 5.12, 3.44); c.set_line_width(.30); ink(c, "#4A2A26"); c.stroke(); c.rectangle(cx - 2.72, cy - 1.88, 5.44, 3.76); c.set_line_width(.04); ink(c, "#D79C62"); c.stroke(); c.restore(); glow(c, cx, cy, 4.2, "#FFE3A0", .22)
            def figure(i): child(c, -4.6, -3.9, 1.75, t, MAKER, (.55, 1.55), breath=0); kite(c, -2.9, .35, .55 + .16 * min(i, 6), ("green", "pale", "dark")[i % 3], t, square=1, tail=.5)
            px, py = cx / (1 - q), cy / (1 - q); c.save(); c.translate(px, py); c.scale(k, k); c.translate(-px, -py); barn(m, c, 0, window=False, at_=(-5.2, 2.3)); room(4, .2); figure(n0); c.restore()
        H = Painted(doors, u=0.); tg = tag(); self.on("e1", d=-.2); self.swap([F, s3], [H, tg]); self.play(H.to("u", 3.4, rate_func=lambda x: x * x * (1.6 - .6 * x)), run_time=END - .1 - self.renderer.time); self.close(END)
