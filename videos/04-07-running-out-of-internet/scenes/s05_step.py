"""4.7, scene 5: the old shelf went into the bin. Left standing, it saves what was missed."""
from kit import *

T = dict(a1=0.3, b1=11.8, c1=27.7, d1=38.7, e1=52.2, f1=59.2)
END = 68.6
MUSIC = [(0, .15), (4, .6), (9, .9), (24, .75), (40, .6), (53, .65), (61, .7), (70, .3)]
BX, BY, BW, BH = -3.9, -3.55, 7.8, 3.7


def binned(m, c, v):
    f = v["fall"]; bin_(c, BX, BY, BW, BH, v["bin"])
    for k, (x, y, r, i) in enumerate(((-2.2, -2.55, .30, 3), (2.0, -2.6, -.25, 4), (-.6, -2.2, -.12, 2), (1.6, -1.65, .16, 1))): c.save(); c.translate(x, y); c.rotate(r); place(c, f"r{i}", REPL[i], -1.7, -.9, 3.4, 1.8, v["bin"], dark=.35); c.restore()
    x, y, r = mix(-3.4, -.3, ease(0, .7, f)), mix(1.55 - 1.75 * v["mid"], -1.05, f ** 2) + 1.3 * np.sin(np.pi * min(1, f * 1.4)) * (f < .714), .22 * f; w = mix(6.1, 4.6, f); h = w * .524
    if f > .9: [rect(c, x - w / 2 - .1 * k, y - h / 2 - .1 * k, w + .2 * k, h + .2 * k, GOLD, .03 * (f - .9) * 10) for k in (1, 2, 3)]
    c.save(); c.translate(x, y); c.rotate(r); place(c, "r0", REPL[0], -w / 2, -h / 2, w, h, 1.); c.restore(); bin_front(c, BX, BY, BW, BH, v["bin"])
    e = v["new"]
    if e > .01: place(c, "r1", REPL[1], .35 + 8 * (1 - e), -.05 - 1.75 * v["mid"], 6.1, 3.196, 1.)


def build(m, c, v): hall(c, v["n"], 1., v["first"], v["rest"])


MISS = [t for t in range(200) if t not in set(KEEP[9].tolist())]
def versus(m, c, v):
    place(c, "r9", REPL[9], -6.55, -3.45, 6.1, 3.2); w, h = 6.1, 3.2; x, y = .45, -3.45
    fw, fh = w * .78, h * .72; fx, fy = x + (w - fw) / 2, y + h + .72
    for k in (4, 3, 2, 1): rect(c, fx - .1 * k, fy - .08 * k, fw + .2 * k, fh + .16 * k, GOLD, .035 * v["first"])
    place(c, "r0", REPL[0], fx, fy, fw, fh, 1., dark=1 - v["first"])
    for k in range(4, 0, -1): s_ = 1 - .04 * k; place(c, f"k{9 - k}", KEEP[9 - k], x + w * (1 - s_) / 2, y + .16 * k, w * s_, h, 1., dark=.15 + .12 * k)
    place(c, "k9", KEEP[9], x, y, w, h)
    if v["miss"] > .01:
        r = np.random.default_rng(4)
        for i, t in enumerate(MISS[:51]):
            s_ = int(np.flatnonzero(REPL[0] == t)[0]); X, Y = spot(s_, fx, fy, fw, fh); o = clip01(v["miss"] * 1.6 - i / 85); book_(c, X, Y, fw / C_ * 1.5, fh / R_ * .93, t, o, 1.)
            if v["again"] > .01 and i % 5 == 0: u = clip01(v["again"] * 1.5 - i / 100); tx, ty = x + .4 + (i * .1236 % 1) * (w - .8), y + r.uniform(1.9, h - .3); stroke(c, [(X, Y), (mix(X, tx, u), mix(Y, ty, u))], .035, GOLD, .85); disc(c, mix(X, tx, u), mix(Y, ty, u), .07, GOLD, 1)


