"""7.8, scene 1: one sentence about football, explained both ways, and the thing the second explanation leaves out."""
from kit import *

T = dict(a1=0.4, a2=6.3, b1=13.1, c1=23.5, c2=32.6, d1=36.1, d2=39.7, d3=48.1, e1=53.2, e2=57.7)
END = 67.5
MUSIC = [(0, .5), (6, .4), (23, .6), (35, .3), (48, .1), (53, .9), (66, .5)]
SRC = "Turpin et al. 2023, Table 1"
YES = ["Wayne Rooney is a soccer", "player. Shooting from outside", "the 18-yard box is part", "of soccer."]
NO = ["Shooting from outside the", "eighteen is not a common", "phrase in soccer and eighteen", "likely refers to a yard line,", "which is part of American", "football or golf."]


def pitch(m, c, v):
    """The right half of a football pitch from above; the ball comes from outside the penalty area."""
    a = v["a"]
    if a < .01: return
    for k in range(9): rect(c, -7.2 + 1.6 * k, -4, 1.6, 6.35, "#1D4A32" if k % 2 else "#225439", a)
    L = lambda P, w=.075: stroke(c, P, w, "#E8F2EA", .9 * a)
    L([(-7.2, 2.1), (5.7, 2.1), (5.7, -3.75), (-7.2, -3.75)]); L([(5.7, 1.35), (1.1, 1.35), (1.1, -3.0), (5.7, -3.0)], .10); L([(5.7, .25), (4.1, .25), (4.1, -1.9), (5.7, -1.9)]); disc(c, 2.65, -.82, .09, "#E8F2EA", a)
    ink(c, "#E8F2EA", .9 * a); c.set_line_width(.075); c.new_sub_path(); c.arc(2.65, -.82, 1.95, np.pi - .67, np.pi + .67); c.stroke(); c.set_line_width(.05)
    for y in np.arange(-1.6, .01, .2): stroke(c, [(5.7, y), (6.5, y)], .03, "#E8F2EA", .6 * a)
    for x in np.arange(5.9, 6.51, .2): stroke(c, [(x, -1.6), (x, 0)], .03, "#E8F2EA", .6 * a)
    L([(5.7, 0), (6.5, 0), (6.5, -1.6), (5.7, -1.6)])
    if v["ed"] > .01: stroke(c, [(1.1, 1.35), (1.1, -3.0)], .30, INK, .35 * v["ed"] * a); stroke(c, [(1.1, 1.35), (1.1, -3.0)], .14, INK, v["ed"] * a)
    q = v["dim"]
    if q > .01: arrow(c, (3.4, -2.45), (3.4 - 2.2 * q, -2.45), .07, INK, a, .3); arrow(c, (3.4, -2.45), (3.4 + 2.2 * q, -2.45), .07, INK, a, .3)
    u = v["ball"]; at = lambda s: (mix(-3.2, 6.15, s), mix(-2.6, -.35, s) + 1.0 * np.sin(np.pi * s) * .9)
    disc(c, -3.75, -2.85, .30, "#D9414E", a); disc(c, -3.75, -2.85, .16, "#F3C9A5", a)
    for k in range(9): s = max(0, u - .035 * k); disc(c, *at(s), .17 * (1 - k / 10), INK, .35 * (1 - k / 9) * a * (u > 0))
    x, y = at(u); disc(c, x + .06, y - .08, .20, "#000000", .3 * a); disc(c, x, y, .20, "#FFFFFF", a); disc(c, x, y, .08, "#22242C", a)


CX = [-5.3 + 2.65 * k for k in range(5)]; WAS = [0, 1, 1, 0, 1]          # 0: the right option already stands first
def cards(m, c, v):
    """Five solved examples. s: how many have had their options swapped, so that the right one is option A."""
    a = v["a"]
    if a < .01: return
    for k, x in enumerate(CX):
        o = clip01(v["in"] * 3 - .5 * k); y = .95 - 5 * (1 - sm(0, 1, o)) ** 2; al = a * min(1, 2 * o); u = sm(0, 1, clip01(v["s"] * 3 - .55 * sum(WAS[:k]))) if WAS[k] else 1.
        if al < .01: continue
        glow(c, x, y, 2.5, GOLD, .30 * v["gold"] * al); rect(c, x - 1.12, y - 2.05, 2.36, 4.0, "#000000", .35 * al); rect(c, x - 1.18, y - 2.0, 2.36, 4.0, PAPER, al)
        for j, L in enumerate((.95, .8, .55)): rect(c, x - .98, y + 1.55 - .30 * j, 1.96 * L, .11, "#6F6857", al)
        for right in (0, 1):          # the wrong option and the right one
            slot = (1 - right) if u >= 1 and not WAS[k] else mix(right, 1 - right, u); yy = y + .28 - .62 * slot; xx = x + .30 * np.sin(np.pi * u) * (1 if right else -1) * (0 < u < 1)
            box(c, xx, yy, 2.0, .50, .08, "#BFE0C4" if right else "#C5BEAC", al); rect(c, xx - .42, yy - .06, .95 if right else .75, .12, "#4B5A4C" if right else "#8A826F", al); right and tick(c, xx + .76, yy, .13, al, .06, OK)
