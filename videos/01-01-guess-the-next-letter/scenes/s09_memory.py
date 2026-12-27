"""1.1, scene 9: what the machine saw before the L, and what ten letters of memory do. All numbers are ours."""
from kit import *

T = dict(a1=0.5, a2=4.5, b1=12.6, c1=22.0, c2=27.6, d1=31.6, e1=37.3, e2=45.0)
END = 50.1
MUSIC = [(0, .3), (4, .3), (12.5, .5), (22, .4), (29, .1), (31.6, .6), (37.5, .5), (45, .3)]
R = LET["scores"]; NEW = [r["new_text"] for r in R]; OWN = [r["own_text_blended"] for r in R]; F = BUT["after_E_BUT"]; KW = BUT["lines"]; assert sum(F.values()) == 105 and F[" "] == 102


class Memory(Voice):
    SID, T = "s09", T

    def construct(self):
        # ---- the worst moment, seen through five letters
        Y, h = 2.75, .33; row = tiles("THE BUTL", Y, .8, .92, 8, -3.22); X = [t.at[0] for t in row]; dn = [bricks(b, x, Y - .55, .6, up=-1, h=h) for b, x in zip(OURS, X)]; note = ours("ours: five letters of memory")
        self.play(*[FadeIn(t) for t in row], FadeIn(note), LaggedStart(*[FadeIn(b, shift=DOWN * .2) for s in dn for b in s], lag_ratio=.02), run_time=1.1); self.on("a1", "worst"); self.play(Indicate(dn[7], 1.04, "#FFF3C4"), run_time=.8)
        self.until(T["a2"] - .3); lamp = halo(.76, .86, row[7].at, GOLD, .36, .11, 10, .1); self.play(*[FadeOut(s, shift=UP * .3) for s in dn], Flip(row[7], False), run_time=.45); self.play(FadeIn(lamp), run_time=.1); self.add(lamp, *row)
        fr = lambda k: RoundedRectangle(width=.92 * k + .08, height=1.16, corner_radius=.16, stroke_color=GOLD, stroke_width=4.5).move_to([X[6] - .92 * (k - 1) / 2, Y, 0]); f = fr(5); veil = VGroup(*[Rectangle(width=.9, height=1.0, stroke_width=0, fill_color=BG, fill_opacity=0).move_to(t.at) for t in row[:2]]); mem = VGroup(words("5", 54, GOLD, "SEMIBOLD"), words("letters", 26, INK, "SEMIBOLD")).arrange(RIGHT, buff=.18).move_to([5.35, Y, 0])
        # what you see, and what it sees
        BP, bs = 1.2, 1.04; r1, r2 = [tiles("THE BUT ", y, bs, BP, 7, -2.5) for y in (1.45, -1.55)]; l1, l2 = halo(.98, 1.12, r1[7].at, GOLD, .44, .11, 12, .15), halo(.98, 1.12, r2[7].at, GOLD, .44, .11, 12, .15); w1, w2 = [words(t, 50, c, "SEMIBOLD").move_to([-6.5, y, 0], aligned_edge=LEFT) for t, c, y in (("you see", INK, 1.45), ("it sees", GOLD, -1.55))]
        self.on("a2", "you", d=-.2); self.play(*[FadeOut(m) for m in (lamp, *row)], FadeIn(l1), FadeIn(r1), FadeIn(w1), run_time=.4); self.add(l1, r1); self.on("a2", "machine", d=-.2); self.play(FadeIn(l2), FadeIn(r2), FadeIn(w2), run_time=.4); self.add(l2, r2)
        bf = RoundedRectangle(width=BP * 5 + .1, height=1.52, corner_radius=.2, stroke_color=GOLD, stroke_width=6).move_to([r2[4].at[0], -1.55, 0]); self.on("a2", "five", d=-.3); self.play(Create(bf), *[t.animate.set_opacity(.1) for t in r2[:2]], run_time=.7); note5 = words("five letters", 40, GOLD, "SEMIBOLD").move_to([r2[4].at[0], -2.85, 0]); self.play(FadeIn(note5), run_time=.35)
        veil.set_fill(opacity=.85)
        # every E, space, BUT in the book: the same five letters in one column, the next letter in gold
        XC, GAP = -.55, .56; ln = []
        for k in KW:
            pre, nxt, post = k[:22], k[27], k[28:]; g = VGroup(); m = typed(["EnBUT"], 0, 0, 30, 0, INK, "BOLD")[0]; m[1].set_opacity(0); a = VGroup(m[0], *m[2:]); L_, R_ = m.get_left()[0], m.get_right()[0]; g.add(a)
            b = typed([pre], 0, 0, 26, 0, "#B4BBCB")[0]; b.shift(RIGHT * (L_ - .05 - (.15 if pre.endswith(" ") else 0) - b.get_right()[0])); g.add(b); c = VGroup(space_mark([R_ + .2, .12, 0], .95, GOLD)) if nxt == " " else typed([nxt], R_ + .06, 0, 30, 0, GOLD, "BOLD")[0]; g.add(c)
            if post.strip(): g.add(typed([post.lstrip()], c.get_right()[0] + .05 + (.14 if post.startswith(" ") else 0), 0, 26, 0, "#B4BBCB")[0])
            ln.append((g, nxt, g[0].get_center().copy()))
        p = ValueTracker(-1.5)
        def scroll():
            v = VGroup()
            for i, (g, nx, _) in enumerate(ln):
                q = i * GAP - p.get_value()
                if abs(q) > 1.6: [m.set_fill(opacity=0).set_stroke(opacity=0) for m in g]; continue          # a line that leaves in one jump must not stay behind
                y_ = .35 - q; o = float(np.clip(1 - (abs(q) / 1.6) ** 4, 0, 1)); now = g[0].get_center(); g.shift([XC - now[0], y_ - now[1], 0])
                for j, m in enumerate(g):
                    if j == 2 and nx == " ": m.set_stroke(opacity=o)
                    else: m.set_fill(opacity=o * (1, 1, 1, 1)[j])
                if o > .02: v.add(g)
            return v
        kw = VGroup(); kw.add_updater(lambda m: setattr(m, "submobjects", list(scroll()))); band = Rectangle(width=13.4, height=.56, stroke_width=0, fill_color=INK, fill_opacity=.06).move_to([0, .37, 0])
        self.on("a2", "end", d=-.5); self.play(*[FadeOut(m) for m in (l1, l2, r1, r2, w1, w2, bf, note5)], FadeIn(VGroup(lamp, *row)), FadeIn(f), FadeIn(mem), run_time=.35); self.add(veil, kw); self.play(FadeIn(band), p.animate(rate_func=linear).set_value(1.6), run_time=T["b1"] - .1 - self.renderer.time)
        B = Beads(-2.95); cnt = ValueTracker(0); num = always_redraw(lambda: words(f"{int(round(cnt.get_value()))} times", 48, INK, "SEMIBOLD").move_to([0, -2.1, 0]))
        self.add(num); self.play(FadeIn(B.axis), Create(B.line), p.animate(rate_func=smooth).set_value(104 * GAP), cnt.animate(rate_func=smooth).set_value(105), run_time=self.t("b1", "times", 0, .3) - self.renderer.time)
        share = hundred(F); B.put(share); self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 1.2) for d in B.dots], lag_ratio=.008), FadeOut(kw), FadeOut(band), run_time=1.0); self.remove(kw)
        v = words("102", 48, GOLD, "SEMIBOLD").move_to([B.cx(" ") - .2, 1.62, 0]); self.on("b1", "space"); self.play(*[d.animate.set_fill(GOLD) for d in B.of(" ")], FadeIn(v), run_time=.4)
        three = VGroup(*[words(str(F[c]), 40, INK, "SEMIBOLD").move_to([B.cx(c), B.y + .62, 0]) for c in "CT"]); self.play(FadeIn(three), run_time=.3); bt = VGroup(*[front(c, [-1.4 + .92 * k, .55, 0], .8) for k, c in enumerate("BUT ")]); stop = words("finished?", 40, GOLD, "SEMIBOLD").move_to([3.35, .55, 0]); self.on("b1", "but", 1, -.2); self.play(LaggedStart(*[FadeIn(m, shift=UP * .15) for m in bt], lag_ratio=.15), run_time=.6); self.on("b1", "finished"); self.play(FadeIn(stop), Indicate(bt[3], 1.2, GOLD), run_time=.5)

        # ---- ten letters
        self.until(T["c1"] - .2); self.play(*[FadeOut(m) for m in (B.axis, B.line, B.dots, num, v, three, bt, stop)], run_time=.35); before = tiles("...", Y, .8, .92, 3, X[0] - 3 * .92)
        self.on("c1", "further", d=-.3); self.play(Transform(f, fr(7)), veil.animate.set_fill(opacity=0), run_time=.6); low = DOWN * 1.35; self.play(VGroup(lamp, *row, f, mem, veil).animate.shift(low), run_time=.5); self.on("c1", "ten", d=-.4); big = words("5  →  10", 140, GOLD, "SEMIBOLD").move_to([0, -1.0, 0]); sub = words("letters of memory", 54, INK, "SEMIBOLD").move_to([0, -2.4, 0]); wide = RoundedRectangle(width=.92 * 10 + .08, height=1.16, corner_radius=.16, stroke_color=GOLD, stroke_width=4.5).move_to([X[6] - .92 * 9 / 2, Y, 0]); self.play(Transform(f, wide.shift(low)), FadeOut(mem), FadeIn(big, scale=1.15), FadeIn(sub), run_time=.6)

        # ---- the curve
        self.until(T["c2"] - .3); self.clear_all(.3); X0, X1, Y0, Y1 = -5.2, 5.6, -2.35, 2.55; xv = lambda k: X0 + .45 + k * (X1 - X0 - .9) / 10; yv = lambda b: Y0 + b * (Y1 - Y0) / 4.5
        rul = ruler(GOLD, "Surprise per letter (bits)", X0 - .1, Y0, yv(4), marks=("0", "1", "2", "3", "4")); base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, yv(b), 0], [X1, yv(b), 0], color=FAINT, stroke_width=1) for b in range(1, 5)])
        ks = VGroup(*[words(str(k), 28, INK, "SEMIBOLD").move_to([xv(k), Y0 - .35, 0]) for k in range(11)]); xl = words("letters of memory", 24, DIM).move_to([(X0 + X1) / 2, Y0 - .85, 0]); nt = ours(); dots = [glow_dot([xv(k), yv(b), 0], .08, GOLD) for k, b in enumerate(NEW)]; c1 = through([xv(k) for k in range(6)], [yv(b) for b in NEW[:6]], GOLD, 5)
        self.play(FadeIn(rul, shift=RIGHT * .3), Create(base), FadeIn(grid), FadeIn(ks), FadeIn(xl), FadeIn(nt), run_time=.4); self.play(Create(c1), LaggedStart(*[FadeIn(d) for d in dots[:6]], lag_ratio=.35), run_time=1.1)
        up = through([xv(5), xv(6.7), xv(8.3), xv(10)], [yv(NEW[5]), yv(2.0), yv(2.35), yv(2.75)], INK, 3.5); dw = through([xv(5), xv(6.7), xv(8.3), xv(10)], [yv(NEW[5]), yv(1.45), yv(1.15), yv(.9)], INK, 3.5); g = VGroup(DashedVMobject(dw, num_dashes=26), DashedVMobject(up, num_dashes=26)).set_opacity(.65); qs = words("?", 60, INK, "SEMIBOLD").move_to([xv(9), yv(1.72), 0])
        self.play(Create(g[0]), run_time=.6); self.play(Create(g[1]), run_time=.6); self.play(FadeIn(qs, scale=1.3), run_time=.35)
        self.until(T["d1"]); c2 = through([xv(k) for k in range(5, 11)], [yv(b) for b in NEW[5:]], GOLD, 5); self.play(gone(g, .25), gone(qs, .25), Create(c2), LaggedStart(*[FadeIn(d) for d in dots[6:]], lag_ratio=.5), run_time=1.2)
        v5 = words("1.79", 34, GOLD, "SEMIBOLD").move_to([xv(5), yv(NEW[5]) + .45, 0]); v10 = words("2.24", 34, GOLD, "SEMIBOLD").move_to([xv(10), yv(NEW[10]) + .42, 0]); cap = words("a cleverer patch would soften the climb", 19, DIM).move_to([xv(10) + .5, yv(NEW[10]) + .85, 0], aligned_edge=RIGHT); n1 = words("new pages", 28, GOLD, "SEMIBOLD").move_to([xv(7.6), yv(NEW[8]) + .36, 0]); self.play(FadeIn(v5), FadeIn(v10), FadeIn(cap), FadeIn(n1), run_time=.4)
        L = Tile("L", [1.3, 3.1, 0], .72, True); a_ = VGroup(words("14.3", 40, GOLD, "SEMIBOLD"), words("→", 36, INK), words("18.2", 52, GOLD, "SEMIBOLD"), words("bricks", 28, GOLD, "SEMIBOLD")).arrange(RIGHT, buff=.22).move_to([1.95, 3.1, 0], aligned_edge=LEFT); self.on("d1", "l", d=-.15); self.play(FadeIn(L), FadeIn(a_[0]), run_time=.35); self.on("d1", "eighteen"); self.play(FadeIn(a_[1:], shift=RIGHT * .15), run_time=.4)

        # ---- the pages it has read
        self.on("e1", "pages", d=-.2); d2 = [glow_dot([xv(k), yv(b), 0], .07, INK) for k, b in enumerate(OWN)]; w = through([xv(k) for k in range(11)], [yv(b) for b in OWN], INK, 4.5); self.play(FadeOut(L), FadeOut(a_), Create(w), LaggedStart(*[FadeIn(d) for d in d2], lag_ratio=.3), run_time=1.8); n2 = words("pages it has read", 28, INK, "SEMIBOLD").move_to([xv(5.6), yv(.33), 0]); self.play(FadeIn(n2), run_time=.3)
        self.on("e1", "less"); v = words(f"{OWN[10]:.2f}", 38, INK, "SEMIBOLD").move_to([X1 + .6, yv(OWN[10]), 0]); self.play(FadeIn(v, scale=1.2), run_time=.4)
        self.on("e1", "beats"); pb = VGroup(Rectangle(width=X1 - X0, height=yv(1.3) - yv(.6), stroke_width=0, fill_color=INK, fill_opacity=.13).move_to([(X0 + X1) / 2, (yv(.6) + yv(1.3)) / 2, 0]), words("people, Shannon 1951", 22, "#C3C9D6").move_to([X0 + .2, yv(.95), 0], aligned_edge=LEFT)); self.play(FadeIn(pb), run_time=.6)
        self.on("e2", "genius", d=-.3); self.play(Indicate(VGroup(w, *d2), 1.02, "#FFFFFF"), run_time=.8); self.on("e2", "fall"); self.play(Indicate(VGroup(c2, *dots[5:]), 1.03, "#FFF3C4"), run_time=.9)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
