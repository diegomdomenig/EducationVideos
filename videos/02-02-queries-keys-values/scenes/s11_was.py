"""2.2, scene 11: back to the relay, and the one row of the grid that will cause trouble."""
from kit import *

T = dict(a1=0.6, a2=4.7, b1=11.6, b2=15.2, b3=19.3, b4=25.6, b5=28.6)
END = 37.0
MUSIC = [(0, .6), (11, .4), (28, .6), (34, .9)]


class Was(TimedScene):
    def construct(self):
        w = cues("s11_was", T); R = Relay(); m, N = R.m, R.names; m.set(shell=.8, att1=.7, att2=.8, attx=.7, water=1.); tg = tag("illustration: one possible route"); names = VGroup(*N.values()); bo = R.last[5].copy().set_color(GOLD); cu = N[11]; names.remove(cu); still = VGroup(R.beam(6, 8, 1), R.beam(3, 5, 1), R.beam(11, 12, 3)); mid = R.middle(); n1, n2 = R.light(8, R.base(2)), R.light(5, R.base(2)); R.full.set_value(.85)
        self.play(*[FadeIn(o) for o in (m, names, cu, R.blocks, tg, still, mid, n1, n2, R.bars, R.barnames)], run_time=.55)
        def pick(n, i): g = n.copy(); self.add(g); self.play(R.go(g, [*R.arc(i, 11, 2), R.at(11, R.base(3)), *R.arc(11, 12, 3), R.at(12, 14.3)], 1.4), run_time=1.4); return g
        g = pick(n1, 8); self.play(FadeOut(g), m.to("bright", 1), run_time=.3)
        self.until(w("a2", "nothing", d=-.6)); self.play(pop(N[12], 1.4), FadeOut(cu, shift=UP * .2), FadeIn(bo, shift=UP * .2), m.to("bright", 0), R.full.animate.set_value(.12), run_time=.6); self.until(w("a2", "ask", d=-.7)); self.play(R.src.animate(rate_func=smooth).set_value(5), run_time=.9); g = pick(n2, 5); self.play(FadeOut(g), m.to("bright", 1), R.empty.animate.set_value(.85), run_time=.4)
        self.until(w("a2", "asking", d=-.3)); self.play(pop(still[0], 1.06), pop(still[1], 1.06), pop(n1, 1.5), pop(n2, 1.5), run_time=.8)

        # ---- the grid once more, and its top row
        self.until(w("b1") - .3); mid.update().clear_updaters(); R.bars.update().clear_updaters(); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); C, gx, gy = .86, -2.15, 1.05; col = [gx + (j + .5) * 1.72 * C for j in range(5)]; W = CUP["weights"]
        tops = VGroup(*[tile(s, x, gy + .42, INK, 26, .56) for s, x in zip(FIVE, col)]); side = VGroup(*[tile(s, gx - .95, gy - (i + .5) * .82, INK, 26, .56) for i, s in enumerate(FIVE)])
        cells = [VGroup(*[VGroup(Rectangle(width=1.72 * C, height=.82, stroke_width=1.2, stroke_color="#4A5268", fill_color=mixc(PANEL, "#FFF6DA", .04 + .86 * W[i][j]), fill_opacity=1), words(f"{100 * W[i][j]:.0f}%", 24, "#14161E" if W[i][j] > .45 else INK, "BOLD")).move_to([col[j], gy - (i + .5) * .82, 0]) for j in range(5)]) for i in range(5)]; G = VGroup(*cells); ask = label("who asks", gx - .95, gy + .33, 23, DIM); ill = tag()
        self.play(FadeIn(G), FadeIn(tops), FadeIn(side), FadeIn(ask), FadeIn(ill), run_time=.5); hot = SurroundingRectangle(cells[4], color=GOLD, buff=.03, stroke_width=4); self.play(Create(hot), *[c.animate.set_opacity(.25) for c in cells[:4]], *[q.animate.set_opacity(.25) for q in side[:4]], run_time=.3)
        # the light climbs from the row we know to the first one
        for i in (3, 2, 1, 0): self.play(hot.animate.move_to(cells[i]), cells[i].animate.set_opacity(1), side[i].animate.set_opacity(1), cells[i + 1].animate.set_opacity(.25), side[i + 1].animate.set_opacity(.25), run_time=.42 if i else .6); self.bring_to_front(hot)
        by = gy + .76; self.until(w("b2", "over", d=-.4)); old = VGroup()
        for i in (4, 3, 2, 1): fan = VGroup(*[beam(col[i], col[j], by, .16, lift=.35 + .16 * (i - j)) for j in range(i)]); self.play(*([FadeOut(b[1]) for b in old]), *[Create(b[1]) for b in fan], tops[i][0].animate(rate_func=there_and_back).set_stroke(GOLD, 5), run_time=.72); old = fan
        self.until(w("b3") - .1); self.play(*[FadeOut(b[1]) for b in old], run_time=.3)
        self.until(w("b3", "asks", d=-.4)); self.play(*[m[0].animate.set_stroke(GOLD) for m in (side[0], tops[0])], *[m[1].animate.set_color(GOLD) for m in (side[0], tops[0])], run_time=.4)
        right = VGroup(*[beam(col[0], col[j], by, .10 + .75 * W[0][j], lift=.35 + .16 * j) for j in range(1, 5)]); self.until(w("b3", "nothing", d=-.1))
        for j in range(4): self.play(Create(right[j][1]), pop(tops[j + 1], 1.15), run_time=.6)
        [self.remove(b[1]) for b in right]; self.add(right); self.until(w("b4", "finished", d=-.2)); self.play(LaggedStart(*[pop(t, 1.12) for t in tops], lag_ratio=.3), run_time=1.2)
        for d in (0, .95): self.until(T["b5"] + d); self.play(*[ShowPassingFlash(b[1].copy().set_stroke(GOLD, 7, 1), time_width=.5) for b in right], run_time=.85)
        # and if the next word is the thing to guess?
        self.until(w("b5", "guess", d=-.35)); hide = VGroup(*[tile("?", col[j], gy + .42, GOLD, 26, .56, tops[j].width) for j in range(1, 5)]); self.play(LaggedStart(*[AnimationGroup(FadeOut(tops[j], shift=UP * .15), FadeIn(hide[j - 1], shift=UP * .15)) for j in range(1, 5)], lag_ratio=.2), run_time=.8); self.play(right.animate.set_stroke(opacity=.15), run_time=.15); self.play(right.animate.set_stroke(opacity=.8), run_time=.15)
        self.until(T["b5"] + 4.1); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); self.play(FadeIn(label("Next", 0, .65, 27, DIM)), FadeIn(label("No Peeking", 0, -.25, 58, INK)), run_time=.5); self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.45); print("animations:", self.renderer.num_plays)