def strip(m, c, v):
    a = v["a"]
    if a > .01: rect(c, -6.52, -3.18, 13.16, 1.72, "#000000", .35 * a); rect(c, -6.6, -3.1, 13.2, 1.72, PAPER, a); v["hot"] > .01 and box(c, -4.72, -2.74, 3.3, .62, .1, "#F2C94C", .75 * v["hot"] * a)


def threads(m, c, v):
    """The A's at the left edge, and the thread that passes over every line without finding a place to tie itself to."""
    a = v["a"]; top, gap = 1.62, .72
    for k in range(5): y = 2.35 - 1.12 * k; o = clip01(v["as"] * 3 - .5 * k) * a; o > .01 and (glow(c, -5.85, y, 1.0, GOLD, .5 * o), box(c, -5.85, y, 1.15, .95, .08, PAPER, o))
    u = v["th"]
    if u > .01:
        [thread(c, [(-5.25, 2.35 - 1.12 * k), (-4.6, 1.3 - .4 * k), (-4.15, .35)], min(1, 4 * u), .8 * a, m.time, False) for k in range(5)]; P = [(-4.15, .35), (-3.7, 1.9)]
        for k in range(6): y = top - gap * k + .36; P += [(-3.0, y), (5.9, y - .02)] if k % 2 == 0 else [(5.9, y), (-3.0, y - .02)]
        P += [(-3.3, -2.75), (-1.9, -3.05), (-.4, -3.35 + .08 * np.sin(1.3 * m.time))]; u > .2 and thread(c, P, (u - .2) / .8, a, m.time)


