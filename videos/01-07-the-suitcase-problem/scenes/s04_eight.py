"""1.7, scene 4: sixteen notes, eight suitcases. Then why a real one is bigger, and why this one always closes. The packing rule is computed in experiments/suitcase.py."""
from kit import *

T = dict(a1=0.4, a2=6.2, b1=13.2, b2=16.4, b3=18.7, c1=28.4, d1=34.0, d2=40.1, d3=45.4, e1=50.3, e2=57.3, e3=62.1, e4=68.5, f1=75.3, f2=78.4, f3=84.8)
END = 90.1
MUSIC = [(0, .3), (12, .5), (28, .6), (33, .1), (37, .7), (52, .4), (70, .5), (80, .3), (90, .1)]
BITS = [tuple(int(c) for c in f"{k:03b}") for k in range(8)]


def card(bits, x, y, gold=False, last=False):
    """A note with yes-or-no answers, one per line."""
    n = len(bits); h = .28 * n + .2; g = VGroup(RoundedRectangle(width=.86, height=h, corner_radius=.08, stroke_color=GOLD if gold else INK, stroke_width=3 if gold else 1.6, fill_color=NODE, fill_opacity=1))
    for k, b in enumerate(bits): g.add(label("yes" if b else "no", 0, h / 2 - .32 - .28 * k, 20, GOLD if (last and k == n - 1) or gold else INK if b else SOFT))
    return g.shift(A(x, y))


