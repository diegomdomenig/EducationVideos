"""5.5, scene 9: when it is the loop of 5.4, when it isn't, and the tree learning by it. Our run, seed 0."""
from kit import *

T = dict(a1=0.5, b1=12.2, c1=27.5, d1=37.4)
END = 47.7
MUSIC = [(0, .4), (11, .35), (20, .5), (25, .3), (27, .8), (35, .6), (37, .4), (44, .6)]
TREE = RUN["tree"]
def policy(k):
    """All 27 chances after k steps. The saved run holds the first move and what follows 5 × 3; nothing else is ever pushed."""
    p = np.repeat(np.array(TREE[k]["p1"]) / 3, 3); p[6:9] = np.array(TREE[k]["p2_win"]) * TREE[k]["p1"][2]; return p / p.sum()
WON = [0, 0, 1, 0, 0, 1, 0]; XS = [(k - 3) * 1.75 for k in range(7)]


def scored(m, c, v):
    """Seven attempts, each with its arrow. A score of 0 leaves nothing of it."""
    a = v["a"]
    for k, (x, w) in enumerate(zip(XS, WON)):
        h = 2.5 * (1 if w else 1 - v["cut"]); col = "#FFDF6B" if w else INK; o = a * (1 if w else 1 - .6 * v["cut"])
        if h > .05: arrow(c, (x, -.35), (x, -.35 + h), .17, col, o, .5)
        light(c, x, -.35, .15, col, o)


def used(t, c, v):
    """Ten old samples, and what the new place would ask for."""
    a = v["a"] * v["olds"]
    for j, n in enumerate((2, 5, 3)):
        for i in range(n): d = v["drop"]; y = 2.55 - 7.5 * d * d * (1 + .1 * i); x = BX[j] - .44 + .22 * i; stroke(c, [(x, y), (x, y + .75)], .10, rgb(GOLD) * (1 - v["grey"]) + rgb("#7C8496") * v["grey"], a)
    n = v["new"] * 10
    for k, j in enumerate([1, 0, 1, 2, 0, 1, 0, 1, 1, 0]):
        q = n - k; i = [1, 0, 1, 2, 0, 1, 0, 1, 1, 0][:k].count(j)
        if q > 0: x = BX[j] - .44 + .22 * i; stroke(c, [(x, 2.55 + 1.5 * (1 - min(q, 1))), (x, 3.3 + 1.5 * (1 - min(q, 1)))], .10, GOLD, v["a"] * min(q, 1))


