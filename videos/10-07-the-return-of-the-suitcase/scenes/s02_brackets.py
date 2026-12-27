"""10.7, scene 2: the question goes to the notes, or the notes go into a table. The numbers are worked out by hand and checked in brackets.py; the sizes are those of our small model, see FACTS.md."""
from kit import *

T = dict(a1=0.3, a2=10.9, b1=21.9, b2=35.0, c1=43.0, d1=50.0, e1=63.1, e2=73.3)
END = 82.8
MUSIC = [(0, .4), (22, .4), (43, .6), (50, .5), (61, .1), (63, .8), (73, .6)]


class Under(Canvas):
    """The formula's picture. m: a row of notes turns into one table. come: notes stream in from the left and dissolve."""
    base = dict(m=0., come=0., a=1.)
    def draw(self, g, v, t):
        m, a = v["m"], v["a"]; g.shade([(-7.2, -4), (7.2, -4), (7.2, 0), (-7.2, 0)], 0, -4, 0, 0, C["panel"], .9, 0); far = 1 - ease(0, .75, m)
        for i in range(9):
            x = (-6.1 + i * 1.525) * far; q = a * float(np.clip(1.4 - 1.5 * m, 0, 1)); k = .55 + .35 * np.sin(t * 2.2 - i * .7); y = -1.75; h = 1.0 - .4 * m; g.rect(x - .66, y - h - .12, x + .66, y + h + .12, C["panel"], q, 0, .1, C["edge"], .025, q); g.rect(x - .52, y - h, x - .06, y + h, C["teal"] * (.6 + .5 * k), q, .3, .05); g.rect(x + .06, y - h * .8, x + .52, y + h * .8, C["violet"] * (.6 + .5 * k), q, .3, .05)
        b = a * ease(.55, 1, m)
        if b > .01: s = 1.55; z = .3 + .6 * order(8, 8) + .15 * np.sin(t * 3 + 30 * order(8, 8)); g.rect(-s - .15, -1.75 - s - .15, s + .15, -1.75 + s + .15, C["dark"], b, 0, .1, C["ink"], .04, b); g.tiles(C["violet"] * z[..., None], (-s, -1.75 - s, s, -1.75 + s), .1, b, .3)


class Stream(Canvas):
    """One note after another dissolves into the same table."""
    def draw(self, g, v, t):
        s = 2.55; X, Y0 = 3.4, .1; beat = 1.15; n = int(t / beat); u = t / beat - n; hit = np.exp(-6 * u); r = lambda k: np.random.default_rng(k + 9).random((8, 8)); z = r(n) * ease(0, .35, u) + r(n - 1) * (1 - ease(0, .35, u)); g.rect(X - s - .2, Y0 - s - .2, X + s + .2, Y0 + s + .2, C["dark"], 1, 0, .14, C["ink"], .05, 1); g.tiles(C["violet"] * (.22 + .75 * z + .25 * hit)[..., None], (X - s, Y0 - s, X + s, Y0 + s), .1, 1, .3)
        for k in range(4):
            q = u + k; x = .1 - (4 - q) * 0 - 7.3 + 0; p = 1 - (k + 1 - u) / 4; x = -7.6 + 8.6 * p; a = float(np.clip((1.0 - p) * 6, 0, 1)); h = 1.25; g.rect(x - .8, Y0 - h - .15, x + .8, Y0 + h + .15, C["panel"], a, 0, .1, C["edge"], .03, a); g.rect(x - .64, Y0 - h, x - .07, Y0 + h, C["teal"], a, .3, .05); g.rect(x + .07, Y0 - h * .8, x + .64, Y0 + h * .8, C["violet"], a, .3, .05)
        w = rnd(3, 90); q = (u * 1.4 + rnd(4, 90) * .3); ok = (q > .0) & (q < 1); g.dots(.5 + (X - s - .3) * 0 + q[ok] * (1.4 + 2.6 * w[ok]), Y0 + (rnd(5, 90)[ok] - .5) * 3.6, C["violet"], (1 - q[ok]) * .9, 3, 1)


