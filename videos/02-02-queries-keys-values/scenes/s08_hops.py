"""2.2, scene 8: the same move three times. Two pieces of news wait, and the last noun decides which one is picked up."""
from kit import *

T = dict(a1=0.4, a2=2.7, a3=8.1, a4=10.8, b1=16.5, b2=24.1, b3=26.6, c1=29.9, c2=35.8, d1=43.4, e1=61.8, e2=63.7, e3=71.2, f1=76.5, f2=78.9)
END = 85.9
MUSIC = [(0, .3), (15, .5), (30, .5), (46, .7), (52, .95), (60, .8), (72, .4)]


class Hops(TimedScene):
    def construct(self):
        w = cues("s08_hops", T); R = Relay(); m, N = R.m, R.names; m.set(shell=0., water=0.); tg = tag("illustration: one possible route"); S = two(SENT, .3, (12,)); self.add(m); self.play(FadeIn(S), run_time=.45)
        self.until(w("a1", "know", d=-.3)); q = label("?", S[12].get_x(), -1.35, 60, GOLD); self.play(FadeIn(q, shift=UP * .1), run_time=.35); self.until(w("a2", "first", d=-.2)); q2 = label("getting fuller?", S[8].get_x(), -1.25, 34, VIOLET); self.play(FadeIn(q2, shift=UP * .1), run_time=.35)
        self.until(w("a3") - .1); self.play(FadeOut(q), FadeOut(q2), *[FadeOut(S[k]) for k in range(13) if k not in R.ROUTE], run_time=.35); self.play(*[AnimationGroup(FadeOut(S[k], target_position=N[k]), FadeIn(N[k], target_position=S[k])) for k in R.ROUTE], m.to("water", 1), run_time=.8); self.play(FadeIn(tg), run_time=.2)
        self.until(w("a4", "stack", d=-.4)); self.play(m.to("shell", 1), run_time=.7); self.play(LaggedStart(*[FadeIn(b) for b in R.blocks], lag_ratio=.4), run_time=.8)
        self.until(w("a4", "tables", d=-.3)); tb = VGroup(*[VGroup(*[VGroup(*[Rectangle(width=.21, height=.17, stroke_width=1.2, stroke_color=c, fill_color=mixc(PANEL, c, f), fill_opacity=1).move_to([-6.61 + .55 * j + .22 * a, b.get_y() - .44 - .18 * r, 0]) for a in range(2) for r, f in enumerate(np.random.default_rng(9 * n + 3 * j + a).uniform(.1, .9, 3))]) for j, c in enumerate((ORANGE, TEAL, VIOLET))]) for n, b in enumerate(R.blocks)]); self.play(LaggedStart(*[FadeIn(t) for t in tb], lag_ratio=.3), run_time=.8)

        # ---- block 1
        self.until(w("b1", "one", d=-.2)); self.play(m.to("att1", 1), run_time=.4); b68, b35, b812, b23 = R.beam(6, 8, 1), R.beam(3, 5, 1), R.middle(), R.beam(11, 12, 3); self.until(w("b1", "looks", d=-.1)); self.play(Create(b68), pop(N[8], 1.25), run_time=.9)
        self.until(w("b1", "into", d=-.2)); self.play(pop(N[6], 1.35), run_time=.6); n1 = R.light(6, R.base(1)); self.play(FadeIn(n1), run_time=.2); self.play(R.go(n1, R.arc(6, 8, 1), .9)); self.until(w("b2", "into", d=-.1)); fu = label("filling", *(R.at(8, R.base(1) + 1.6) + A(.72, -.08))[:2], 23, VIOLET); fu = VGroup(BackgroundRectangle(fu, color=BG, fill_opacity=.85, buff=.07), fu); self.play(FadeIn(fu, run_time=.5), R.go(n1, R.rise(8, R.base(1), R.base(1) + 1.6), .7), run_time=.7)
        self.until(w("b3", "bottle", d=-.4)); self.play(Create(b35), pop(N[5], 1.25), run_time=.5); n2 = R.light(3, R.base(1)); self.add(n2); self.play(R.go(n2, R.arc(3, 5, 1), .7), pop(N[3], 1.3)); self.play(R.go(n2, R.rise(5, R.base(1), R.base(1) + 1.6), .5))

        # ---- block 2
        self.until(w("c1", "later", d=-.3)); self.play(FadeOut(fu), m.to("att2", 1), m.to("att1", .25), R.go(n1, R.rise(8, R.base(1) + 1.6, R.base(2)), .9), R.go(n2, R.rise(5, R.base(1) + 1.6, R.base(2)), .9), run_time=.9)
        mid = R.beam(8, 11, 2); self.until(w("c1", "looks", d=-.2)); self.play(Create(mid), pop(N[11], 1.25), run_time=.9); g = n1.copy(); self.add(g); self.until(w("c1", "hand", d=-.6)); self.play(R.go(g, R.arc(8, 11, 2), 1.0))
        self.until(w("c2", "same", d=-.2)); self.play(m.to("att2", .3), run_time=.35); self.play(m.to("att2", 1), run_time=.35); self.until(w("c2", "time", d=-.2)); self.play(R.go(g, R.rise(11, R.base(2), R.base(3)), 1.0))
        # ---- block 3
        self.until(w("d1", "block", d=-.2)); self.play(m.to("attx", 1), m.to("att2", .25), run_time=.4); self.until(w("d1", "looks", d=-.1)); self.play(Create(b23), pop(N[12], 1.25), run_time=.6); self.until(w("d1", "already", d=-.4)); self.play(R.go(g, R.arc(11, 12, 3), .8)); self.play(R.go(g, R.rise(12, R.base(3), 14.2), .8), m.to("bright", 1), run_time=.8); self.play(FadeOut(g), run_time=.2)

        # ---- the whole relay, without a word
        t0 = T["e1"] - 12.7; self.until(t0); self.play(*[FadeOut(o) for o in (b68, b35, mid, b23, n1, n2, tb)], m.to("bright", 0), *[m.to(k, .3) for k in ("att1", "att2", "attx")], run_time=.6); self.add(R.bars); self.play(FadeIn(R.barnames), FadeIn(R.bars), run_time=.4)
        n1, n2 = R.light(6, 3.0), R.light(3, 3.0); self.play(FadeIn(n1), FadeIn(n2), FadeIn(b68), FadeIn(b35), run_time=.3)
        self.play(R.go(n1, [*R.rise(6, 3., R.base(1)), *R.arc(6, 8, 1), R.at(8, R.base(2))], 1.9), R.go(n2, [*R.rise(3, 3., R.base(1)), *R.arc(3, 5, 1), R.at(5, R.base(2))], 1.9), m.to("att1", .8), run_time=1.9)
        self.play(pop(n1, 1.4), pop(n2, 1.4), run_time=.5); mid = R.middle(); one = R.beam(8, 11, 2); self.play(Create(one), m.to("att2", .8), run_time=.6); self.remove(one); self.add(mid, n1, n2); g = n1.copy(); self.add(g); self.play(R.go(g, [*R.arc(8, 11, 2), R.at(11, R.base(3))], 1.3)); self.play(Create(b23), m.to("attx", .8), run_time=.35); self.play(R.go(g, [*R.arc(11, 12, 3), R.at(12, 14.3)], 1.0), m.to("bright", 1), run_time=1.0); self.play(FadeOut(g), R.full.animate.set_value(.85), run_time=.6)
        # ---- the last noun flips, and only the middle beam moves
        self.until(T["e1"] - 4.3); bo = R.last[5].copy().set_color(GOLD); self.play(FadeOut(N[11], shift=UP * .2), FadeIn(bo, shift=UP * .2), R.full.animate.set_value(.12), m.to("bright", 0), run_time=.5); self.play(R.src.animate(rate_func=smooth).set_value(5), run_time=1.1); g = n2.copy(); self.add(g); self.play(R.go(g, [*R.arc(5, 11, 2), R.at(11, R.base(3)), *R.arc(11, 12, 3), R.at(12, 14.3)], 1.6), run_time=1.6); self.play(FadeOut(g), m.to("bright", 1), R.empty.animate.set_value(.85), run_time=.5)

        # ---- what didn't change
        self.until(w("e2", "bottle", d=-.2)); e1 = label("emptying", *(R.at(5, R.base(2)) + A(-.15, -.62))[:2], 23, VIOLET); f1 = label("filling", *(R.at(8, R.base(2)) + A(.15, -.62))[:2], 23, VIOLET); back = [BackgroundRectangle(e, color=BG, fill_opacity=.8, buff=.07) for e in (e1, f1)]
        self.play(pop(n2, 1.6), FadeIn(back[0]), FadeIn(e1), run_time=.7); self.until(w("e2", "cup", d=-.2)); self.play(pop(n1, 1.6), FadeIn(back[1]), FadeIn(f1), run_time=.7); self.until(w("e2", "waiting", d=-.3)); self.play(pop(n1, 1.4), pop(n2, 1.4), run_time=.8)
        self.until(w("e3", "decides", d=-.2)); self.play(R.src.animate(rate_func=smooth).set_value(8), R.empty.animate.set_value(.12), FadeOut(bo), FadeIn(N[11]), run_time=.9); self.play(R.full.animate.set_value(.85), run_time=.5)
        self.until(w("f1", "invention", d=-.4)); self.play(tg.animate.set_color(GOLD), run_time=.4)
        self.until(w("f2", "messier", d=-.9)); rng = np.random.default_rng(12); mess = VGroup(*[R.beam(int(i), int(j), int(n), 3) for i, j, n in ((0, 5, 1), (2, 8, 1), (1, 6, 1), (3, 8, 2), (2, 6, 2), (5, 12, 2), (6, 11, 3), (3, 12, 3), (8, 12, 3), (5, 8, 3))]); self.play(LaggedStart(*[Create(b) for b in mess], lag_ratio=.12), run_time=1.3)
        self.until(END - .5); mid.update().clear_updaters(); R.bars.update().clear_updaters(); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.45); print("animations:", self.renderer.num_plays)