def brickbars(m, c, v):
    for k, (x, b) in enumerate(((-4.2, 2.63), (0, 3.45), (4.2, 2.51))):
        n = b * 4 * clip01(v[f"b{k}"])
        for j in range(int(np.ceil(n - 1e-6))): f = min(1, n - j); brick(c, x, -2.35 + j * .30, 2.2, .30 * f, 1)
    stroke(c, [(-6.2, -2.37), (6.2, -2.37)], .03, "#7C8496"); dashes(c, (-6.2, -2.35 + 2.63 * 1.2), (6.2, -2.35 + 2.63 * 1.2), .03, INK, .8 * v["line"])


def piles(m, c, v):
    for side, keep in ((-1, 1), (1, 0)):
        for k in range(4):
            o = clip01(v["n"] * 4 - k); y = -2.35 + 1.13 * k + (1 - o) * 1.2; x = side * 4.35 - 2.2
            if k == 0 and keep: [rect(c, x - .1 * i, y - .08 * i, 4.4 + .2 * i, 1.0 + .16 * i, GOLD, .05 * o) for i in (1, 2, 3)]
            place(c, "r0" if k == 0 and keep else f"{'k' if keep else 'r'}{k + (0 if keep else 3)}", REPL[0] if k == 0 and keep else (KEEP[k] if keep else REPL[k + 3]), x, y, 4.4, 1.02, o)
        b = (2.51 if keep else 3.15) * 4 * v["bars"]; X = side * .95
        for j in range(int(np.ceil(b - 1e-6))): f = min(1, b - j); brick(c, X, -2.42 + j * .30, 1.35, .30 * f, 1)


def doors(m, c, v):
    a, b = v["l"], v["r"]
    if a > .01: place(c, "r0", REPL[0], -6.6, -1.6, 2.95, 3.3, a); place(c, "k1", KEEP[1], -3.45 + 3 * (1 - v["la"]), -1.6, 2.95, 3.3, v["la"]); rect(c, -.03, -3.4, .06, 6.9, EDGE, a)
    if b > .01:
        p = v["ra"]; c.save(); c.translate(3.7 - 1.0 * p, .05 - 7.2 * p ** 2); c.rotate(.5 * p); place(c, "r0", REPL[0], -1.47, -1.65, 2.95, 3.3, b); c.restore()
        if p > .3: place(c, "r1", REPL[1], 2.22, -1.6 + 5 * (1 - ease(.3, 1, p)), 2.95, 3.3, 1.)
        for k in range(3): rabbit(c, mix(8, 2.2 + 1.5 * k, clip01(v["hop"] * 1.6 - .2 * k)), -3.35, .85, ("#FBF8EF", "#3B82F6", "#D8404E")[k], -1, 1., hop=(v["hop"] * 5 + k * .3) % 1 if v["hop"] < .99 else 0.)


def tenth(m, c, v): books(c, -6.3, -3.5, W0, 2.1, REPL[1], glow=0., only=lambda t: .16); [book_(c, *spot(s_, -6.3, -3.5, W0, 2.1), W0 / C_, 2.1 / R_ * .93, REPL[0][s_], clip01(v["o"] * 1.5 - i / 200), 1.) for i, s_ in enumerate(np.random.default_rng(1).permutation(N)[:100])]


