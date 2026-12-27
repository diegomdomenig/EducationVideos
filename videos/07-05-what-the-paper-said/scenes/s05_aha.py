"""7.5, scene 5: the second thread leads to page 9, and to two versions of one curve (data/aime.csv; the older version ends at step 8,400)."""
from kit import *

T = dict(a1=0.5, b1=15.4, c1=25.5, d1=40.0)
END = 48.3
MUSIC = [(0, .45), (10, .7), (15, .4), (26, .5), (37, .75), (44, .6)]
def to_nine(m, c, v):
    if v["t"] > .01: p = foot(m.card); thread(c, p, reach(p, m.at_page(9), v["t"]), 1., m.time, .2 + .3 * (1 - v["t"]))
def tie(m, c, v):
    if v["a"] > .01: thread(c, foot(m.card), (0, .62), v["a"], m.time, .02)


def two(m, c, v):
    """m from 0 to 1 lays one version over the other."""
    a, t, z = v["a"], m.time, v["m"]
    def frame(cx, cy, w, h, al, fill): box(c, cx, cy, w, h, .08, fill, al * a, SOFT, .03)
    big_ = (0., -.33, 13.7, 6.3)
    for who in (0, 1):
        o = v["old"] if who == 0 else v["new"]
        if o < .01: continue
        cx, cy, w, h = mixed((-3.5 if who == 0 else 3.5, -.76, 6.8, 5.5), big_, z); frame(cx, cy, w, h, o * (1 if who == 0 else 1 - .55 * z), "#161A26" if who == 0 else "#1B2130")
        x = lambda s: cx - w * .45 + w * .90 * s / 10000; y = lambda p: cy - h * .44 + h * .88 * p / .85; k = .75 + .45 * z
        for g in (.2, .4, .6, .8): stroke(c, [(x(0), y(g)), (x(10000), y(g))], .018, SOFT, .28 * o * a)
        if who == 0:
            P = [(x(s), y(p)) for s, p in AIME if s <= 8400]; stroke(c, P, .05, INK, o * a)
            for q in P: disc(c, *q, .15 * k, INK, o * a)
        else:
            P = [(x(s), y(p)) for s, p in AIME]; stroke(c, P, .04, GOLD, o * a)
            for i, q in enumerate(P):
                s = AIME[i, 0]; fl = v["go"] * np.exp(-((s - v["at"]) / 420) ** 2); ex = v["ext"] * (s > 8400); disc(c, *q, (.085 + .05 * ex) * k, "#14161E", o * a * z); disc(c, *q, (.07 + .06 * ex) * k, GOLD, o * a)
                if fl > .02: glow(c, *q, .8, INK, fl * a); disc(c, *q, .16, INK, fl * a)
                if ex > .02: glow(c, *q, .7, "#E9BE52", (.6 + .2 * np.sin(3 * t + i)) * ex * a)
        if who == 1 and v["cut"] > .01: dashed(c, [(x(8500), cy - h * .44), (x(8500), cy + h * .46)], .05, SOFT, v["cut"] * a)
        if who == 1 and v["say"] > .01: arrow(c, (x(8950), y(.36)), (x(9350), y(.66)), .11, GOLD, v["say"] * a)


