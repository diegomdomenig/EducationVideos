"""10.4, scene 3: which guesses may stay. The bars are made up; the counts follow from them (experiments/leftover.py)."""
from kit import *

T = dict(a1=0.4, a2=9.8, b1=16.8, c1=23.8, c2=35.8, d1=45.7, e1=59.8, e2=65.8)
END = 78.0
MUSIC = [(0.0, 0.4), (9.2, 0.3), (16.4, 0.4), (24.6, 0.5), (46.2, 0.4), (58.5, 0.15), (61.6, 0.7), (78.0, 0.4)]

XS = [-5.1, -1.7, 1.7, 5.1]
RNG = np.random.default_rng(9); STAY = np.sort(RNG.permutation(80)[:40]); GO = np.setdiff1d(np.arange(80), STAY)
START = stacks_of([80, 10, 10]); P0 = START.copy(); P0[:, 1] = P0[:, 1] - 9.     # they rise from below
AFTER = np.full(100, PENCIL_); AFTER[STAY] = INK_; AFTER[GO] = OUT_
SORTED = START.copy(); SORTED[STAY] = [slot(0, k) for k in range(40)]; SORTED[GO] = [slot(0, 40 + k) for k in range(40)]
DONE = AFTER.copy(); DONE[80:] = INK_


class Close(Canvas):
    """Two words whose bars are almost equally tall, seen from very near."""
    def draw(self, g, v, t):
        for x, s, c in ((-3.3, 0, "ink"), (3.3, 1, "pale")):
            h = 4.55 + .13 * np.sin(t * 1.9 + s * np.pi) + .05 * np.sin(t * 5.3 + s * 2); g.rect(x - 2.6, -4.3, x + 2.6, -2.35 + h, C[c] * .92, 1, .3, .08); g.line([(x - 2.9, -2.35 + h), (x + 2.9, -2.35 + h)], C["gold"], .05, .55 + .45 * (np.sin(t * 1.9 + s * np.pi) > 0), 1.)
        g.line([(-6.8, 2.2), (6.8, 2.2)], C["pale"], .025, .7, .1, dash=[.18, .16])


class Ratio(Canvas):
    """The two bars of one word, side by side."""
    base = dict(up=0.)
    def draw(self, g, v, t):
        S = .062; y0 = -2.45
        for x, q, c in ((-5.0, SMALL[0], "pencilhi"), (-1.9, BIG[0], "ink")): g.rect(x - 1.25, y0, x + 1.25, y0 + q * S * v["up"], C[c] * .95, 1, .25 + .06 * np.sin(t * 2 + x), .07)
        y = y0 + BIG[0] * S; g.line([(-6.5, y), (-.5, y)], C["gold"], .05, .8 * v["up"], .9)


