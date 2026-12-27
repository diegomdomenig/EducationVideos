"""9.3, scene 5: the race on Wikipedia."""
from kit import *

T = dict(a1=0.5, a2=8.1, b1=14.7, b2=21.7, c1=28.8)
END = 41.2
MUSIC = [(0, .5), (8, .6), (15, .35), (30, .4)]
TESTS = [("Natural Questions", 59.1, 78.4), ("TREC", 70.9, 79.8), ("TriviaQA", 66.9, 79.4), ("WebQuestions", 55.0, 73.2), ("SQuAD", 68.8, 63.2)]


class Wiki(S):
    T, sid = T, "s05_wiki"
    def construct(self):
        r = np.random.default_rng(6); N = 420; AN, RD, Z0 = r.uniform(0, 6.283, N), r.uniform(1.0, 5.5, N), r.uniform(0, 1, N); DA = r.uniform(-.5, .5, (N, 2)); num = [Word(s, 210, INK) for s in ("59,000",)][0]; PR = Word("pairs", 96, SOFT)
        def stream(m, c, v):
            t = m.time; Z = (Z0 - .10 * t) % 1
            for i in np.argsort(-Z):
                z = Z[i] * 11 + .7; k = 5.5 / z; x, y = RD[i] * np.cos(AN[i]) * k, RD[i] * np.sin(AN[i]) * k * .8
                if abs(x) > 8.5 or abs(y) > 5: continue
                o = clip((1 - Z[i]) * 4) * v["on"]; d = (DA[i] + [.55, 0]) * k * .9; w = .075 * k; stroke(c, [(x, y), (x + d[0], y + d[1])], .018 * k, GOLD, .8 * o); glow(c, x, y, 3.6 * w, GOLD, .55 * o); disc(c, x, y, w, "#FFF0B0", o); glow(c, x + d[0], y + d[1], 3 * w, "#DDE6FF", .4 * o); disc(c, x + d[0], y + d[1], w, INK, o)
            n = v["num"]; rect(c, 0, 0, 14.6, 8.2, BG, .55 * n); num.draw(c, 0, .35, .9 + .1 * n, n); PR.draw(c, 0, -1.95, 1., n)
        A = Painted(stream, on=0., num=0.); self.add(A); who = label("Vladimir Karpukhin and colleagues, 2020", 0, 3.2, 44, INK, "BOLD").set_z_index(22); wb = BackgroundRectangle(who, color=BG, fill_opacity=.8, buff=.2).set_z_index(21); self.play(A.to("on", 1), run_time=.4); self.on("a1", "vladimir", d=-.1); self.play(FadeIn(wb), FadeIn(who), run_time=.35); self.on("a1", "59", d=-.6); self.play(A.to("num", 1), run_time=.45)
        # ---- Wikipedia is cut into passages, and they turn into the field
        WK = Word("Wikipedia", 70, PENCIL); wd = r.uniform(.55, 1., (24, 2))
        def cut(m, c, v):
            u = v["cut"]; far = ease(0, 1, v["far"]); k0 = np.exp(-2.6 * far); g = bend(u); rng = np.random.default_rng(3)
            for i in range(6):
                for j in range(2):
                    x0, y0 = (-2.55 + 5.1 * j), 1.45 - .93 * i; x, y = x0 * (1 + .30 * g), y0 * (1 + .42 * g) + .2; tw = rng.uniform(-.08, .08) * g
                    c.save(); c.translate(x * k0, y * k0); c.rotate(tw); c.scale(k0, k0); rect(c, .07, -.08, 5.1, .95, "#000000", .4 * g); rect(c, 0, 0, 5.12, .95, PAPER, 1.); [rect(c, -2.3 + 2.3 * wd[(4 * i + 2 * j + q) % 24, q % 2], .27 - .25 * q, 4.6 * wd[(4 * i + 2 * j + q) % 24, q % 2], .10, "#6F6857") for q in range(3)]; c.restore()
            o = 1 - g
            if o > .01: rect(c, 0, 2.62, 10.22, 1.5, PAPER, o); WK.draw(c, 0, 2.65, 1., o); rect(c, 0, 2.05, 9.4, .035, "#9A9484", o)
        B = Painted(cut, cut=0., far=0.); self.on("a2", "they", d=-.25); self.play(FadeOut(who), FadeOut(wb), run_time=.2); self.swap([A], [B], t=.4); self.on("a2", "wikipedia", d=-.1); self.play(B.to("cut", 1, rate_func=linear), run_time=.9); W = Space(a=0., dist=4., cx=0, layer=-6, q=0.); self.add(W); self.play(B.to("far", 1), W.to("a", 1), W.to("dist", 16), run_time=1.0); self.play(B.to("a", 0), run_time=.15); self.remove(B)
        n = big("21,015,324 passages", 0, .2, 88); self.play(FadeIn(n), W.to("dots", .5), run_time=.35); self.on("a2", "real", d=-.2); bx = RoundedRectangle(width=12.9, height=1.5, corner_radius=.7, stroke_width=0, fill_color="#F4F5F8", fill_opacity=1).set_z_index(24); qx = label("what is the body of water between England and Ireland?", .5, -.12, 31, PENCIL, "SEMIBOLD").set_z_index(26); ln = VGroup(Circle(.2, color=PENCIL, stroke_width=6).move_to([-5.95, .06, 0]), Line([-5.81, -.08, 0], [-5.62, -.27, 0], color=PENCIL, stroke_width=7)).set_z_index(26)
        self.play(FadeOut(n), run_time=.2); self.play(FadeIn(bx), FadeIn(ln), W.to("q", 1), run_time=.3); self.play(AddTextLetterByLetter(qx, time_per_char=.022), run_time=1.3)
        # ---- 59 and 78, then all five tests
        PC = [Word(f"{j}%", 130, INK) for j in range(80)]; KW, AR = Word("keyword search", 54, SOFT), Word("arrows", 54, GOLD); NM = [[Word(q, 34, INK) for q in s_.split()] for s_ in ("Natural Questions", "TREC", "TriviaQA", "Web Questions", "SQuAD")]; VAL = [[Word(f"{b_:.0f}", 58, SOFT), Word(f"{d_:.0f}", 58, GOLD)] for _, b_, d_ in TESTS]; HD = Word("answer among the first twenty passages", 46, SOFT); L1, L2 = Word("keyword search", 40, SOFT), Word("arrows", 40, GOLD)
        def bars(m, c, v):
            s = ease(0, .45, v["five"]); base = -2.3; on = clip(v["l"] * 9); HD.draw(c, 0, 3.5, 1., on); stroke(c, [(-6.8, base), (6.8, base)], .04, EDGE, on); H = 4.8
            for i, (n_, b_, d_) in enumerate(TESTS):
                o = 1 if i == 0 else clip((v["five"] - .36 - .08 * i) / .25); X = -5.45 + 2.72 * i; k = s if i == 0 else 1.; cx = X * k + 0 * (1 - k); w = .98 * k + 2.9 * (1 - k); off = .55 * k + 2.9 * (1 - k); up = [v["l"], v["r"]] if i == 0 else [o, o]; dim = 1 - .6 * v["last"] * (i != 4)
                for j, (val, col, u) in enumerate(((b_, SOFT, up[0]), (d_, GOLD, up[1]))):
                    x = cx + (-1, 1)[j] * off; h = H * val / 100 * ease(0, 1, u); column(c, x, base + .02, w, h, col, dim)
                    if i == 0 and s < .5: PC[int(round(val * ease(0, 1, u)))].draw(c, x, base + h + .82, 1., clip(4 * u) * (1 - 2 * s), col); (KW, AR)[j].draw(c, x, base - .62, 1., clip(4 * u) * (1 - 2 * s))
                    else: VAL[i][j].draw(c, x, base + h + .38, 1., (1 if i else 2 * s - 1) * o * dim)
                [w_.draw(c, cx, base - .42 - .46 * l_, min(1, 2.5 / w_.w), (s if i == 0 else o) * dim) for l_, w_ in enumerate(NM[i])]
                if i == 4 and v["last"] > .01: ink(c, INK, v["last"]); c.set_line_width(.055); rounded(c, cx, -.55, 2.66, 5.0, .15); c.stroke()
            q = s; rect(c, -4.4, 2.75, .34, .34, SOFT, q); L1.draw(c, -4.1, 2.75, 1., q, left=True); rect(c, .6, 2.75, .34, .34, GOLD, q); L2.draw(c, .9, 2.75, 1., q, left=True)
        C = Painted(bars, l=0., r=0., five=0., last=0.); s = src("Karpukhin et al. 2020, Table 2"); self.until(self.T["b1"] - .3); self.play(FadeOut(bx), FadeOut(qx), FadeOut(ln), run_time=.2); self.play(W.to("a", 0), run_time=.2); self.remove(W); self.add(C); L_ = self.t("b1", "59") - self.renderer.time; self.play(C.to("l", 1, rate_func=linear), later(L_, .05, (.3, FadeIn(s))), run_time=L_); self.on("b1", "78", d=-.7); self.play(C.to("r", 1), run_time=.9)
        self.on("b2", "widest", d=0.); self.play(C.to("five", 1, rate_func=linear), run_time=2.0); self.on("b2", "1", d=-.1); self.play(C.to("last", 1), run_time=.4)
        # ---- British Cycling and the Irish Sea
        P1 = Page("British Cycling", ["…England is not", "recognised… supports", "the England team…", "Cycling in Northern", "Ireland… part of the", "all-Ireland governing", "body Cycling Ireland…"], 6.75, 5.3, 43, .58, 52); P2 = Page("Irish Sea", ["…The Irish Sea is", "connected to the North", "Atlantic at both its", "northern and southern", "ends…"], 6.75, 5.3, 43, .66, 52)
        hot = [(r_, i) for r_, i, n_, *_ in P1.spots() if "England" in n_ or "Ireland" in n_]; sea = [(r_, i) for r_, i, n_, *_ in P2.spots() if n_ in ("Irish", "Sea")]; QW = Word("What is the body of water between England and Ireland?", 45, GOLD); QL = [Word("What is the body of water", 64, GOLD), Word("between England and Ireland?", 64, GOLD)]; K1, K2 = Word("keyword search", 48, SOFT), Word("arrows", 48, GOLD)
        def two(m, c, v):
            t = m.time; q_ = ease(0, 1, v["up"]); QW.draw(c, 0, 3.45, 13.4 / QW.w, v["q"] * clip(2 * q_ - 1)); [w_.draw(c, 0, .75 - 1.5 * l_ + 2.2 * q_, 1 - .4 * q_, v["q"] * clip(1 - 4 * q_)) for l_, w_ in enumerate(QL)]
            for g, P, x, K, H_, u in ((v["p1"], P1, -3.52, K1, hot, v["h1"]), (v["p2"], P2, 3.52, K2, sea, v["h2"])):
                e = 1 - (1 - g) ** 3; o = clip(g * 2); P.draw(c, x, -.75 - 6 * (1 - e), 1., o, 0., {h: clip(u * len(H_) - i) for i, h in enumerate(H_)}, tone=PAPER); K.draw(c, x, 2.4, 1., o)
                if P is P2: halo(c, x, -.75, 6.75, 5.3, GOLD, 1.1 * v["h2"], .4); P.draw(c, x, -.75 - 6 * (1 - e), 1., o, 0., {h: clip(u * len(H_) - i) for i, h in enumerate(H_)})
        D = Painted(two, up=0., q=0., p1=0., p2=0., h1=0., h2=0.); self.until(self.T["c1"] - .35); s2 = src("Karpukhin et al. 2020, Table 7"); self.swap([C, s], [D], t=.4); self.play(D.to("q", 1), run_time=.4); self.on("c1", "keyword", d=-.6); self.play(D.to("up", 1), run_time=.6); self.play(D.to("p1", 1), FadeIn(s2), run_time=.6); self.on("c1", "england", 2, d=-.3); self.play(D.to("h1", 1, rate_func=linear), run_time=1.2); self.on("c1", "arrows", d=-.2); self.play(D.to("p2", 1), run_time=.7); self.on("c1", "irish", d=-.1); self.play(D.to("h2", 1), run_time=.4); self.close(END)
