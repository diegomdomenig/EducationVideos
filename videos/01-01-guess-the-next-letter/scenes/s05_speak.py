"""1.1, scene 5: text drawn from the counts. Excerpts from one draw per memory, seed 1951 (data/samples.txt)."""
from kit import *

T = dict(a1=0.7, a2=5.8, b1=9.9, c1=15.1, d1=21.2, e1=26.1, f1=29.4, f2=31.2, g1=37.9, h1=44.0, h2=48.4, i1=53.2, j1=58.9, j2=65.2, k1=71.4)
END = 79.1
MUSIC = [(0, .4), (9, .2), (20, .4), (33, .6), (41, .1), (45, .9), (56, .5), (75, .4)]
S = {k: v["text"] for k, v in LET["samples"].items()}
LINES = [("none", S["blind"][:40]), ("0", S["0"][:41]), ("1", S["1"][:40]), ("2", S["2"][:45]), ("3", "SHALL SUDDENTER LUXURY"), ("5", "TO OCCURRED TO ALLOW ME THAT MR FRANKLIN")]
assert LINES[4][1] in S["3"] and LINES[5][1] in S["5"] and "THERS IT DOUBLIGENT" in S["3"]


def line(s, x, y, size=30, color=INK):
    """Capitals with even word spaces. One submobject per letter."""
    g = VGroup(); m = typed([s.replace(" ", "n")], x, y, size, 0, color, "MEDIUM")[0]; k = 0
    for c, q in zip(s, m):
        if c != " ": g.add(q)
    return g