class KeepScene(Sc):
    sid, T = "s03", T
    def construct(self):
        b = Bars(XS, -1.6, 5.0, 3.0, 5, hits=[1, 3, 2, 0]); w = VGroup(*[tok("", x, -2.65, "pencil", h=1.0, w=2.5) for x in XS]); blur = lambda x, c, k: VGroup(*[RoundedRectangle(width=q, height=.26, corner_radius=.08, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x + d, -2.65, 0]) for q, d in (((1.5, 0),) if k % 2 else ((.7, -.45), (.75, .42)))]).set_z_index(6)
        z = VGroup(*[blur(x, "#6E7690", k) for k, x in enumerate(XS)]); self.play(b.come(.3), FadeIn(w), FadeIn(z), b.to("up", 4), run_time=.7); il = tag(); self.play(FadeIn(il), run_time=.25); self.on("a1", "favorite", d=-.2); self.play(b.to("all_", 0), b.to("fav", 0), run_time=.5, rate_func=rush_into); self.play(b.to("fav", 3), run_time=.9, rate_func=linear); self.play(b.to("fav", 0), run_time=.25)
        self.on("a1", "keep", d=-.2)
        for k in range(3): n = VGroup(tok("", XS[k], -2.65, "ink", h=1.0, w=2.5), blur(XS[k], INK, k)); n[1].set_z_index(7); self.play(FadeOut(VGroup(w[k], z[k])), FadeIn(n), run_time=.35); self.play(b.to("fav", k + 1), run_time=.3)
        self.on("a1", "first", d=-.1); st = strike(XS[3], -2.65, 2.3); self.play(Create(st), run_time=.35); self.on("a1", "put", d=-.1); n = VGroup(tok("", XS[3], -2.65, "ink", h=1.0, w=2.5), blur(XS[3], INK, 0)); n[1].set_z_index(7); self.play(FadeOut(VGroup(w[3], z[3], st), shift=DOWN * .5), run_time=.35); self.play(FadeIn(n, shift=DOWN * 1.2), run_time=.45)
        # ---- a close call
        new = [m for m in self.mobjects if isinstance(m, VGroup) and len(m) == 2 and isinstance(m[0], VGroup) and abs(m[0].get_center()[1] + 2.65) < .1]; self.until(T["a2"] + .1); self.play(LaggedStart(*[bump(o, 1.1) for o in new], lag_ratio=.3), run_time=1.6); self.on("a2", "though", d=-.35); bye(self); c = Close(); self.play(c.come(.3), run_time=.3); self.on("a2", "rounding", d=-.1); l = label("which one is taller?", 0, 3.1, 44, INK); self.play(FadeIn(l), run_time=.35)
        # ---- dice
        self.until(T["b1"] - .3); bye(self); b = Bars(XS, -1.6, 4.6, 3.0, 5, hits=[1, 3, 2, 0], up=4., ball=0.); w = VGroup(*[tok("", x, -2.65, "pencil", h=1.0, w=2.5) for x in XS]); z = VGroup(*[blur(x, "#6E7690", k) for k, x in enumerate(XS)]); self.play(b.come(.3), FadeIn(w), FadeIn(z), run_time=.3); il = tag(); self.play(b.to("ball", 1), FadeIn(il), run_time=.3); self.on("b1", "when", d=-.1); q = VGroup(*[label("?", x, -3.6, 44, GOLD) for x in XS]); self.play(FadeIn(q), run_time=.35)
        # ---- one place
        self.until(T["c1"] - .3); bye(self); il = tag("illustration: made-up numbers"); s1 = label("She poured water from the bottle", 0, .95, 62, GREY); s2 = label("into the cup until it was", -1.35, -.35, 62, GREY); e = tok("", s2.get_right()[0] + 1.5, -.08, "blank", h=1.1, w=2.4); self.play(FadeIn(s1), FadeIn(s2), FadeIn(e), FadeIn(il), run_time=.3); self.on("c1", "single", d=-.2); self.play(bump(e, 1.2), run_time=.9); self.on("c1", "she", d=-.2); self.play(s1.animate.set_color(INK), run_time=.4); self.on("c1", "into", d=-.2); self.play(s2.animate.set_color(INK), run_time=.4); self.on("c1", "comes", d=-.2); self.play(bump(e, 1.15), run_time=.8)
        self.on("c1", "small", d=-.35); self.play(FadeOut(VGroup(s1, s2, e)), run_time=.3); poses = [(P0, np.full(100, PENCIL_), "line"), (START, np.full(100, PENCIL_), "line"), (START, AFTER, "coin"), (SORTED, AFTER, "line"), (SORTED, DONE, "line")]; m = Hundred(poses, outline=0.); n = feet(None); hd = label("the small model", 0, 3.25, 40, GREY); self.play(m.come(.3), FadeIn(n), FadeIn(hd), run_time=.3); self.play(m.to("stage", 1), run_time=1.6); n1 = feet([80, 10, 10]); self.on("c1", "80", d=-.25); self.play(FadeOut(n), run_time=.15); self.play(FadeIn(n1), run_time=.3)
        self.until(T["c2"]); h2 = label("the big model: white outlines", 0, 3.25, 40, INK); self.play(FadeOut(hd), run_time=.2); self.play(FadeIn(h2), run_time=.3); self.on("c2", "gives", d=-.3); self.play(m.to("outline", 1), run_time=.9); t3 = [label("40", CX[0] - 5 * TS - .42, -.56, 36, INK), label("40", CX[1], -.27, 44, INK), label("20", CX[2], -1.3, 44, INK)]; self.play(*[FadeIn(x) for x in t3[:2]], run_time=.35); self.on("c2", "20", d=-.1); self.play(FadeIn(t3[2]), run_time=.3)
        # ---- twice as often
        self.until(T["d1"]); self.play(FadeOut(h2), run_time=.25); h3 = label("the same place, 100 times", 0, 3.25, 40, SOFT); self.play(FadeIn(h3), run_time=.3); self.on("d1", "stay", d=-.1); self.play(m.to("over", 1), run_time=.4); self.on("d1", "twice", d=-.1); tw = plate("twice as often", CX[0], 2.15, 38, GOLD, GOLD); self.play(FadeIn(tw), run_time=.3)
        # ---- coins
        self.until(T["e1"] + .7); self.play(FadeOut(tw), FadeOut(t3[0]), FadeOut(h3), m.to("over", 0), run_time=.3); self.on("e1", "flip", d=-.6); self.play(m.to("stage", 2), run_time=self.left("e1", d=5.0), rate_func=linear); self.play(m.to("stage", 3), run_time=.9)
        self.until(T["e2"]); self.play(m.to("stage", 4), run_time=.6); self.on("e2", "any", d=-.9); bye(self); r = Ratio(); L = VGroup(label("small", -5.0, -3.1, 38, GREY), label("big", -1.9, -3.1, 38, INK)); f = label("full", -3.45, 3.25, 44, INK); self.play(r.come(.3), r.to("up", 1), FadeIn(L), FadeIn(f), run_time=.6); N = VGroup(label("80", -5.0, 1.0, 60, BG), label("40", -1.9, -1.4, 60, BG)); self.play(FadeIn(N), run_time=.25)
        self.on("e2", "chance", d=-.1); c0 = label("chance of staying", 3.55, 2.1, 38, SOFT); self.play(FadeIn(c0), run_time=.3); self.on("e2", "big", d=-.2); fr = VGroup(label("40", 2.4, .75, 84, INK), Line(A(1.6, .45), A(3.2, .45), color=INK, stroke_width=6), label("80", 2.4, -.6, 84, GREY), label("= ½", 4.7, .15, 84, GOLD)); self.play(FadeIn(fr[0]), run_time=.3); self.on("e2", "divided", d=-.1); self.play(FadeIn(fr[1:3]), run_time=.35); self.play(FadeIn(fr[3]), run_time=.35)
        self.on("e2", "certain", d=-.1); c1 = label("big is taller: always stays", 3.55, -2.0, 38, INK); self.play(FadeIn(c1), run_time=.35); self.close(END, .2)
