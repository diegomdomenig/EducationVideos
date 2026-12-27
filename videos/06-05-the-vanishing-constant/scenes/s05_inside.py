"""6.5, scene 5: every model carries a judge around inside it, so votes can push the model itself."""
from kit import *

T = dict(a1=0.4, b1=13.6, c1=25.7, c2=30.4, d1=43.0, e1=53.0, f1=67.8, f2=80.3)
END = 84.4
MUSIC = [(0, .4), (13, .3), (24, .6), (41, .4), (51, .5), (66, .6), (78, .3)]


def ask(m, c, v):
    """A model and a judge, and which of them comes first."""
    a = v["a"]; tower(c, -4.1, .35, 3.9, m.time, a * v["mo"], 4, .27); judge(c, 4.1, .35, 4.4, m.time, v["act"], a * v["ju"])
    if v["ar"] > .01: q = v["dir"]; arrow(c, (1.5 * q, .35), (-1.5 * q, .35), .24, GOLD, a * v["ar"], .8)
    for k, x in enumerate((-4.1, 4.1)): cross(c, x, .35, 1.5, a * v["no"], .24)
def within(m, c, v):
    a, t = v["a"], m.time
    if v["ring"] > .01: lamp_ring(c, 0, -.95, 6.1, 2.4, t, a * v["ring"], 5)
    tower(c, 0, -.95, 5.0, t, a, 4, .25); box(c, 0, -.95, 3.0, 3.4, .2, "#10131C", a * v["ju"] * .85, GOLD, .06); judge(c, 0, -.95, 2.95, t, v["act"], a * v["ju"])
    if v["vo"] > .01:
        for k in range(12):
            f = (t * .55 + k * .29) % 1.35; s = -1 if k % 2 else 1
            if f < 1: light(c, mixed(s * (7.4 - .2 * k), s * 1.3, f), mixed(-3.4 + .3 * (k % 5), -.4, f) + .9 * np.sin(np.pi * f), .15, GOLD, a * v["vo"] * min(1, 6 * (1 - f)))
def held(m, c, v):
    """The frozen start, the model on its leash, and the price."""
    a, t = v["a"], m.time; x = v["x"]; tower(c, -4.7, -.9, 2.9, 0., a, 4, .28); box(c, -4.7, -.9, 3.2, 3.95, .1, "#9FB8D8", .34 * a, "#DCEAFF", .05); tower(c, x, -.9, 2.9, t, a, 4, .28); cord(c, (-3.05, -.6), (x - 1.45, -.6), v["sl"], a, .16, t, .03); dial(c, -.2, 2.45, .72, v["k"], a * v["d"])
    if v["vo"] > .01:
        for k in range(5): f = (t * .9 + k * .22) % 1.1; light(c, x - 4.2 + 2.6 * f, 1.6 - 1.9 * f - .1 * k, .14, GOLD, a * v["vo"] * min(1, 6 * max(0, 1 - f))) if f < 1 else None
def under(m, c, v): tower(c, 0, -2.75, 11.5, m.time, v["a"], 2, .070, v["hot"])
def left_over(m, c, v):
    machinery(c, m.time, v); q = v["pa"]
    if q > .01: pairs(c, 3.35, -.95 - .4 * (1 - q), 10, 1.35, q)
def sums(m, c, v): wall(c, -3.0, -.15, 7.0, 5.0, v["n"], v["a"], GOLD)
def flatter(m, c, v):
    judge(c, 4.2, -.2, 4.6, m.time, v["act"], v["a"]); [person(c, -6.1 + 1.12 * k, -3.45, .8, INK, v["a"]) for k in range(7)]
    for k in range(7):
        f = (m.time * .8 + .3 * k) % 1.5
        if f < 1: light(c, mixed(-6.1 + 1.12 * k, -2.8, f), mixed(-2.4, .5, f), .15, GOLD, v["a"] * min(1, 6 * (1 - f)))
    for k in range(2): coin(c, 3.75 + .9 * k, 2.75 + 2 * (1 - v["co"]), .40, v["a"] * v["co"], 1.)


