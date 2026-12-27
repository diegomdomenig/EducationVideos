"""9.1, scene 6: how a model learns when to ask."""
from kit import *

T = dict(a1=0.3, b1=5.4, c1=22.8, d1=36.4, e1=51.9, f1=61.4)
END = 79.7
MUSIC = [(0, .4), (5, .5), (31, .3), (36, .55), (47, .75), (52, .55), (63, .35), (72, .6)]
TXT = ["Pittsburgh lies where two rivers meet to", "form a third. For a century, its mills made", "the steel for bridges and railways, which", "is why Pittsburgh is also known as the", "Steel City. Most of the mills are gone, and", "today hospitals and universities employ", "more people than steel ever did."]


class Ask(S):
    T, sid = T, "s06_ask"
    def construct(self):
        mk = Tile("ask", "k", 64)
        def hover(m, c, v):
            if v["ha2"] < .01: return
            x = 4.6 * np.sin(m.time * 1.1); y = STRIP + 2.0 + .16 * np.sin(m.time * 4.3); glow(c, x, y, 2.4, WARM, .35 * v["a"]); paint_tile(c, mk, x, y, 1., v["ha2"], 0., .6)
        W = World(tiles("How|old|was|the|bridge|when|it|fell|?", "u") + tiles("It|was|built|in|1931|,|so"), None, front=hover, n=9., ha2=1.); self.add(W); il = tag(); self.add(il); self.play(W.to("n", 16, rate_func=linear), run_time=self.t("b1", d=-.35) - self.renderer.time)
        # ---- ordinary text, with requests scattered into it
        pg = VGroup(sheet(13.4, 7.0).shift(UP * .19)); tx = typed(TXT, -6.25, 2.86, 40, .95, PENCIL, "SEMIBOLD"); s = src("Schick et al. 2023, Toolformer, Figure 2"); self.play(W.to("a", 0), FadeOut(il), run_time=.25); self.play(FadeIn(pg), FadeIn(tx), run_time=.35); self.on("b1", "timo", d=-.1); self.play(FadeIn(s), run_time=.3)
        pins, away = VGroup(), []; self.on("b1", "scatter", d=-.1)
        for ln, k in ((0, 3), (1, 5), (2, 2), (3, 2), (4, 4), (5, 3)):                              # line, and the word after which the request goes
            i = sum(len(w) for w in TXT[ln].split()[:k]); row = tx[ln]; x = row[i].get_left()[0]; pins.add(VGroup(RoundedRectangle(width=1.15, height=.66, corner_radius=.14, stroke_color=WARM, stroke_width=4, fill_color="#363D50", fill_opacity=1), label("ask", 0, -.1, 30, INK, "BOLD")).move_to([x + .52, 2.86 - .95 * ln + .17, 0]).set_z_index(12)); away.append(row[i:].animate.shift(RIGHT * 1.24))
        self.play(LaggedStart(*[AnimationGroup(w, FadeIn(p, shift=DOWN * .4)) for w, p in zip(away, pins)], lag_ratio=.3), run_time=1.9); self.on("b1", "reads", d=-.3); self.play(FadeOut(pins), FadeOut(tx), run_time=.25)
        # ---- one sentence, two requests
        A, B, Z = Word("Pittsburgh is also known as", 45, "#33302A"), Word("the Steel City", 45, "#33302A"), Word("Pittsburgh is also known as the Steel City.", 47, "#33302A"); SL = [Tile("United States", "r", 43, 1.0), Tile("Steel City", "r", 43, 1.0)]; RQ = [ask("which country is Pittsburgh in?", size=38), ask("what else is Pittsburgh called?", size=38)]; Y = (1.86, -1.86)
        for q in RQ: [setattr(t, "h", .95) for t in q]
        def cards(m, c, v):
            sp = ease(0, 1, v["split"]); rect(c, 0, .15, 14.6, 9, BG, sp)
            if sp < 1: box(c, 0, .15, 13.9, 2.1, .1, "#FFF9EA", 1 - sp, "#C9B98F", .04); Z.draw(c, 0, .15, 1., 1 - sp)
            for k in range(2 if sp > .01 else 0):
                y = .15 + (Y[k] - .15) * sp; gap = SL[k].w + .3; tot = B.w + gap * v["open"]; x = -tot / 2; g = v[f"g{k}"]; o = sp * (1 - .75 * v["drop"] * (k == 0))
                halo(c, 0, y, 13.7, 3.55, WARM, 1.6 * v["doubt"] * clip(.5 + 1.4 * np.sin(m.time * 3.2) * (1 - 2 * k)), .45)
                box(c, 0, y, 13.7, 3.55, .12, "#F6ECD6", o, "#A98757", .03); down = ease(0, .35, v[f"q{k}"]); yq, y1, yt = y + 1.12, y + mix(.62, .20, down), y + mix(-.62, -.95, down); A.draw(c, 0, y1, 1., o); bx = x + gap * v["open"]; B.draw(c, bx, yt, 1., o, left=True)
                sx = x + SL[k].w / 2; w0 = sum(t.w + .12 for t in RQ[k]) - .12; q = -w0 / 2
                for i, t in enumerate(RQ[k]): paint_tile(c, t, q + t.w / 2, yq, 1., clip(v[f"q{k}"] * 3 - i) * o, 0., .35); q += t.w + .12
                if v["open"] > .5 and g < .45: box(c, sx, yt, SL[k].w, 1.0, .1, "#E3D3AC", o * (2 * v["open"] - 1), "#A98757", .04)
                if g > 0:
                    w, l = grip(g); aim = np.array([sx + .30 * SL[k].w, yt - .2 + .4 * l]); b = np.array(FRONT) + [0, y]; at = b + (aim - b) * (.42 + .58 * w); laid = g > .42; hit = clip(1 - abs(g - .45) / .1)
                    if hit > 0: halo(c, sx, yt, SL[k].w, 1., "#FFB648", 2.2 * hit, .5)
                    paint_tile(c, SL[k], *((sx, yt) if laid else (at[0] - .3 * SL[k].w, at[1] + .2)), 1., 1., 1.)
                    if g < 1: hand(c, m.px, at, b, "press", 1., arm=6.)
                if v["cover"] > .01: box(c, bx + B.w / 2, yt, (B.w + .3) * ease(0, 1, v["cover"]), .95, .1, "#1D2230", 1., "#F2CF87", .04)
        C = Painted(cards, layer=5, a=0., split=0., open=0., q0=0., q1=0., g0=0., g1=0., cover=0., drop=0., doubt=0.); self.add(C); self.play(C.to("a", 1), run_time=.35); self.on("b1", "before", d=-.2); self.play(C.to("split", 1), FadeOut(s), run_time=.7); self.remove(pg); self.play(C.to("open", 1), run_time=.6); il = tag("bricks: illustration")
        self.on("c1", "asks", d=-.1); self.play(C.to("q0", 1, rate_func=linear), run_time=1.0); self.on("c1", "gets", d=-1.35); self.play(C.to("g0", 1, rate_func=linear), run_time=2.7); self.on("c1", "asks", 2, d=-.1); self.play(C.to("q1", 1, rate_func=linear), run_time=1.0); self.on("c1", "gets", 2, d=-1.25); self.play(C.to("g1", 1, rate_func=linear), run_time=2.7); self.on("c1", "which", 2, d=-.2); self.play(C.to("doubt", 1), run_time=.4); self.on("d1", "heres", d=-.2); self.play(C.to("doubt", 0), run_time=.3); self.on("d1", "cover", d=-.1); self.play(C.to("cover", 1), run_time=.5)
        # ---- bricks
        HD = [Word("no help", 60, INK), Tile("United States", "r", 40, 1.25), Tile("Steel City", "r", 40, 1.25)]; NB = [Word("5", 80, GOLD), Word("5", 80, GOLD), Word("1", 80, GOLD)]
        def bricks(m, c, v):
            for r in range(3):
                y = 2.45 - 2.35 * r; n = v[f"n{r}"]; gone = v["go"] * (r == 1); o = clip(v["rows"] * 3 - r); keep = v["keep"] * (r == 2); box(c, 0, y - .5 * gone, 13.7, 2.05, .15, mix(rgb(DARK), rgb("#2B2117"), keep), o * (1 - gone), mix(rgb(EDGE), rgb(WARM), keep), .035 + .03 * keep)
                if r == 0: HD[0].draw(c, -4.6, y, 1., o)
                else: paint_tile(c, HD[r], -4.45, y - .5 * gone, 1., o * (1 - gone), 1.)
                for i in range(5):
                    a = clip(n - i); lost = clip(v["lose"] * 1.8 - .2 * (4 - i)) if r == 2 and i > 0 else gone; a = a * (1 - lost); X = -1.55 + 1.42 * i; YY = y - 2.2 * lost ** 2
                    if a > .01: c.save(); c.translate(X, YY); c.rotate((-.5 + .25 * i) * lost); box(c, 0, 0, 1.3, .92, .08, GOLD, a, "#FFE9A8", .04); c.restore()
                NB[r].draw(c, 6.1, y, 1., (o * clip(n - 4) if r < 2 else v["lose"] * clip(2 * v["lose"])) * (1 - gone))
        G = Painted(bricks, rows=0., n0=0., n1=0., n2=0., lose=0., go=0., keep=0.); self.on("d1", "without", d=-.55); self.swap([C], [G], t=.4); self.add(il); self.play(G.to("rows", 1), run_time=.5); self.on("d1", "5", d=-.5); self.play(G.to("n0", 5, rate_func=linear), run_time=.9); self.on("d1", "united", d=-.1); self.play(G.to("n1", 5, rate_func=linear), run_time=.9)
        self.on("d1", "with", 2, d=-.3); self.play(G.to("n2", 5, rate_func=linear), run_time=.6); self.on("d1", "only", d=-.2); self.play(G.to("lose", 1), run_time=.8); self.on("d1", "stays", d=-.2); self.play(G.to("keep", 1), run_time=.35); self.on("d1", "other", d=-.1); self.play(G.to("go", 1), run_time=.8)
        # ---- the texts go into the tower
        self.out(il, t=.2); rr = np.random.default_rng(3).random((40, 12))
        def feed(m, c, v):
            for k in range(3):
                for i in range(6):
                    x = -11.5 + ((3.7 * i + 1.7 * k + v["run"] * 3.2) % 22.2); y = 2.55 - 2.6 * k; s_ = 1.
                    if x > 5.2: continue
                    c.save(); c.translate(x, y); rect(c, .06, -.06, 3.2, 2.3, "#000000", .4); rect(c, 0, 0, 3.2, 2.3, "#FBF1D9"); q = rr[6 * k + i]
                    for j in range(6): rect(c, -1.35 + 1.25 * (.7 + .3 * q[j]), .85 - .34 * j, 2.5 * (.7 + .3 * q[j]), .12, "#A99A78")
                    if (i + k) % 2: box(c, -.5 + q[8], .85 - .34 * int(1 + 4 * q[9]), 1.15, .42, .08, WARM, 1., "#B47A24", .05)
                    c.restore()
            rect(c, 5.03, 0, 4.8, 8.2, BG); tower(c, m.px, m.time * .8, 4.75, -3.45, 4.3, 6.9, 1., (m.time * .55) % 1)
        F = Painted(feed, run=0.); self.until(self.T["e1"] - .35); self.swap([G], [F], t=.4); self.play(F.to("run", 1.7, rate_func=linear), run_time=self.t("f1", d=-.45) - self.renderer.time)
        # ---- forty, fifteen
        R0 = np.random.default_rng(11).permutation(100); rank = np.empty(100, int); rank[R0] = range(100); NN = {k: Word(k, 120) for k in ("40", "15")}; OF = Word("of 100", 66, SOFT); AK = Tile("ask", "k", 56)
        def dots(m, c, v):
            n = v["n"]
            for i in range(100):
                x = -6.42 + .676 * (i % 20); y = 3.45 - .70 * (i // 20); on = clip(n - rank[i]); glow(c, x, y, .5, WARM, .35 * on) if on > .02 else None; disc(c, x, y, .27, mix(rgb("#2A2F3C"), rgb(INK), on))
            NN["40" if v["fif"] < .5 else "15"].draw(c, -5.2, -1.75, 1., clip(v["num"])); OF.draw(c, -2.35, -1.9, 1., clip(v["num"]))
            b = v["bar"]
            if b > .01:
                h = 1.75 * (1 - ease(0, 1, v["zero"])); column(c, .7, -2.05, 1.5, h, INK, b); stroke(c, [(-.3, -2.05), (1.7, -2.05)], .05, EDGE, b); paint_tile(c, AK, .7, -2.95, .82, b, 0., 0.); at = np.array([3.1, -1.05]); ba = np.array([10.5, -6.6]); u = ease(0, 1, v["tie"]); hand(c, m.px, at, ba, "rest", b, arm=6.)
                if u > .01: e_ = (at - ba) / np.hypot(*(at - ba)); w = at - 2.6 * e_; c.save(); c.translate(*w); c.rotate(np.arctan2(e_[1], e_[0]) - np.pi / 2); box(c, 0, 0, 1.05, .30, .08, "#F7F9FC", u, "#8E97A8", .03); bow(c, 0, .05, 1.05, u); c.restore()
        D = Painted(dots, n=0., num=0., tie=0., bar=0., zero=0., fif=0.); s = src("Schick et al. 2023, Toolformer, Table 4"); self.swap([F], [D, s], t=.45); self.on("f1", "got", d=-.6); self.play(D.to("n", 40, rate_func=linear), run_time=.9); self.play(D.to("num", 1), run_time=.25); self.on("f1", "they", d=-.2); self.play(D.to("bar", 1), run_time=.35); self.play(D.to("tie", 1), run_time=.6); self.on("f1", "bar", d=-.1); self.play(D.to("zero", 1), run_time=1.1); self.on("f1", "got", 2, d=-.4); self.play(D.to("n", 15, rate_func=linear), D.to("num", 0), run_time=.55); D.set(fif=1.); self.play(D.to("num", 1), run_time=.25)
        # ---- today
        P_ = lambda q, *r: [Tile(q, "u", 47, 1.45), *[Tile(w, "k" if w in ("ask", "over") else "m", 47, 1.45) for w in r]]; CASES = [[P_("4817 × 362 ?", "ask", "calculator", "over"), P_("Weather in Austin ?", "ask", "weather", "over"), P_("Latest news ?", "ask", "web page", "over")], [P_("Weather in Austin ?", "ask", "weather", "over"), P_("Weather in Austin ?", "It's sunny."), P_("4817 × 362 ?", "It's 1,742,354.")]]
        def today(which):
            def paint(m, c, v):
                for j, row in enumerate(CASES[which]):
                    y = 1.25 - 1.95 * j; a = clip(v["l"] * 2.4 - .5 * j); x = -6.6; box(c, 0, y, 13.9, 1.78, .15, DARK, a, EDGE, .03)
                    for i, t in enumerate(row): paint_tile(c, t, x + t.w * .88 / 2, y, .88, clip(2.4 * a - .4 * i)); x += (t.w + .1) * .88
                    if which: q = clip(v["mark"] * 2.4 - .5 * j); [stroke(c, p, .15, WRONG if j else "#8FE0A6", q) for p in ([[(5.85, y - z * .32), (6.49, y + z * .32)] for z in (-1, 1)] if j else [[(5.8, y), (6.05, y - .30), (6.55, y + .36)]])]
            return Painted(paint, l=.4, mark=0.)
        H, R_ = today(0), today(1); self.on("f1", "mostly", d=.3); self.swap([D, s], [H], t=.4); il = tag(); h1 = big("worked examples", 0, 3.1, 72); h2 = big("rewards", 0, 3.1, 72); self.play(H.to("l", 1), FadeIn(il), FadeIn(h1), run_time=.6); self.on("f1", "and", 2, d=-.1); self.play(H.to("a", 0), FadeOut(h1), run_time=.2); self.remove(H, h1); R_.set(a=0.); self.add(R_); self.play(R_.to("a", 1), R_.to("l", 1), FadeIn(h2), run_time=.45); self.on("f1", "rewards", d=0.); self.play(R_.to("mark", 1), run_time=.6); self.close(END)
