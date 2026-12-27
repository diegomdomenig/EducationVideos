"""5.7, scene 1: a game is won in two moves. Which one deserves more of the credit?"""
from kit import *

T = dict(a1=0.5, b1=14.5, c1=26.5)
END = 41.6
MUSIC = [(0, .5), (11.4, .1), (14.4, .5), (26.4, .6), (36.5, .8)]


class Two(VoiceScene):
    T, sid = T, "s01_two"
    def construct(self):
        C = Climb(); S = VGroup(*[big(n, x, -2.95, 1.35) for n, x in zip((3, 5, 7), (-6.15, -4.65, -3.15))]).set_z_index(6); self.play(FadeIn(C), FadeIn(S), run_time=.4)
        [(self.on("a1", w, d=-.15), self.go(Indicate(S[k], color=COIN, scale_factor=1.18), t=.38)) for k, w in enumerate(("3", "5", "7"))]; self.on("a1", "multiplies", d=-.2); m1 = label("5 × 3", -4.25, -.35, 92, INK, "BOLD").set_z_index(7); M = VGroup(big(15, PB[0] - .68, PB[1], 1.25), big(7, PB[0] + .68, PB[1], 1.25)).set_z_index(6); self.play(C.to("u", 1.), FadeIn(m1), run_time=1.1); self.go(FadeIn(M, scale=.8), t=.3)
        self.on("a1", "adds", d=-.2); m2 = label("+ 7", 1.35, 1.85, 92, INK, "BOLD").set_z_index(7); W = big(22, PC[0], PC[1], 1.7, COIN).set_z_index(6); self.play(C.to("u", 2.), FadeIn(m2), run_time=.9); self.on("a1", "22", d=-.35); self.play(FadeIn(W, scale=.7), C.to("gold", 1.), run_time=.35)
        self.on("a1", "which", d=-.1); q = VGroup(label("?", -6.45, -.42, 110, COIN, "BOLD"), label("?", -.25, 1.78, 110, COIN, "BOLD")).set_z_index(7); self.play(C.to("l1", 1.), FadeIn(q[0], scale=.6), run_time=.6); self.play(C.to("l1", .1), C.to("l2", 1.), FadeIn(q[1], scale=.6), run_time=.6)
        for k in range(4): self.play(C.to("l1", 1. - k % 2), C.to("l2", float(k % 2)), run_time=.75)
        # ---- the case for the first, and for the second
        self.until(self.T["b1"] - .1); t = Tree(gold=1., a=0.); L = t.labels(); self.add(t); self.play(*[FadeOut(m) for m in (S, m1, M, m2, W, q)], C.to("a", 0.), t.to("a", 1.), *[FadeIn(m) for m in L], run_time=.5); self.remove(C)
        self.on("b1", "9", d=-.2); a = plate("1st move: 1 of 9", -4.4, -2.0, 42, COIN); self.go(FadeIn(a), t=.3); self.on("b1", "8", d=-.2); self.play(LaggedStart(*[p[1].animate.set_opacity(.35) for i, p in enumerate(L[1]) if i != 2], lag_ratio=.12), *[n.animate.set_opacity(.22) for j, n in enumerate(L[0]) if j // 3 != 2], t.to("dim", .85), run_time=1.3)
        self.on("b1", "2nd" if any(clean(w) == "2nd" for w, _ in HEARD[self.sid]["b1"]) else "second", d=-.2); b = plate("2nd move: 1 of 3", 4.4, -2.0, 42, COIN); t.lit = 7; self.go(FadeIn(b), t=.3)
        for j in (7, 8): t.lit = j; self.play(t.to("path", .8), run_time=.35); self.play(t.to("path", 0.), run_time=.3)
        t.shoot(t.time + .2, 1.5, WIN); self.on("b1", "win", d=-.2); self.play(Flash(t.leaf(WIN) + UP * .55, color=COIN, flash_radius=.8, line_length=.4, num_lines=14), run_time=.5)
        # ---- the score counts in full for both
        self.until(self.T["c1"] - .1); C = Climb(u=2., gold=1., a=0.); self.add(C); self.play(t.to("a", 0.), *[FadeOut(m) for m in (*L, a, b)], C.to("a", 1.), *[FadeIn(m) for m in (S, m1, M, m2, W)], run_time=.5); self.remove(t)
        self.on("c1", "score", d=-.2); one = VGroup(plate("1", -6.55, -.05, 56, COIN), plate("1", -.35, 2.15, 56, COIN)); self.play(C.to("fall", 1.), run_time=1.0, rate_func=linear); self.play(C.to("l1", 1.), C.to("l2", 1.), FadeIn(one, scale=.7), run_time=.35)
        self.on("c1", "separate", d=-.2); self.play(C.to("l1", .15), C.to("l2", .15), FadeOut(one), FadeIn(q), run_time=.5); self.on("c1", "2", d=-.2); self.play(C.to("l1", 0.), C.to("l2", 1.), run_time=.7); self.play(C.to("l1", 1.), C.to("l2", 0.), run_time=.7)
        self.until(END - 3.3); tt = title("Which Move", "Won the Game?"); self.play(*[FadeOut(m) for m in (S, m1, M, m2, W, q)], C.to("a", .22), FadeIn(tt), run_time=.5); self.finish(END)
