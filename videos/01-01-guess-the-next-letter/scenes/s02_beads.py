"""1.1, scene 2: a guess is a spread of a hundred beads. The spread after THE BUT is an illustration, those after TH and Q are counted."""
from kit import *

T = dict(a1=0.7, a2=2.9, b1=7.6, b2=12.0, c1=15.3, c2=21.1, c3=24.2, c4=26.5, d1=30.2, d2=33.7, e1=40.1, f1=43.4, g1=50.6, g2=55.2)
END = 59.7
MUSIC = [(0, .4), (8, .5), (24, .25), (30, .7), (45, .6), (58, .4)]


class BeadsScene(TimedScene):
    def construct(self):
        Y = 1.95; row = tiles(SENT, Y, open=7); top = Y
        # close up on the tile that matters, then back to the whole line
        z = 2.6; near = tiles(SENT, 0, .66 * z, .74 * z, open=8, x0=1.2 - 7 * .74 * z); big = halo(.62 * z, .7 * z, near[7].at, GOLD, .34 * z, .11, 14, .1 * z); self.play(FadeIn(near), run_time=.4)
        self.until(T["a1"] + 1.2); self.play(Flip(near[7], False), run_time=.6); self.play(FadeIn(big), run_time=.4); self.add(*near)
        lamp = halo(.62, .7, row[7].at, GOLD, .34, .11, 14, .1); self.until(T["a2"] + .5); self.play(ReplacementTransform(big, lamp), *[ReplacementTransform(a, b) for a, b in zip(near, row)], run_time=1.1); self.add(lamp, *row)
        rng = np.random.default_rng(5); B = Beads(-2.0)
        # several half-formed answers above the dark tile's column
        ghosts = VGroup(*[words(w, z, INK).set_opacity(o).move_to([x, y, 0]) for w, z, o, x, y in (("butter", 44, .75, -2.4, .75), ("butcher", 34, .5, 2.2, .95), ("button", 40, .65, 1.2, -.35), ("but", 28, .38, -3.6, -.55), ("butler", 36, .52, -.9, -1.35), ("butterfly", 22, .28, 3.9, -.9))])
        self.until(T["a2"] + 1.7); self.play(LaggedStart(*[FadeIn(g, scale=.7, shift=UP * .15) for g in ghosts], lag_ratio=.22), run_time=2.0)

        # ---- a hundred beads
        cloud = A([[2.3 * r * np.cos(a), .15 + 1.0 * r * np.sin(a), 0] for r, a in zip(np.sqrt(rng.uniform(size=100)), np.arange(100) * PI * (3 - 5 ** .5))])
        for d, p in zip(B.dots, cloud): d.move_to(p)
        self.until(T["b1"] - .1); self.play(FadeOut(ghosts, scale=.6), LaggedStart(*[FadeIn(d, scale=3) for d in B.dots], lag_ratio=.012), run_time=1.3)
        self.until(T["b1"] + 1.5); self.play(LaggedStart(*[FadeIn(a, shift=UP * .1) for a in B.axis], lag_ratio=.03), Create(B.line), run_time=1.0); note = illustration(); self.play(Rotate(B.dots, .5, about_point=[0, .15, 0]), run_time=self.span(T["b1"] + 2.6, T["b2"] - T["b1"] - 2.6), rate_func=smooth)
        self.until(T["b2"] + .1)
        self.play(B.to(GUESS, 2.1, .9, .012), FadeIn(note), run_time=2.1)
        def point(c, s, n, dy=.32):
            t = words(s, 24, INK, "SEMIBOLD").move_to([B.cx(c), B.y + .1 + B.D * np.ceil(n / 4) + dy, 0]); return t
        def spotlight(c): return [d for d, k in zip(B.dots, owner) if k == c]
        P = A([d.get_center() for d in B.dots]); owner = [AZ[int(round((x - B.x) / B.p)) + 13] for x in P[:, 0]]
        marks = VGroup(); prev = []
        for c, s, t in (("T", "butter, button", T["c1"] + .3), ("L", "?", T["c1"] + 2.7), ("C", "butcher", T["c1"] + 3.8), (" ", "but", T["c2"] + .3)):
            m = point(c, s, GUESS[c]); self.until(t); g = VGroup(*spotlight(c)); marks.add(m)
            self.play(FadeIn(m, shift=UP * .1), g.animate.set_fill(GOLD), *[p.animate.set_fill(INK) for p in prev], run_time=.45); prev = [g]
        self.until(T["c3"] + .1); q = Rectangle(width=.44, height=1.5, stroke_width=0, fill_color=["#59627A", BG], fill_opacity=[.6, 0]).set_sheen_direction(UP).move_to([B.cx("Q"), B.y + .75, 0]); q0 = words("0", 30, INK, "SEMIBOLD").move_to([B.cx("Q"), B.y + .35, 0])
        self.play(FadeIn(q), B.axis[AZ.index("Q")].animate.set_color(INK).scale(1.35), *[p.animate.set_fill(INK) for p in prev], run_time=.4)
        self.until(T["c3"] + 1.0); self.play(FadeIn(q0, scale=1.8), run_time=.35)

        # ---- the names
        self.until(T["d1"] - .3); ring = RoundedRectangle(width=13.1, height=3.65, corner_radius=.18, stroke_color=GOLD, stroke_width=2).move_to([0, B.y + 1.22, 0]); lift = VGroup(row, lamp)
        nm = words("probability distribution", 34, GOLD, "SEMIBOLD").move_to([0, B.y + 2.25, 0])
        self.play(FadeOut(marks), FadeOut(q), FadeOut(q0), B.axis[AZ.index("Q")].animate.set_color(DIM).scale(1 / 1.35), run_time=.4); self.play(Create(ring), VGroup(lamp, *row).animate.shift(UP * 1.15), run_time=1.0); Y = 3.1
        self.until(T["d1"] + 1.6); self.play(FadeIn(nm, shift=UP * .12), run_time=.5)
        self.until(T["d2"] - .1); box = VGroup(halo(3.6, .8, [0, 1.92, 0], INK, .3, .03), RoundedRectangle(width=3.6, height=.8, corner_radius=.16, stroke_color=INK, stroke_width=2.4, fill_color=NIGHT, fill_opacity=1).move_to([0, 1.92, 0]), words("language model", 28, INK, "SEMIBOLD").move_to([0, 1.92, 0]))
        a1, a2 = Arrow([0, Y - .5, 0], [0, 2.36, 0], buff=0, color=INK, stroke_width=4, tip_length=.17), Arrow([0, 1.5, 0], [0, 1.06, 0], buff=0, color=INK, stroke_width=4, tip_length=.17)
        self.play(FadeOut(nm), FadeIn(box, scale=.9), run_time=.5); self.until(T["d2"] + 2.4); self.play(GrowArrow(a1), run_time=.5); self.until(T["d2"] + 3.5); self.play(GrowArrow(a2), run_time=.4)
        self.play(LaggedStart(*[Indicate(d, 1.5, GOLD) for d in B.dots], lag_ratio=.006), run_time=1.4)

        # ---- change the text, and the beads move
        flat = row; cur = VGroup(lamp, *row); real = {k: hundred(LET["followers"][k]) for k in ("TH", "Q")}
        def text(s):
            r = tiles(s + " ", Y, open=len(s), x0=-len(s) * .37); return VGroup(*r, halo(.62, .7, r[-1].at, GOLD, .34, .11, 10, .1), r[-1].copy())
        src = {"TH": ours(), "Q": ours(), "ONCE UPON A TIM": illustration()}; tag = note
        for s, sp, t in (("TH", real["TH"], T["e1"] - .15), ("Q", real["Q"], T["e1"] + 1.4), ("ONCE UPON A TIM", {"E": 100}, T["f1"] + .7)):
            self.until(t); nx = text(s); n2 = src[s]
            self.play(gone(cur, .3), come(nx, .35), *([FadeOut(tag), FadeIn(n2)] if n2 is not tag else []), B.to(sp, 1.25, .8, .004), run_time=1.25); cur, tag = nx, n2

        # ---- one move, repeated: the beads write
        self.until(T["f1"] + 3.4); line = "ONCE UPON A TIME THERE WAS A"; seq = "ONCE UPON A TIM"
        for i, (add, sp) in enumerate((("E", {" ": 88, "S": 7, "Z": 5}), (" ", {"T": 62, "I": 18, "A": 12, "W": 8}), ("T", {"H": 96, "O": 4}), ("H", {"E": 94, "I": 6}))):
            seq += add; nx = text(seq[-16:]); self.play(gone(cur, .35), come(nx, .4), B.to(sp, .55, .8, .001), run_time=.6); cur = nx

        # ---- pieces of text instead of letters
        self.until(T["g1"] - .2); names = ["the", "was", "house", "a", "ing", "butler", "time", "un", "of", "dog", "said", "very", "ness", "door", "and", "blue", "ed", "night", "there", "she", "or", "tion", "cat", "by", "red", "upon", "it"]
        many = VGroup(); xs = np.linspace(-9, 9, 190); hs = .02 + 1.5 * rng.pareto(1.3, 190) * .05; hs = np.clip(hs, .02, 1.5)
        for x, h in zip(xs, hs): many.add(Rectangle(width=.055, height=h, stroke_width=0, fill_color=INK, fill_opacity=.9).move_to([x, B.y + .02 + h / 2, 0]))
        tags = VGroup(*[words(names[k], 19, DIM).rotate(PI / 2.6).move_to([-6.2 + k * .48, B.y - .42, 0]) for k in range(27)])
        ln = Line([-7.2, B.y, 0], [7.2, B.y, 0], color=SLATE, stroke_width=1.6); n3 = illustration(); keep = [box, a1, a2]
        self.play(FadeOut(B.dots, scale=.9), FadeOut(B.axis), ring.animate.set_stroke(opacity=0), Transform(B.line, ln), LaggedStart(*[GrowFromEdge(m, DOWN) for m in many], lag_ratio=.004), FadeIn(tags), run_time=1.5)
        self.until(T["g1"] + 2.0); w = text("ONCE UPON A TIME THERE"); 
        pieces = VGroup(); x = -4.1
        for s in ("once", "upon", "a", "time", "there"):
            t = words(s, 30, INK, "SEMIBOLD"); b = RoundedRectangle(width=t.width + .5, height=.76, corner_radius=.11, stroke_color=INK, stroke_width=2.4, fill_color="#232A3B", fill_opacity=1); pieces.add(VGroup(b.move_to([x + b.width / 2, Y, 0]), label(s, x + b.width / 2, Y - .09, 30))); x += b.width + .14
        pieces.move_to([0, Y, 0]); self.play(FadeOut(cur), run_time=.25); self.play(LaggedStart(*[FadeIn(p, shift=UP * .12) for p in pieces], lag_ratio=.15), run_time=1.1)
        self.until(T["g2"] + .1); B.put(hundred(LET["followers"]["TH"])); nx = text("TH"); n4 = ours()
        self.play(FadeOut(many), FadeOut(tags), FadeOut(pieces), FadeIn(nx), FadeIn(B.axis), FadeIn(B.dots, scale=1.05), *([FadeOut(tag)] if tag in self.mobjects else []), FadeIn(n4), run_time=1.1)
        self.until(END - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