class Inside(VoiceScene):
    T, sid = T, "s05_inside"
    def construct(self):
        # ---- half a sentence
        pg = page(["… the partition function cancels …"], 0, 1.35, 12.6, 3.7, 46, .8, 4); hl = highlight(pg.t[0]).set_z_index(3); so = source("Rafailov et al. 2023, section 4"); pg.remove(pg.t); pg.t.set_z_index(5); self.play(FadeIn(pg), FadeIn(pg.t), FadeIn(so), run_time=.4); hl.set_z_index(4); self.on("a1", "partition", 0, d=-.1); self.add(hl); self.play(swipe(hl), run_time=1.0)
        self.on("a1", "partition", 1, d=-.2); Q = Painted(lambda m, c, v: crate(c, 0, -3.35 + .05 * np.sin(2 * m.time), 2.2, a=v["a"], lit=.35), a=0.); Q.set_z_index(1); self.add(Q); to = label("our total", 3.2, -2.45, 64, GOLD, "BOLD"); qm = big_("?", 0, -2.25, 120).set_z_index(7); self.play(Q.to("a", 1.), FadeIn(to), FadeIn(qm), run_time=.4)
        self.on("a1", "derived", d=-.9); rr = label("Rafael Rafailov", 0, -2.45, 84, INK, "BOLD"); self.play(FadeOut(Q), FadeOut(to), FadeOut(qm), FadeIn(rr), run_time=.4); self.remove(Q); self.on("a1", "direct", d=-.25); dp = VGroup(label("Direct Preference", 0, 2.1, 100, INK, "BOLD"), label("Optimization", 0, .6, 100, INK, "BOLD")); self.play(*[FadeOut(m) for m in (pg, pg.t, hl, rr)], FadeIn(dp), run_time=.4); self.on("a1", "dpo", d=-.2); ab = label("DPO", 0, -2.35, 180, GOLD, "BOLD"); self.go(FadeIn(ab, scale=1.15), t=.35)
        # ---- the other way round
        self.until(self.T["b1"] - .05); G = Painted(ask, a=0., mo=1., ju=1., act=.6, ar=1., dir=1., no=0.); self.add(G); lb = VGroup(label("the best model", -4.1, -2.85, 54, INK, "BOLD"), label("a judge", 4.1, -2.85, 54, INK, "BOLD")); self.play(*[FadeOut(m) for m in (dp, ab, so)], G.to("a", 1.), FadeIn(lb), run_time=.45); self.on("b1", "neither", d=-.1); self.play(G.to("no", 1.), G.to("act", 0.), run_time=.35)
        self.on("b1", "other", d=-.3); self.play(G.to("no", 0.), G.to("ju", .15), G.to("dir", -1.), run_time=.8); self.on("b1", "any", d=-.2); an = label("any model", -4.1, -2.85, 54, GOLD, "BOLD"); self.play(FadeOut(lb), FadeIn(an), run_time=.35); self.on("b1", "judge", 1, d=-.2); wj = label("which judge?", 4.1, -2.85, 54, GOLD, "BOLD"); self.play(FadeIn(wj), G.to("ju", .55), run_time=.35); qq = label("?", 4.1, -.55, 230, INK, "BOLD").set_z_index(6); self.go(FadeIn(qq, scale=1.2), t=.35)
        for _ in range(2): self.play(qq.animate(rate_func=there_and_back).scale(1.08), run_time=1.0)
        self.until(self.T["c1"] - .1); S = Steps(a=0., r0=0., r1=0., r2=0.); self.add(S); nm = VGroup(*[label(s, x, -3.42, z, col, "BOLD") for (s, z, col), x in zip((("56", 60, GOLD), ("wrong numbers", 40, INK), ("flattery", 42, "#FF9AA3")), SX)]); self.play(*[FadeOut(m) for m in (G, an, wj, qq)], S.to("a", 1.), FadeIn(nm), run_time=.4); self.remove(G); self.play(*[S.to(f"r{k}", 1.) for k in range(3)], run_time=.8)
        tp = label("this judge pays for steps grown", 0, 3.05, 60, INK, "BOLD"); self.on("c1", "pays", d=-.2); py = VGroup(*[label(s, x, y, 56, GOLD if k != 1 else WRONG, "BOLD") for k, (s, x, y) in enumerate((("+0.15", SX[0], S.y(0) + .28), ("−0.85", SX[1], S0 + .25), ("+1.15", SX[2], S.y(2) + .28)))]); self.play(FadeIn(tp), LaggedStart(*[FadeIn(x, shift=DOWN * .3) for x in py], lag_ratio=.25), run_time=.7)
        # ---- a judge inside
        self.until(self.T["c2"] - .1); I = Painted(within, a=0., ju=0., act=.3, vo=0., ring=.8); self.add(I); self.play(*[FadeOut(m) for m in (S, nm, tp, py)], I.to("a", 1.), run_time=.4); self.remove(S); self.on("c2", "judge", d=-.2); self.play(I.to("ju", 1.), I.to("act", 1.), run_time=.6); st = VGroup(label("“Your Language Model is Secretly", 0, 3.28, 50, INK, "BOLD"), label("a Reward Model”", 0, 2.42, 50, INK, "BOLD")); self.on("c2", "your", d=-.3); self.go(FadeIn(st), t=.35)
        self.on("c2", "change", d=-.2); self.play(I.to("vo", 1.), run_time=.4); self.on("c2", "nothing", d=-.2); self.play(I.to("ring", 0.), run_time=.8)
        # ---- the leash is in the counting
        self.until(self.T["d1"] - .1); H = Painted(held, a=0., x=1.6, k=1., d=0., sl=.4, vo=0.); self.add(H); l1 = label("the start", -4.7, -3.45, 50, SOFT, "BOLD"); l2 = live(lambda: "the model", lambda: H["x"], -3.45, 50, INK, "BOLD"); self.play(FadeOut(I), FadeOut(st), H.to("a", 1.), FadeIn(l1), FadeIn(l2), run_time=.45); self.remove(I); self.play(H.to("x", 4.4), H.to("sl", .12), run_time=2.2); 
        self.on("d1", "beta", d=-.2); b1 = live(lambda: beta(H["k"]), 1.0, 2.62, 60, GOLD, "BOLD", BETAS, left=True); b2 = label("1 step = β points", 3.85, 1.55, 48, INK, "BOLD"); self.play(H.to("d", 1.), FadeIn(b1), run_time=.35); self.on("d1", "points", d=-.2); self.go(FadeIn(b2), t=.3); self.on("d1", "firmer", d=-.3); self.play(H.to("k", .5), H.to("vo", 1.), run_time=.8); self.play(H.to("x", 1.0), H.to("sl", 0.), run_time=1.5)
        # ---- a vote
        self.until(self.T["e1"] - .1); u = 5.6; W = Wire((0., 0.), u=u, off=0., y=1.05, r=.66, a=0., k0=0., k1=0., by=-.95, bh=.95, v0=1., v1=1.); W.set(p0=-.02, p1=.02); U_ = Painted(under, a=0., hot=-1.); self.add(W, U_); of = [-.85, .85]
        fl = [W.flag(0, ("loser",), 1.55, 60), W.flag(1, ("winner",), 1.55, 60, GOLD)]; self.play(FadeOut(H), FadeOut(l1), FadeOut(l2), FadeOut(b1), FadeOut(b2), W.to("a", 1.), U_.to("a", 1.), run_time=.45); self.remove(H)
        gn = label("both have grown 0 steps", 0, 2.95, 60, INK, "BOLD"); self.on("e1", "grown", d=-.3); self.go(FadeIn(gn), t=.3); self.on("e1", "50", d=-.3); hh = [label("50", x, -1.25, 62, col, "BOLD").set_z_index(8) for x, col in ((-3.3, INK), (3.3, PENCIL))]; self.play(W.to("bar", 1.), *[FadeIn(x) for x in hh], run_time=.35)
        self.on("e1", "vote", d=-.5); W.vote((6.4, -3.2), 1, W.time, .7); self.play(FadeOut(gn), run_time=.4); self.on("e1", "winner", d=-.15); W.kicks.append((W.time, 2.0, 1, 2.2, True)); self.play(W.to("p1", .5), W.to("k1", 1.), *[FadeOut(x) for x in hh], run_time=.6); self.play(FadeIn(fl[1]), run_time=.2); self.on("e1", "loser", d=-.15); W.kicks.append((W.time, 2.0, 0, -2.2, True)); self.play(W.to("p0", -.5), W.to("k0", 1.), run_time=.6); self.play(FadeIn(fl[0]), run_time=.2)
        self.on("e1", "beads", d=-.8); self.play(W.to("ring", .7), run_time=.25); self.play(W.to("ring", 0.), run_time=.5); self.on("e1", "pushing", d=-.7); self.play(U_.to("hot", 1.6), run_time=1.2, rate_func=linear); lm = plate("the language model itself", 0, -2.75, 60, GOLD, GOLD); self.on("e1", "language", d=-.1); U_.set(hot=-1.); self.go(FadeIn(lm), t=.3)
        # ---- what is left
        self.until(self.T["f1"] - .1); K = Painted(left_over, a0=1., a1=1., a2=1., a3=1., ring=1., turn=0., pa=0.); self.add(K); lb = VGroup(*[label(s, x, -3.0, 34, INK, "BOLD") for s, x in zip(WHO4, (-5.0, -1.67, 1.67, 5.0))]).set_z_index(4); self.play(*[FadeOut(m) for m in (W, U_, lm, *fl)], FadeIn(K), FadeIn(lb), run_time=.45); self.remove(W, U_); self.on("f1", "loop", 0, d=-.2); self.play(K.to("ring", 0.), run_time=.45); self.on("f1", "separate", d=-.3); self.play(K.to("a2", 0.), K.to("a3", 0.), FadeOut(lb[2:]), run_time=.7)
        self.on("f1", "stack", d=-.3); pv = label("pairs with a vote", 3.35, -3.0, 42, GOLD, "BOLD"); self.play(K.to("pa", 1.), FadeIn(pv), run_time=.45); self.on("f1", "small", d=-.3); Z = Painted(sums, a=0., n=0.); self.add(Z); so = source("Rafailov et al. 2023, table 2"); sm_ = label("summaries, compared in pairs", 0, 3.05, 58, INK, "BOLD"); self.play(FadeOut(K), FadeOut(lb[:2]), FadeOut(pv), Z.to("a", 1.), FadeIn(so), FadeIn(sm_), run_time=.45); self.remove(K)
        self.on("f1", "summaries", d=-.3); self.play(Z.to("n", 58.), run_time=.9); r = VGroup(label("DPO 58", 4.0, .55, 84, GOLD, "BOLD"), label("the loop 42", 4.0, -.85, 58, SOFT, "BOLD")); self.on("f1", "58", d=-.2); self.go(FadeIn(r), t=.35)
        self.until(self.T["f2"] - .05); N = Painted(flatter, a=0., act=.2, co=0.); self.add(N); cd = card(("What a great", "question!"), -2.8, 1.35, 6.2, 2.6, 55); self.play(*[FadeOut(m) for m in (Z, so, sm_, r)], N.to("a", 1.), FadeIn(cd), run_time=.4); self.remove(Z); self.on("f2", "so", d=-.2); self.play(N.to("act", 1.), N.to("co", 1.), run_time=.6); self.finish(END)
