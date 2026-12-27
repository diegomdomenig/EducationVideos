"""10.7, scene 7: 128 drawings, each with a key of its own, in one table of 64 rows. Computed by experiments/brackets.py."""
from kit import *

T = dict(a1=0.3, b1=14.9, c1=27.8)
END = 37.5
MUSIC = [(0, .5), (11.8, .1), (15, .5), (28, .4), (36, .2)]
AV = {k: NUM["new_label_every_time"]["128"][q]["average"] for k, q in (("add", "add"), ("erase", "difference"))}


class KeysScene(S):
    sid, T = "s07", T
    def construct(self):
        xs = [(i % 4 - 1.5) * 3.3 for i in range(8)]; ys = [(1.95, -1.8)[i // 4] for i in range(8)]; ps = [shot("erase_200_read", i, x, y, 2.55, 0.) for i, (x, y) in enumerate(zip(xs, ys))]; ks = [keypic(i, x, y + 1.6, 2.1) for i, (x, y) in enumerate(zip(xs, ys))]; self.show(*ps, *ks, t=.4); self.on("a1", "same", d=-.1)
        for i in range(8): self.play(ks[i].v["light"].animate(rate_func=there_and_back).set_value(1.), ps[i].v["light"].animate(rate_func=there_and_back).set_value(.35), run_time=.24)
        self.on("a1", "new", d=-.2); w = Wall(F["strip_truth"], 16, 0, 0, 13.4); self.off(*ks, t=.2); W1 = 13.4 / 16; self.play(*[p.to(x=-6.7 + (i + .5) * W1, y=3.35 - .5 * W1, w=W1 * .9, h=W1 * .9) for i, p in enumerate(ps)], run_time=.6); ENTER.append(w); w.set(n=8); self.play(*[p.to(a=0.) for p in ps], w.v["n"].animate(rate_func=linear).set_value(128), run_time=max(1.5, self.left("a1", "each", d=0))); [self.remove(p) for p in ps]
        p = plate("128 pictures, 128 keys", 0, 0, 62, INK); self.show(p, t=.3); self.on("a1", "which", d=-.1); self.off(p, t=.2); q = plate("only add?", -3.2, 0, 60, INK, INK), plate("the difference?", 3.2, 0, 60, GOLD, GOLD); self.show(q[0], t=.3); self.show(q[1], t=.3); self.play(q[0].animate(rate_func=there_and_back).scale(1.08), run_time=1.1); self.play(q[1].animate(rate_func=there_and_back).scale(1.08), run_time=1.1)
        # ---- two walls
        self.until(T["b1"] - .2); W, y, x = 6.45, .1, 3.5; A_, B_ = Wall(F["strip_add"], 12, -x, y, W), Wall(F["strip_erase"], 12, x, y, W); h1, h2 = label("only add", -x, 3.35, 42, INK), label("write the difference", x, 3.35, 42, GOLD); self.swap(h1, h2, t=.35); ENTER.extend((A_, B_)); self.play(A_.v["n"].animate(rate_func=linear).set_value(128), run_time=.9); self.play(B_.v["n"].animate(rate_func=linear).set_value(128), run_time=.9)
        cell = W / 12; fr = lambda x0, r0, r1, n, col: Rectangle(width=n * cell, height=(r1 - r0) * cell, stroke_color=col, stroke_width=6).move_to([x0 - W / 2 + n * cell / 2, y + 11 * cell / 2 - (r0 + r1) / 2 * cell, 0]).set_z_index(7); a = fr(x, 9, 11, 12, GOLD); self.on("b1", "latest", d=-.1); self.play(Create(a), run_time=.4); self.on("b1", "first", d=-.1); b = fr(x, 0, 2, 12, RED); self.play(Create(b), run_time=.4); self.on("b1", "gone", d=.45)
        near = []; pick = [0, 1, 2, 3, 124, 125, 126, 127]          # the first four and the last four, the same ones from both walls
        for k, X in (("strip_add", -x), ("strip_erase", x)):
            for n, i in enumerate(pick): near.append((shot(k, i, X - W / 2 + (i % 12 + .5) * cell, y + (11 / 2 - i // 12 - .5) * cell, cell, 0., z_index=8), X + (n % 4 - 1.5) * 1.62, (1.4, -1.85)[n // 4]))
        [ENTER.append(p) for p, _, _ in near]; self.play(*[p.to(a=1.) for p, _, _ in near], A_.to(a=0.), B_.to(a=0.), FadeOut(a), FadeOut(b), run_time=.3); self.play(*[p.to(x=X, y=Y, w=1.55, h=1.55) for p, X, Y in near], run_time=.6); self.remove(A_, B_)
        rows = [label(s, X, Y, 34, SOFT) for X in (-x, x) for s, Y in (("the first four", 2.4), ("the latest four", -.85))]; ta = tag("computed by our script"); self.show(*rows, ta, t=.25)
        self.on("b1", "average", d=-.25); self.off(h1, h2, t=.15); m = [label(f"average of all 128:  {AV[k]:.2f}", X, 3.3, 42, c) for k, X, c in (("add", -x, INK), ("erase", x, GOLD))]; self.show(*m, t=.3)
        # ---- one in, one out
        self.until(T["c1"] - .4); bag = Bag(0, -.55, 8.0, 4.1, F["erase_40_table"]); bag.case.v["lid"].set_value(.55); bag.case.fresh(); self.swap(bag.case, bag.rug, t=.5); tabs = ["erase_200_table", "erase_16_table", "erase_40_table", "erase_200_table", "erase_16_table"]; end = T["c1"] + 6.6; j = 0
        while self.renderer.time < end - .9:
            i, o = shot("icons", j % 8, 6.7, -.4, 1.9, 0.), shot("erase_200_read", (j + 3) % 8, -3.2, -.4, 1.2, 0.); [ENTER.append(p) for p in (i, o)]; self.play(i.v["a"].animate(rate_func=lambda a: float(min(1, 4 * a) * min(1, 4 * (1 - a)))).set_value(1.), i.to(x=2.9, w=1.1, h=1.1), o.v["a"].animate(rate_func=lambda a: float(min(1, 5 * a) * (1 - a) ** .8)).set_value(1.), o.to(x=-6.1, w=1.9, h=1.9), bag.write(F[tabs[j % 5]]), run_time=1.15); self.remove(i, o); j += 1
        self.play(bag.rug.to(a=0.), bag.case.to(lid=-1), run_time=.9); self.close(END, .4)