class Step(S):
    T, sid = T, "s05_step"
    def construct(self):
        P = Painted(binned, fall=0., bin=1., new=0., mid=0.); self.add(P); toy = tag("our toy"); P.set(a=0.); self.play(P.to("a", 1), FadeIn(toy), run_time=.35); self.on("a1", "goes", 1, d=-.3); self.play(P.to("fall", 1, rate_func=linear), run_time=1.3); self.on("a1", "goes", 2, d=-.1); l = plate("the last copies", 3.6, 1.35, 34, GOLD); ar = Arrow(A(3.0, .95), A(1.3, -.5), color=GOLD, stroke_width=7, buff=0).set_z_index(12); self.play(FadeIn(l), GrowArrow(ar), run_time=.4)
        self.on("a1", "step", d=-.2); st = plate("this is the step", 0, 3.1, 44, INK); self.play(FadeIn(st, scale=1.1), run_time=.3); self.on("a1", "tried", d=-.3); self.play(FadeOut(l), FadeOut(ar), FadeOut(st), run_time=.25); self.play(P.to("fall", 0, rate_func=linear), run_time=1.2); self.play(P.to("bin", 0), P.to("mid", 1), run_time=.45); self.on("a1", "put", d=-.3); self.play(P.to("new", 1), run_time=.8); kp = plate("kept", -3.4, 2.0, 38, GOLD); nw = plate("new", 3.4, 2.0, 38, INK); self.play(FadeIn(kp), FadeIn(nw), run_time=.3)
        # ---- the hall
        self.until(self.T["b1"] - .05); H = Painted(build, a=0., n=0., first=1., rest=1.); H.set(n=1.); self.add(H); self.play(P.to("a", 0), H.to("a", 1), FadeOut(kp), FadeOut(nw), run_time=.45); self.remove(P); self.play(H.to("n", 9, rate_func=linear), run_time=self.left("b1", "9", 2, d=.1, least=1.8)); l1 = plate("the first shelf", 5.15, 2.7, 29, GOLD); l2 = plate("9 by models", 5.6, -2.0, 27, INK); self.play(FadeIn(l1), run_time=.25); self.on("b1", "model", d=-.7); self.play(FadeIn(l2), run_time=.25)
        self.on("b1", "newest", d=-.2); V_ = Painted(versus, a=0., first=.25, miss=0., again=0.); self.add(V_); self.play(H.to("a", 0), V_.to("a", 1), FadeOut(l1), FadeOut(l2), run_time=.45); self.remove(H); self.on("b1", "149", d=-.1); n1 = plate("149 titles", 3.5, -1.85, 46, GOLD); self.play(FadeIn(n1), run_time=.3); self.on("b1", "73", d=-.2); n2 = plate("73 titles", -3.5, -1.85, 46, GOLD); c1 = plate("thrown away every time", -3.5, .35, 27, SOFT); self.play(FadeIn(n2), FadeIn(c1), run_time=.3)
        self.on("b1", "50", d=-.2); n3 = plate("51 are missing", 3.5, -2.85, 32, WRONG); self.play(FadeIn(n3), run_time=.3); self.on("b1", "first", d=-.4); self.play(V_.to("first", 1), FadeOut(n3), run_time=.4); self.play(V_.to("miss", 1), run_time=.7); self.on("b1", "drawn", d=-.7); self.play(V_.to("again", 1), run_time=1.0)
        # ---- the children's stories
        self.until(self.T["c1"] - .05); B = Painted(brickbars, a=0., b0=0., b1=0., b2=0., line=0.); self.add(B); s = src("Gerstgrasser et al. 2024, Table 2 and Figure 2"); ti = label("average surprise at stories none of them had read", 0, 3.35, 30, SOFT); self.play(V_.to("a", 0), B.to("a", 1), *[FadeOut(x) for x in (n1, n2, c1, toy)], FadeIn(ti), FadeIn(s), run_time=.4); self.remove(V_); L1 = [label(a_, x, -2.88, 29, INK) for a_, x in (("model 1", -4.2), ("model 4", 0), ("model 4", 4.2))]; L2 = [label("old ones thrown away", 0, -3.32, 24, SOFT), label("old ones kept", 4.2, -3.32, 24, SOFT)]; val = [label(b, x, y, 36, GOLD, "BOLD") for b, x, y in (("2.6 bits", -4.2, 1.05), ("3.4 bits", 0, 2.05), ("2.5 bits", 4.2, 1.05))]
        self.play(FadeIn(L1[0]), B.to("b0", 1), run_time=.6); self.play(FadeIn(val[0]), B.to("line", 1), run_time=.3); self.on("c1", "up", 1, d=-.3); self.play(B.to("b1", 1), FadeIn(L1[1]), FadeIn(L2[0]), run_time=.9); self.play(FadeIn(val[1]), run_time=.3); self.on("c1", "kept", d=-.4); self.play(B.to("b2", 1), FadeIn(L1[2]), FadeIn(L2[1]), run_time=.8); self.play(FadeIn(val[2]), run_time=.3); self.on("c1", "stayed", d=-.1); fv = plate("followed for five models", 4.2, 2.1, 27, INK); self.play(FadeIn(fv), run_time=.3)
        # ---- is that fair?
        self.until(self.T["d1"] - .05); Q = Painted(piles, a=0., n=0., bars=0.); self.add(Q); self.play(B.to("a", 0), Q.to("a", 1), *[FadeOut(x) for x in (*L1, *L2, *val, fv, ti)], run_time=.35); self.remove(B); ill = tag("shelves: our toy, as an illustration"); self.play(Q.to("n", 1, rate_func=linear), FadeIn(ill), run_time=self.left("d1", "so", 1, d=.4, least=1.6)); fq = plate("is that fair?", 0, .2, 40, GOLD); self.on("d1", "fair", d=-.2) if self.t("d1", "fair") > self.renderer.time else None; self.play(FadeIn(fq), run_time=.3); eq = label("just as much text", 0, 3.35, 32, INK); self.on("d1", "just", d=-.2); self.play(FadeIn(eq), FadeOut(fq), run_time=.3); g1, g2 = plate("with the originals", -4.35, 2.55, 29, GOLD), plate("all freshly written", 4.35, 2.55, 29, INK); self.play(FadeIn(g1), run_time=.25); self.on("d1", "freshly", d=-.2); self.play(FadeIn(g2), run_time=.3); self.on("d1", "still", d=-.3); self.play(Q.to("bars", 1), run_time=.8); w1, w2 = label("2.5", -.95, .85, 38, GOLD, "BOLD"), label("3.1", .95, 1.75, 38, GOLD, "BOLD"); bt = label("bits per token, model 4", 0, -2.95, 26, SOFT); self.play(FadeIn(w1), FadeIn(w2), FadeIn(bt), run_time=.3)
        # ---- added, or in their place
        self.until(self.T["e1"] - .05); D = Painted(doors, a=0., l=1., r=1., la=0., ra=0., hop=0.); self.add(D); self.play(Q.to("a", 0), D.to("a", 1), *[FadeOut(x) for x in (eq, g1, g2, w1, w2, bt, s)], run_time=.4); self.remove(Q); po = plate("“AI text is poison for AI”", 0, 3.42, 30, INK); self.on("e1", "poison", d=-.6); self.play(FadeIn(po), run_time=.3); self.on("e1", "add", d=-.3); d1 = plate("added", -3.4, 2.38, 36, GOLD); self.play(D.to("la", 1), FadeIn(d1), run_time=.7); self.on("e1", "put", d=-.2); d2 = plate("in their place", 3.7, 2.38, 36, WRONG); self.play(D.to("ra", 1), FadeIn(d2), run_time=.8); self.play(D.to("hop", 1, rate_func=linear), run_time=1.0)
        # ---- the clue
        self.until(self.T["f1"] - .05); pg = VGroup(Rectangle(width=12.6, height=4.3, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to([0, 1.35, 0]), typed(["Nature, July 2024, page 758"], -5.9, 2.95, 22, .4, "#6E6A5E"), typed(["“... preservation of the original data allows", "for better model fine-tuning and leads to only", "minor degradation of performance.”"], -5.9, 1.95, 38, .72, PENCIL, "SEMIBOLD").set_z_index(4), typed(["This run also trained for ten epochs instead of five."], -5.9, -.42, 21, .4, "#6E6A5E")); s3 = src("Shumailov et al. 2024"); X = Painted(tenth, a=0., o=0.); self.add(X); self.play(D.to("a", 0), FadeOut(po), FadeOut(d1), FadeOut(d2), FadeIn(pg, shift=UP * .2), FadeIn(s3), run_time=.45); self.remove(D); self.on("f1", "tenth", d=-.6); self.play(X.to("a", 1), run_time=.4); self.play(X.to("o", 1), run_time=.8); tn = plate("a tenth kept", 0, -2.45, 38, GOLD); self.play(FadeIn(tn), run_time=.3)
        h1, h2 = highlight(pg[2][1][-4:], GOLD, .8).set_z_index(3), highlight(pg[2][2][:16], GOLD, .8).set_z_index(3); self.on("f1", "only", d=-.3); self.play(GrowFromEdge(h1, LEFT), run_time=.2); self.play(GrowFromEdge(h2, LEFT), run_time=.45); self.close(END)
