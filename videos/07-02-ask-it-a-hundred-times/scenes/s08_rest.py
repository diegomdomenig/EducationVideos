"""7.2, scene 8: the vote, the one who can tell, or neither. One slip is kept, and the other thirty-nine come back."""
from kit import *

T = dict(a1=0.6, b1=16.1, c1=26.3)
END = 37.8
MUSIC = [(0, .5), (17, .4), (28, .3), (33, .6), (39, .5)]
HS, YS = .235, -2.75; XL = [-6.1 + .92 * k for k in range(7)]; XR = [2.4, 4.75]
def lampy(m, c, v): calculator(c, v["x"], 2.25, 2.7, v["lamp"], v["a"])
EIGHT = [0, 1, 0, 0, 1, 0, 0, 0]


class Rest(VoiceScene):
    T, sid = T, "s08_rest"
    def construct(self):
        tg = tag(); A = Slips(NP, GP, stack(KP, XL, YS, .86, HS), z=1); B = Slips(NH, GH, stack(KH, XR, YS, 1.95, HS), z=1); n = VGroup(label("the pears", -3.35, -3.42, 48, INK, "BOLD"), label("the hill", 3.55, -3.42, 48, INK, "BOLD")); A.keep, B.keep = np.array(GP), ~np.array(GH); up = np.array([0, 9, 0, 0, 0]); ga, gb = A.q, B.q; A.p = A.q = ga + up; B.p = B.q = gb + up; self.add(A, B); self.go(FadeIn(n), FadeIn(tg), t=.35); self.play(A.move(ga, "fall", np.arange(40) / 9), B.move(gb, "fall", np.arange(40) / 9), run_time=self.left("a1", "if", d=-.1))
        self.on("a1", "favorite", d=-.5); self.play(A.to("lit", .5), B.to("dim", .7), run_time=.5); self.on("a1", "vote", d=-.3); f = label("vote", -3.3, 1.2, 84, GOLD, "BOLD"); self.play(FadeIn(f), A.to("turn", 1.), run_time=.5); self.on("a1", "isnt", d=-.2); self.play(B.to("dim", 0.), A.to("dim", .6), A.to("lit", 0.), B.to("lit", .5), run_time=.5); K = Painted(lampy, z=5, x=-.6, lamp=0., a=0.); self.add(K); self.on("a1", "somebody", d=-.3); self.play(K.to("a", 1.), B.to("lit", 0.), run_time=.4); self.on("a1", "recognize", d=-.5); self.play(K.to("x", 2.4), run_time=.7); self.play(K.to("lamp", 1.), B.to("turn", 1.), run_time=.4)
        self.on("a1", "neither", d=-.3); self.play(FadeOut(K), FadeOut(f), A.to("turn", 0.), B.to("turn", 0.), A.to("dim", .8), run_time=.5); self.remove(K); B.keep = ~np.array(GH); self.play(B.to("lit", .7), run_time=.4); self.on("a1", "mistake", d=-.4); B.keep = ~np.array(GH); self.play(B.to("turn", 1.), B.to("lit", 0.), run_time=.4); self.on("b1", d=-.1)
        S = Slips(NP, GP, A.where(), z=2, turn=0.); self.add(S); self.remove(A); self.play(FadeOut(B), FadeOut(n), S.move(G40, "arc", np.arange(40) / 50), run_time=1.5); self.remove(B); self.on("b1", "tomorrow", d=-.1); R = G40.copy(); R[:, 1] -= 9; O = S; U = G40.copy(); U[:, 1] += 8; S = Slips(NP, GP, U, z=2); self.add(S); self.play(O.move(R, "slide", np.arange(40)[::-1] / 40, rate_func=rate_functions.ease_in_quad), S.move(G40, "fall", np.arange(40)[::-1] / 40), run_time=1.9); self.remove(O)
        self.on("b1", "pick", d=-.3); one = GP.index(True); S.keep = np.arange(40) == one; big_ = G40.copy(); big_[one] = [0, .2, 4.6, 2.6, 0]; S.order = np.r_[[i for i in range(40) if i != one], one]; self.play(S.move(big_), S.to("dim", .55), run_time=.8); self.on("b1", "throw", d=-.2); self.play(S.to("dim", .93), run_time=.9)
        self.on("c1", d=.1); self.play(S.to("dim", 0.), S.move(G40), run_time=.8); self.on("c1", "checker", d=-.4); self.play(S.to("turn", 1.), run_time=.6); good, bad = [i for i in range(40) if GP[i]], [i for i in range(40) if not GP[i]]; pick = [good.pop(0) if g else bad.pop(0) for g in (1, 0, 0, 1, 0, 1, 0, 0)]; P = G40.copy(); P[:, 1] += np.where(np.arange(40) % 2, 9, -9)
        for j, i in enumerate(pick): P[i] = [(j % 4 - 1.5) * 3.3, 1.9 if j < 4 else -1.65, 2.7, 1.5, 0]
        self.on("c1", "these", d=0.); self.play(S.move(P), run_time=.85); self.on("c1", "how", d=-.2); q = VGroup(*[label("+ ?" if GP[i] else "− ?", (j % 4 - 1.5) * 3.3, .3 if j < 4 else -3.25, 64, GOLD if GP[i] else REDDISH, "BOLD") for j, i in enumerate(pick)]); q.shift(UP * .1); self.play(FadeOut(tg), LaggedStart(*[FadeIn(x) for x in q], lag_ratio=.12), run_time=1.2); self.until(self.T["c1"] + 7.6)
        nx = VGroup(label("Next", 0, 1.7, 52, SOFT), label("GRPO:", 0, .25, 96, INK, "BOLD"), label("Grading on a Curve", 0, -1.15, 96, INK, "BOLD")); self.play(FadeOut(S), FadeOut(q), run_time=.35); self.play(FadeIn(nx), run_time=.45); self.finish(END)
G40 = grid(40, 8, 1.62, 1.28, 1.36, .84, y=0.)
