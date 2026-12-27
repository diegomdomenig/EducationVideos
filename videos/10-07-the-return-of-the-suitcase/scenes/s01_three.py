"""10.7, scene 1: three tables of numbers, two ways to multiply them, and an old friend. The cell counts are 120,000 x 120,000 and 128 x 128."""
from kit import *

T = dict(a1=0.3, b1=9.5, c1=20.5, d1=30.3)
END = 44.1
MUSIC = [(0, .5), (10, .6), (15, .3), (21, .4), (31, .6), (40, .8)]
Y = (-2.55, 3.05)


class Slabs(Canvas):
    """Three tables. left / right: how far the first or the last two have gone into each other; plain: the huge table; tint: the colours; mask: only earlier words count; same: both answers."""
    base = dict(left=0., right=0., plain=0., tint=0., mask=0., same=0., b=0., side=0., gap=0.)
    def draw(self, g, v, t):
        w = C["pale"]; o, k, q = (w + (C[c] * 1.05 - w) * v["tint"] for c in ("orange", "teal", "violet")); L, R, on = v["left"], v["right"], 1 - v["same"]; g.shade([(-7.2, -4), (7.2, -4), (7.2, -1), (-7.2, -1)], 0, -4, 0, -1, C["panel"], .8, 0)
        ax, bx, cx = -5.75 + 2.1 * L, -.05 - .0 * L, 5.55 - 2.1 * R; fade = lambda u: float(np.clip(1.6 - 1.6 * u, 0, 1)); r = 2.95
        bw = r * (1 - .8 * R) ; bh = .85
        slab(g, (ax - .75, Y[0], ax + .75, Y[1]), o, t, on * fade(L), 0, (30, 8)); slab(g, (bx - bw, .25 - bh, bx + bw, .25 + bh), k, t, on * fade(max(L, R)), 1, (9, 32)); slab(g, (cx - .75, Y[0], cx + .75, Y[1]), q, t, on * fade(R), 2, (30, 8))
        if R > .55: a = (R - .55) / .45 * on; s = .25 + .75 * a; g.tiles(np.clip(.2 + .9 * order(16, 16), 0, 1)[..., None] * C["warm"], (1.7 - s, .25 - s, 1.7 + s, .25 + s), .12, a, .35)
        if v["b"] > .01:
            u = v["side"]; x0, x1 = mix(-6.95 + 2.1 * L, -3.25 + 3.6 * R, u), mix(3.25, 6.85 - 3.8 * R, u); a = v["b"] * on * (1 - np.clip(v["plain"] * 3, 0, 1)); bracket(g, x0, Y[0] - .15, Y[1] + .2, True, w=.13, a=a); bracket(g, x1, Y[0] - .15, Y[1] + .2, False, w=.13, a=a)
        p = v["plain"]
        if p > .003:
            e = p ** 1.5; X, H = .4 + 6.6 * e, .3 + 3.55 * e; n, m = 100, 178; z = order(n, m); i, j = np.indices((n, m)); wave = np.exp(-(((i / n + j / m) / 2 - (t * .3) % 1.3 + .1) / .06) ** 2); z = .16 + .5 * z ** 3 + .35 * wave; keep = np.clip((i / n - j / m) * 60 + 1, 0, 1); z = z * (1 - v["mask"] * (1 - keep) * .9) * (1 + .4 * v["mask"] * keep); g.rect(-X, -H, X, H, C["dark"], min(1, p * 4), 0, .02); g.tiles(np.clip(z, 0, 1)[..., None] * (C["warm"] * (1 - .25 * v["mask"]) + .25 * v["mask"] * C["orange"]), (-X, -H, X, H), .22, min(1, p * 4), .10)
        s = v["same"]
        for d, x in ((0, -3.2), (1, 3.2)): slab(g, (x - 1.5, Y[0], x + 1.5, Y[1]), C["pale"], t, s, 0, (30, 14))
        if v["gap"] > .01: g.line([(-4.45, Y[0] + .1), (-3.35, Y[0] + .1), (-3.35, Y[1] - .1), (-4.45, Y[1] - .1)], C["gold"], .06, v["gap"] * (.65 + .35 * np.sin(t * 4)), .5, True, (.2, .16))