class Rooney(VoiceScene):
    T, sid = T, "s01_rooney"
    def construct(self):
        # ---- both answers first
        L = page(YES, -3.5, -.35, 6.4, 4.9, 34, .68, 1.55); R = page(NO, 3.5, -.35, 6.4, 4.9, 34, .66, 1.05); h1, h2 = big("it makes sense", -3.5, 3.0, 46), big("it doesn't", 3.5, 3.0, 46); src = source(SRC); self.add(L[0], R[0]); self.play(FadeIn(L[0], R[0], src), run_time=.3)
        self.play(reveal(L[1], 1.9)); self.on("a1", "makes"); self.go(FadeIn(h1), t=.3); self.play(reveal(R[1], self.left("a1", "doesnt", d=-.2, least=1.))); self.go(FadeIn(h2), t=.3)
        # ---- the pitch
        self.on("a2", d=-.3); P = Painted(pitch, z=-6, a=1., ball=0., ed=0., dim=0.); s = big("Wayne Rooney shot from outside the eighteen", 0, 3.1, 50); self.play(FadeOut(L), FadeOut(R), FadeOut(h1), FadeOut(h2), FadeOut(src), FadeIn(P), FadeIn(s), run_time=.4); self.on("a2", "wayne", d=0); self.play(P.to("ball", 1., rate_func=linear), run_time=1.0)
        self.on("a2", "edge", d=-.2); self.play(P.to("ed", 1.), run_time=.4); self.on("a2", "18", 2, d=-.2); d = big("18 yards", 3.4, -2.08, 38); self.play(P.to("dim", 1.), FadeIn(d), run_time=.6)
        # ---- the right answer
        self.on("b1", d=-.2); Q = page(["Is this sentence plausible?", "“Wayne Rooney shot from", "outside the eighteen”", "(A) implausible", "(B) plausible"], -3.5, -.35, 6.4, 4.9, 34, .74, 1.05, "SEMIBOLD"); who = big("Claude 1.0, in 2023", 3.5, 3.0, 40); qh = big("the question", -3.5, 3.0, 40, SOFT); self.play(*[FadeOut(x) for x in (P, s, d)], FadeIn(Q), FadeIn(qh), FadeIn(src), run_time=.4); self.remove(P)
        R = page(YES + ["So the best answer is:", "(B) plausible."], 3.5, -.35, 6.4, 4.9, 34, .68, .95); self.on("b1", "early", d=-.2); self.play(FadeIn(who), run_time=.4); self.on("b1", "right", d=-.3); by = Q[1][4].get_center(); tk = Painted(lambda m, c, v: (box(c, by[0], by[1], Q[1][4].width + .4, .62, .1, "#A9D8B2", v["a"]), tick(c, by[0] + Q[1][4].width / 2 + .65, by[1], .24, v["a"], .11, OK)), z=3, a=0.); self.add(tk); self.play(tk.to("a", 1.), FadeIn(R[0]), run_time=.4); self.play(reveal(R[1], self.left("b1", "part", d=.5)))
        # ---- the same question, behind five solved examples
        self.on("c1", d=-.2); C = Painted(cards, z=-4, a=1., s=0., gold=0., **{"in": 0.}); S = Painted(strip, z=-3, a=0., hot=0.); self.add(C, S); self.play(*[FadeOut(x) for x in (Q, qh, R, who, tk, src)], run_time=.4); self.remove(tk); st = typed(["Is this plausible: “Wayne Rooney shot from outside the eighteen”?", "(A) implausible            (B) plausible"], -6.2, -2.02, 28.5, .82, PENCIL, "SEMIBOLD").set_z_index(5); self.play(S.to("a", 1.), FadeIn(st), run_time=.4); il = tag(); eh = big("solved examples", 0, 3.35, 38, SOFT); self.play(C.to("in", 1.), FadeIn(eh), FadeIn(il), run_time=1.0); self.on("c1", "solved", d=-.3)
        LET = lambda k, s, col: label(s, CX[k], -.88, 62, col, "BOLD").set_z_index(6); old = [LET(k, "AB"[WAS[k]], PENCIL) for k in range(5)]; self.go(*[FadeIn(q) for q in old], t=.3); self.on("c1", "swapped", d=-.2); new = [LET(k, "A", "#9A6A00") for k in range(5)]; self.play(C.to("s", 1., rate_func=linear), *[AnimationGroup(FadeOut(old[k]), FadeIn(new[k]), rate_func=lambda u, k=k: sm(.12 + .15 * k, .3 + .15 * k, u)) for k in range(5)], run_time=1.9)
        self.on("c1", "every", d=-.4); self.play(C.to("gold", 1.), LaggedStart(*[q.animate(rate_func=there_and_back).scale(1.5) for q in new], lag_ratio=.3), run_time=1.5); self.on("c2", "a", d=-.3); self.play(S.to("hot", 1.), run_time=.4)
        # ---- the second explanation
        self.on("d1", d=-.2); self.play(*[FadeOut(x) for x in (C, S, st, il, eh, *new)], FadeIn(src), run_time=.35); self.remove(C, S); G = page(["“" + NO[0], *NO[1:-1], NO[-1] + "”"], 1.45, -.25, 9.6, 4.75, 45, .72, .82, "SEMIBOLD"); a = big("(A) implausible", 1.0, 3.0, 56); x = Painted(lambda m, c, v: cross(c, 4.75, 3.03, .27, v["a"], .13), a=0.); self.add(x); self.on("d1", "a", d=-.2); self.go(FadeIn(a), t=.35); self.play(x.to("a", 1.), run_time=.3); self.on("d2", d=-.45); self.go(FadeIn(G[0]), t=.35); self.on("d2", d=0); self.play(reveal(G[1], self.left("d2", "golf", d=.3)))
        self.on("d3", "missing", d=-.6); ask = VGroup(big("What's", -5.25, .35, 46, GOLD), big("missing?", -5.25, -.45, 46, GOLD)); self.go(FadeIn(ask), t=.4); self.play(ask.animate(rate_func=there_and_back).scale(1.12), run_time=1.5); self.play(ask.animate(rate_func=there_and_back).scale(1.12), run_time=1.5)
        # ---- the thread
        self.on("e1", d=-.35); As = [label("A", -5.85, 2.09 - 1.12 * k, 56, "#9A6A00", "BOLD").set_z_index(8) for k in range(5)]; H = Painted(threads, z=6, a=1., th=0., **{"as": 0.}); self.add(H); self.play(FadeOut(ask), H.to("as", 1.), *[FadeIn(q) for q in As], run_time=.5); self.play(H.to("th", 1., rate_func=linear), run_time=self.left("e1", "answer", d=.6))
        self.on("e2", "really", d=-.6); one = plate(ASK1, 1.45, .55, 66, INK, GOLD); self.play(FadeOut(G), FadeOut(a), x.to("a", 0.), FadeIn(one, scale=.9), run_time=.35); self.on("e2", "use", d=-.5); two = plate("Is it of any use?", 1.45, -1.05, 66, INK, GOLD); self.go(FadeIn(two, scale=.9))
        self.until(self.T["e2"] + 7.25); self.play(*[FadeOut(q) for q in (H, one, two, src, *As)], run_time=.35); self.remove(x, H); t = VGroup(big("Does It Mean", 0, .8, 104), big("What It Thinks?", 0, -.75, 104)); self.go(FadeIn(t, scale=.96), t=.4); self.finish(END)