class Books(Canvas):
    """All the notes of a book as a wall that grows, and one case that doesn't. The heights are not to scale: the notes are 1,875 times as large."""
    base = dict(n=0., two=0., side=0.)
    def draw(self, g, v, t):
        rows = 15; k = v["n"] * rows
        for i in range(rows): a = float(np.clip(k - i, 0, 1)); y = -3.75 + i * .53 + .25 - v["two"] * 0; pile(g, .5, mix(6.95, 3.6, v["two"]), y, .44, t, i, a, a); b = float(np.clip(v["two"] * rows * 1.3 - i * 1.2, 0, 1)); pile(g, 3.8, 6.95, y, .44, t, i + 40, b, b)
        u = v["side"]; mini(g, -3.65 * u, mix(.15, -.45, u), mix(8.6, 5.3, u), mix(3.0, 1.9, u), t, 3, 1.)


class BracketsScene(S):
    sid, T = "s02", T
    def construct(self):
        # ---- two notes and a question
        bo, cu = card("bottle", 1, (1, 0), (0, 1), .35, 1.75), card("cup", 0, (0, 1), (1, 0), .35, -1.6); q = chips((1, 2), -5.55, .1, 1.35, ORANGE_, down=True); ql = label("question", -5.55, 1.75, 34, ORANGE_)
        e1, e2 = label("emptier", bo[3].get_x(), .5, 38, VIOLET), label("fuller", cu[3].get_x(), -2.85, 38, VIOLET); lit = lambda c: c[0].animate(rate_func=there_and_back).set_stroke(INK, 8); big = 1.24
        def size(c, e, x, y, k, was=1.):
            """Where the parts of a card go when it is k times as large, with its middle at (x, y)."""
            m, f = c[0].get_center(), k / was; P = lambda q: A(x + (q[0] - m[0]) * f, y + (q[1] - m[1]) * f); p = c.pic; X, Y, _ = P((p["x"], p["y"])); return (VGroup(c, e), f, m, A(x, y)), p.to(x=X, y=Y, w=1.95 * k, h=1.95 * k)
        def go(*moves, t): self.play(*[z for (g, f, m, to), pic in moves for z in (*[h.animate.scale(f, about_point=m).shift(to - m) for h in g], pic)], run_time=t)
        for c, e, y1 in ((bo, e1, 1.9), (cu, e2, -1.9)): (g, f, m, to), _ = size(c, e, 0, y1, big); p = c.pic; p.set(x=(p["x"] - m[0]) * f, y=y1 + (p["y"] - m[1]) * f, w=1.95 * f, h=1.95 * f); g.scale(f, about_point=m).shift(to - m)
        self.show(bo, bo.pic, cu, cu.pic, t=.35); self.on("a1", "bottle"); self.play(lit(bo), run_time=.6); self.on("a1", "emptier", d=-.2); self.show(e1, t=.3); self.on("a1", "cup"); self.play(lit(cu), run_time=.5); self.on("a1", "fuller", d=-.2); self.show(e2, t=.3); self.on("a1", "question", d=-.3); go(size(bo, e1, .35, 1.75, 1., big), size(cu, e2, .35, -1.6, 1., big), t=.5); self.show(q, ql, t=.35); self.on("a1", "mostly"); self.play(q[1].animate(rate_func=there_and_back).scale(1.18), run_time=.8); self.on("a1", "cup", 1, -.1); self.play(lit(cu), run_time=.5)
        self.on("a2", "question", d=-.2); scores = []
        for c, w, s in ((bo, "one", "1"), (cu, "two", "2")):
            f = q.copy().set_z_index(7); self.on("a2", "to" if s == "1" else "and", 1 if s == "1" else 0, -.1 if s == "1" else -.55); self.play(f.animate.move_to(c[2]).scale(.5), run_time=.45); self.play(FadeOut(f), run_time=.15); self.on("a2", w, 0, -.15); z = label(f"score {s}", c[2].get_x(), c[0].get_bottom()[1] + .22, 38, ORANGE_); scores.append(z); self.show(z, t=.25)
        self.on("a2", "take", 1, -.1); heads = VGroup(label("fuller", 5.85, 2.05, 38, VIOLET), label("emptier", 5.85, -2.15, 34, VIOLET)); r = chips((0, 0), 5.85, .1, 1.45, INK, down=True); self.show(heads, r, t=.3)
        def fly(c, new):
            nonlocal r
            f = c[3].copy().set_z_index(7); self.play(f.animate.move_to([5.85, .1, 0]).scale(.7), run_time=.4); n = chips(new, 5.85, .1, 1.45, INK, down=True); self.play(FadeOut(f), FadeOut(r), FadeIn(n), run_time=.2); r = n
        self.on("a2", "once", d=-.3); fly(bo, (0, 1)); self.on("a2", "twice", d=-.35); fly(cu, (1, 1)); fly(cu, (2, 1)); self.on("a2", "fuller"); self.play(r[0].animate(rate_func=there_and_back).scale(1.15), run_time=.6); self.on("a2", "emptier"); self.play(r[1].animate(rate_func=there_and_back).scale(1.15), run_time=.6)
        # ---- the same two notes, poured into a table
        self.until(T["b1"] - .1); self.off(*scores, r, heads, q, ql, t=.3)
        go(size(bo, e1, -3.35, 1.5, .86), size(cu, e2, -3.35, -1.5, .86), t=.7); g = Grid(((None, None), (None, None)), 3.05, -.1, 1.9); self.show(g, t=.4)
        self.on("b1", "key", d=-.1); self.play(*[c[2].animate(rate_func=there_and_back).scale(1.18) for c in (bo, cu)], run_time=.9); self.on("b1", "value", d=-.1); self.play(*[c[3].animate(rate_func=there_and_back).scale(1.18) for c in (bo, cu)], run_time=.9)
        for i, c, w, n, v in ((0, bo, "writes", 0, (0, 1)), (1, cu, "writes", 1, (1, 0))): self.on("b1", w, n, 0); f = c[3].copy().set_z_index(7); self.play(f.animate.move_to(g.rows[i]).scale(2.), run_time=.7); an, new = g.change(i, v); self.play(*an, FadeOut(f), run_time=.25); g.add(new)
        self.until(T["b2"] - .1); self.off(bo, cu, e1, e2, bo.pic, cu.pic, t=.3); self.play(g.animate.shift(LEFT * 4.6), run_time=.6); q = VGroup(chip_(1, -5.75, -.1 + 1.08, 1.6, ORANGE_), chip_(2, -5.75, -.1 - 1.08, 1.6, ORANGE_)); g.heads[2].set_opacity(0), g.heads[3].set_opacity(0); self.show(q, t=.3); ys = (.98, -1.18)
        self.on("b2", "first", d=-.1); a = chips((0, 1), 5.0, ys[0], 1.35, VIOLET); t1 = label("once", 2.6, ys[0] - .15, 44, ORANGE_); f = g.rows[0].copy(); self.play(f.animate.move_to(a).scale(.65), FadeIn(t1), run_time=.5); self.remove(f); self.add(a); self.on("b2", "second", d=-.1); b = chips((2, 0), 5.0, ys[1], 1.35, VIOLET); t2 = label("twice", 2.6, ys[1] - .15, 44, ORANGE_); f = g.rows[1].copy(); self.play(f.animate.move_to(b).scale(.65), FadeIn(t2), run_time=.5); self.play(FadeOut(f), FadeIn(b), run_time=.2)
        self.on("b2", "two", d=-.25); r = chips((2, 1), 4.75, -.1, 1.75, INK); hh = VGroup(label("fuller", 4.75 - .94, 1.15, 34, VIOLET), label("emptier", 4.75 + .94, 1.15, 34, VIOLET)); self.play(a.animate.move_to(r), b.animate.move_to(r), FadeOut(t1), FadeOut(t2), run_time=.35); self.play(FadeOut(a), FadeOut(b), FadeIn(r), FadeIn(hh), run_time=.25); self.on("b2", "without", d=-.1); e = label("the same answer", 4.75, -1.75, 38, GOLD); self.show(e, t=.3)
        # ---- the brackets
        self.until(T["c1"] - .4); u = Under(); y = 1.75; W = [label(s, x, y, 58, c) for s, x, c in (("question", -4.55, ORANGE_), ("×", -2.15, INK), ("keys", 0, TEALTEXT), ("×", 2.15, INK), ("values", 4.4, VIOLET))]; br = [label(s, x, y - .06, 104, GOLD) for s, x in (("(", -6.35), (")", 1.2))]; self.swap(u, *W, *br, t=.6)
        self.on("c1", "brackets", d=-.1); self.play(*[b.animate(rate_func=there_and_back).shift(UP * .3) for b in br], run_time=.35); self.play(br[0].animate(path_arc=-.5).set_x(-1.25), br[1].animate(path_arc=-.5).set_x(6.1), run_time=.8); self.play(u.to("m", 1), run_time=1.6); 
        self.until(T["d1"] - .3); s = Stream(); self.swap(s, t=.5); la = label("the next words", -3.2, 2.35, 38, SOFT); lb = label("always the same size", 3.4, -3.35, 38, INK); self.show(la, t=.3); self.on("d1", "same", d=-.2); self.show(lb, t=.3)
        self.on("d1", "old", d=-.2); self.off(la, t=.2); eq = label("old memory + new word", -3.3, 2.35, 38, GOLD); self.show(eq, t=.25); self.on("d1", "memory", 1, -.2); self.off(lb, t=.2); lc = label("new memory, same size", 3.4, -3.35, 38, GOLD); self.show(lc, t=.25)
        # ---- it's the suitcase
        self.until(T["e1"] - .15); b = Bag(1.1, -1.35, 10.4, 3.3, F["add_16_table"]); b.case.v["lid"].set_value(.02); b.case.fresh(); self.swap(b.case, b.rug, t=.45); self.play(b.case.to(lid=1), run_time=.6); p = packer(-5.85, -1.35, .8); wr = Line([-5.05, -1.35, 0], [-4.2, -1.35, 0], color=INK, stroke_width=6); self.show(p, wr, t=.3)
        self.on("e1", "without", d=.2); self.play(b.write(F["add_40_table"]), run_time=.9); self.play(beam(wr, t=.4)); self.on("e1", "recurrent", d=-.2); z = label("a recurrent network", 1.1, 1.05, 62, INK).set_z_index(6); self.play(FadeIn(z), b.write(F["add_200_table"]), run_time=.6); self.on("e1", "paper", d=-.2); so = src("Katharopoulos et al., 2020"); self.show(so, t=.3); self.on("e1", "transformers", d=-.35); self.off(z, t=.2); z = label("“Transformers are RNNs”", 1.1, 1.05, 60, GOLD).set_z_index(6); self.show(z, t=.3)
        # ---- how much room
        self.until(T["e2"] - .1); k = Books(); self.swap(k, t=.5); l0 = label("all suitcases", 0, 2.25, 54, SOFT); self.show(l0, t=.3); self.on("e2", "34", d=-.2); m = label("34 MB", 0, -3.0, 112, INK); self.show(m, t=.3); self.on("e2", "where", d=-.25); self.play(k.to("side", 1), l0.animate.scale(.8).move_to([-3.65, 1.25, 0]), m.animate.scale(.82).move_to([-3.65, -2.3, 0]), run_time=.45); self.play(k.to("n", 1), run_time=.5); self.on("e2", "63", d=-.1); n = plate("63 GB", 3.75, .2, 92, INK); self.show(n, t=.3); so = tag("not to scale: the notes take almost 1,900 times as much"); self.show(so, t=.3)
        self.on("e2", "second", d=-.2); self.off(n, t=.2); self.play(k.to("two", 1), run_time=1.); n = plate("126 GB", 3.75, .2, 92, INK); m2 = label("still 34 MB", -3.65, -2.75, 80, GOLD); self.off(m, t=.15); self.show(n, m2, t=.3); self.close(END, .35)
