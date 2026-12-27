"""10.7, scene 5: read what is there, write only the difference. The small table is worked out by hand, the drawings by experiments/brackets.py."""
from kit import *

T = dict(a1=0.3, b1=15.0, c1=26.6, d1=34.7, e1=49.5)
END = 62.5
MUSIC = [(0, .3), (14, .4), (23.4, .1), (26.6, .5), (35, .5), (49, .8), (53, 1.), (58, .6)]
XS = [-3.02 + i * 1.32 for i in range(8)]


class DifferenceScene(S):
    sid, T = "s05", T
    def construct(self):
        g = Grid(((0, 1), (1, 0)), -4.55, -.4, 2.1); c = card("cup, later", 0, (0, 1), (0, 1), 3.2, .1, 1.0, 7.2, 3.1); [m.shift(LEFT * d) for m, d in ((c[2], .35), (c[3], .75), (c[4][0], .35), (c[4][1], .75))]
        self.show(g, t=.35); self.on("a1", "suppose", d=-.2); c.pic.A = c.pic.B = framed(tile16(F["icons"][0])); self.show(c, c.pic, t=.35); self.on("a1", "key", d=-.2); self.play(c[2].animate(rate_func=there_and_back).scale(1.2), run_time=.7); self.on("a1", "value", d=-.1); self.play(c[3].animate(rate_func=there_and_back).scale(1.2), run_time=.8); e = label("emptier", c[3].get_x(), -1.1, 38, VIOLET); self.show(e, t=.25)
        self.on("a1", "second", d=-.5); f = c[3].copy().set_z_index(7); self.play(f.animate.move_to(g.rows[1]).scale(2.1), run_time=.7); an, new = g.change(1, (1, 1), color=RED); self.play(*an, FadeOut(f), run_time=.3); self.on("a1", "fuller", d=-.15); hs = g.heads; self.play(hs[0].animate(rate_func=there_and_back_with_pause).set_color(RED).scale(1.2), run_time=.65); self.on("a1", "emptier", d=-.15); self.play(hs[1].animate(rate_func=there_and_back_with_pause).set_color(RED).scale(1.2), run_time=.65)
        # ---- what do you add?
        self.until(T["b1"] - .5); an, r1 = g.change(1, (1, 0)); self.off(c, c.pic, e, t=.3); self.remove(new); self.play(*an, run_time=.35); x, s = 5.0, 1.7; rows = {}; lab = {}; ad = label("+  only adds", 3.4, -.6, 76, GOLD); self.on("b1", "only", d=-.2); self.show(ad, t=.3)
        def put(k, v, y, col, name, **o): rows[k] = chips(v, x, y, s, col, **o); lab[k] = says(name, 2.95, y - .18, 48, SOFT if k != "d" else GOLD, right=True); return rows[k], lab[k]
        self.on("b1", "says", d=-.75); self.off(ad, t=.25); f = r1.copy().set_z_index(7); a, la = put("now", (1, 0), 2.15, VIOLET, "it says"); self.play(f.animate.move_to(a).scale(.81), run_time=.5); self.remove(f); self.add(a); self.show(la, t=.25); self.on("b1", "like", d=-.3); self.show(*put("wish", (0, 1), -2.35, VIOLET, "you'd like"), t=.35); self.on("b1", "what", d=-.2); q = chips(("?", "?"), x, -.1, s, GOLD); lq = says("you add", 2.95, -.28, 48, GOLD, right=True); self.show(q, lq, t=.35)
        self.play(q.animate(rate_func=there_and_back).scale(1.12), run_time=1.); self.until(T["c1"] - 2.); self.play(q.animate(rate_func=there_and_back).scale(1.12), run_time=1.)
        self.on("c1", "minus", d=-.25); q1 = chip_(-1, x - s / 2 - .06, -.1, s, GOLD); self.play(FadeOut(q[0]), FadeIn(q1), run_time=.25); self.on("c1", "plus", d=-.2); q2 = chip_("+1", x + s / 2 + .06, -.1, s, GOLD); self.play(FadeOut(q[1]), FadeIn(q2), run_time=.25); d = VGroup(q1, q2); f = d.copy().set_z_index(7); self.on("c1", "old", d=-.5); self.play(f.animate.move_to(r1).scale(1.24), run_time=.6); an, r2 = g.change(1, (0, 1)); self.play(*an, FadeOut(f), run_time=.35)
        self.on("c1", "bottles", d=-.2); b = SurroundingRectangle(g.rows[0], color=INK, buff=.12, corner_radius=.2, stroke_width=6); self.play(Create(b), run_time=.5); self.on("c1", "all", d=.2); self.play(FadeOut(b), run_time=.25)
        # ---- the rule on the large table
        self.until(T["d1"] - .5); cy = -1.75; bag = Bag(0, cy, 13.0, 3.0, F["add_8_table"]); bag.case.v["lid"].set_value(.04); bag.case.fresh(); self.swap(bag.case, bag.rug, t=.5); y, w = 2.2, 2.35; k = keypic(0, -5.7, y, 2.2); ol, nw = shot("icons", 0, -5.7, cy, .6, 0.), shot("icons", 3, -2.4, y, w, 0.); self.show(k, t=.25)
        self.on("d1", "read", d=-.4); tx = [label("key", -5.7, .75, 34, TEALTEXT), label("what's there", 1.0, .55, 34, INK), label("what you want", -2.4, .55, 34, INK), label("the difference", 4.9, .55, 34, GOLD)]; self.play(k.to(y=cy + .2, a=0.), FadeIn(tx[0]), run_time=.45); k.set(y=y); ENTER.append(k); ol.set(x=1.0); ENTER.append(ol); self.play(ol.to(y=y, w=w, h=w, a=1.), k.to(a=1.), FadeIn(tx[1]), run_time=.6); self.on("d1", "and", d=-.35); mi = label("−", -.7, y - .2, 80, INK); eq = label("=", 2.95, y - .2, 80, INK); df = Pic(framed((tile16(F["icons"][3]) - tile16(F["icons"][0])), edge=.4), 4.9, y, w, w, goldish, a=0.)
        self.show(nw, mi, tx[2], t=.3); self.show(df, eq, tx[3], t=.3); self.on("d1", "difference", d=.1); d2 = Pic(df.A, 4.9, y, w, w, goldish, a=1., z_index=8); self.add(d2); self.play(d2.to(y=cy + .1, w=5., h=.9, a=0.), run_time=.5); self.remove(d2); self.play(bag.write(F["erase_16_table"]), run_time=.4); self.on("d1", "delta", d=-.3); t0 = plate("the delta rule", 0, cy + .1, 62, GOLD); self.show(t0, t=.3); self.on("d1", "1960", d=-.4); so = src("Widrow & Hoff, 1960"); self.show(so, t=.3); self.on("d1", "2021", d=-.4); s2 = src("Schlag, Irie & Schmidhuber, 2021"); self.off(so, t=.15); self.show(s2, t=.3)
        self.on("d1", "network", d=-.3); self.off(t0, t=.25)
        for j, z in ((4, "erase_40_table"), (5, "erase_200_table"), (6, "erase_40_table")):
            q = framed(tile16(F["icons"][j])); p = framed((tile16(F["icons"][j]) - tile16(F["icons"][j - 1 if j > 4 else 3])), edge=.4)
            if self.renderer.time < T["e1"] - 1.3: self.play(ol.into(nw.A), nw.into(q), df.into(p), bag.write(F[z]), run_time=.8); nw.A = q
        # ---- the same two hundred drawings, twice
        self.until(T["e1"] - .5); R = {k: Pic(carpet(F[f"{k}_1_table"]), 1.6, y, 10.5, 1.05, signed, a=0.) for k, y in (("add", 3.12), ("erase", -.78))}; nm = VGroup(label("old rule", -5.4, 3.0, 46, INK), label("only add", -5.4, 2.42, 32, SOFT), label("new rule", -5.4, -.9, 46, GOLD), label("only the", -5.4, -1.48, 32, SOFT), label("difference", -5.4, -1.93, 32, SOFT)); self.swap(*R.values(), nm, t=.5); n = ValueTracker(1); c = count(n.get_value, -5.4, .9, 84, INK); cl = label("pictures", -5.4, .38, 32, SOFT); self.show(c, cl, t=.25)
        r = np.random.default_rng(3); ys = {"add": 1.4, "erase": -2.55}; rain = {k: [shot("icons", i, x, y, 1.24, 0.) for i, x in enumerate(XS)] for k, y in ys.items()}; al = rain["add"] + rain["erase"]; [ENTER.append(p) for p in al]; tot = max(2.6, self.t("e1", "one", d=.5) - self.renderer.time); N = 8
        for j in range(N):
            new = r.permutation(8); v, st = ((8, 8), (16, 16), (28, 0), (40, 40), (80, 0), (120, 0), (160, 0), (200, 200))[j]
            for i in range(8): z = framed(tile16(F["icons"][new[i]] if j < N - 1 else F["truth_200"][i])); [setattr(rain[k][i], "A", z) or setattr(rain[k][i], "B", z) for k in ys]
            [rain[k][i].set(y=ys[k], a=0.) for k in ys for i in range(8)]; go = lambda a: a * a
            self.play(n.animate.set_value(v), *[p.v["a"].animate(rate_func=lambda a: float(min(1, 5 * a) * min(1, 4 * (1 - a)))).set_value(1.) for p in al], *[p.v["y"].animate(rate_func=go).set_value(ys[k] + .9) for k in ys for p in rain[k]], *([R[k].into(carpet(F[f"{k}_{st}_table"])) for k in ys] if st else []), run_time=tot / N)
            [p.set(a=0.) for p in al]
        [self.remove(p) for p in al]; out = {k: [shot(f"{k}_200_read", i, x, ys[k] + 1.6, .5, 0.) for i, x in enumerate(XS)] for k in ys}; c.clear_updaters()
        for k in ys: [ENTER.append(p) for p in out[k]]; self.play(LaggedStart(*[p.to(y=ys[k], w=1.24, h=1.24, a=1.) for p in out[k]], lag_ratio=.12), run_time=.9)
        self.wait(.5); self.off(*R.values(), nm, c, cl, t=.35); self.play(*[p.to(x=(i - 3.5) * 1.7, y=dict(add=1.55, erase=-2.05)[k], w=1.62, h=1.62) for k in ys for i, p in enumerate(out[k])], run_time=.7); self.show(label("old rule: only add", 0, 2.85, 46, INK), label("new rule: write the difference", 0, -.75, 46, GOLD), t=.3); self.close(END, .4)
