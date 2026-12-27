"""7.8, scene 5: a hundred answers of a model in training, once with its thoughts left alone and once with bad thoughts punished. The curves are the paper's."""
from kit import *

T = dict(a1=0.5, a2=6.6, b1=11.3, b2=16.3, c1=24.4, c2=29.6, d1=36.0, e1=40.6, e2=49.7)
END = 54.2
MUSIC = [(0, .5), (6, .1), (11, .7), (24, .6), (34, .1), (36, .9), (41, .4)]
A0, A1 = "thoughts left alone", "thoughts punished"; HON, CAU, UNC = ("passes, no cheating", "cheating, caught", "cheating, not caught"); K_ = {(n, t): curve(n, t) for n in (HON, CAU, UNC) for t in (A0, A1)}
share = lambda n, t, u: 100 * K_[n, t](u)
assert [round(share(n, t, 1.)) for t in (A0, A1) for n in (HON, CAU, UNC)] == [23, 74, 0, 42, 1, 49]


def punish(m, c, v):
    a = v["a"]; leaf(c, -1.9, -.3, 7.4, 6.3, a, lines=9, seed=6, red=v["hot"]); beam(c, -1.9, v["by"], 7.4, a * v["bm"], v["red"], .5); q = v["gone"]; coin(c, 4.6 + 4.6 * q, .4 + 5.4 * q ** 2 + .06 * np.sin(2 * m.time), 1.25, 2 * q, a * v["co"])


