"""9.3, scene 7: a rare name, and eighteen collections."""
from kit import *

T = dict(a1=0.5, a2=8.1, b1=14.7, b2=19.8, c1=29.9, d1=40.6, d2=43.9)
END = 52.5
MUSIC = [(0, .4), (14, .25), (17, .4), (38, 0), (42, .6), (47, .45)]
QU = "Who plays Thoros of Myr in Game of Thrones?".split()
BEIR = [("TREC-COVID", .332, .656), ("BioASQ", .127, .465), ("NFCorpus", .189, .325), ("Natural Questions", .474, .329), ("HotpotQA", .391, .603), ("FiQA", .112, .236), ("Signal-1M", .155, .330), ("TREC-NEWS", .161, .398), ("Robust04", .252, .408), ("ArguAna", .175, .315), ("Touché", .131, .367), ("CQADupStack", .153, .299), ("Quora", .248, .789), ("DBPedia", .263, .313), ("SCIDOCS", .077, .158), ("FEVER", .562, .753), ("Climate-FEVER", .148, .213), ("SciFact", .318, .665)]


class Thoros(S):
    T, sid = T, "s07_thoros"
    def construct(self):
        QT = [Word(w, 50) for w in QU]; WD = [w.w + .36 for w in QT]; k0 = 13.5 / (sum(WD) + .1 * 8); XS = [k0 * (sum(WD[:i]) + .1 * i + WD[i] / 2) - 6.75 for i in range(9)]
        ROWS = (range(0, 5), range(5, 9)); wide = [sum(WD[i] for i in r) + .1 * (len(r) - 1) for r in ROWS]; k2 = 13.3 / max(wide); BIG = [(k2 * (sum(WD[j] for j in r if j < i) + .1 * (i - r[0]) + WD[i] / 2 - wide[q] / 2), .95 - 1.9 * q) for q, r in enumerate(ROWS) for i in r]      # large, on two lines, while it's alone
        AP = Page("Pål Sverre Hagen", ["…a Norwegian stage and", "screen actor… and played", "Thor Heyerdahl in the", "Oscar-nominated 2012", "film “Kon-Tiki”…"], 8.0, 5.0, 45, .72, 54); sp = {n: (r, i) for r, i, n, *_ in AP.spots()}; TH, TS = Word("Thor", 230, INK), Word("Thoros", 230, GOLD); FA = Word("arrows", 54, GOLD)
        def one(m, c, v):
            t = m.time; up = ease(0, 1, v["up"]); y = 3.2
            if v["kw"] > .01: th = v["toss"]; c.save(); c.translate(19 * th ** 2, -8 * th ** 2 + 1.2 * th); c.rotate(-1.1 * th); KS.draw(c, 0, 0, 1., v["kw"]); c.restore()
            for i, w in enumerate(QT): o = clip(v["n"] - i); rare = v["rare"] * (i in (2, 4)); paint_tile(c, w, BIG[i][0] + (XS[i] - BIG[i][0]) * up, BIG[i][1] + (y - BIG[i][1]) * up + .2 * (1 - o), WD[i], 1.0, o, k2 + (k0 - k2) * up, mix(rgb(INK), rgb(GOLD), rare), warm=rare)
            g = v["pg"]; e = 1 - (1 - g) ** 3; hot = {sp["actor…"]: v["h1"], sp["played"]: v["h2"], sp["Thor"]: v["h3"]}; o = 1 - v["name"]
            if g > .01:
                AP.draw(c, 2.6 + 9 * (1 - e), -.75, 1., o, 0., hot); x = -4.4 - 9 * (1 - e) * 0; q = clip(g * 2) * (1 - v["name"]); FA.draw(c, x, 1.4, 1., q)
                z = [m_ for m_ in ((-5.9, .2), (-3.0, -.6), (-5.2, -2.0), (-3.6, -2.7), (-6.2, -3.0), (-2.6, -1.9), (-4.6, .5))]; X, Y = -4.3, -1.15; stroke(c, [(X, Y), (-1.4, -1.15)], .05, GOLD, q); [disc(c, *a, .08, INK, .7 * q) for a in z]; glow(c, X, Y, 1.3, GOLD, .9 * q); disc(c, X, Y, .16, "#FFF6CF", q); disc(c, X + .45, Y + .1, .12, INK, q)
            if v["name"] > .01: q = v["name"]; TS.draw(c, -TS.w / 2, .85, 1., q, left=True); TH.draw(c, -TS.w / 2, -2.0, 1., q, left=True); ink(c, WARM, .85 * q); c.set_line_width(.05); X = -TS.w / 2 + TH.w / 2; rounded(c, X, -.6, TH.w + .35, 5.6, .2); c.stroke()
        KS = Word("keyword search", 130, SOFT); A = Painted(one, kw=0., toss=0., n=0., up=0., pg=0., h1=0., h2=0., h3=0., name=0., rare=0.); self.add(A); self.play(A.to("kw", 1), run_time=.4); self.on("a1", "away", d=-.3); self.play(A.to("toss", 1, rate_func=linear), run_time=.8); A.set(kw=0.); self.play(A.to("n", 9, rate_func=linear), run_time=2.0); self.on("a1", "thoros", d=0.); self.play(A.to("rare", 1), run_time=.4); s = src("Karpukhin et al. 2020, Table 7"); self.until(self.T["a2"] - .3); self.play(A.to("up", 1), A.to("rare", 0), run_time=.6); self.play(A.to("pg", 1), FadeIn(s), run_time=.7); self.on("a2", "thor", d=-.1); self.play(A.to("h3", 1), run_time=.4)
        self.until(self.T["b1"]); self.play(A.to("h3", 0), run_time=.25); self.on("b1", "actor", d=-.15); self.play(A.to("h1", 1), run_time=.35); self.on("b1", "part", d=-.15); self.play(A.to("h2", 1), run_time=.35); self.on("b1", "name", d=-.15); g = under(words("our guess", 24, SOFT).move_to([-6.75, -3.68, 0], aligned_edge=LEFT)); self.play(A.to("name", 1), A.to("h3", 1), FadeIn(g), run_time=.5)
        # ---- one arrow for the whole passage
        TX = ["…“No One” saw the", "reintroduction of Richard", "Dormer and Paul Kaye,", "who portrayed Beric", "Dondarrion and Thoros of", "Myr, respectively, in the", "third season…"]; NP = Page("No One (Game of Thrones)", TX, 7.6, 6.7, 44, .70, 46); ws = [(r, i, n, x, y, w) for r, i, n, x, y, w in NP.spots()]; rng = np.random.default_rng(7); lag = {(r, i): .05 * r + .03 * i for r, i, *_ in ws}; rare = [(r, i) for r, i, n, *_ in ws if n in ("Thoros", "Myr,")]; KW = Word("keyword search", 54, SOFT); rs = np.random.default_rng(12)
        CEL = [(x, y) for y in range(-3, 4) for x in range(-6, 7)]
        def press(m, c, v):
            t = m.time; f = v["melt"]; o = v["on"]; X, Y = -2.9, 0
            if v["find"] < .99:
                q = 1 - v["find"]; NP.draw(c, X, Y, 1., o * q * (1 - .55 * clip(f * 1.5)), 0., None, shade=.7 * clip(f * 3))
                S0, S1 = np.array([2.2, -2.9]), np.array([5.6, 2.9]); u = ease(.25, 1, f)
                for (r, i, n, x, y, w) in ws:
                    z = clip((f * 1.6 - lag[(r, i)]) / .7)
                    if z <= 0 or z >= 1: continue
                    e = bend(z); goal = S0 + (S1 - S0) * (.15 + .7 * ((r * 7 + i * 3) % 11) / 11); p = np.array([X + x, Y + y]) * (1 - e) + goal * e + [0, .8 * np.sin(np.pi * e)]; NP.rows[r][1][i].draw(c, *p, 1 - .7 * e, (1 - z ** 4) * q, GOLD if (r, i) in rare else INK)
                if u > .02: arrow(c, S0, S0 + (S1 - S0) * u, .22, INK, q, 1.)
                l = v["lost"]
                if l > .01: p = np.array([4.0, 1.2 - 3.6 * ease(0, 1, v["sink"])]); MY.draw(c, *p, 1., l * q * (1 - .85 * v["sink"]))
            if v["find"] > .01:
                q = v["find"]
                for j, (cx, cy) in enumerate(CEL):
                    me = (cx, cy) == (2, 0); x, y = cx * 1.16, cy * 1.42 - .1; z = v["zoom"] if me else 0
                    if me: continue
                    slip(c, x, y, .92, 1.18, q, j, 5, tone="#5E5A50")
                x, y, z = 2.32, -.1, ease(0, 1, v["zoom"]); k = .155 + (1.0 - .155) * z; x, y = x * (1 - z), y * (1 - z); glow(c, x, y, 1.6 + 4 * z, GOLD, .9 * q); rect(c, 0, 0, 14.6, 8.4, BG, .62 * z); NP.draw(c, x, y, k, q, 0., {h: v["zoom"] for h in rare})
        MY = Word("Thoros of Myr", 50, GOLD); B = Painted(press, on=1., melt=0., lost=0., sink=0., find=0., zoom=0.); self.until(self.T["b2"] - .35); self.play(FadeOut(g), run_time=.15); self.swap([A], [B], t=.45); self.on("b2", "stand", d=-.4); self.play(B.to("melt", 1, rate_func=linear), run_time=2.2); self.on("b2", "rare", d=-.4); self.play(B.to("lost", 1), run_time=.4); self.play(B.to("sink", 1), run_time=1.0); self.on("b2", "keyword", d=-.3); self.play(B.to("find", 1), run_time=.6); self.on("b2", "right", d=0.); self.play(B.to("zoom", 1), run_time=.9)
        # ---- eighteen collections
        NM = [[Word(q, 38, INK) for q in n.replace("-", "- ").replace("DupS", "Dup S").split()] for n, *_ in BEIR]; VB = [Word("0.33", 40, SOFT), Word("0.47", 40, GOLD)]; ORD = np.random.default_rng(4).permutation(18)
        def cards(m, c, v):
            z = ease(0, 1, v["near"])
            for i, (n, d, b) in sorted(enumerate(BEIR), key=lambda q: q[0] == 3):
                x, y = -5.83 + 2.332 * (i % 6), 2.64 - 2.42 * (i // 6); c.save()
                if i == 3 and z > 0: rect(c, 0, 0, 14.6, 8.4, BG, .72 * z); k = 1 + 1.9 * z; c.translate(x * (1 - z), y * (1 - z) + .15 * z); c.scale(k, k); c.translate(-x, -y)
                a = clip(v["n"] * 1.8 - .045 * i); u = ease(0, 1, clip(v["bars"] * 1.9 - .05 * ORD[i])); win = v["win"] * (d > b); dim = 1 - .55 * v["win"] * (d < b)
                if win > .01: halo(c, x, y, 2.24, 2.32, GOLD, 1.8 * win, .3)
                box(c, x, y - .3 * (1 - a), 2.24, 2.32, .13, mix(rgb(PANEL), rgb("#3A3115"), win), a, mix(rgb(EDGE), rgb(GOLD), win), .03 + .03 * win); [w.draw(c, x, y + .82 - .48 * l_ - .3 * (1 - a), min(1., min(2.06 / q.w for q in NM[i])), a * dim) for l_, w in enumerate(NM[i])]
                for j, (val, col) in enumerate(((b, SOFT), (d, GOLD))): column(c, x - .46 + .92 * j, y - 1.05, .66, 1.42 * val * u, col, dim); i == 3 and VB[j].draw(c, x - .46 + .92 * j, y - 1.05 + 1.42 * val + .16, .52, clip(2 * z - 1))
                if v["q"] > .01 and u < .5: QM_.draw(c, x, y - .52, 1., v["q"] * (1 - 2 * u) * a, EDGE)
                c.restore()
        QM_ = Word("?", 80, EDGE); C = Painted(cards, n=0., q=0., bars=0., win=0., near=0.); s2 = src("Thakur et al. 2021 (BEIR), Table 2, nDCG@10"); self.until(self.T["c1"] - .35); self.swap([B, s], [C], t=.4); self.play(C.to("n", 1, rate_func=linear), run_time=max(1., self.t("c1", "18") + .3 - self.renderer.time)); self.on("c1", "trained", d=0.); self.play(C.to("q", 1), run_time=.5)
        lg = VGroup(Square(.24, stroke_width=0, fill_color=SOFT, fill_opacity=1), label("keyword search", 0, 0, 28, SOFT), Square(.24, stroke_width=0, fill_color=GOLD, fill_opacity=1), label("arrows", 0, 0, 28, GOLD)).arrange(RIGHT, buff=.22).move_to([-6.75, -3.68, 0], aligned_edge=LEFT).set_z_index(22)
        self.until(self.T["d1"] - 1.5); self.play(FadeIn(lg), FadeIn(s2), C.to("bars", 1, rate_func=linear), run_time=1.45); self.on("d1", "1", d=-.1); self.play(C.to("win", 1), run_time=.4); self.play(C.to("near", 1), run_time=.8)
        # ---- both lists
        def lists(m, c, v):
            mg = v["merge"]
            for s_, col, hd in ((-1, SOFT, H1), (1, GOLD, H2)):
                a = v["l"] if s_ < 0 else v["r"]; hd.draw(c, 3.9 * s_, 3.3, 1., a * (1 - mg))
                for i in range(5):
                    e = bend(clip(mg * 1.6 - .12 * i)); k = 2 * i + (s_ > 0); x0, y0 = 3.9 * s_, 2.05 - 1.22 * i; x1, y1 = 0, 3.2 - .72 * k; x, y = x0 + (x1 - x0) * e, y0 + (y1 - y0) * e; b = clip(a * 2 - .2 * i); h = 1.02 - .38 * e; w = 5.4 + 2.2 * e; box(c, x, y - .3 * (1 - b), w, h, .06, PAPER, b, col, .06); [rect(c, x - w * .45 + w * .45 * (.5 + .4 * ((i * 5 + j * 3 + s_) % 7) / 7), y + .16 - .32 * j if e < .5 else y + .10 - .22 * j, w * .9 * (.5 + .4 * ((i * 5 + j * 3 + s_) % 7) / 7), .11, "#6F6857", b) for j in range(2)]
        H1, H2 = Word("keyword search", 56, SOFT), Word("arrows", 56, GOLD); D = Painted(lists, l=0., r=0., merge=0.); self.on("d2", "away", d=-.2); self.swap([C, s2, lg], [D], t=.35); self.play(D.to("l", 1), D.to("r", 1), run_time=.9); self.on("d2", "both", d=-.4); self.play(D.to("merge", 1, rate_func=linear), run_time=1.3); self.close(END)
