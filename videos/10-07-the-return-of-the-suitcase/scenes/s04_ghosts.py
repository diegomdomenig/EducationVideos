"""10.7, scene 4: eight drawings in one table, then two hundred. Everything that comes back is computed by experiments/brackets.py."""
from kit import *

T = dict(a1=0.3, a2=10.7, b1=20.5, b2=28.7)
END = 34.8
MUSIC = [(0, .4), (10, .5), (20, .6), (27.6, .1), (29, .4)]
XS = [(i - 3.5) * 1.68 for i in range(8)]; TY, KY, CY = 2.35, 3.52, -1.75

FIRST = np.corrcoef(np.vstack([F["add_8_read"], F["icons"]]))[:8, 8:].argmax(1)          # which drawing went in with which key


class GhostsScene(S):
    sid, T = "s04", T
    def construct(self):
        b = Bag(0, CY, 13.4, 3.1, F["add_1_table"] * 0); b.case.v["lid"].set_value(.04); b.case.fresh(); self.show(b.case, b.rug, t=.35); keys = [keypic(i, x, KY, 1.45) for i, x in enumerate(XS)]; pics = [shot("icons", FIRST[i], x, TY, 1.5, 0.) for i, x in enumerate(XS)]; ta = tag("computed by our script")
        self.on("a1", "suitcase", d=-.2); self.show(*pics, t=.4); self.show(ta, t=.2); self.on("a1", "eight", d=-.2); k = label("8 random keys", 0, .55, 44, TEALTEXT); 
        for i in range(0, 8, 2): self.show(*keys[i:i + 2], *([k] if i == 0 else []), t=.25)
        self.on("a1", "written", d=-.4); self.off(k, t=.2); steps = max(1.6, self.left("a1", "table", d=.35)) / 4
        for j in range(4): self.play(*[p.to(y=CY + .3, w=.9, h=.3, a=0.) for p in pics[2 * j:2 * j + 2]], b.write(F["add_1_table"] if j == 0 else F["add_1_table"] + (F["add_8_table"] - F["add_1_table"]) * j / 3), run_time=steps)
        [self.remove(p) for p in pics]
        def rise(name, y=TY, s=1.55): return [shot(name, i, x, CY + .3, .6, 0.) for i, x in enumerate(XS)]
        back = rise("add_8_read"); self.until(T["a2"] + .1)
        for i, p in enumerate(back): self.on("a2", "for" if i == 0 else "them", d=0) if i < 1 else None; ENTER.append(p); self.play(keys[i].v["light"].animate(rate_func=there_and_back).set_value(1.), p.to(y=TY, w=1.55, h=1.55, a=1.), run_time=.27)
        self.on("a2", "roughly", d=-.4); n = label("almost at right angles, but not quite", 0, .5, 40, SOFT); self.show(n, t=.3); self.on("a2", "faint", d=-.2); self.play(*[p.v["light"].animate(rate_func=there_and_back).set_value(.5) for p in back], run_time=.9)
        # ---- two hundred
        self.until(T["b1"] - .1); self.off(n, *back, t=.3); w = ValueTracker(8); c = count(w.get_value, -.9, .35, 72, INK); cl = says("pictures", .1, .35, 44, SOFT); self.show(c, cl, t=.3); r = np.random.default_rng(1); marks = (("keep", 0, 16, "16"), ("new", 0, 40, "40"), ("200", 0, 200, "200"))
        old = [shot("icons", FIRST[i], x, TY, 1.5, 0.) for i, x in enumerate(XS)]; self.show(*old, t=.25); t0 = self.renderer.time; end = self.t("b1", "ask", d=0.); N = 9; dt = (end - t0) / N
        for j in range(N):
            new = r.permutation(8); u = (j + 1) / N; v = [16, 24, 40, 70, 100, 130, 160, 180, 200][j]; step = {0: "16", 2: "40", 8: "200"}.get(j)
            for p, q in zip(old, new): p.A = p.B = framed(tile16(F["icons"][q] if j < N - 1 else F["truth_200"][q])); p.last = None
            self.play(w.animate.set_value(v), *[p.v["y"].animate(rate_func=lambda a: a ** 3 if a < 1 else 1).set_value(TY) for p in old], *([b.write(F[f"add_{step}_table"])] if step else [b.rug.v["light"].animate(rate_func=there_and_back).set_value(.5)]), run_time=max(dt, .1))
        c.clear_updaters(); self.play(*[p.to(y=CY + .3, w=.9, h=.3, a=0.) for p in old], run_time=.5); [self.remove(p) for p in old]
        # ---- what comes back
        self.until(T["b2"] - .7); self.off(c, cl, t=.25); g = rise("add_200_read"); [ENTER.append(p) for p in g]; self.play(*[p.to(y=2.1, w=1.62, h=1.62, a=1.) for p in g], *[k.to(y=3.4) for k in keys], run_time=.9); self.on("b2", "same", d=-.3); n = label("8 keys, much the same ghost", 0, .4, 46, INK); self.show(n, t=.3); self.play(*[p.v["light"].animate(rate_func=there_and_back).set_value(.35) for p in g], run_time=1.); self.close(END, .35)