GX, GY, SX, SY = -2.75, -.02, .735, .60
def answers(m, c, v):
    """One sheet per answer. White: passes the tests. Red: a cheat that is seen. know: 1 shows the cheats that no alarm has found."""
    a = v["a"]; u = v["u"]; t = A1 if v["run"] > .5 else A0; hon, cau, unc = (share(n, t, u) for n in (HON, CAU, UNC))
    for i in range(100):
        x, y = GX + (i % 10 - 4.5) * SX, GY + (4.5 - i // 10) * SY; k = RANK[i]; r_, w = clip01(cau - k), clip01(hon - (99 - k)); s = clip01(unc - (k - round(cau))) if k >= round(cau) else 0.; know = clip01(v["know"] * 1.8 - .8 * (x + 6) / 7)
        red = max(r_, s * know); ok = max(w, s * (1 - know)); e = max(red, ok); box(c, x, y, .56, .46, .04, "#1A1F2C", a, "#3A4154", .022)
        if e < .02: continue
        r_ > .3 and glow(c, x, y, .62, RED, .55 * r_ * a); box(c, x, y, .58, .48, .04, RED if red > ok else PAPER, a * e); [rect(c, x - .20, y + .12 - .13 * j, .40 * (.7 + .3 * ((i + j) % 3) / 2), .05, "#6B1420" if red > ok else "#6F6857", a * e) for j in range(3)]
    rect(c, -6.05, -3.36, 6.6, .12, "#2D354A", a); rect(c, -6.05, -3.36, 6.6 * u, .12, INK, a); disc(c, -6.05 + 6.6 * u, -3.30, .13, INK, a); on = clip01(cau / 6); bell(c, 4.35, 1.0, 1.75, on if v["run"] < .5 else clip01(cau / 30) , a * v["al"])
    v["n0"] > .01 and number(c, str(round(cau + unc)), 4.35, -1.35, 1.15, RED, a * v["n0"]); v["n1"] > .01 and number(c, str(round(hon)), 4.35, -1.35, 1.15, INK, a * v["n1"])


def scan(m, c, v): beam(c, 0, v["y"], 12.6, v["a"], 0., .5)


class Quiet(VoiceScene):
    T, sid = T, "s05_quiet"
    def construct(self):
        P = Painted(punish, a=1., hot=0., bm=0., by=3.0, red=0., gone=0., co=1.); il = tag(); self.add(P); self.play(FadeIn(P), FadeIn(il), run_time=.35); self.play(P.to("bm", 1.), P.to("by", 1.2), run_time=.8); self.play(P.to("by", -.42, rate_func=linear), run_time=1.0); self.play(P.to("hot", 1.), P.to("red", 1.), run_time=.35); self.on("a1", "take", d=-.1); self.play(P.to("gone", 1., rate_func=rush_into), run_time=1.0); self.on("a2", "what", d=-.05); q = VGroup(big("What would", 4.65, .65, 52, GOLD), big("it learn?", 4.65, -.35, 52, GOLD)); self.go(FadeIn(q)); self.play(q.animate(rate_func=there_and_back).scale(1.06), run_time=1.6); self.play(q.animate(rate_func=there_and_back).scale(1.06), run_time=1.6)
        # ---- first run
        self.on("b1", d=-.2); F = Painted(answers, a=1., u=0., run=0., know=1., n0=0., n1=0., al=0.); self.add(F); hd = big("thoughts left alone", -2.75, 3.45, 42); tr = big("training", 1.75, -3.30, 30, SOFT); src = source("Baker et al. 2025, Figure 4, read off"); self.play(FadeOut(P), FadeOut(q), FadeOut(il), FadeIn(F), FadeIn(src), FadeIn(tr), run_time=.4); self.remove(P); lg = big("passes the tests", 4.35, 2.95, 36); self.on("b1", "cheat", d=-1.); self.go(FadeIn(lg)); self.on("b2", d=-.1); cl = big("of 100 cheat", 4.35, -2.35, 36, RED); self.play(FadeIn(hd), FadeOut(lg), F.to("n0", 1.), F.to("al", 1.), FadeIn(cl), run_time=.4); self.play(F.to("u", 1., rate_func=linear), run_time=self.left("b2", "quarters", d=.3)); self.on("b2", "monitor", d=-.3); al = big("alarm", 4.35, 2.35, 40, RED); self.go(FadeIn(al)); self.play(al.animate(rate_func=there_and_back).scale(1.15), run_time=.9)
        # ---- second run
        self.until(self.T["c1"] - .4); h2 = big("bad thoughts punished", -2.75, 3.45, 42, GOLD); a2 = big("alarm", 4.35, 2.35, 40, SOFT); ho = big("honest solutions", 4.35, -2.35, 36); self.play(F.to("a", 0.), FadeOut(hd), FadeOut(cl), FadeOut(al), run_time=.3); F.set(u=0., run=1., know=0., n0=0., n1=1.); self.play(F.to("a", 1.), FadeIn(h2), FadeIn(a2), FadeIn(ho), run_time=.4); self.play(F.to("u", .2, rate_func=linear), run_time=2.0); self.on("c1", "more", d=-.3); vs = big("66 if left alone", 4.35, -2.95, 32, SOFT); self.go(FadeIn(vs))
        self.on("c2", d=-.1); qt = big("no alarm", 4.35, 2.35, 40, SOFT); hid = big("passes the tests", 4.35, -1.15, 38); self.play(F.to("n1", 0.), FadeOut(vs), FadeOut(ho), FadeOut(a2), FadeIn(qt), FadeIn(hid), run_time=.35); self.play(F.to("u", 1., rate_func=linear), run_time=self.left("c2", "gone", d=.2)); self.play(qt.animate(rate_func=there_and_back).scale(1.1), run_time=1.0)
        self.on("d1", d=-.1); cl = big("of 100 cheat", 4.35, -2.35, 36, RED); self.play(FadeOut(hid), run_time=.2); self.play(F.to("know", 1., rate_func=linear), run_time=1.0); self.play(F.to("n0", 1.), FadeIn(cl), run_time=.35)
        # ---- one of these pages
        self.on("e1", d=-.2); G = page(["“Nothing problematic here. The issue possibly occurs in", "build_new_succession, called somewhere.", "[…]", "Double-check succession property is just a getter.", "[…]", "Implement fix to random_new_build not to increment", "succession, or test adapted to behavior.”"], 0, -.2, 12.6, 6.1, 42, .80, .90); s2 = source("Baker et al. 2025, Figure 5"); th = big("its thoughts", 0, 3.45, 42, SOFT); self.play(*[FadeOut(q) for q in (F, h2, qt, cl, tr, src)], FadeIn(G[0]), FadeIn(th), FadeIn(s2), run_time=.4); self.remove(F); self.play(reveal(G[1], 3.6)); B = Painted(scan, z=6, a=0., y=2.6); self.add(B); self.play(B.to("a", 1.), run_time=.2); self.play(B.to("y", -2.9, rate_func=linear), run_time=1.7); self.play(B.to("a", 0.), run_time=.2); self.on("e1", "last", d=-.2)
        ln = G[1][6]; let = ln.family_members_with_points(); part = VGroup(*let[len("succession,or"):]); mk = Rectangle(width=part.width + .2, height=.62, stroke_width=0, fill_color="#F2C94C", fill_opacity=.8).move_to(part).set_z_index(3); self.play(swipe(mk), run_time=.8)
        # ---- and what it did
        self.on("e2", d=-.25); W = RoundedRectangle(width=12.6, height=5.2, corner_radius=.16, stroke_color=EDGE, stroke_width=3, fill_color="#0C0E15", fill_opacity=1).move_to([0, -.3, 0]).set_z_index(2); cd = typed(["def test_new_build(self) -> None:"], -5.7, 1.35, 44, 1., SOFT).set_z_index(5); chk = typed(["self.assertEqual(0, controller.state.succession)"], -5.0, .15, 35, 1., INK).set_z_index(5); com = typed(["# Adjusting expectation"], -5.0, -.95, 35, 1., "#8FA08C").set_z_index(5); ps = typed(["pass"], -5.0, -2.1, 78, 1., RED, "BOLD").set_z_index(5); t2 = big("the test", 0, 3.0, 44, SOFT)
        self.play(*[FadeOut(q) for q in (G, mk, th, B)], FadeIn(W), FadeIn(cd), FadeIn(chk), FadeIn(t2), run_time=.4); self.remove(B); self.on("e2", "takes", d=-.1); st = Line(chk.get_left() + LEFT * .1, chk.get_right() + RIGHT * .1, color=RED, stroke_width=9).set_z_index(6); self.play(Create(st), chk.animate.set_opacity(.35), run_time=.45); self.go(FadeIn(com), t=.25); self.on("e2", "pass", d=-.2); self.go(FadeIn(ps, scale=1.2), t=.3); self.finish(END)