class Eight(VoiceScene):
    T, sid = T, "s04_eight"

    def construct(self):
        # ---- is it the room?
        r = rng(2); c = Case(0, -1.55, some(16, 3), 1, 10.4, 1.9); bits = VGroup(*[RoundedRectangle(width=w, height=.34, corner_radius=.07, stroke_color=SOFT, stroke_width=1.6, fill_color=NODE, fill_opacity=1) for w in r.uniform(.4, 1.1, 44)]); rows = [VGroup(*bits[k::4]).arrange(RIGHT, buff=.1) for k in range(4)]; VGroup(*rows).arrange(DOWN, buff=.13).scale_to_fit_width(12.6).move_to([0, 2.45, 0])
        cit = cite("Cho et al. 2014, page 5"); self.play(FadeIn(c, bits, cit), run_time=.45); self.on("a1", "memory", d=-.3); self.play(*[b.animate(rate_func=there_and_back).shift(DOWN * .3) for b in rows], run_time=1.2); q = label("no room?", 0, -3.5, 34, GOLD); self.play(FadeIn(q), run_time=.3)
        self.until(self.T["a2"] - .1); self.play(FadeOut(bits, q, cit), run_time=.4); self.on("a2", "exact", d=-.3); s = Case(0, -.5, [0, 0, 0], 1, 5.6, 2.3, r=.56); self.play(c.to(y=-.5, w=5.6, h=2.3), run_time=.7); self.play(FadeIn(s), run_time=.15); self.remove(c); self.on("a2", "every", d=-.2)
        for b in ((1, 0, 0), (1, 1, 0), (0, 1, 1)): self.play(s.glow(b), run_time=.35)
        # ---- eight ways to pack it
        self.on("b1", "three", d=-.2); br = VGroup(*[label(w, x, -2.65, 28, SOFT) for w, x in zip(("first", "second", "third"), (-1.95, 0, 1.95))]); self.play(FadeIn(br), s.glow((0, 0, 0)), run_time=.35); self.on("b1", "on", d=-.1); self.play(s.glow((1, 1, 1)), run_time=.35); self.on("b1", "off", d=-.1); self.play(s.glow((0, 0, 0)), run_time=.35)
        xs = [-5.6 + 1.6 * k for k in range(8)]; yc = -1.6; self.until(self.T["b2"] - .1); self.play(FadeOut(br), run_time=.15); E = [Case(0, -.5, b, 1, 1.42, .9, r=.15) for b in BITS]; self.remove(s); self.add(*E); self.play(*[e.to(x=x, y=yc) for e, x in zip(E, xs)], run_time=.9); eight = label("8 ways to pack it", 0, -3.2, 34, SOFT); self.play(FadeIn(eight), run_time=.3)
        self.on("b3", "three", d=-.3); Q = VGroup(*[pill(s, A(0, 0), INK, SOFT, 27) for s in ("Is it a question?", "Is it about money?", "Is it in the past?")]).arrange(RIGHT, buff=.35).move_to([0, 2.75, 0]); N = [card(b, x, .75).scale(1.2) for b, x in zip(BITS, xs)]; fly = [Line(A(x, .1), A(x, yc + 1.22), stroke_width=3.5, color=WIRE).set_z_index(-1) for x in xs]; self.play(LaggedStart(*[FadeIn(q, shift=DOWN * .1) for q in Q], lag_ratio=.35), Succession(Wait(.4), LaggedStart(*[AnimationGroup(FadeIn(m, shift=DOWN * .15), Create(l)) for m, l in zip(N, fly)], lag_ratio=.12, run_time=.9)), run_time=1.3); self.on("b3", "each", d=-.2); [m.save_state() for m in N]
        self.play(LaggedStart(*[AnimationGroup(beam(l), m.animate.move_to([x, yc + .1, 0]).scale(.3).set_opacity(0)) for m, l, x in zip(N, fly, xs)], lag_ratio=.14), run_time=1.8); self.on("b3", "read", d=-.2); self.play(LaggedStart(*[AnimationGroup(beam(l.copy().reverse_points()), Restore(m)) for m, l in zip(N, fly)], lag_ratio=.12), run_time=1.5)
        # ---- the fourth question
        self.until(self.T["c1"] - .1); G = sorted([(*b, d) for b in BITS for d in (0, 1)], key=lambda q: q[1:] + q[:1]); G4 = [(d, *b) for b in BITS for d in (0, 1)]; top = [card((*b, 0), x, 2.42, last=True) for b, x in zip(BITS, xs)]; bot = [card((*b, 1), x, .92, last=True) for b, x in zip(BITS, xs)]
        self.on("c1", "fourth", d=-.3); self.play(*[FadeOut(m) for m in N], *[FadeOut(l) for l in fly], Q.animate.scale(.86).arrange(RIGHT, buff=.2).move_to([-1.25, 3.52, 0]), run_time=.3); q4 = pill("Is it urgent?", A(0, 0), GOLD, GOLD, 23).next_to(Q, RIGHT, buff=.25); self.play(*[FadeIn(m, shift=UP * .1) for m in top], *[FadeIn(m, shift=DOWN * .1) for m in bot], FadeIn(q4, scale=1.2), FadeOut(eight), run_time=.5); qm = label("16 notes, 8 cases", 0, -3.2, 38, GOLD); self.on("c1", "happens", d=0); self.play(FadeIn(qm), run_time=.35)
        # note b1 b2 b3 b4 lands in the case that keeps its last three answers
        seat = lambda b: BITS.index(tuple(b[1:])); al = [((*b, 0), m) for b, m in zip(BITS, top)] + [((*b, 1), m) for b, m in zip(BITS, bot)]; gold = [(0, 1, 1, 0), (1, 1, 1, 0)]; rest = [(b, m) for b, m in al if b not in gold]; two = [(b, m) for b, m in al if b in gold]
        self.until(self.T["d1"] - .5); go = lambda b, m: m.animate(path_arc=.35 * np.sign(xs[seat(b)] - m.get_center()[0] + 1e-6)).move_to([xs[seat(b)], yc + .1, 0]).scale(.3).set_opacity(0); self.play(*[m[0].animate.set_stroke(GOLD, 4) for _, m in two], LaggedStart(*[go(b, m) for b, m in rest], lag_ratio=.07), run_time=2.6)
        self.on("d1", "share", d=-1.2); s6 = seat(gold[0]); self.play(*[go(b, m) for b, m in two], run_time=1.0); hot = RoundedRectangle(width=1.58, height=2.12, corner_radius=.12, stroke_color=GOLD, stroke_width=4).move_to([xs[s6], yc + .27, 0]); self.play(Create(hot), run_time=.35)
        self.until(self.T["d2"] - .1); self.play(*[e.to(y=-6) for k, e in enumerate(E) if k != s6], FadeOut(hot, qm, Q, q4), run_time=.5); self.remove(*[e for k, e in enumerate(E) if k != s6]); e = E[s6]; self.play(e.to(x=0, y=.0, w=5.4, h=2.3, lid=-1), run_time=.6); self.on("d2", "opens", d=-.4); self.remove(e); e = Case(0, .0, BITS[s6], -1, 5.4, 2.3, r=.56); self.add(e); self.play(e.to(lid=1, y=-.6), run_time=.5)
        g1, g2 = card(gold[0], 0, 0, True).scale(2.1).move_to([-4.9, .2, 0]), card(gold[1], 0, 0, True).scale(2.1).move_to([4.9, .2, 0]); wh = label("?", 0, 2.85, 90, GOLD); self.play(FadeIn(g1, shift=LEFT * .8), FadeIn(g2, shift=RIGHT * .8), run_time=.45); self.play(FadeIn(wh, scale=1.2), run_time=.3); df = [RoundedRectangle(width=1.4, height=.58, corner_radius=.1, stroke_color=WRONG, stroke_width=4).move_to([g[0].get_center()[0], g1[1].get_center()[1], 0]) for g in (g1, g2)]; self.on("d2", "which", d=-.1); self.play(*[Create(m) for m in df], run_time=.4)
        self.on("d3", "packing", d=-.4); a = label("lost in the packing", 0, -3.0, 36, GOLD); self.play(FadeIn(a), run_time=.35)
        # ---- a real one has a thousand
        self.until(self.T["e1"] - .3); self.out(); big = Case(0, .0, [], 1, 11.6, 2.6, r=.1); dots = VGroup(*[VMobject(stroke_width=0, fill_color=mix("#30364a", INK, v), fill_opacity=1) for v in (.12, .35, .65, 1)]); rr = rng(8)
        for i in range(12):
            for j in range(84):
                if i * 84 + j < 1000: dots[int(rr.choice(4, p=(.4, .3, .2, .1)))].append_points(Circle(.040).shift(A(-5.3 + .1277 * j, .88 - .146 * i)).points)
        th = label("1,000 numbers", 0, -2.5, 28, SOFT); ill = note(); self.play(FadeIn(big), run_time=.3); self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=.3), FadeIn(th, ill), run_time=.9); self.on("e1", "sentence", d=-.7); line = VGroup(*[RoundedRectangle(width=w, height=.15, corner_radius=.05, stroke_width=0, fill_color=GOLD, fill_opacity=1) for w in rng(2).uniform(.1, .3, 44)]).arrange(RIGHT, buff=.04); line.scale_to_fit_width(10.4).move_to([0, -2.95, 0]); fs = label("44 words", 0, -3.45, 26, GOLD); self.play(FadeIn(line, fs, shift=UP * .1), run_time=.4)
        self.on("e2", "counting", d=-.2); self.play(line.animate.scale(.42).move_to([-2.9, .073, 0]), fs.animate.shift(UP * .2), dots.animate.set_opacity(.35), run_time=1.0)
        # ---- a packing the other one can read
        self.until(self.T["e3"] - .2); self.out(ill, t=.35); c = Case(0, -.5, some(7, 21), 1, 5.4, 2.0); P1, P2 = packer(-5.2, -.5, .95), packer(5.2, -.5, .95); a1, a2 = Line(A(-4.2, -.5), A(-2.75, -.5), stroke_width=4, color=WIRE), Line(A(2.75, -.5), A(4.2, -.5), stroke_width=4, color=WIRE); n1, n2 = label("packs", -5.2, -2.1, 30, SOFT), label("has to read it", 5.2, -2.1, 30, SOFT)
        self.play(FadeIn(P1, P2, a1, a2, n1, c), run_time=.4); self.on("e3", "way", d=-.2); self.play(beam(a1), c.glow(some(7, 22)), run_time=.7); self.on("e3", "read", d=-.4); self.play(beam(a2), FadeIn(n2), run_time=.6); h = label("?", 5.2, 1.0, 76, GOLD); self.on("e3", "hadnt" if any(w == "hadnt" for w, _ in WORDS[self.sid]["e3"]) else "this", d=-.1); self.play(FadeIn(h, shift=UP * .1), run_time=.35)
        # ---- the text has no fixed size
        self.until(self.T["e4"] - .3); self.out(t=.35); c = Case(-3.6, -.5, some(9, 31), 1, 5.6, 2.0); fx = label("always this size", -3.6, -2.45, 30, SOFT); self.play(FadeIn(c, fx), run_time=.35); mk = lambda n, s, w: VGroup(*[Line([0, -k * .15 * s, 0], [w * u, -k * .15 * s, 0], stroke_width=3.4 * s, color=INK) for k, u in enumerate(rng(n).uniform(.86, 1, n))])
        t1, t2 = label("a sentence", 3.3, -3.35, 27), label("a page", 3.3, -3.35, 27); m1 = mk(2, 1.2, 3.2).move_to([3.3, 0, 0]); self.on("e4", "text", d=-.3); self.play(FadeIn(m1, t1), run_time=.35); pg = VGroup(RoundedRectangle(width=3.6, height=4.7, corner_radius=.06, stroke_color=INK, stroke_width=2, fill_color=NODE, fill_opacity=1).move_to([3.3, .1, 0]), mk(27, 1.05, 3.0).move_to([3.3, .1, 0])); self.play(FadeOut(m1, t1), FadeIn(pg, t2, scale=.9), run_time=.5)
        self.on("e4", "whatever", d=-.1); bk = VGroup(*[VGroup(RoundedRectangle(width=3.6, height=4.7, corner_radius=.06, stroke_color=INK, stroke_width=1.6, fill_color=NODE, fill_opacity=1).move_to([3.3 + .075 * k, .1 + .06 * k, 0])) for k in range(16, 0, -1)]); t3 = label("a book, a library …", 3.8, -3.35, 27, GOLD); self.bring_to_front(pg); self.play(LaggedStart(*[FadeIn(b) for b in bk[::-1]], lag_ratio=.15), FadeOut(t2), run_time=.01) if False else None
        bk.set_z_index(-1); self.play(LaggedStart(*[FadeIn(b, shift=DL * .1) for b in bk[::-1]], lag_ratio=.12), FadeOut(t2), Succession(Wait(.4), FadeIn(t3, run_time=.3)), run_time=1.6)
        # ---- where the picture misleads
        self.until(self.T["f1"] - .35); self.out(); lid = ValueTracker(.32); at, x, y, w, h = ValueTracker(0), 0, -.7, 4.4, 1.5; cloth = lambda pts, col: VMobject(stroke_color=INK, stroke_width=2, fill_color=col, fill_opacity=1).set_points_smoothly([A(x + a, y + b) for a, b in pts])
        def real():
            q = lid.get_value(); b = (q - .32) * .9; g = VGroup(case(x, y, [], q, w, h, r=.1)); g.add(cloth([(-1.9, .35), (-1.75, .98 + b), (-1.1, .86 + b), (-.7, 1.12 + b), (.0, .92 + b), (.7, 1.16 + b), (1.3, .9 + b), (1.85, 1.0 + b), (1.95, .35), (1.92, -.3), (1.2, -.46), (-1.2, -.46), (-1.92, -.3), (-1.9, .35)], "#4A4E63"), cloth([(.75, .95 + b), (1.2, 1.02 + b), (1.75, .3), (1.9, -1.0), (1.72, -1.52), (1.28, -1.45), (1.32, -.9), (1.15, .2), (.75, .95 + b)], "#8C8678"), polyline([(x + 1.33, y - 1.2), (x + 1.86, y - 1.28)], INK, 2), polyline([(x - 1.2, y + .45), (x - .95, y + .72 + b)], SOFT, 2), polyline([(x - .1, y + .42), (x + .05, y + .8 + b)], SOFT, 2), cloth([(-1.75, .5 + b), (-2.05, .45 + b), (-2.5, .1), (-2.72, -.05), (-2.6, -.28), (-2.3, -.2), (-1.95, .15), (-1.75, .5 + b)], "#6B7086")); return g.scale(1.22, about_point=A(0, -.7)).shift(RIGHT * at.get_value())
        rs = always_redraw(real); n1 = label("a real one", 0, -3.2, 28, SOFT); self.play(FadeIn(rs, n1), run_time=.4); self.on("f2", "refuses", d=-.3)
        for _ in range(2): self.play(lid.animate(rate_func=rush_into).set_value(.12), run_time=.28); self.play(lid.animate(rate_func=rush_from).set_value(.36), run_time=.3)
        kc = Case(3.55, -.7, some(8, 14), 1, 5.37, 1.83); n2 = label("the network's", 3.55, -3.2, 28, GOLD); self.on("f2", "this", d=-.55); self.play(at.animate.set_value(-3.2), n1.animate.shift(LEFT * 3.2), FadeIn(kc, n2, shift=LEFT * .8), run_time=.6); self.on("f2", "closes", d=-.3); self.play(kc.to(lid=-1), rate_func=rush_into, run_time=.4)
        self.until(self.T["f3"] - .2); rs.clear_updaters(); self.play(FadeOut(rs, n1, n2), kc.to(x=0, y=-.7, w=8.6, h=2.5), run_time=.6); self.play(kc.to(lid=1), run_time=.4)
        for k in range(2): self.play(kc.glow(np.full(8, .45) + (some(8, 60 + k) - .45) * (.5 - .35 * k)), run_time=.6)
        self.on("f3", "nothing", d=-.1); self.play(kc.to(lid=-1), run_time=.6); self.until(END - .4); self.out(t=.4); print("animations:", self.renderer.num_plays)
