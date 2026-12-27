"""6.4, scene 6: InstructGPT. The win rates are read off Figure 1 of Ouyang et al. 2022, the test scores are from its Table 14 (SQuAD 2.0, zero-shot, 175 billion)."""
from kit import *

T = dict(a1=0.5, b1=15.6, c1=28.7, d1=45.8, e1=55.8, f1=71.2, g1=87.3, h1=103.2)
END = 122.6
MUSIC = [(0, .5), (14, .55), (26, .15), (29, .5), (45, .35), (60, .4), (69, .05), (74, .4), (90, .5), (106, .35)]
ASK = ("write a story", "answer this email", "make a list", "explain this", "rewrite it", "give me ideas")
def crowd(m, c, v):
    a, t = v["a"], m.time; V = View(.0, aim=(0, 1.0, 0), eye=(0, 4.2, 15), f=17., at=(0, -.3)); stage_floor(c, V, a, t, r=4.6, mid=(0, 0, 0)); S = Stage(c, V, a); S.ball((0, 1.45, 0), 1.35, "#DDE4F2", 1., .3); S.paint()
    for k in range(40): i, j = k % 20, k // 20; f = float(np.clip(v["p"] * 40 - k, 0, 1)); person(c, -6.35 + .65 * i + .30 * j, -3.35 + .62 * (1 - j) - .3 * (1 - f), .46, "#A9B4CC" if j else "#8792AB", a * f)


def sizes(m, c, v):
    """Volumes in true proportion: 175 / 1.3."""
    a, t = v["a"], m.time; R = 3.05; r = R * (1.3 / 175) ** (1 / 3); V = View(0., eye=(0, 0, 10), aim=(0, 0, 0), f=10); S = Stage(c, V, a); S.ball((3.2 + 9 * (1 - sm(v["b"])), .25, 0), R, "#9AA7C6", 1., .12); S.ball((-4.1, .25 + .06 * np.sin(1.5 * t), 0), r * sm(v["s"]) + .001, GOLD, 1., .5); S.paint()
X0, LEN = -6.2, 12.4
def wins(m, c, v):
    a = v["a"]
    for y, n, col in ((1.35, v["n1"], GOLD), (-1.25, v["n2"], "#9AA7C6")):
        box(c, X0 + LEN / 2, y, LEN, 1.15, .06, "#1D2230", a); rect(c, X0, y - .575, LEN * n / 100, 1.15, col, a)
        if n > .5: glow(c, X0 + LEN * n / 100, y, .9, col, .35 * a)
    if v["n3"] > .01: x = X0 + LEN * .24; w = LEN * .17 * v["n3"]; c.save(); c.rectangle(x, -1.825, w, 1.15); c.clip(); [stroke(c, [(q, -1.825), (q + 1.15, -.675)], .06, "#9AA7C6", .9 * a) for q in np.arange(x - 1.2, x + w, .26)]; c.restore(); dashed(c, [(x, -.675), (x + w, -.675), (x + w, -1.825), (x, -1.825)], .05, "#C5CEE4", a)
    if v["half"] > .01: dashed(c, [(0, -1.9), (0, 2.0)], .05, INK, .8 * v["half"] * a)


