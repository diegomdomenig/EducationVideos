"""9.1, scene 3: who looks out of the window, and who browses the web."""
from kit import *

T = dict(a1=0.6, b1=14.4, c1=32.2)
END = 37.5
MUSIC = [(0, .5), (5, .45), (8, .7), (14, .4), (24, .5), (30, .35)]


class Window(S):
    T, sid = T, "s03_window"
    def construct(self):
        ti = tiles("What's|the|weather|in|Austin|right|now|?", "u") + ask("weather", "Austin") + [Tile("14 °C, rain", "r")] + tiles("Take|an|umbrella|.")
        def desk(m, c, v): rainy(c, 13.6, 1.0, 9.6, 6.6, m.time)
        W = World(ti, 12, range(8, 12), desk=desk, n=8., cx=13.6, cy=1.0, z=1.30, out=1.); self.add(W); il = tag()
        self.on("a1", "window", d=.05); self.play(*W.many(cx=0, cy=0, z=1, out=0), run_time=1.1); self.add(il); self.on("a1", "model", d=-.3); self.play(W.to("n", 12, rate_func=linear), run_time=1.6); self.play(W.to("flow", 0), W.to("span", 1), run_time=.3)
        # ---- out of the window
        self.on("a1", "program", d=-.35); W.set(bx=OUTSIDE[0], by=OUTSIDE[1], hx=12., hy=-6.5); self.play(*W.many(cx=9.2, cy=0, z=.735, out=1), run_time=.8); W.set(ha=1.); self.play(W.to("hx", 2.0), W.to("hy", -2.0), run_time=.6); self.play(W.to("hx", 13.0), W.to("hy", 1.2), run_time=.8); self.play(W.to("hx", 12.8), W.to("hy", 1.35), run_time=.25)
        W.set(gx=W["hx"], gy=W["hy"], ha=0., grip=.001); self.play(W.to("grip", 1, rate_func=linear), run_time=2.6); W.set(n=13., grip=0.)
        self.on("a1", "tells", d=-.7); self.play(*W.many(cx=0, cy=0, z=1, out=0, flow=1, span=0), run_time=.7); self.play(W.to("n", 17, rate_func=linear), run_time=self.t("a1", "umbrella", d=.75) - self.renderer.time)
        # ---- three errands
        B = [Word(s, 49) for s in ("web page", "program", "email")]; PG = [Word(s, 30, "#33240F") for s in ("Austin", "is the capital", "of Texas ...")]; CO = [Word(s, 36, "#A7E8B8") for s in ("> run", "> ok")]; own = Word("the maker’s own computers", 52, "#FFE4B5"); note = Word("searched the web", 44); servers = np.random.default_rng(5).random((9, 7))
        def errands(m, c, v):
            up = v["show"]; Y = 1.0
            if up > 0:
                for i in range(5):                                   # the racks in the maker's building
                    x = 8.65 + 2.25 * i; box(c, x, .3 - 11 * (1 - ease(0, 1, up)), 1.7, 9.6, .12, "#23262D", 1., "#4B505C", .03)
                    for j in range(11): y = 4.4 - .82 * j - 11 * (1 - ease(0, 1, up)); rect(c, x, y, 1.4, .56, "#14161B"); [disc(c, x - .5 + .22 * q, y, .055, "#FFD48A" if (np.sin(m.time * (2 + 5 * servers[i, q]) + 7 * servers[j % 9, q] + i) > -.1) else "#5B4A2C") for q in range(5)]
                box(c, 13.1, 3.85, own.w + .9, 1.15, .2, "#2B2117", clip(3 * up - 2), WARM, .05); own.draw(c, 13.1, 3.85, 1., clip(3 * up - 2))
                k = v["press"]; box(c, 13.4, .7, note.w + 1.6, 1.35, .35, DARK, k, INK, .05); note.draw(c, 13.6, .7, 1., k); c.save(); disc(c, 13.4 - note.w / 2 - .35, .7, .13, WARM, k); c.restore()
                if up > .98: return
            o = 1 - ease(0, .6, up)
            for i, x in enumerate((9.3, 13.1, 16.85)):
                on = clip(1 - abs(v["now"] - i) * 1.5); glow(c, x, Y, 3.4, WARM, .55 * on * o); k = 1 + .06 * on
                if i == 0: box(c, x, Y, 3.3 * k, 4.2 * k, .1, "#FBF1D9", o); [PG[j].draw(c, x - 1.35, Y + 1.3 - .62 * j, 1., o, left=True) for j in range(3)]; [rect(c, x - .1 * (j % 2), Y - .75 - .32 * j, 2.6 - .2 * (j % 2), .10, "#B9A67F", o) for j in range(4)]
                if i == 1: box(c, x, Y, 3.5 * k, 3.2 * k, .16, "#0C1410", o, "#7FBF95", .05); [CO[j].draw(c, x - 1.4, Y + .9 - .75 * j, 1., o * (j == 0 or v["now"] > .8), left=True) for j in range(2)]
                if i == 2: box(c, x, Y, 3.4 * k, 2.4 * k, .08, "#F6ECD6", o, "#A98757", .04); stroke(c, [(x - 1.65 * k, Y + 1.15 * k), (x, Y - .15), (x + 1.65 * k, Y + 1.15 * k)], .06, "#A98757", o)
                B[i].draw(c, x, Y - 2.85, 1., o)
        E_ = World(ask("web page") + ask("run program") + ask("send email") + ask("web page") + [Tile("Austin is the capital ...", "r")], 12, range(0, 3), desk=errands, n=0., **CLOSE, out=1., flow=0., bx=OUTSIDE[0], by=OUTSIDE[1], hx=13, hy=-6.5); self.until(self.T["b1"] - .45); self.swap([W], [E_], t=.5); E_.set(ha=1.)
        for i, (w, x) in enumerate((("web", 9.6), ("program", 13.4), ("email", 17.0))):
            self.on("b1", w, d=-.75); E_.set(span=0.); E_.req = range(3 * i, 3 * i + 3); self.play(E_.to("n", 3 * i + 3, rate_func=linear), run_time=.2); self.play(E_.to("span", 1), run_time=.15); self.play(E_.to("hx", x), E_.to("hy", -.1), E_.to("now", i), run_time=.45)
        self.on("b1", "but", d=-.1); self.play(E_.to("hy", -7.5), E_.to("hx", 14.), E_.to("now", -2), E_.to("span", 0), run_time=.6); E_.set(ha=0., n=9., span=0.); E_.req = range(9, 12); self.on("b1", "every", d=-.2); self.play(*E_.many(cx=0, cy=0, z=1, pan=0, tx=0, out=0, flow=1), run_time=.6); self.play(E_.to("n", 12, rate_func=linear), run_time=1.0); self.play(E_.to("flow", 0), E_.to("span", 1), run_time=.25)
        self.on("b1", "something", d=-.35); E_.set(hx=12., hy=-6., ha=1.); self.play(*E_.many(**CLOSE, out=1), E_.to("hx", 9.8), E_.to("hy", .1), run_time=.8); E_.set(gx=9.8, gy=.1, ha=0., grip=.001); self.play(E_.to("grip", 1, rate_func=linear), run_time=2.2); E_.set(n=13., grip=0.)
        self.on("b1", "often", d=-.1); self.play(E_.to("show", 1, rate_func=linear), run_time=1.2); self.on("b1", "short", d=-.2); self.play(E_.to("press", 1), run_time=.35); self.on("b1", "still", d=-.3); self.play(E_.to("out", 2.8), run_time=.7)
        # ---- the boundary
        L = World(SUM(), RES, REQ, desk=lambda m, c, v: (program(m, c, 11.6, .2, int(m.time / .7) % 5)), n=18., cx=7.11, cy=.82, z=.78, out=1.4, flow=1.); self.until(self.T["c1"] - .4); self.play(FadeOut(il), run_time=.12); self.swap([E_], [L], t=.5); a, b = big("asks", -3.5, 3.24, 64), big("acts", 3.5, 3.24, 64, WARM); self.on("c1", "splitting", d=-.2); self.play(FadeIn(a, shift=RIGHT * .2), run_time=.35); self.play(FadeIn(b, shift=LEFT * .2), run_time=.35); self.on("c1", "wrong", d=-.4); self.play(L.to("out", 3.2, rate_func=there_and_back), run_time=.9); self.close(END)