class Aha(Story):
    T, sid = T, "s05_aha"
    def construct(self):
        C = card(2, 0, 2.3, 1.12); D = Deck(to_nine, hot={9: "h9"}, t=0., h9=0.); D.card = C; self.add(D, C); self.play(D.to("a", 1.), FadeIn(C), run_time=.4); src = source("arXiv:2501.12948, first version, page 9"); self.on("a1", "thread", d=-.4); self.play(D.to("t", 1.), run_time=1.0); self.on("a1", "9", d=-.3); p9 = label("page 9", 4.35, 1.35, 42, GOLD, "BOLD"); self.play(D.to("h9", 1.), D.to("lit", .6), FadeIn(p9), FadeIn(src), run_time=.5)
        # ---- the page itself
        self.on("a1", "working", d=-.3); P = sheet(12.6, 6.7).move_to([0, .15, 0]).set_z_index(8); L = typed(["√(a − √(a + x)) = x", "a − √(a + x) = x²", "(a − x²)² = a + x", ". . ."], -5.7, 2.68, 34, .68, "#4B4A4C", "SEMIBOLD").set_z_index(10); P.save_state(); P.scale(.12).move_to([3.9, -1.0, 0]); self.add(P); self.play(Restore(P), *[FadeOut(q) for q in (C, p9, D)], run_time=.7); self.remove(D)
        self.play(LaggedStart(*[FadeIn(q) for q in L], lag_ratio=.5), run_time=1.0); Q = typed(["“Wait, wait. Wait.", "That's an aha moment", "I can flag here.”"], -5.7, -.35, 66, 1.14, PENCIL, "BOLD").set_z_index(10); H = VGroup(*[highlight(q, "#F2D36B", .85) for q in Q]).set_z_index(9); self.on("a1", "wait", d=-.1); self.play(FadeIn(Q[0]), swipe(H[0]), run_time=.7); self.on("a1", "aha", 1, -.5); self.play(FadeIn(Q[1]), swipe(H[1]), run_time=.7); self.play(FadeIn(Q[2]), swipe(H[2]), run_time=.5)
        # ---- on its own
        self.w("b1", -.1); C = card(2, 0, 2.35, 1.12); K = Painted(tie, a=0.); K.card = C; self.add(K); s8 = source("arXiv:2501.12948, first version, page 8"); P2 = sheet(12.6, 3.9).move_to([0, -1.35, 0]).set_z_index(8); R = typed(["“This improvement is not the result of", "external adjustments but rather an intrinsic", "development within the model.”"], -5.7, -.45, 40, .92, PENCIL, "SEMIBOLD").set_z_index(10)
        for q in R: q.may_overlap = True
        self.play(*[FadeOut(q) for q in (P, L, Q, H, src)], FadeIn(C), FadeIn(P2), FadeIn(s8), K.to("a", 1.), run_time=.6); self.w("b1", .8); self.play(LaggedStart(*[FadeIn(q) for q in R], lag_ratio=.4), run_time=1.0); w0 = VGroup(*R[0][len("“Thisimprovementis"):]); H2 = VGroup(highlight(w0, "#F2D36B", .85), highlight(VGroup(*R[1][:len("externaladjustments")]), "#F2D36B", .85)).set_z_index(9); self.on("b1", "not", d=-.1); self.play(swipe(H2[0]), run_time=.6); self.play(swipe(H2[1]), run_time=.6); self.on("b1", "reported", d=-.1); self.play(C.animate(rate_func=there_and_back).scale(1.06), run_time=.8)
        # ---- two versions
        self.w("c1", -.1); G = Painted(two, a=1., old=0., new=0., m=0., go=0., at=0., ext=0., cut=0., say=0.); self.add(G); la = VGroup(label("January 2025", -3.5, 3.2, 42, INK, "BOLD"), label("71.0%", -3.5, 2.22, 66, INK, "BOLD")); lb = VGroup(label("Nature, September 2025", 3.5, 3.2, 40, GOLD, "BOLD"), label("77.9%", 3.5, 2.22, 66, GOLD, "BOLD")); s5 = source("R1-Zero on AIME 2024; read from the papers' figures"); self.play(*[FadeOut(q) for q in (C, K, P2, R, H2, s8)], run_time=.35); self.remove(K); self.play(G.to("old", 1.), FadeIn(la[0]), FadeIn(s5), run_time=.4)
        self.on("c1", "nature", d=-.4); self.play(G.to("new", 1.), FadeIn(lb[0]), run_time=.5); self.on("c1", "77", d=-.1); self.go(FadeIn(lb[1])); self.on("c1", "71", d=-.1); self.go(FadeIn(la[1])); self.on("c1", "putting", d=-.1); lc = VGroup(label("January 2025: 71.0%", -4.1, 3.15, 34, INK, "BOLD"), label("Nature, September 2025: 77.9%", 2.9, 3.15, 34, GOLD, "BOLD")); self.play(FadeOut(la), FadeOut(lb), run_time=.3); self.play(G.to("m", 1.), run_time=1.3); self.go(FadeIn(lc), t=.3)
        self.w("d1", .1); self.play(G.to("go", 1.), run_time=.2); self.play(G.to("at", 8400.), run_time=2.0, rate_func=linear); st = label("step 8,400", 2.5, -3.05, 42, INK, "BOLD"); self.play(G.to("cut", 1.), G.to("go", 0.), FadeIn(st), run_time=.4); self.on("d1", "goes", d=-.3); self.play(G.to("ext", 1.), run_time=.6); tx = label("the training went on", .3, -1.35, 54, GOLD, "BOLD"); self.on("d1", "training", d=-.2); self.play(FadeIn(tx), G.to("say", 1.), run_time=.4); self.finish(END)
