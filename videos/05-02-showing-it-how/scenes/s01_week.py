"""5.2, scene 1: two papers, one week apart. A thousand examples, a hundred thousand, and a trivia test."""
from kit import *

T = dict(a1=0.6, a2=10.7, b1=23.1, c1=38.7, c2=49.2, d1=52.7)
END = 66.6
MUSIC = [(0, .5), (6, .6), (14, .45), (24, .6), (38, .45), (46, .05), (49, .5), (58, .6)]
r = np.random.default_rng(2); NX, NY = 50, 20; GX, GY = np.meshgrid(np.arange(NX), np.arange(NY)); GX, GY = GX.ravel(), GY.ravel(); LATE = r.uniform(0, 1, 1000); SX = r.uniform(-1.4, 1.4, 1000)


def leaf(c, x, y, w, h, a):
    rect(c, x - w / 2, y - h / 2, w, h, PAPER, a)
    if w > .1:
        for k in range(4): rect(c, x - w * .34, y + h * (.27 - .17 * k), w * (.68 if k < 3 else .4), h * .07, "#7E796C", a)


def snow(m, c, v):
    a = v["a"]
    if a > .01:
        s = v["small"]; W, H = 13.3 * (1 - s) + .60 * s, 7.0 * (1 - s) + .60 * s; X, Y = -6.25 * s + v["px"], 3.2 * s
        for k in range(1000):
            f = np.clip(v["fall"] * 1.5 - .5 * LATE[k], 0, 1); e = 1 - (1 - f) ** 3
            if f <= 0: continue
            leaf(c, X + ((GX[k] + .5) / NX - .5) * W + SX[k] * (1 - e), Y + (.5 - (GY[k] + .5) / NY) * H + 8.5 * (1 - e), W / NX * .80, H / NY * .84, a * (.70 + .30 * np.sin(.7 * m.time + 6 * LATE[k])))
    if v["many"] > .01:         # 200 blocks of the first size
        for k in range(200):
            f = np.clip(v["many"] * 205 - k, 0, 1)
            if f <= 0: break
            x, y = -6.25 + (k % 20) * .658, 3.2 - (k // 20) * .70; rect(c, x - .30, y - .30, .60, .60, "#3A3A3C", f * v["am"])
            for i in range(9): rect(c, x - .28, y + .235 - i * .062, .56, .034, PAPER, f * v["am"] * (.6 + .3 * np.sin(1.3 * k + i)))


def votes(m, c, v):
    """300 picks as dots in three groups."""
    n = v["n"]; g = v["gap"]
    for k in range(300):
        if k >= n: break
        i, j = k // 6, k % 6; w = 0 if k < 54 else 1 if k < 129 else 2; x = -6.0 + i * .235 + (0, .10, .10 + .5 * g)[w]; y = -1.05 - j * .27; q = v["dim"] if w == 2 else 1.
        disc(c, x, y, .098, (GOLD, INK, SLATE)[w], q * v["a"])


def cards(m, c, v): wall(c, -1.9, .1, 9.0, 7.2, v["n"], v["a"], v["was"], v["gone"])


class Week(VoiceScene):
    T, sid = T, "s01_week"
    def construct(self):
        P = Painted(snow, a=1., fall=0., small=0., many=0., am=1., px=0.); self.add(P); s = source("Zhou et al. 2023, LIMA"); self.play(P.to("fall", .55), FadeIn(s), run_time=self.left("a1", "showed", d=-.2), rate_func=linear)
        self.play(P.to("fall", 1.), run_time=1.2, rate_func=linear); p = plate("1,000 chosen examples", 0, 0, 60); self.on("a1", "examples", d=-.8); self.play(FadeIn(p, scale=.9), run_time=.35)
        # ---- compared with GPT-4
        self.until(self.T["a2"] - .2); A1, A2 = answer(-3.3, 1.95, 5.2, 3.5, "new model", 5, 3), answer(3.3, 1.95, 5.2, 3.5, "GPT-4", 5, 5); self.play(FadeOut(p), P.to("a", 0.), FadeIn(A1, shift=RIGHT * .5), FadeIn(A2, shift=LEFT * .5), run_time=.6)
        V = Painted(votes, n=0., gap=0., dim=1., a=1.); self.add(V); rim = [SurroundingRectangle(q[0], color=GOLD, stroke_width=9, buff=.04) for q in (A1, A2)]
        t0 = self.t("a2", "43", d=-.5); picks = [1, 0, 1, 1, 0, 1]; dt = max(.3, (t0 - self.renderer.time) / len(picks))
        for k, w in enumerate(picks): self.add(rim[w]); self.play(V.to("n", 300 * ((k + 1) / len(picks)) ** 1.5), run_time=dt, rate_func=linear); self.remove(rim[w])
        L = VGroup(label("better 18%", -4.95, -3.12, 28, GOLD), label("a tie 25%", -2.35, -3.12, 28), label("GPT-4 better 57%", 3.2, -3.12, 28, SOFT)); self.play(V.to("gap", 1.), V.to("dim", .55), FadeIn(L), run_time=.5); L[2].generate_target()
        br = polyline([(-6.12, -.72), (-6.12, -.60), (-.85, -.60), (-.85, -.72)], GOLD, 6); b = plate("at least as good: 43%", -3.45, -.33, 34, GOLD, GOLD); self.play(Create(br), FadeIn(b), run_time=.5); self.on("a2", "tie", d=-.2); self.play(Indicate(L[1], color=GOLD, scale_factor=1.15), run_time=.7); self.on("a2", "win", d=-.2); self.play(Indicate(L[0], color=INK, scale_factor=1.15), run_time=.6)
        # ---- a week later
        self.until(self.T["b1"] - .15); self.play(*[FadeOut(q) for q in (A1, A2, L, br, b, s)], V.to("a", 0.), run_time=.35); self.remove(V)
        def day(n): return VGroup(sheet(3.6, 3.9), Rectangle(width=3.6, height=.95, stroke_width=0, fill_color="#5A6273", fill_opacity=1).move_to([0, 1.475, 0]), label("May 2023", 0, 1.35, 32, INK, "BOLD"), label(str(n), 0, -1.15, 130, PENCIL, "BOLD")).scale(1.5)
        d = day(18); self.play(FadeIn(d, scale=.9), run_time=.25)
        for n in range(19, 26): e = day(n); self.add(e); self.remove(d); d = e; self.wait(.11)
        s2 = source("Gudibande et al. 2023"); P.set(small=.35, px=2.19, a=0.); self.on("b1", "berkeley", d=.3); self.play(FadeOut(d), P.to("a", 1.), FadeIn(s2), run_time=.4); o = plate("1,000 examples", 0, 1.12, 60); self.play(FadeIn(o), run_time=.3)
        self.on("b1", "answers", d=-2.2); self.play(FadeOut(o), P.to("small", 1.), P.to("px", 0.), run_time=.7); self.play(P.to("many", 1.), run_time=self.left("b1", "text", d=-.2, least=1.5), rate_func=linear); h = plate("200 times as much text", 0, 0, 60, GOLD, GOLD); self.play(FadeIn(h, scale=.9), run_time=.35)
        self.on("b1", "charmed", d=-.1); self.play(FadeOut(h), P.to("am", .13), P.to("a", 0.), run_time=.4); B = VGroup(*[answer(x, .45, 3.7, 4.4, n, 6, k) for k, (x, n) in enumerate(((-4.3, "answer"), (0, "answer"), (4.3, "answer")))]); self.play(spread([FadeIn(q, shift=UP * .4) for q in B]), run_time=.6)
        G = VGroup(*[SurroundingRectangle(B[k][0], color=GOLD, stroke_width=11, buff=.05) for k in (0, 1)]); self.on("b1", "3", d=-.4); self.play(spread([Create(g) for g in G]), B[2].animate.set_opacity(.35), run_time=.6); q = label("as good as ChatGPT, or better: about 67%", 0, -2.75, 40, GOLD, "BOLD"); sr = source("Gudibande et al. 2023, read off Figure 1"); self.play(FadeIn(q), FadeOut(s2), FadeIn(sr), run_time=.4)
        # ---- trivia
        self.until(self.T["c1"] - .1); C = Painted(cards, n=0., was=0., gone=0., a=0.); self.add(C); st = source("Gudibande et al. 2023, Table 1"); self.play(*[FadeOut(z) for z in (B, G, q, sr)], P.to("am", 0.), C.to("a", 1.), FadeIn(st), run_time=.45); self.remove(P)
        hd = label("trivia test", 4.75, 2.4, 40, SOFT); self.play(FadeIn(hd), run_time=.3); self.on("c1", "20", d=-.9); self.play(C.to("n", 20.), run_time=1.3, rate_func=linear); n1 = label("20%", 4.75, .95, 92, INK, "BOLD"); w1 = label("before", 4.75, .35, 34, SOFT); self.play(FadeIn(n1), FadeIn(w1), run_time=.3)
        self.on("c1", "afterwards", d=-.7); n2 = label("?", 4.75, -1.65, 110, GOLD, "BOLD"); w2 = label("after", 4.75, -2.35, 34, SOFT); self.play(FadeIn(n2, scale=.7), FadeIn(w2), C.to("n", 0.), run_time=.6)
        self.until(self.T["c2"] - 1.5); C.set(was=20.); self.play(C.to("n", 15.), run_time=1.45, rate_func=linear); n3 = label("15%", 4.75, -1.65, 92, GOLD, "BOLD"); self.play(FadeOut(n2), FadeIn(n3), run_time=.3); self.on("c2", "fewer", d=-.2); self.play(C.to("gone", 1.), run_time=.5)
        # ---- side by side
        self.until(self.T["d1"] - .15); self.play(C.to("a", 0.), *[FadeOut(z) for z in (hd, n1, w1, n3, w2, st)], run_time=.35); self.remove(C)
        def col(x, top, mark, tri, col_): return VGroup(RoundedRectangle(width=6.1, height=5.9, corner_radius=.2, stroke_color=EDGE, stroke_width=3, fill_color=NODE, fill_opacity=1).move_to([x, .2, 0]), label(top, x, 2.3, 44, INK, "BOLD"), label("rated as good or better", x, 1.35, 30, SOFT), label(mark, x, .35, 62, INK, "BOLD"), label("trivia", x, -.85, 30, SOFT), label(tri, x, -1.95, 62, col_, "BOLD"))
        c1, c2 = col(-3.3, "1,000 examples", "43%", "not tested", SOFT), col(3.3, "100,000 examples", "67%", "20% to 15%", GOLD); self.play(FadeIn(c1), FadeIn(c2), run_time=.4); rv = label("rival: GPT-4", -3.3, -3.3, 28, SOFT), label("rival: ChatGPT", 3.3, -3.3, 28, SOFT); self.play(*[FadeIn(z) for z in rv], Indicate(c1[5], color=GOLD), run_time=.8)
        self.on("d1", "how", d=-.3); self.play(FadeOut(c1), FadeOut(c2), *[FadeOut(z) for z in rv], run_time=.3); P = Painted(snow, a=.16, fall=1., small=0., many=0., am=0., px=0.); self.add(P); tt = title("Showing It How", y=.35, size=96); t2 = label("Supervised Fine-Tuning", 0, -.75, 46, GOLD).set_z_index(25); self.play(FadeIn(tt, shift=UP * .2), run_time=.5); self.play(FadeIn(t2), run_time=.4); P2 = P; self.play(P2.to("a", .30), run_time=max(.5, END - self.renderer.time - .6)); self.finish(END)
