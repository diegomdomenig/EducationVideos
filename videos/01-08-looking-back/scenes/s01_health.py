"""1.8, scene 1: a sentence that one suitcase garbles, and the same sentence translated with looking back. Both French endings are the paper's (section 5.2.2)."""
from kit import *

T = dict(a1=0.5, a2=6.8, a3=11.9, a4=15.4, b1=24.0, b2=25.7, b3=32.2, c1=40.3, c2=42.4, d1=49.3, d2=54.0, d3=60.2, e1=64.7, e2=70.3)
END = 79.4
MUSIC = [(0, .4), (22, .5), (36, .7), (44, .0), (47, .3), (58, .7), (80, .6)]
BAD, GOOD = "en fonction de son état de santé".split(), "selon son statut de travailleur des soins de santé à l'hôpital".split()


class Health(VoiceScene):
    T, sid = T, "s01_health"

    def construct(self):
        # ---- the table as 1.7 left it
        cnt, P, wall = table(); c = Case(3.4, -.95, some(7, 12), 1, 3.6, 1.2); old = flow(LONG, -3.35, 3.35, 6.2, 19, .46, .07, .56); S = flow(DOC, -3.35, 3.35, 6.2, 19, .46, .07, .56); self.add(cnt, P, wall, c); self.play(FadeIn(cnt, P, wall, c, old), run_time=.35)
        self.on("a1", "marijuana", d=-.2); m = old[[w.strip(",.“”") for w in LONG].index("marijuana")]; self.play(m[0].animate.set_stroke(GOLD, 4), run_time=.3); self.on("a1", "never", d=-.3); self.play(wall.animate(rate_func=there_and_back).set_stroke(INK, 5), run_time=.7)
        self.on("a3", "same", d=-.2); S.shift(DOWN * 7).set_z_index(-2); self.play(old.animate.shift(LEFT * 8), S.animate.shift(UP * 7), run_time=.9); self.remove(old)
        g = lambda ws, i, j: [S[k][0].animate.set_stroke(GOLD, 3.5) for k in range(i, j)]; self.on("a4", "doctor", d=-.2); self.play(*g(S, 8, 16), run_time=.4); self.on("a4", "because", d=-.2); self.play(*[S[k][0].animate.set_stroke(INK, 2) for k in range(8, 16)], *g(S, 28, 37), run_time=.4)
        # ---- one suitcase
        self.until(self.T["b1"] - .1); self.play(*[S[k][0].animate.set_stroke(INK, 2) for k in range(28, 37)], c.to(x=-3.35, y=-.95), FadeOut(P), S.animate.scale(.92, about_point=A(-3.35, 3.5)), run_time=.6); L = packer(-6.35, -.95, .36); il = note(); self.play(FadeIn(L, il), c.glow([0] * 7), run_time=.3)
        self.on("b2", "packs", d=-.2); G = S.copy(); S.set_opacity(.25); self.add(G); n = len(G); when = self.renderer.time + 2.0 * np.linspace(0, 1, n); xs = np.linspace(-1.5, 1.5, 7); sp = Sparks(self, melt(G, when, lambda k, r: A(-3.35 + xs[r.integers(7)], -.92), per=30)); sp.set_z_index(6); vanish(self, G, when); self.add(sp); self.play(c.glow(some(7, 21)), run_time=2.7, rate_func=linear); G.clear_updaters(); self.remove(G, sp)
        self.play(c.to(lid=-1), run_time=.35); wall.set_z_index(-1); self.play(c.to(x=3.4), run_time=.8); wall.set_z_index(5); P = packer(3.4, 1.22, .3); self.play(c.to(lid=1), FadeIn(P), run_time=.4)
        F = VGroup(*flow("Un privilège d'admission est le droit d'un médecin de reconnaître un patient à l'hôpital ou un centre médical d'un diagnostic ou de prendre un diagnostic".split(), 3.75, 3.45, 5.9, 17, .42, .06, .47)); wr = lambda: beam(Line(P[0].get_bottom() + DOWN * .02, A(3.4, .55)).reverse_points(), t=.3); y1 = F.get_bottom()[1]
        half = 17; self.on("b3", "well", d=-.4); dt = max(.6, self.t("b3", "half") + .3 - self.renderer.time); self.play(LaggedStart(*[FadeIn(t, shift=UP * .1) for t in F[:half]], lag_ratio=.3), run_time=dt); self.on("b3", "slip", d=-.6); [t[0].set_stroke("#B98A93") for t in F[half:]]; self.play(LaggedStart(*[FadeIn(t, shift=UP * .1) for t in F[half:]], lag_ratio=.3), run_time=1.5)
        B = strip(BAD, 3.68, -2.4, 20, .07, center=True, h=.54, color=WRONG); [t[1].set_color(INK) for t in B]; self.on("b3", "end", d=-.1); self.play(LaggedStart(*[FadeIn(t, shift=UP * .15) for t in B], lag_ratio=.6), run_time=1.9); en = label("“based on his state of health”", 3.72, -3.18, 28, WRONG); src = cite("Bahdanau, Cho & Bengio 2014, section 5.2.2"); self.on("b3", "state", d=-.3); self.play(FadeIn(en, src), run_time=.4)
        # ---- how that might happen
        self.until(self.T["c1"] - .1); self.play(FadeOut(F), S.animate.set_opacity(.35), run_time=.3); idx = {w: [k for k, x in enumerate(DOC) if x == w][-1] for w in ("health", "status")}
        for w, j in (("health", 6), ("status", 4)):
            self.on("c2", w, d=-.3); a, b = S[idx[w]], B[j]; b2 = CubicBezier(a.get_bottom(), a.get_bottom() + DOWN * 1.2, b.get_top() + UP * 1.3, b.get_top(), stroke_color=GOLD, stroke_width=4).set_z_index(7); self.play(a.animate.set_opacity(1), a[0].animate.set_stroke(GOLD, 3.5), Create(b2), b[0].animate.set_stroke(GOLD, 3.5), run_time=.55); setattr(self, w, b2)
        # ---- the wall goes down
        self.until(self.T["d1"] - .1); self.play(FadeOut(self.health, self.status, L, en), *[t[0].animate.set_stroke(WRONG, 2) for t in B], *[S[k][0].animate.set_stroke(GOLD, 3.5) for k in idx.values()], run_time=.35); self.play(S.animate.set_opacity(1), run_time=.35); self.on("d1", "allow", d=-.3); self.play(wall.animate.shift(DOWN * 7.5).set_opacity(0), rate_func=rush_into, run_time=.9); self.remove(wall); Q = packer(3.4, 1.7, .5); self.play(FadeOut(P, c), FadeIn(Q), run_time=.4); P = Q
        rays = VGroup(*[shaft(A(3.0, 1.7), S[k].get_center(), .06, .42, .20 + .25 * (k in (30, 33, 36))) for k in range(0, 40, 3)] + [shaft(A(3.0, 1.7), S[k].get_center(), .06, .5, .55) for k in (31, 34, 35, 36)]).set_z_index(-3); self.play(FadeIn(rays), run_time=.6); dt = label("September 2014", 3.4, 3.1, 32, SOFT); self.on("d2", "published", d=-.2); self.play(FadeIn(dt), run_time=.35)
        self.until(self.T["d3"] - .15); self.play(FadeOut(B), run_time=.25); N1 = strip(GOOD[:6], 3.72, -2.3, 21, .08, center=True, h=.54); N2 = strip(GOOD[6:], 3.72, -2.95, 21, .08, center=True, h=.54); N = VGroup(*N1, *N2); self.play(LaggedStart(*[FadeIn(t, shift=UP * .15) for t in N], lag_ratio=.35), run_time=1.8); self.on("d3", "job", d=-.3); self.play(*[N[k][0].animate.set_stroke(GOLD, 4) for k in (2, 4)], run_time=.35)
        # ---- the title, and what it takes
        self.until(self.T["e1"] - .2); self.out(t=.4); a, b = label("Looking Back", 0, .55, 84), label("where attention came from", 0, -.45, 36, SOFT); bm = VGroup(*[shaft(A(4.6, -3.4), A(x, 3.9), .05, .9, .28 * w) for x, w in ((-6, .5), (-4, .8), (-2, 1.2), (0, .6), (2, .35), (4, .5))]).set_z_index(-2); self.play(FadeIn(a, b, bm), run_time=.6)
        self.on("e2", "turns", d=.2); self.play(FadeOut(a, b, bm), run_time=.3); three = [("one small new network", -4.3), ("a softmax", 0), ("an average", 4.3)]; k1 = packer(-4.3, .6, .62); bars = VGroup(*[Rectangle(width=.45, height=h, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, -.05, 0], aligned_edge=DOWN) for x, h in ((-.6, .12), (0, .55), (.6, 1.4))]); av = VGroup(*[shaft(A(x, 1.45), A(4.3, .1), .3, .12, o) for x, o in ((3.3, .25), (4.3, .5), (5.3, .85))], lamp(.8, 4.3, .0, .2)); T3 = [label(s, x, -1.75, 34) for s, x in three]; [q.scale(1.6, about_point=A(x, .6)).shift(UP * .35) for q, (_, x) in zip((k1, bars, av), three)]
        for m, t, w, d in ((k1, T3[0], "new", -.3), (bars, T3[1], "softmax", -.3), (av, T3[2], "average", -.3)): self.on("e2", w, d=d); self.play(FadeIn(m, t), run_time=.4)
        self.until(END - .45); self.out(t=.4); print("animations:", self.renderer.num_plays)