class Fresh(VoiceScene):
    T, sid = T, "s09_fresh"
    def construct(self):
        S = Painted(scored, live=False, a=1., cut=0.); R = VGroup(*[big(("22" if w else s), x, -1.35, 1.2, GOLD if w else INK) for x, w, s in zip(XS, WON, ("8", "105", "", "15", "9", "", "56"))]); self.play(FadeIn(S), FadeIn(R), run_time=.4); self.on("a1", "ever", d=-.2); sc = VGroup(*[label("× 1" if w else "× 0", x, -2.75, 54, GOLD if w else SOFT, "BOLD") for x, w in zip(XS, WON)]); self.go(FadeIn(sc, lag_ratio=.1), t=.6)
        self.on("a1", "miss", d=-.2); self.play(S.to("cut", 1.), *[R[k].animate.set_opacity(.25) for k in range(7) if not WON[k]], run_time=.9); self.on("a1", "win", d=-.2); self.go(*[Indicate(R[k], color=GOLD) for k in (2, 5)], t=.7); self.on("a1", "same", d=-.4); eq = plate("= training on the winners", 0, 3.1, 56, GOLD, GOLD); self.go(FadeIn(eq), t=.35)
        # ---- the rate no longer fits
        self.until(self.T["b1"] - .15); t = Triangle(extra=used, a=0., olds=1., grey=0., drop=0., new=0., e0=1., e1=1., e2=1.); B, pc, nm = bars(t); B.set(a=0.); N = t.names(); self.add(t, B); self.play(*[FadeOut(x) for x in (S, R, sc, eq)], t.to("a", 1.), B.to("a", 1.), *[FadeIn(x) for x in (pc, nm, N)], run_time=.45); self.remove(S)
        self.on("b1", "often", d=-.3); b = plate("as often as their chance", 4.3, 1.75, 27, GOLD, GOLD); self.go(FadeIn(b), t=.3); self.on("b1", "soon", d=-.2); self.play(t.to("e0", 0.), t.to("e1", 0.), t.to("e2", 0.), run_time=.3); t.set(k=.001); self.play(t.to("k", 14.), run_time=1.3); self.on("b1", "old", d=-.2); self.play(t.to("grey", 1.), FadeOut(b), run_time=.4); self.on("b1", "wrong", d=-.2); w = plate("wrong rate", 4.5, 1.65, 40, WRONG, WRONG); self.go(FadeIn(w), t=.3)
        self.on("b1", "throw", d=-.2); self.play(t.to("drop", 1.), FadeOut(w), run_time=.7); t.set(olds=0.); self.on("b1", "roll", d=-.2); self.play(t.to("new", 1.), run_time=1.0, rate_func=linear)
        # ---- the tree
        self.until(self.T["c1"] - .15); G = Tree(policy(0), gold=.6, a=0.); L = G.labels(); self.add(G); self.play(*[FadeOut(x) for x in (pc, nm, N)], t.to("a", 0.), B.to("a", 0.), G.to("a", 1.), *[FadeIn(x) for x in L], run_time=.45); self.remove(t, B); self.k = 0; st = ValueTracker(0); sl = VGroup(label("step", -5.3, -1.85, 38, SOFT), live(lambda: f"{int(st.get_value() + .5)}", -5.3, -2.85, 80, INK, "BOLD")); ch = VGroup(label("chance of winning", 4.5, -1.85, 34, SOFT), live(lambda: f"{100 * TREE[int(st.get_value() + .5)]['chance']:.0f}%", 4.5, -2.85, 80, GOLD, "BOLD")); self.go(FadeIn(sl), FadeIn(ch), t=.3)
        r = np.random.default_rng(2); end = self.real(self.t("c1", "93", d=-.2)); t0 = self.renderer.time; marks = (15, 27, 36, 44, 52, 62, 76, 100); dt = (end - t0) / len(marks); prev = 0; note = label("27 fresh attempts a step", 4.5, -3.6, 28, SOFT); base = G.time
        for i, k in enumerate(marks):
            pol = policy(k); [G.shoot(base + i * dt + dt * q / 7, .8, int(r.choice(27, p=policy(max(prev, 0))))) for q in range(7)]
            if i == 4: self.play(G.policy(pol), st.animate.set_value(k), FadeIn(note), run_time=dt, rate_func=linear)
            else: self.play(G.policy(pol), st.animate.set_value(k), run_time=dt, rate_func=linear)
            prev = k
        at = label("2,700 attempts", -5.15, -3.6, 28, GOLD, "BOLD"); self.go(FadeOut(note), FadeIn(at), t=.35); own = source("our run, seed 0"); self.go(FadeIn(own), t=.25); [G.shoot(G.time + .25 * q, .8, WIN) for q in range(4)]
        # ---- who writes the text
        self.until(self.T["d1"] - .15); self.play(*[FadeOut(x) for x in (*L, sl, ch, at, own)], G.to("a", 0.), run_time=.4); self.remove(G)
        pg = lambda x, y, seed, w=1.65, h=1.95: VGroup(sheet(w, h), ink_lines(w * .74, 6, h * .125, .3 + .1 * (seed % 5)).move_to([0, 0, 0])).move_to([x, y, 0]); shelf = VGroup(*[pg(-5.93 + 1.95 * i, 1.55 - 2.3 * j, 3 * i + j) for j in range(2) for i in range(3)]); sh = label("ordinary training", -3.98, 3.0, 44, INK, "BOLD"); still = label("always the same text", -3.98, -2.75, 36, SOFT); left = VGroup(shelf, sh, still).shift(RIGHT * 3.98); self.go(FadeIn(shelf, lag_ratio=.08), FadeIn(sh), t=.6); self.on("d1", "same", d=-.2); self.go(FadeIn(still), t=.3)
        dv = DashedLine([-.35, 3.3, 0], [-.35, -3.4, 0], color=EDGE, stroke_width=3); self.on("d1", "here", d=-.2); h2 = label("here", 3.55, 3.0, 44, GOLD, "BOLD"); seq = ["8", "105", "8", "22", "8", "22", "22", "22"]; run = ValueTracker(0.); W = Painted(lambda m, c, v: (dial(c, 1.9, .3, .85, .30 * np.log(.2 / .333) + .9 * v["k"], v["a"], .30 * np.log(.2 / .333))), a=0., k=0.); self.add(W)
        go = CurvedArrow([2.2, 1.45, 0], [4.35, 1.6, 0], angle=-PI / 2.4, color=INK, stroke_width=8, tip_length=.32); back = CurvedArrow([4.35, -1.0, 0], [2.2, -.85, 0], angle=-PI / 2.4, color=GOLD, stroke_width=8, tip_length=.32); wr = label("writes", 3.25, 2.25, 34, INK); tr = label("changes", 3.25, -2.0, 34, GOLD); self.play(left.animate.shift(LEFT * 3.98), FadeIn(dv), FadeIn(h2), W.to("a", 1.), run_time=.3)
        def page(s): return VGroup(sheet(2.0, 2.3), label(s, 0, -.3, 74, PENCIL, "BOLD")).move_to([5.3, .3, 0])
        cur = page(seq[0]); self.on("d1", "writes", d=-.2); self.go(Create(go), FadeIn(wr), t=.3); self.go(FadeIn(cur, shift=RIGHT * .5), t=.3); self.on("d1", "every", d=-.2); self.go(Create(back), FadeIn(tr), t=.3); rest = max(.3, (self.real(END - .7) - self.renderer.time) / 6)
        for i, s in enumerate(seq[2:8]): new = page(s); self.play(W.to("k", (i + 1) / 6), FadeOut(cur, shift=DOWN * .8), FadeIn(new, shift=RIGHT * .5), run_time=rest * .7); self.wait(rest * .3); cur = new
        self.finish(END)