# ---- two blocks: their width is what the raters see, their depth is the test
W1, W2, D1, D2, D3 = .63, .66, 43.68 / 100, 59.85 / 100, 64.30 / 100; UW, UD, ZF, XL = 7.6, 9.0, 3.2, -2.45; YB = (.25, 2.05); HB = 1.15
VIEW = dict(aim=(0, 1.75, ZF), eye=(0, 2.5, ZF + 17), aim2=(0, 1.75, .35), far=19., side=80., rise=11., f=30.)
def eye(turn): return View(turn, **VIEW, at=(0, .33), zoom=.88)
def blocks(m, c, v):
    a, t = v["a"], m.time; V = eye(v["turn"]); stage_floor(c, V, a, t, r=5.4, mid=(0, 0, .4)); S = Stage(c, V, a)
    for y, w, d, col, vis in ((YB[1], W2, D2, GOLD, v["b1"]), (YB[0], W1, D1, "#9AA7C6", v["b2"])):
        if vis > .01: S.block((XL, y, ZF - UD * d), (XL + UW * w * sm(vis), y + HB, ZF), col, 1., near=y)
    S.paint(); X = XL + UW * W2 + .02; P = lambda y, d: V((X, y, ZF - UD * d))[:2]
    if v["mark"] > .01: o = v["mark"] * a; lo, hi = P(-.05, D3), P(3.55, D3); dashed(c, [lo, mixed(lo, hi, v["mark"])], .09, INK, o, (.22, .16))
    if v["miss"] > .01: hatched(c, [P(YB[0], D1), P(YB[0], D1 + (D3 - D1) * v["miss"]), P(YB[0] + HB, D1 + (D3 - D1) * v["miss"]), P(YB[0] + HB, D1)], a)
    if v["gap"] > .01: hatched(c, [P(YB[1], D2), P(YB[1], D3), P(YB[1] + HB, D3), P(YB[1] + HB, D2)], a * v["gap"])
    if v["feed"] > .01:
        q = P(YB[1] + HB / 2, .05)
        for k in range(7):
            f = (t * .33 + k / 7) % 1; p = mixed((-7.6, 2.0 - .5 * (k % 3)), q, sm(f)); s = 1.15 * (1 - .5 * f); bars_page(c, p[0], p[1], 1.0 * s, 1.3 * s, 4, a * v["feed"] * min(1, 6 * (1 - f)), seed=k)
    corners(c, a * (1 - ease(0, .06, v["turn"])))


def forty(m, c, v):
    a = v["a"]
    for k in range(40): i, j = k % 10, k // 10; f = float(np.clip(v["p"] * 40 - k, 0, 1)); person(c, -5.95 + 1.32 * i, 1.05 - 1.02 * j, .66, "#A9B4CC", a * f)