class Speak(TimedScene):
    def construct(self):
        # ---- draw a bead, write its letter, look again
        Y = 1.35; B = Beads(-2.3); s = "TH"; X0 = -1.85; row = VGroup(*[Tile(c, [X0 + i * .74, Y, 0], open=True) for i, c in enumerate(s)]); lamp = halo(.62, .7, [X0 + 2 * .74, Y, 0], GOLD, .34, .11, 10, .1); nxt = Tile(" ", [X0 + 2 * .74, Y, 0]); note = ours()
        fr = RoundedRectangle(width=1.56, height=1.0, corner_radius=.13, stroke_color=GOLD, stroke_width=3.5).move_to([X0 + .37, Y, 0]); B.put(hundred(LET["followers"]["TH"]))
        self.play(FadeIn(row), FadeIn(lamp), FadeIn(nxt), FadeIn(fr), FadeIn(B.axis), FadeIn(B.line), FadeIn(B.dots), FadeIn(note), run_time=.5); rng = np.random.default_rng(1); pick = ["E", " ", "S"]; ctx = ["TH", "HE", "E "]
        times = [T["a1"] + 2.4, T["a2"] + .1, T["a2"] + 2.0]
        for i, c in enumerate(pick):
            self.until(times[i]); own = [d for d in B.dots if abs(d.get_x() - B.cx(c)) < .24]; d = own[int(rng.integers(len(own)))]; at = nxt.at
            fast = i > 0; self.play(d.animate.set_fill(GOLD).scale(2.2), run_time=.25 if fast else .45); 
            if not fast: self.until(T["a1"] + 3.75)
            t = Tile(c, at, open=True); self.play(MoveAlongPath(d, ArcBetweenPoints(d.get_center(), at, angle=-.7)), run_time=.4 if fast else .6); self.remove(nxt, lamp); self.play(FadeIn(t, scale=.5), d.animate.set_opacity(0), run_time=.2)
            nxt = Tile(" ", at + RIGHT * .74); lamp = halo(.62, .7, nxt.at, GOLD, .34, .11, 10, .1)
            if i < 2: self.remove(d); keep = B.dots.submobjects.index(d); B.dots[keep].become(Circle(.052, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([B.cx(c), B.y + .1, 0])); self.play(FadeIn(lamp), FadeIn(nxt), fr.animate.shift(RIGHT * .74), B.to(hundred(LET["followers"][ctx[i + 1]]), .75), run_time=.75)
        self.until(T["b1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4)

        # ---- the page
        Y0, DY, XL = 2.72, 1.03, -4.95; head = words("memory", 22, DIM).move_to([-5.95, 3.5, 0]); tag = ours("ours: excerpts from one draw per memory"); self.play(FadeIn(head), FadeIn(tag), run_time=.3); rows = []
        def chip(s, y): return VGroup(RoundedRectangle(width=1.25 if s == "none" else .74, height=.62, corner_radius=.12, stroke_color=GOLD, stroke_width=2.2, fill_color=NIGHT, fill_opacity=1).move_to([-5.95, y + .12, 0]), words(s, 24 if s == "none" else 30, GOLD, "SEMIBOLD").move_to([-5.95, y + .12, 0]))
        def write(i, t0, rt):
            y = Y0 - i * DY; c = chip(LINES[i][0], y); size = 30 if len(LINES[i][1]) < 50 else 25; m = line(LINES[i][1], XL, y, size); assert m.get_right()[0] < 6.8, m.get_right()
            self.until(t0); fade = [r.animate.set_opacity(.45) for r in rows[-1:]]; self.play(FadeIn(c, scale=1.2), *fade, run_time=.3); self.play(LaggedStart(*[FadeIn(q, run_time=.12) for q in m], lag_ratio=1.0), run_time=rt); rows.append(m); return m
        write(0, T["b1"] - .1, 2.6); write(1, T["c1"] - .1, 2.6); write(2, T["d1"] - .1, 2.4); write(3, T["e1"] - .1, 1.6)
        m = write(4, T["f1"] - .35, .75); w = LINES[4][1]; n = lambda a: len(w[:w.index(a)].replace(" ", "")); a = n("SUDDENTER"); glow = m[a:a + 9]; self.play(glow.animate.set_color(GOLD), run_time=.25)
        self.until(T["f2"] - .05); y = Y0 - 4 * DY; dbl = line("DOUBLIGENT", 0, y, 30, GOLD); dbl.move_to([3.2, dbl.get_y(), 0]); el = words("…", 34, INK).move_to([1.35, y + .05, 0]); self.play(FadeIn(el), LaggedStart(*[FadeIn(q) for q in dbl], lag_ratio=.3), run_time=.6); rows[-1] = VGroup(m, el, dbl)
        self.until(T["g1"] - .1); y = Y0 - 5 * DY; c = chip("5", y); lampx = halo(.74, .62, [-5.95, y + .12, 0], GOLD, .4, .1, 10, .1); self.play(FadeIn(lampx), FadeIn(c, scale=1.2), rows[-1].animate.set_opacity(.45), run_time=.5); self.until(T["h1"] - 2.0); self.play(FadeOut(lampx), run_time=.2)
        m = line(LINES[5][1], XL, y, 30); assert m.get_right()[0] < 6.8; self.play(LaggedStart(*[FadeIn(q, run_time=.12) for q in m], lag_ratio=1.0), run_time=2.9); rows.append(m)
        self.until(T["h1"] + 2.2); self.play(m[-8:].animate.set_color(GOLD), run_time=.4)
        self.until(T["i1"] - .1); self.play(LaggedStart(*[r.animate.set_opacity(1) for r in rows], lag_ratio=.25), run_time=2.0)
        self.until(T["i1"] + 2.4); self.play(LaggedStart(*[r.animate(rate_func=there_and_back).shift(RIGHT * .12) for r in rows], lag_ratio=.18), run_time=1.8)

        # ---- Shannon did this by hand
        self.until(T["j1"] - .45); self.play(*[FadeOut(q) for q in self.mobjects], run_time=.45); P = lambda s_, z, yy, wt="MEDIUM", c_=PENCIL: words(s_, z, c_, wt).move_to([0, yy, 0])
        body = ["XFOML RXKHRJFFJUJ ZLPWCFWKCYJ", "OCRO HLI RGWR NMIELWIS EU LL", "ON IE ANTSOUTINYS ARE T INCTORE ST BE", "IN NO IST LAT WHEY CRATICT FROURE BIRS"]; sm = VGroup(*[words(b, 19, PENCIL, "SEMIBOLD").move_to([0, .45 - .62 * k, 0]) for k, b in enumerate(body)])
        page = VGroup(sheet(6.2, 7.0), P("A Mathematical Theory of", 27, 2.8, "SEMIBOLD"), P("Communication", 27, 2.38, "SEMIBOLD"), P("C. E. Shannon", 20, 1.9), P("1948", 17, 1.58, c_="#6B675C"), ink_lines(5.2, 2, last=.7).move_to([0, 1.12, 0]), sm, ink_lines(5.2, 6, last=.5).move_to([0, -2.5, 0])).scale(.93).move_to([0, -8, 0]); src = cite("Shannon 1948, p. 7")
        self.play(page.animate.move_to([-3.3, 0, 0]), FadeIn(src), run_time=1.0, rate_func=rush_from); self.until(T["j1"] + 3.7)
        hl = VGroup(*[highlight(q, "#F2C94C", .8) for q in sm]); [page.add(q) for q in ()]; self.add(hl[3], sm); self.play(swipe(hl[3]), run_time=.8)
        # his method: a book, a letter, the letter after it, another page
        def leaf(seed, L1, L2):
            r_ = np.random.default_rng(seed); g = VGroup(sheet(3.9, 4.6)); xx, yy = float(r_.uniform(-.9, .9)), int(r_.integers(2, 6))
            for k in range(8): g.add(*[Line([-1.55, 1.75 - .5 * k, 0], [1.55, 1.75 - .5 * k, 0], stroke_width=5, color="#A9A392")] if k != yy else [Line([-1.55, 1.75 - .5 * k, 0], [xx - .56, 1.75 - .5 * k, 0], stroke_width=5, color="#A9A392"), Line([xx + .56, 1.75 - .5 * k, 0], [1.55, 1.75 - .5 * k, 0], stroke_width=5, color="#A9A392")])
            a = words(L1, 30, PENCIL, "BOLD").move_to([xx - .23, 1.75 - .5 * yy, 0]); b = words(L2, 30, PENCIL, "BOLD").move_to([xx + .25, 1.75 - .5 * yy, 0]); g.add(a, b); return g, a, b
        out = VGroup(); bx = 3.45; self.until(T["j2"] - .1); prev = None; lt = "BIRS"
        for k in range(4):
            g, a, b = leaf(k + 4, lt[k - 1] if k else "O", lt[k]); g.move_to([bx, .75, 0]); self.play(FadeIn(g, shift=LEFT * .8), *([FadeOut(prev, shift=LEFT * .8)] if prev else []), run_time=.2 if k else .5)
            if k == 0: self.until(T["j2"] + 1.4)
            rg = pen_circle(a.get_center(), .23, .26); self.play(Create(rg), run_time=.35 if k == 0 else .1)
            if k == 0: self.until(T["j2"] + 2.8)
            g.remove(b); fly = VGroup(b); self.play(fly.animate.set_color(INK).scale(1.7).move_to([bx - 1.2 + .8 * k, -2.45, 0]), run_time=.45 if k == 0 else .2); out.add(fly); prev = VGroup(g, rg)
            if k == 0: self.until(T["j2"] + 4.1)
        self.until(T["k1"] - .2); self.play(FadeOut(prev), FadeOut(out), run_time=.4); q = typed(["“The labor involved", "becomes enormous", "at the next stage.”"], .65, .95, 40, .85); mk = highlight(q[1]); hot = q[1].copy().set_color(PENCIL)
        for k, dt in enumerate((1.95, 3.8, 4.7)): self.until(T["k1"] + dt); self.play(FadeIn(q[k], shift=UP * .1), run_time=.4); 
        self.play(swipe(mk), FadeIn(hot), FadeOut(src), FadeIn(cite("Shannon 1948, pp. 7–8")), run_time=.6)
        self.until(END - .5); self.play(*[FadeOut(z) for z in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
