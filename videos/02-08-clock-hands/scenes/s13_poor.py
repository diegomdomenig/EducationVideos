"""2.8, scene 13: back to the headline, and on to the whole machine."""
from kit import *

T = dict(a1=0.5, a2=5.4, a3=11.7, b1=21.3, b2=31.3)
END = 42.5
MUSIC = [(0, .5), (14, .75), (24, .5), (36, .6), (43, 0)]
H = 1 / 12


class PoorDog(TimedScene):
    def construct(self):
        w = cues("s13_poor", T); h = Headline(.2); self.play(*[FadeIn(t, shift=UP * .2) for t in h.tiles], run_time=.5); self.until(w("a1", "from", d=-.3)); swing(self, h, 1.0); qm = label("?", h.xs[5], h.y - .22, 70, GOLD); self.play(FadeIn(qm), run_time=.25); self.until(T["a2"] - 1.7); swing(self, h, .75)
        # one layer adds up
        self.until(T["a2"] - .1); self.play(VGroup(h.all, qm).animate.shift(DOWN * 2.6), run_time=.4); h.y -= 2.6; W = VGroup(*[beam(h.xs[4], h.xs[j], h.y + .75, q, lift=.75 + .19 * abs(h.xs[4] - h.xs[j]), most=22) for j, q in enumerate((.42, .06, .42, .06))]); self.play(*[Create(b[1]) for b in W], run_time=.8); self.until(w("a2", "adds", d=-.3)); V = []
        for j in (0, 2): r = W[j][1].copy(); r.reverse_points(); V.append((block(*r.get_start()[:2], .42), r))
        self.play(*[MoveAlongPath(b, r) for b, r in V], run_time=1.0); self.until(w("a2", "loses", d=-.2)); q = VGroup(*[label("?", h.xs[j], .4, 100, GOLD) for j in (0, 2)]); self.play(*[FadeOut(b) for b, _ in V], W.animate.set_stroke(opacity=.12), *[FadeIn(z, shift=DOWN * .2) for z in q], run_time=.4)

        # ---- a clock over every word
        self.until(T["a3"] - .15); self.play(FadeOut(W), FadeOut(q), run_time=.3); R = 1.12; order = [0, 1, 2, 3, 4]; cy = .55
        def clocks(m, c, v):
            for j in range(5):
                a = float(ease(j * .1, j * .1 + .5, v["on"])); t = (j + 1) * H * v["turn"]; r = R if j != 3 else .62; face(c, h.xs[j], cy, r, a); col = {0: TEALHAND, 2: TEALHAND, 4: ORANGE}.get(j, SOFT); needle(c, h.xs[j], cy, r * .9, t + (-2 * H if j == 4 else 0), col, a, "ask" if j == 4 else "found", .085 if j != 3 else .055)
            if v["big"] > .01: x = h.xs[5]; face(c, x, cy, R, v["big"]); wedge(c, x, cy, R * .72, H, 3 * H, v["big"]); needle(c, x, cy, R * .9, H, TEALHAND, v["big"], "found", .085); needle(c, x, cy, R * .9, 3 * H, ORANGE, v["big"], "ask", .07)
        ck = Painted(clocks, on=0., turn=0., big=0.); self.add(ck); self.play(ck.to("on", 1), run_time=.8); self.until(w("a3", "little", d=-.3)); self.play(ck.to("turn", 1), run_time=1.8); self.until(w("a3", "two", d=-.2)); arcs = VGroup(ArcBetweenPoints(A(h.xs[4], cy + 1.3), A(h.xs[0], cy + 1.3), angle=.75, stroke_color=GOLD, stroke_width=7)); self.play(Create(arcs), run_time=.6); self.until(w("a3", "angle", d=-.3)); self.play(ck.to("big", 1), run_time=.5); far = label("four places apart", h.xs[2], 3.38, 34, GOLD); far.move_to([h.xs[2], 3.62, 0]); self.until(w("a3", "far", d=-.3)); self.play(FadeIn(far), run_time=.35); self.remove(qm); ans = h.answer("man" if h.names[2] == "man" else "dog"); self.play(FadeIn(ans, scale=1.1), run_time=.4)

        # ---- the machine, and its last dark part
        self.until(T["b1"] - .15); everything_out(self, t=.4); lit = {f"a{k}": 1. for k in range(1, 13)}; m = machine(cam=3.35, foot=-9., top=99., fold=1., att1=.0, mlp1=.0, bead1=.2, zoom=.86); self.play(FadeIn(m), run_time=.5); pl = VGroup(*[tile(str(k + 1), m.at(x, 0)[0], -2.35, GOLD, 24, .5, .72, "#12151E", 3) for k, x in enumerate(M.XS)]).set_z_index(5); pn = label("place", 0, -3.25, 30, GOLD); self.until(w("b1", "table", d=-.4)); self.play(LaggedStart(*[FadeIn(p, shift=UP * .25) for p in pl], lag_ratio=.04), FadeIn(pn), run_time=.8); self.until(w("b1", "every", d=-.3)); self.play(m.to("att1", 1), *[m.to(k, v) for k, v in lit.items()], run_time=.9); self.play(m.to("mlp1", 1), m.to("bead1", 1), run_time=.7)
        # one at a time
        self.until(T["b2"] - .1); self.play(FadeOut(m), FadeOut(pl), FadeOut(pn), run_time=.4); P = (("places", GOLD, -4.7, 2.3), ("queries", ORANGE, 0, 2.3), ("keys", TEALHAND, 4.7, 2.3), ("values", VIOLET, -4.7, .1), ("the mask", INK, 0, .1), ("heads", INK, 4.7, .1), ("the river", BLUE, -4.7, -2.1), ("MLP", SOFT, 0, -2.1), ("normaliser", INK, 4.7, -2.1)); K = [tile(s, x, y, c, 44, 1.3, 3.9, PANEL, 5) for s, c, x, y in P]; self.play(LaggedStart(*[FadeIn(k, scale=.8) for k in K], lag_ratio=.12), run_time=1.6); self.until(w("b2", "together", d=-.7)); self.play(*[k.animate.move_to([k.get_x() * .84, k.get_y() * .58, 0]) for k in K], run_time=.9); self.until(w("b2", "number", d=-.4)); self.play(LaggedStart(*[pop(k, 1.12) for k in K], lag_ratio=.05), run_time=.8)
        self.until(END - 3.9); everything_out(self, t=.4); endcard(self, "Building GPT-2, Piece by Piece", END); self.until(END - .02); print("animations:", self.renderer.num_plays)
