"""2.2, scene 3: the first list, made from the river by a table of weights."""
from kit import *

T = dict(a1=0.4, a2=4.8, a3=13.9, b1=16.7, b2=19.9, b3=28.1, b4=30.0, c1=36.8, c2=40.3, c3=45.1, d1=53.3, d2=57.1)
END = 65.8
MUSIC = [(0, .4), (20, .5), (40, .4), (50, .7), (60, .5)]


class Query(TimedScene):
    def construct(self):
        w = cues("s03_query", T); xc, xt, top = -4.35, -2.55, 1.75; me, bo = CUP["river"][4], BOT["river"][4]; q, qb = CUP["q"][4], BOT["q"][4]
        Z, frm, to = 1.3, A(-3.95, -.05), A(-2.75, -.10); big = lambda m: m.scale(Z, about_point=frm).shift(to - frm)      # the table stands large until the plane needs the room
        t = big(tile("cup", xc, -1.55, GOLD, 28)); col = big(column(me, xc, top)); nm = big(cellnames(xc - .5, top)); ill = tag(); self.play(FadeIn(t), FadeIn(col), FadeIn(nm), FadeIn(ill), run_time=.45)
        ask = VGroup(label("What am I", 3.1, .75, 58, ORANGE), label("looking for?", 3.1, -.15, 58, ORANGE)); self.until(w("a1", "say", d=-.3)); self.play(FadeIn(ask), run_time=.45)
        W = big(table(TOY["W_Q"], xt, top, ORANGE)); wl = big(label("table of weights", xt + .1, top + .55, 23, SOFT)); self.until(w("a2", "table", d=-.3)); self.play(FadeIn(W, shift=LEFT * .2), FadeIn(wl), run_time=.5)
        out = big(pair(q, xt, -1.55, ORANGE)); wires = lambda v: VGroup(*[Line(A(xc + .37, top - k * (CH + .05)), A(xt - .58, top - k * (CH + .05)), stroke_width=3 if v[k] else 1.2, color=GOLD if v[k] else "#4A5268") for k in range(6)])
        self.until(w("a2", "weighted", d=-.3)); wr = big(wires(me)); down = big(Arrow(A(xt, -.72), A(xt, -1.28), buff=0, color=ORANGE, stroke_width=4, tip_length=.18, max_tip_length_to_length_ratio=.5)); self.play(Create(wr), FadeOut(ask), run_time=.5); self.play(GrowArrow(down), FadeIn(out), run_time=.5)
        nd = VGroup(*[Line(A(.9, .3 + d), A(2.04, .3 + d * .25), stroke_width=2.5, color=DIM) for d in (-.9, -.3, .3, .9)], Line(A(2.6, .3), A(3.6, .3), stroke_width=2.5, color=DIM), Circle(.36, stroke_color=INK, stroke_width=2.5, fill_color=PANEL, fill_opacity=1).move_to([2.3, .3, 0]), label("+", 2.3, .17, 34, INK), label("weigh, then add up", 2.3, -1.15, 24, SOFT)).scale(1.5).move_to([3.5, .3, 0])
        self.play(FadeIn(nd), run_time=.4); self.until(w("a2", "nodes", d=-.3)); self.play(pop(nd, 1.12), run_time=.7)
        self.until(w("a3", "query", d=-.3)); ql = big(label("query", xt, -2.35, 34, ORANGE)); self.play(FadeIn(ql), pop(out, 1.2), run_time=.5)

        # ---- by hand: add up the rows that are switched on
        self.until(w("b2") - .1); rule = lambda v, s, y: VGroup(cell(v, 1.4, y, 1.05, .66, size=30), Arrow(A(2.05, y), A(2.75, y), buff=0, color=DIM, stroke_width=3, tip_length=.16), label(s, 4.6, y - .12, 34, INK if v else DIM)); g0, g1 = rule(0, "row wiped out", .9), rule(1, "row kept", -.3); self.play(FadeOut(nd), FadeIn(g0), run_time=.4); self.until(w("b2", "wipes", d=-.4)); D = big(table(TOY["W_Q"], xt, top, ORANGE, lit=(1, 3))); off = [k for k in range(6) if not me[k]]; self.play(FadeOut(out), *[Transform(W[k], D[k]) for k in off], *[wr[k].animate.set_opacity(.15) for k in off], run_time=.6)
        self.until(w("b2", "keeps", d=-.5)); self.play(FadeIn(g1), pop(W[1], 1.12), pop(W[3], 1.12), run_time=.6); xs = 2.1
        self.until(w("b3") - .35); self.play(FadeOut(g0), FadeOut(g1), run_time=.3)
        G = lambda m: m.scale(1.5, about_point=A(1.5, .2)).shift(A(2.0, 0))
        self.until(w("b3", "cup", d=-.2)); r1 = G(pair((1, 2), xs, .95, ORANGE)); l1 = G(label("cup", xs - 1.35, .86, 28, SOFT)); self.play(TransformFromCopy(W[1], r1), FadeIn(l1), run_time=.5); self.until(w("b3", "late", d=-.2)); r2 = G(pair((0, 0), xs, .25, ORANGE)); l2 = G(label("late", xs - 1.35, .16, 28, SOFT)); self.play(TransformFromCopy(W[3], r2), FadeIn(l2), run_time=.5)
        self.until(w("b4", "one", d=-.15)); self.play(pop(r1, 1.2), run_time=.6); self.until(w("b4", "late", d=.1)); self.play(pop(r2, 1.2), run_time=.6)
        ln = G(Line(A(xs - .8, -.12), A(xs + .8, -.12), stroke_width=3, color=INK)); plus = G(label("+", xs - 2.1, .16, 32, INK)); r3 = G(pair((1, 2), xs, -.55, ORANGE)); self.until(w("b4", "because", d=-.3)); self.play(Create(ln), FadeIn(plus), run_time=.3); self.play(FadeIn(r3, shift=DOWN * .3), run_time=.4)

        # ---- the plane
        self.until(w("c1") - .1); P = Plane(2.15, -1.05, 1.2, (-1.6, 2.75, -1.15, 2.95)); out = pair(q, xt, -1.55, ORANGE); left = VGroup(t, col, nm, W, wl, wr, down, ql); self.play(*[FadeOut(o) for o in (r1, r2, l1, l2, ln, plus)], ReplacementTransform(r3, out), left.animate.scale(1 / Z, about_point=to).shift(frm - to), run_time=.9); self.until(w("c1", "arrows", d=-.9)); self.play(FadeIn(P.grid), FadeIn(P.axes), run_time=.5)
        self.until(w("c2", "right", d=-.2)); self.play(FadeIn(P.icons[0], shift=RIGHT * .2), run_time=.4); self.until(w("c2", "up", d=-.2)); self.play(FadeIn(P.icons[1], shift=UP * .2), run_time=.4)
        h, v, f = ValueTracker(1), ValueTracker(2), ValueTracker(0); arrow = redraw(lambda: P.q((h.get_value() * f.get_value(), v.get_value() * f.get_value()), width=9) if f.get_value() > .05 else VGroup()); self.add(arrow)
        g = VGroup(DashedLine(P.at((0, 0)), P.at((1, 0)), color=ORANGE, stroke_width=3), DashedLine(P.at((1, 0)), P.at((1, 2)), color=ORANGE, stroke_width=3)); self.until(w("c3", "one", d=-.2)); self.play(Create(g[0]), run_time=.4); self.until(w("c3", "two", d=-.3)); self.play(Create(g[1]), run_time=.4)
        self.play(f.animate.set_value(1), run_time=.6); al = label("cup's query", *(P.at((1, 2)) + A(1.15, .12))[:2], 26, ORANGE); self.play(FadeIn(al), FadeOut(g), run_time=.3)
        self.until(w("c3", "mostly", d=-.2)); say = label("mostly a cup, but a bottle would do", 2.55, -3.05, 27, INK); self.play(FadeIn(say), run_time=.4)

        # ---- the same table, another word
        self.until(w("d1", "every", d=-.3)); full = table(TOY["W_Q"], xt, top, ORANGE); self.play(FadeOut(say), Transform(W, full), run_time=.4); self.play(pop(W, 1.05), run_time=.7)
        self.until(w("d2", "different", d=-.4)); t2, c2 = tile("bottle", xc, -1.55, GOLD, 28), column(bo, xc, top); D2 = table(TOY["W_Q"], xt, top, ORANGE, lit=(0, 3)); w2 = wires(bo)
        self.play(FadeOut(t), FadeIn(t2), FadeOut(col), FadeIn(c2), FadeOut(wr), FadeIn(w2), FadeOut(W), FadeIn(D2), FadeOut(al), run_time=.6); o2 = pair(qb, xt, -1.55, ORANGE); self.play(FadeOut(out), FadeIn(o2), run_time=.3)
        ghost = P.q((1, 2), width=5, opacity=.28); self.add(ghost, arrow); self.until(w("d2", "bottled", d=-.3)); self.play(h.animate.set_value(2), v.animate.set_value(1), run_time=1.1); bl = label("bottle's query", *(P.at((2, 1)) + A(.35, .32))[:2], 26, ORANGE); self.play(FadeIn(bl), run_time=.3)
        self.until(END - .45); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); print("animations:", self.renderer.num_plays)
