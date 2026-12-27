"""1.1, scene 5: text drawn from the counts. Excerpts from one draw per memory, seed 1951 (data/samples.txt)."""
from kit import *

T = dict(a1=0.5, a2=2.8, b1=8.3, b2=12.0, c1=20.6, d1=25.0, d2=29.4)
END = 34.9
MUSIC = [(0, .4), (9, .3), (20, .4), (23, .1), (26, .9), (34, .6)]
S = {k: v["text"] for k, v in LET["samples"].items()}
LINES = [("0", S["0"][:33]), ("2", S["2"][:33]), ("3", "SHALL SUDDENTER LUXURY"), ("5", "TO OCCURRED TO ALLOW ME THAT MR FRANKLIN")]
assert LINES[2][1] in S["3"] and LINES[3][1] in S["5"] and "THERS IT DOUBLIGENT" in S["3"]


class Speak(Voice):
    SID, T = "s05", T

    def construct(self):
        # ---- draw a bead, write its letter, look again
        Y = 2.35; B = Beads(-3.05); s = "TH"; X0 = -2.6; row = VGroup(*[Tile(c, [X0 + i * 1.05, Y, 0], .95, open=True) for i, c in enumerate(s)]); lamp = halo(.88, 1.0, [X0 + 2 * 1.05, Y, 0], GOLD, .34, .11, 10, .1); nxt = Tile(" ", [X0 + 2 * 1.05, Y, 0], .95); note = ours()
        fr = RoundedRectangle(width=2.2, height=1.4, corner_radius=.13, stroke_color=GOLD, stroke_width=3.5).move_to([X0 + .525, Y, 0]); B.put(hundred(LET["followers"]["TH"]))
        self.play(FadeIn(row), FadeIn(lamp), FadeIn(nxt), FadeIn(fr), FadeIn(B.axis), FadeIn(B.line), FadeIn(B.dots), FadeIn(note), run_time=.5); rng = np.random.default_rng(1); pick = ["E", " ", "S"]; ctx = ["TH", "HE", "E "]
        times = [T["a2"] - .35, self.t("a2", "guess", 0, .12), T["a2"] + 4.55]
        for i, c in enumerate(pick):
            self.until(times[i]); own = B.of(c); d = own[int(rng.integers(len(own)))]; at = nxt.at; fast = i > 0; self.play(d.animate.set_fill(GOLD).scale(1.9), run_time=.2 if fast else .45)
            if not fast: self.on("a2", "write", d=-.2)
            t = Tile(c, at, .95, open=True); self.play(MoveAlongPath(d, ArcBetweenPoints(d.get_center(), at, angle=-.7)), run_time=.35 if fast else .55); self.remove(nxt, lamp); self.play(FadeIn(t, scale=.5), d.animate.set_opacity(0), run_time=.2)
            nxt = Tile(" ", at + RIGHT * 1.05, .95); lamp = halo(.88, 1.0, nxt.at, GOLD, .34, .11, 10, .1)
            if i < 2: self.remove(d); keep = B.dots.submobjects.index(d); B.dots[keep].become(Circle(B.r, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([B.cx(c), B.y + .1, 0])); self.play(FadeIn(lamp), FadeIn(nxt), fr.animate.shift(RIGHT * 1.05), B.to(hundred(LET["followers"][ctx[i + 1]]), .6), run_time=.6)
        self.until(T["b1"] - .25); self.clear_all(.25)

        # ---- the line being spoken is large; the ones before it wait above
        tag = ours("ours: excerpts from one draw per memory"); self.play(FadeIn(tag), run_time=.2); rows, big, XS = [], None, -6.4; GREY = "#A4ACBE"
        cap = lambda k: VGroup(words(k, 96, GOLD, "SEMIBOLD"), words("letters of memory", 46, INK, "SEMIBOLD")).arrange(RIGHT, buff=.35).move_to([XS, .35, 0], aligned_edge=LEFT)
        def mini(i, y, size=32): return VGroup(words(LINES[i][0], size + 4, GOLD, "SEMIBOLD").move_to([XS, y + .13, 0], aligned_edge=LEFT), line(LINES[i][1], XS + .75, y, size, GREY))
        def large(s_, y): m = line(s_, XS, y, 58); assert m.get_right()[0] < 6.95, (s_, m.get_right()); return m
        def write(i, s_, t0, rt):
            """The last line shrinks to its place at the top, then the new one is typed in large letters."""
            nonlocal big; self.until(t0); c = cap(LINES[i][0]); a = [come(c, .5)]
            if big: k = big[0]; r = mini(k, 3.15 - .72 * len(rows)); rows.append(r); a += [FadeOut(big[1], shift=UP * 1.2, scale=.6), come(r, .4)]
            self.play(*a, run_time=.4); m = large(s_, -1.15); self.play(LaggedStart(*[FadeIn(q, run_time=.12) for q in m], lag_ratio=1.0), run_time=rt); big = (i, VGroup(c, m)); return m
        write(0, LINES[0][1][:20], T["b1"] + .05, 2.0); write(1, "IS FOLOTIVAT TROOKE", T["b2"] - .3, 1.5); m = write(2, LINES[2][1], self.t("b2", "three", 0, -.5), .8); assert LINES[1][1].startswith("IS FOLOTIVAT TROOKE"); w = LINES[2][1]; a = len(w[:w.index("SUDDENTER")].replace(" ", ""))
        self.on("b2", "suddenter"); self.play(m[a:a + 9].animate.set_color(GOLD), run_time=.25); self.on("b2", "doubligent", d=-.2); dbl = large("DOUBLIGENT", -2.35).set_color(GOLD); self.play(LaggedStart(*[FadeIn(q) for q in dbl], lag_ratio=.3), run_time=.6); big[1].add(dbl)
        self.on("c1", "five", d=-.5); c = cap("5"); r = mini(2, 3.15 - .72 * 2); rows.append(r); self.play(come(c, .5), come(r, .4), FadeOut(big[1], shift=UP * 1.2, scale=.6), run_time=.5); lampx = halo(.8, 1.0, c[0].get_center(), GOLD, .5, .08, 10, .2); cur = Rectangle(width=.1, height=.95, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([XS + .1, -.9, 0]); self.play(FadeIn(lampx), run_time=.3)
        self.add(cur); [self.play(cur.animate(rate_func=there_and_back).set_opacity(.1), run_time=.6) for _ in range(3)]; self.until(T["d1"] - 1.0); self.play(FadeOut(lampx), FadeOut(cur), run_time=.15)
        assert LINES[3][1] == "TO OCCURRED TO ALLOW ME THAT MR FRANKLIN"; m1, m2 = large("TO OCCURRED TO ALLOW", -1.15), large("ME THAT MR FRANKLIN", -2.35); self.play(LaggedStart(*[FadeIn(q, run_time=.12) for q in (*m1, *m2)], lag_ratio=1.0), run_time=2.4)
        self.on("d1", "character"); self.play(m2[-8:].animate.set_color(GOLD), run_time=.5)
        # all four together
        Y0, DY = 2.35, 1.5; fin = VGroup(*[mini(i, Y0 - DY * i, 34 if i < 3 else 31) for i in range(4)]); [f[1].set_color(INK) for f in fin]; k = len(LINES[3][1][:-8].replace(" ", "")); fin[3][1][k:].set_color(GOLD); fin[2][1][a:a + 9].set_color(GOLD); [f[0].scale(1.5) for f in fin]; assert max(f.get_right()[0] for f in fin) < 6.9
        self.until(T["d2"] - .1); self.play(*[ReplacementTransform(r, f) for r, f in zip(rows, fin)], FadeOut(c), FadeOut(m1, shift=DOWN * .3, scale=.7), FadeOut(m2, shift=DOWN * .3, scale=.7), come(fin[3], .4), run_time=1.0); self.play(LaggedStart(*[r.animate(rate_func=there_and_back).shift(RIGHT * .15) for r in fin], lag_ratio=.25), run_time=2.0)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