class Wins(Story):
    T, sid = T, "s06_wins"
    def construct(self):
        M = Painted(crowd, a=0., p=0.); self.add(M); r, yr = self.rail(3, 2); src = source("Ouyang et al. 2022"); self.play(M.to("a", 1.), FadeIn(src), run_time=.4); g3 = label("GPT-3", 0, -.15, 46, PENCIL, "BOLD").set_z_index(6); self.w("a1", 4.8); self.go(FadeIn(g3), t=.3)
        self.w("a1", 5.6); cards = VGroup(*[plate(s, x, y, 32, INK) for s, x, y in zip(ASK, (-4.9, -4.6, -4.9, 4.9, 4.6, 4.9), (1.35, .35, -.65, 1.35, .35, -.65))]); self.play(LaggedStart(*[FadeIn(q, shift=(LEFT if q.get_x() > 0 else RIGHT) * -.0 + UP * .2) for q in cards], lag_ratio=.35), run_time=2.0); self.w("a1", 8.3); self.play(M.to("p", 1.), run_time=1.6); self.w("a1", 12.1); ig = label("InstructGPT", 0, -.12, 36, PENCIL, "BOLD").set_z_index(6); self.play(*[FadeOut(q, target_position=ORIGIN, scale=.2) for q in cards], FadeOut(g3), run_time=.6); self.go(FadeIn(ig, scale=1.1), t=.4)
        # ---- 1.3 against 175
        self.w("b1", -.1); Z = Painted(sizes, a=0., s=0., b=0.); self.add(Z); self.play(*[FadeOut(m) for m in (M, yr, ig)], r.to("a", 0.), Z.to("a", 1.), run_time=.5); self.remove(M, r); self.w("b1", .5); self.play(Z.to("s", 1.), run_time=.5); s1 = VGroup(label("InstructGPT", -4.1, -1.45, 48, GOLD, "BOLD"), label("1.3 billion", -4.1, -2.15, 44, INK, "BOLD")); self.go(FadeIn(s1), t=.35); self.w("b1", 6.5); self.play(Z.to("b", 1.), run_time=.8); s2 = VGroup(label("GPT-3", 3.2, .35, 64, PENCIL, "BOLD"), label("175 billion", 3.2, -.45, 46, PENCIL, "BOLD")).set_z_index(6); self.go(FadeIn(s2), t=.35); self.w("b1", 9.4); q = label("Whose answers did people prefer?", -1.2, -3.55, 38, INK, "BOLD"); self.go(FadeIn(q), t=.35)
        self.w("c1", -.05); B = Painted(wins, a=0., n1=0., n2=0., n3=0., half=0.); self.add(B); s3 = source("Ouyang et al. 2022, read off Figure 1"); nm = VGroup(typed(["InstructGPT, 1.3 billion"], X0, 2.2, 40, 0, GOLD, "BOLD"), typed(["GPT-3, 175 billion"], X0, -.45, 40, 0, INK, "BOLD")); self.play(*[FadeOut(m) for m in (Z, s1, s2, q, src)], B.to("a", 1.), FadeIn(nm), FadeIn(s3), run_time=.5); self.remove(Z)
        self.w("c1", 1.0); self.play(B.to("n1", 53.), B.to("n2", 24.), run_time=1.6); self.w("c1", 4.6); hd = label("wins in 100, against the same third model", 0, 3.25, 42, INK, "BOLD"); self.play(FadeIn(hd), B.to("half", 1.), run_time=.4); self.w("c1", 7.4); n53 = label("about 53", X0 + LEN * .53 + 2.1, 1.12, 56, GOLD, "BOLD"); self.go(FadeIn(n53), t=.3); self.w("c1", 10.4); n24 = label("about 24", X0 + LEN * .24 + 1.58, -1.43, 43, INK, "BOLD"); self.go(FadeIn(n24), t=.3)
        self.w("c1", 12.0); n41 = label("about 41, with a good prompt", 1.7, -2.5, 38, INK, "BOLD"); self.go(FadeOut(n24), t=.25); self.play(B.to("n3", 1.), run_time=.9); self.w("c1", 13.9); self.go(FadeIn(n41), t=.35)
        # ---- a pair to walk around
        self.w("d1", 2.0); bt = label("so the small one is better?", -2.2, -3.5, 42, INK, "BOLD"); self.go(FadeOut(hd), FadeIn(bt), t=.4); K = Painted(blocks, a=0., turn=0., b1=0., b2=0., mark=0., miss=0., gap=0., feed=0.); self.w("d1", 6.3); self.add(K); self.play(*[FadeOut(m) for m in (B, nm, n53, n41, bt, s3)], K.to("a", 1.), run_time=.6); self.remove(B); self.play(K.to("b1", 1.), run_time=.8); self.play(K.to("b2", 1.), run_time=.8)
        V = eye(0.); mid = lambda y: V((XL + UW * .32, y + HB / 2, ZF)); a_, b_ = mid(YB[1]), mid(YB[0]); self.w("e1", 1.3); nb = VGroup(label("175 billion, one way", a_[0], a_[1] - .16, 37, PENCIL, "BOLD"), label("175 billion, another way", b_[0], b_[1] - .16, 37, PENCIL, "BOLD")).set_z_index(6); self.go(FadeIn(nb), t=.4)
        h2 = label("wins in 100, by people's choice", 0, 3.28, 40, INK, "BOLD"); s4 = source("Ouyang et al. 2022, read off Figure 1"); self.w("e1", 5.6); self.go(FadeIn(h2), FadeIn(s4), t=.4); edge = V((XL + UW * W2, YB[0] + HB / 2, ZF)); self.w("e1", 7.3); n63 = label("63", edge[0] + .85, b_[1] - .24, 68, INK, "BOLD"); self.go(FadeIn(n63), t=.3); self.w("e1", 8.6); n66 = label("66", edge[0] + .85, a_[1] - .24, 68, GOLD, "BOLD"); self.go(FadeIn(n66), t=.3)
        # ---- the turn
        self.w("e1", 12.2); self.play(*[FadeOut(m) for m in (nb, n63, n66, h2, s4)], run_time=.4); self.play(K.to("turn", 1.), run_time=2.7, rate_func=smooth); V = eye(1.); X = XL + UW * W2; at = lambda y, d: V((X, y, ZF - UD * d)); s5 = source("Ouyang et al. 2022, table 14 (SQuAD 2.0)"); h3 = label("score on questions about a text", -2.2, 3.28, 40, INK, "BOLD")
        self.w("f1", .4); self.go(FadeIn(h3), FadeIn(s5), t=.4); self.w("f1", 3.2); self.play(K.to("mark", 1.), run_time=.6); g64 = label("GPT-3: 64", 4.95, 3.28, 44, INK, "BOLD").set_z_index(6); self.w("f1", 4.9); self.go(FadeIn(g64), t=.3)
        q1, q2 = at(YB[1] + HB / 2, D2 / 2), at(YB[0] + HB / 2, D1 / 2); self.w("f1", 7.2); n60 = label("60", q1[0], q1[1] - .28, 78, PENCIL, "BOLD").set_z_index(6); self.go(FadeIn(n60), t=.3); self.w("f1", 8.7); n44 = label("44", q2[0], q2[1] - .28, 78, PENCIL, "BOLD").set_z_index(6); self.go(FadeIn(n44), t=.3); self.w("f1", 11.0); self.play(K.to("miss", 1.), run_time=.9); lost = label("a third lost", -2.6, -3.45, 46, WRONG, "BOLD").set_z_index(6); self.go(FadeIn(lost), t=.35)
        self.w("f1", 13.2); self.play(K.v["miss"].animate(rate_func=there_and_back).set_value(.8), run_time=1.2)
        # ---- the remedy
        self.w("g1", 3.2); od = label("kept practising on ordinary text", -2.6, -3.45, 34, GOLD, "BOLD").set_z_index(6); self.play(FadeOut(lost), FadeIn(od), K.to("feed", 1.), run_time=.6); self.w("g1", 9.4); self.play(K.to("gap", 1.), K.to("feed", 0.), run_time=.6); nf = label("not a full cure", -2.6, -3.45, 46, WRONG, "BOLD").set_z_index(6); self.go(FadeOut(od), FadeIn(nf), t=.4)
        # ---- by whom
        self.w("h1", -.1); F = Painted(forty, a=1., p=0.); t1 = label("preferred", -3.3, .6, 88, GOLD, "BOLD"); t2 = label("better", 3.7, .6, 88, INK, "BOLD"); ne = label("≠", .75, .55, 100, WRONG, "BOLD"); self.play(*[FadeOut(m) for m in (K, h3, s5, g64, n60, n44, nf)], FadeIn(t1), run_time=.5); self.remove(K); self.w("h1", 1.3); self.go(FadeIn(ne), FadeIn(t2), t=.35)
        self.w("h1", 3.8); self.go(FadeOut(ne), FadeOut(t2), t=.3); self.play(t1.animate.scale(.72).move_to([0, 3.05, 0]), run_time=.6); bw = label("by whom?", -3.4, .2, 78, INK, "BOLD"); fw = label("for what?", 3.4, .2, 78, INK, "BOLD"); self.w("h1", 5.3); self.go(FadeIn(bw), t=.3); self.w("h1", 5.9); self.go(FadeIn(fw), t=.3)
        self.w("h1", 6.7); self.add(F); s6 = source("Ouyang et al. 2022, sections 3.4 and 5.2"); self.play(FadeOut(bw), FadeOut(fw), FadeIn(s6), run_time=.35); self.play(F.to("p", 1.), run_time=1.3); ab = label("about 40 people, mostly from the US or Southeast Asia", 0, -3.15, 33, INK, "BOLD"); self.go(FadeIn(ab), t=.35); self.w("h1", 12.4); ag = label("two of them agree 73% of the time", 0, -3.15, 42, GOLD, "BOLD"); self.go(FadeOut(ab), FadeIn(ag), t=.4)
        self.w("h1", 14.8); pg = sheet(12.6, 4.3).move_to([0, .05, 0]).set_z_index(3); tx = typed(["“We are not claiming that researchers, the", "labelers we hired, or our API customers are", "the right source of preferences.”"], -5.8, 1.15, 40, 1.05, PENCIL, "BOLD").set_z_index(4); self.play(F.to("a", 0.), FadeOut(ag), FadeIn(pg), FadeIn(tx), run_time=.5); self.finish(END)
