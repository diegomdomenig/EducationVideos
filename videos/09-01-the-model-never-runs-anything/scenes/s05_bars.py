"""9.1, scene 5: a request that the program can read."""
from kit import *

T = dict(a1=0.6, b1=13.3, c1=27.2, d1=35.1)
END = 53.2
MUSIC = [(0, .5), (12, .4), (24, .3), (28, .7), (36, .5), (48, .4)]
VALS, NAMES = (60, 20, 15, 5), ("362", "about", "the", "326"); BX, BASE, UNIT = (-5.55, -2.95, -.35, 2.25), .02, .050
LX, LW, LY = -6.5, 13., 1.05                                  # the line that the bars have to fill


class Bars(S):
    T, sid = T, "s05_bars"
    def construct(self):
        ts = [Tile("ask", "k"), Tile("calculator"), Tile("4817"), Tile("×"), Tile("362")]; tot = sum(t.w + GAP for t in ts) - GAP; xs = np.cumsum([0, *[t.w + GAP for t in ts[:-1]]]) - tot / 2 + np.array([t.w for t in ts]) / 2; ex = xs[-1]; ew = ts[-1].w
        NM = [Word(s, 52) for s in NAMES]; PC = [Word(str(v), 46, SOFT) for v in VALS]; P2 = [Word("92", 60, "#2A2F3C"), None, None, Word("8", 60, "#2A2F3C")]; ends = [Tile(s) for s in ("362", "326")]
        SHOWN = {1: Word("4817 × ?", 50), 2: Word("?", 62), 3: Word("1570342", 62)}; ENG = [Word(ch, 60, "#6E5118") for ch in "0123456789"]; FALL = [Word(s, 64) for s in ("about", "the", "362")]
        def strip(m, c, v):
            rect(c, 0, STRIP, 14.6, TH + .42, DARK); [stroke(c, [(-7.3, STRIP + s * (TH / 2 + .21)), (7.3, STRIP + s * (TH / 2 + .21))], .025, EDGE) for s in (-1, 1)]
            if v["warm"] > .01: halo(c, 0, STRIP, tot, TH, WARM, 1.2 * v["warm"], .55)
            for i, t in enumerate(ts[:-1]): paint_tile(c, t, xs[i], STRIP, 1., 1., 0., v["warm"])
            box(c, ex, STRIP, ew, TH, .16, DARK, 1., INK, .05); rect(c, ex - ew / 2 + .33, STRIP, .07, .85, INK, (np.sin(m.time * 6) > -.2) * (1 - v["fill"]) * (1 - v.get("trial", 0.)))
            if v["fill"] > .01: t = ends[int(round(v["which"]))]; paint_tile(c, t, ex, STRIP, 1., v["fill"], 0., v["warm"]); t.text.draw(c, ex, STRIP, 1., v["fill"] * v["bad"], WRONG)
        def bars(m, c, v):
            strip(m, c, v); lay, st = ease(0, 1, v["lay"]), ease(0, 1, v["stretch"]); up = v["up"]; left = LX
            if lay > .01: box(c, 0, LY, LW + .16, 1.66, .1, DARK, lay, EDGE, .035)
            for i, val in enumerate(VALS):
                z = v["zero"] if i in (1, 2) else 0.; h = val * UNIT * up * (1 - ease(0, 1, z)); on = v["pick"] * (i in (1, 2))
                share = (val / 100 if i in (0, 3) else 0.); share = share + ({0: 60 / 65, 3: 5 / 65}.get(i, 0) - share) * st; w = LW * share
                if i in (0, 3):
                    X, Y, W_, H_ = mix((BX[i], BASE + h / 2, 1.9, h), (left + w / 2, LY, w - .04, 1.5), lay); column(c, X, Y - H_ / 2, W_, H_, mix(rgb(INK), rgb(WARM), .55 * v["little"] * (i == 3)))
                    if i == 3 and v["little"] > .01: halo(c, X, Y, W_, H_, WARM, 2 * v["little"], .6)
                    PC[i].draw(c, BX[i], BASE + h + .36, 1., up * clip(1 - 4 * lay)); NM[i].draw(c, *mix((BX[i], BASE - .48), (X, LY - 1.28), lay), 1., up)
                    if st > .5: P2[i].draw(c, X, LY, 1., 2 * st - 1)
                else:
                    column(c, BX[i], BASE, 1.9, h, INK); PC[i].draw(c, BX[i], BASE + h + .36, 1., up * (1 - z)); NM[i].draw(c, BX[i], BASE - .48, 1., up * (1 - .6 * z) * (1 - clip(3 * lay)), mix(rgb(INK), rgb(WRONG), max(z, on)))
                    if z > .01: w0 = NM[i].w / 2 + .12; stroke(c, [(BX[i] - w0, BASE - .48), (BX[i] - w0 + 2 * w0 * z, BASE - .48)], .07, WRONG, 1 - clip(3 * lay))
                left += w
            if v["trial"] > .01: NM[1].draw(c, ex, STRIP, .74, v["trial"], WRONG)
            if v["hop"] > .01:
                u = v["hopx"]; j = min(int(u), 2); f = u - j; tops = [BASE + q * UNIT + .95 for q in VALS]; X = BX[j] + (BX[j + 1] - BX[j]) * f; Y = tops[j] + (tops[j + 1] - tops[j]) * f + 1.1 * f * (1 - f); glow(c, X, Y, .8, "#FFFFFF", .4 * v["hop"]); disc(c, X, Y, .24, "#FFFFFF", v["hop"])
            if v["calc"] > .01: calculator(c, 5.15 + 5 * (1 - ease(0, 1, v["calc"])), 1.45, .88, SHOWN.get(int(round(v["line"]))) if v["line"] < 1.5 or np.sin(m.time * 8) > -.5 else None, 1., v["press"], WRONG if v["line"] > 1.5 else INK)
            if v["ball"] > .01: Y = 3.75 - (3.75 - LY - 1.0) * v["drop"] ** 2; glow(c, v["bx"], Y, .8, "#FFFFFF", .4 * v["ball"]); disc(c, v["bx"], Y, .24, "#FFFFFF", v["ball"])
        M = Painted(bars, up=0., zero=0., lay=0., stretch=0., calc=1., line=1., press=0., pick=0., ball=0., drop=0., bx=-1., fill=0., which=0., warm=0., bad=0., little=0., trial=0., hop=0., hopx=.35); self.add(M); il = tag(); self.play(M.to("up", 1), FadeIn(il), run_time=.8)
        self.on("a1", "work", d=-.1); self.play(M.to("press", 1, rate_func=linear), run_time=1.8); M.set(press=0.); self.on("a1", "heres", d=-.1); self.play(M.to("warm", 1), run_time=.35); self.on("a1", "written", d=.2); self.play(M.to("warm", 0), run_time=.35)
        self.on("a1", "above", d=-.1); self.play(M.to("hop", 1), run_time=.2); self.play(M.to("hopx", 3, rate_func=linear), run_time=1.4); self.play(M.to("hopx", .35, rate_func=linear), run_time=1.4); self.play(M.to("hop", 0), run_time=.2); M.set(hopx=.35); self.on("a1", "bout", d=-.3); self.play(M.to("pick", 1), M.to("trial", 1), run_time=.3); self.on("a1", "calculator", d=-.2); self.play(M.to("press", 1, rate_func=linear), run_time=.6); M.set(press=0., line=2.)
        self.on("b1", "have", d=-.1); M.set(line=1.); self.play(M.to("pick", 0), M.to("trial", 0), run_time=.4); self.on("b1", "bars", d=-.2); self.play(M.to("up", .8, rate_func=there_and_back), run_time=.8); M.set(up=1.); self.on("b1", "how", d=-.2); self.play(M.to("hop", 1), run_time=.2); self.play(M.to("hopx", 3, rate_func=linear), run_time=1.1); self.play(M.to("hop", 0), run_time=.2); self.on("b1", "number", d=-.1); self.play(M.to("press", 1, rate_func=linear), run_time=.6); M.set(press=0.); self.on("b1", "other", d=-.2); self.play(M.to("pick", 1), run_time=.3)
        # ---- zero, stretch, roll
        self.on("c1", "set", d=-.15); self.play(M.to("zero", 1), M.to("calc", 0), run_time=.6); self.play(M.to("lay", 1), run_time=.55); self.play(M.to("stretch", 1), run_time=.8); self.on("c1", "roll", d=-.1); M.set(bx=-1.6, ball=1.); self.play(M.to("drop", 1, rate_func=rate_functions.ease_out_bounce), run_time=.8); self.play(M.to("fill", 1), run_time=.35)
        # ---- the enforcer: only what looks like a number gets through
        def stencil(m, c, v):
            hx = ex; strip(m, c, v); y0 = .55; fall = v["fall"]
            for j, x0 in enumerate((hx - .1, hx, hx)):
                u = clip(fall - j)
                if not 0 < u < 1: continue
                if j < 2: g = min(u / .45, 1); y = 3.7 - 1.75 * g * g; b = clip((u - .45) / .55); x = x0 - 4.6 * b; y += 3.2 * b * (1 - b) - 1.0 * b * b * 0 + 1.6 * b; FALL[j].draw(c, x, y, 1., 1 - clip(4 * b - 3), WRONG if b > 0 else INK)
                else: y = 3.7 - 5.68 * u * u; FALL[j].draw(c, x0, y, 1., 1.)
            o = ease(0, 1, v["plate"]); X = 14 * (1 - o); c.save(); c.translate(X, 0); w = ew + .35; L0, L1 = hx - w / 2 + 6.9, 6.9 - hx - w / 2
            for x, wd in ((-6.9 + L0 / 2, L0), (hx + w / 2 + L1 / 2, L1)): box(c, x + .08, y0 - .08, wd, 1.5, .12, "#000000", .4); box(c, x, y0, wd, 1.5, .12, "#C9973F", 1., "#F2CF87", .05)
            for d in range(10): ENG[d].draw(c, -6.9 + L0 * (d + .5) / 10, y0, 1., 1.)
            c.restore()
        N = Painted(stencil, plate=0., fall=0., fill=0., which=0., warm=0., bad=0.); self.on("d1", "an", d=-.1); self.swap([M], [N], t=.5); s = src("Kimi K2, Moonshot AI, 2025"); self.play(N.to("plate", 1), FadeIn(s), run_time=.7); e = big("the enforcer", -3.2, 2.75, 84, WARM); self.play(N.to("fall", 2, rate_func=linear), run_time=2.0); self.on("d1", "enforcer", d=-.9); self.play(N.to("fall", 3, rate_func=linear), run_time=.75); N.set(fill=1.); self.play(FadeIn(e, scale=1.1), run_time=.25)
        self.on("d1", "little", d=-.1); self.play(FadeOut(e), FadeOut(s), run_time=.12); M.set(ball=0., drop=0., fill=0., pick=0., calc=0.); self.swap([N], [M], t=.45); self.play(M.to("little", 1), run_time=.4); self.on("d1", "326", d=-.4); M.set(bx=LX + LW * 62.5 / 65, ball=1.); self.play(M.to("drop", 1, rate_func=rate_functions.ease_out_bounce), run_time=.7); M.set(which=1.); self.on("d1", "proper", d=-.1); self.play(M.to("fill", 1), run_time=.35)
        self.on("d1", "wrong", d=-.2); self.play(M.to("bad", 1), run_time=.35); self.on("d1", "readable", d=-.5); r = VGroup(plate("readable", -3.4, 3.0, 60, INK, VIS)); self.play(FadeIn(r), M.to("warm", 1), run_time=.35); self.on("d1", "not", d=-.1); q = plate("right?", 1.2, 3.0, 60, WRONG, WRONG); self.play(FadeIn(q), run_time=.3); self.close(END)