class ThreeScene(S):
    sid, T = "s01", T
    def construct(self):
        s = Slabs(); lines = [label("120,000 lines", x, -3.35, 32, SOFT) for x in (-5.4, 0, 5.3)]; mul = VGroup(label("×", -3.95, .05, 64, INK), label("×", 3.95, .05, 64, INK)); self.play(s.come(.3), FadeIn(mul), run_time=.35)
        for z, (w, d) in zip(lines, (("120", -.1), ("lines", -.1), ("one", 0))): self.on("a1", w, 0, d); self.show(z, t=.3)
        # ---- the two on the left
        self.on("b1", "begin", d=-.2); self.play(s.to("b", 1), run_time=.4); self.on("b1", "left", d=-.1); self.play(s.to("left", 1), FadeOut(mul), *[FadeOut(z) for z in lines], run_time=.55); self.play(s.to("plain", 1), run_time=.8); n = ValueTracker(0); c = count(lambda: 14.4e9 * n.get_value(), 0, -.2, 104, INK); p = RoundedRectangle(width=11.2, height=2.3, corner_radius=.2, stroke_width=0, fill_color="#0E1017", fill_opacity=.88).set_z_index(5); cl = label("cells", 0, -.98, 38, SOFT).set_z_index(6); p.move_to([0, -.05, 0]); self.play(FadeIn(p), FadeIn(cl), run_time=.2); self.add(c); self.play(n.animate.set_value(1), run_time=.6)
        # ---- the two on the right
        self.on("b1", "if", 1, -.25); c.clear_updaters(); self.play(FadeOut(c), FadeOut(p), FadeOut(cl), run_time=.2); self.play(s.to("plain", 0), run_time=.35); s.set(side=1.); self.play(s.to("left", 0), FadeIn(mul), run_time=.35); self.on("b1", "right", d=-.25); self.play(s.to("right", 1), FadeOut(mul), run_time=.6); d = label("16,384", 5.1, .1, 84, INK); d2 = label("cells", 5.1, -.6, 38, SOFT); self.show(d, d2)
        self.on("b1", "yet", d=-.1); self.off(d, d2, t=.25); self.play(s.to("same", 1), s.to("b", 0), run_time=.5); eq = label("=", 0, -.05, 110, GOLD); w1, w2 = label("the huge table first", -3.2, -3.35, 34, SOFT), label("the small table first", 3.2, -3.35, 34, SOFT); self.show(w1, w2, t=.3); self.on("b1", "exactly", d=-.2); self.show(eq)
        # ---- what they are
        self.until(T["c1"] - .15); self.off(eq, w1, w2, t=.25); s.set(left=0., right=0., side=0.); self.play(s.to("same", 0), run_time=.4); self.on("c1", "piece", d=-.3); g = label("softmax", -3.9, 3.3, 38, GOLD); self.play(s.to("gap", 1), FadeIn(g), run_time=.4); self.on("c1", "queries", d=-.5); self.play(s.to("tint", 1), run_time=.5)
        names = [label(a, x, -3.4, 42, c) for a, x, c in (("queries", -5.5, ORANGE_), ("keys", 0, TEALTEXT), ("values", 5.3, VIOLET))]
        for z, w in zip(names, ("queries", "keys", "values")): self.on("c1", w); self.show(z, t=.25)
        self.on("c1", "huge", d=-.25); self.play(*[FadeOut(z) for z in names], FadeOut(g), s.to("gap", 0), run_time=.25); self.play(s.to("plain", 1), run_time=.6); self.play(s.to("mask", 1), run_time=.7); self.on("c1", "looking", 1, -.2); p = plate("every word looks at every other word", 0, -.1, 44, INK); self.show(p, t=.3)
        # ---- the friend
        self.until(T["d1"] - .15); b = Bag(0, -1.5, 9.6, 3.3, F["add_8_table"], a=0.); b.case.v["lid"].set_value(-1.); b.case.fresh(); self.swap(b.case, t=.5); self.on("d1", "friend", d=-.2); ENTER.append(b.rug); self.play(b.case.to(lid=1), b.rug.to(a=1.), run_time=.9); self.on("d1", "gave", d=-.1); self.play(b.write(F["add_16_table"]), run_time=.8); self.on("d1", "largest"); y = label("2026", 0, 2.15 - 1.0, 88, INK).set_z_index(6); self.play(FadeIn(y), b.write(F["add_40_table"]), run_time=.8); self.on("d1", "brought"); self.play(b.write(F["erase_40_table"]), run_time=.9); self.on("d1", "changed", d=-.3); self.play(b.write(F["erase_200_table"]), FadeOut(y), run_time=.9)
        self.on("d1", "why", d=.1); a = label("The Return of the Suitcase", 0, 2.1, 66, INK); z = label("linear attention and Mamba", 0, 1.2, 38, SOFT); self.play(b.case.to(lid=.0, y=-1.7), b.rug.to(y=-1.7 + .1), run_time=.6); self.play(FadeIn(a), FadeIn(z), run_time=.4); self.play(b.write(F["add_200_table"]), run_time=1.2); self.close(END, .35)
