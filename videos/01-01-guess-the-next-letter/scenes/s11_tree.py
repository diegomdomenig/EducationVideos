"""1.1, scene 11: the counts run out. All counts are ours (data/), the 2007 figures are cited."""
from kit import *

T = dict(a1=0.7, a2=5.0, b1=8.5, c1=13.8, c2=14.8, d1=18.2, e1=23.1, e2=24.5, f1=27.8, g1=30.0, g2=37.6, h1=44.3, h2=51.8, i1=58.9, i2=64.0, i3=68.6, j1=73.4, k1=77.4, k2=86.2, l1=91.4, l2=99.2, m1=106.2)
END = 116.1
MUSIC = [(0, .5), (12, .4), (18, .25), (22, .1), (24.4, 0), (28, 0), (30, .05), (37, .3), (44, .3), (58, .4), (73, .5), (86, .5), (99, .4), (106, .2), (113, .05)]
F, SEEN = LET["followers"], SQZ["times_seen"]; COPY = LET["memory_10_longest_copy"].strip(); R10 = LET["scores"][10]
CTX = ["", " ", " T", " TH", " THE", " THE ", " THE B", " THE BU", " THE BUT"]; N = [sum(F[c].values()) for c in CTX]
assert [N[i + 1] for i in range(1, 8)] == [SEEN[SENT[:i]] for i in range(1, 8)] == [27713, 17423, 12504, 10599, 510, 27, 3] and SEEN["THE BUTL"] == 0


def ribbon(p, q, w0, w1, color, op=1.0):
    """A tapering branch from p to q that leaves and arrives level."""
    t = np.linspace(0, 1, 26); s = smooth01(t); x = p[0] + (q[0] - p[0]) * t; y = p[1] + (q[1] - p[1]) * s
    k = 1.0 if color != GOLD else 3.2; w = (w0 + (w1 - w0) * smooth01(np.minimum(1, t * k))) / 2
    fill = ["#D9B650", GOLD] if color == GOLD else color
    return Polygon(*[[a, b + c, 0] for a, b, c in zip(x, y, w)], *[[a, b - c, 0] for a, b, c in zip(x[::-1], y[::-1], w[::-1])], stroke_width=0, fill_color=fill, fill_opacity=op).set_sheen_direction(UP)


class Tree(TimedScene, MovingCameraScene):
    def construct(self):
        cam = self.camera.frame; D = 2.75; th = lambda n: max(.022, 2.3 * (n / N[1]) ** .5); PX = [D * i for i in range(10)]; PX[0] = -1.5; nodes, offs, golds = [], [], []
        for i in range(1, 9):                                   # node i: everything read so far matches SENT[:i-1]
            c = CTX[i]; want = SENT[i - 1]; rest = sorted(((v, k) for k, v in F[c].items() if k != want), reverse=True)[:8 if i < 3 else 6]; g = VGroup(); k_ = 0
            for m, (v, ch) in enumerate(rest):
                side = 1 if m % 2 == 0 else -1; lev = m // 2; y = side * (1.15 + .62 * lev + .25 * th(N[i])); xe = PX[i] + 1.3 - .16 * lev; w = th(v)
                g.add(VGroup(ribbon([PX[i] - .05, side * max(0, th(N[i]) / 2 - w / 2) * .8, 0], [xe, y, 0], w, max(.012, w * .5), "#59627A", .75), glyph(ch, [xe + .24, y, 0], 25, "#A4ACBE")))
            offs.append(g)
        def clear(b):
            """A side branch fades before its letter reaches the source line in the corner of the picture."""
            s = 14.222 / cam.width; x, y = (b[1].get_center() - cam.get_center())[:2] * s; f = float(np.clip((np.hypot(max(0, x + 2.4), max(0, y + 3.35)) - .2) / .8, 0, 1))
            if f < 1 or getattr(b, "dimmed", False): b[0].set_fill(opacity=.75 * f); b[1].set_stroke(opacity=f) if isinstance(b[1], VMobject) and len(b[1].submobjects) == 0 else b[1].set_fill(opacity=f); b.dimmed = f < 1
        for g in offs:
            for b in g: b.add_updater(clear)
        for i in range(1, 9):
            n1 = N[i + 1] if i + 1 < 9 else 0
            if n1: golds.append(ribbon([PX[i], 0, 0], [PX[i + 1], 0, 0], th(N[i]), th(n1), GOLD).set_z_index(1))
        root = ribbon([PX[0] - 6, 0, 0], [PX[1], 0, 0], th(N[1]), th(N[1]), GOLD).set_z_index(1); cam.set(width=13).move_to([PX[1] - .6, 0, 0]); tg = ours(); tag = pinned(VGroup(Rectangle(width=tg.width + .3, height=.36, stroke_width=0, fill_color=BG, fill_opacity=.85).move_to(tg), tg), cam); f = lambda n: f"{n:,}"
        r_l = VGroup(words("everything it has read", 30, "#2B1F10", "SEMIBOLD"), words(f"{f(N[1])} words", 30, "#2B1F10", "SEMIBOLD")).arrange(DOWN, buff=.18).move_to([PX[1] - 2.9, 0, 0]).set_z_index(2)
        self.play(FadeIn(root, shift=RIGHT * .5), FadeIn(tag), run_time=.9); self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * .2) for b in offs[0]], lag_ratio=.1), run_time=1.2); self.until(T["a1"] + 2.5); self.play(FadeIn(r_l), run_time=.4)
        lit = []
        def step(i, t, rt=.8, w=None):
            """Follow letter number i (counting from 1) along its gold branch."""
            self.until(t); x = PX[i + 1]; box = front(SENT[i - 1], [x - .42, 0, 0], .72, INK).set_z_index(2); n = words(f(N[i + 1]), 36 if i < 6 else 42, GOLD, "SEMIBOLD").move_to([x - (.66 if N[i + 1] > 999 else .42), .75 if N[i + 1] > 999 else .85, 0]).set_z_index(3); mv = cam.animate.set(width=w or 9.6).move_to([x - .3, 0, 0])
            self.play(GrowFromEdge(golds[i - 1], LEFT), mv, FadeIn(box, rate_func=squish_rate_func(smooth, .5, 1)), FadeIn(n, rate_func=squish_rate_func(smooth, .6, 1)), LaggedStart(*[FadeIn(b) for b in offs[i]], lag_ratio=.05) if i < 7 else Wait(.01), run_time=rt); lit.extend([box, n])
        step(1, T["a2"] + .5, 1.1, 10.5); step(2, T["b1"] + .1, .8); step(3, T["b1"] + .95, .8); step(4, T["b1"] + 1.8, .9)
        step(5, T["c1"] - .1, .8, 8.8); step(6, T["c2"], .8, 8.2); step(7, T["d1"] - .15, .9, 7.4)
        wd = [VGroup(ribbon([PX[8] + .05, 0, 0], [PX[8] + 1.05, y, 0], .03, .016, "#8A93A8", .9), words(s_, 27, "#C9CEDA").move_to([PX[8] + 1.2, y, 0], aligned_edge=LEFT)) for s_, y in (("BUTCHER", .75), ("BUTCHERS", .3), ("BUTTON", -.75))]
        self.until(T["d1"] + 1.5); self.play(FadeIn(wd[0]), FadeIn(wd[1]), run_time=.4); self.until(T["d1"] + 2.9); self.play(FadeIn(wd[2]), run_time=.4)
        # ---- the L, in the dark
        self.until(T["e1"] - .3); lx = PX[8] + 9.5; L = front("L", [lx, 0, 0], .8, INK); self.play(cam.animate(rate_func=smooth).set(width=9).move_to([lx, 0, 0]), run_time=1.0); self.play(FadeIn(L), run_time=.35)
        self.until(T["e2"] + .05); z = words("0", 60, INK, "SEMIBOLD").move_to([lx, 1.0, 0]); self.play(FadeIn(z), run_time=.25)
        self.until(T["e2"] + 1.0); self.play(cam.animate(rate_func=linear).set(width=12.5), L.animate(rate_func=linear).set_opacity(.55), run_time=self.span(T["e2"] + 1.0, T["f1"] - T["e2"] - 1.0)); self.until(T["f1"] + .9); self.remove(*[m for m in self.mobjects if m not in (L, z, tag, cam)])

        # ---- a machine that only trusts its counts
        self.until(T["g1"] - .4); self.play(FadeOut(L), FadeOut(z), run_time=.35); cam.set(width=14.222).move_to(ORIGIN); row = tiles("THE BUTL", 2.95, .52, .58, open=7, x0=-6.4); lamp = halo(.5, .56, row[7].at, GOLD, .34, .11, 10, .1); B = Beads(-2.45); B.put(hundred(F[" THE BUT"])); xl = B.cx("L")
        self.play(FadeIn(lamp), FadeIn(row), FadeIn(B.axis), FadeIn(B.line), FadeIn(B.dots), run_time=.6); col = Rectangle(width=.4, height=3.6, stroke_width=0, fill_color=[BG, "#59627A"], fill_opacity=.75).set_sheen_direction(DOWN).move_to([xl, B.y + 1.8, 0]); zz = words("0", 34, INK, "SEMIBOLD").move_to([xl, B.y + .3, 0])
        self.until(T["g1"] + 1.6); self.play(FadeIn(col), FadeIn(zz), B.axis[11].animate.set_color(INK), run_time=.5); self.until(T["g1"] + 5.5); ch = words("chance = 0", 34, INK, "SEMIBOLD").move_to([xl + .55, -.4, 0], aligned_edge=LEFT); self.play(FadeIn(ch), run_time=.4)
        self.until(T["g2"] + .1); self.play(FadeOut(ch), FadeOut(zz), FadeOut(col), run_time=.3); H = .34; tall = bricks(60, xl, B.y + .02, .5, h=H); self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .3) for b in tall[:18]], lag_ratio=.35), run_time=1.6); fade_ = Rectangle(width=1.2, height=.0, stroke_width=0)
        self.add(tall); inf = words("∞", 96, GOLD, "SEMIBOLD").move_to([xl + 1.5, 1.0, 0]); mask = Rectangle(width=.9, height=1.6, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([xl, B.y - .86, 0]); self.add(mask, B.axis); self.play(tall.animate(rate_func=linear).shift(DOWN * H * 9), FadeIn(inf, scale=1.3), run_time=1.4)
        av = words("average surprise = ∞", 34, GOLD, "SEMIBOLD").move_to([xl + 1.0, -.6, 0], aligned_edge=LEFT); self.until(T["g2"] + 3.3); self.play(FadeIn(av), tall.animate(rate_func=linear).shift(DOWN * H * 9), run_time=1.6)

        # ---- the patch
        self.until(T["h1"] - .4); self.play(FadeOut(tall), FadeOut(inf), FadeOut(av), FadeOut(mask), run_time=.35); X = [t.at[0] for t in row]
        fr = lambda k: RoundedRectangle(width=.58 * k + .1, height=.8, corner_radius=.12, stroke_color=GOLD, stroke_width=3.5).move_to([(X[7 - k] + X[6]) / 2, 2.95, 0]); fm = fr(5); mem = words("memory 5", 28, GOLD, "SEMIBOLD").move_to([-1.6, 2.95, 0], aligned_edge=LEFT); self.play(Create(fm), FadeIn(mem), run_time=.5); self.until(T["h1"] + 1.9)
        spread = {5: F["E BUT"], 3: F["BUT"], 1: F["H"], 0: F[""]}
        for k in (4, 3, 2, 1):
            m2 = words(f"memory {k}", 28, GOLD, "SEMIBOLD").move_to([-1.6, 2.95, 0], aligned_edge=LEFT); self.play(Transform(fm, fr(k)), gone(mem), come(m2), run_time=.42); mem = m2
        self.until(T["h1"] + 4.6); cr = VGroup(*[Circle(.035, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([B.cx(c), B.y + .07, 0]) for c in AZ if c not in "CT"]); crumb = words("a crumb for every letter", 28, GOLD, "SEMIBOLD").move_to([2.3, -.8, 0]); self.play(LaggedStart(*[FadeIn(c, shift=DOWN * .8) for c in cr], lag_ratio=.05), FadeIn(crumb), run_time=1.3)
        self.until(T["h2"] + .3); self.play(FadeOut(crumb), FadeOut(fm), FadeOut(mem), run_time=.2)
        self.until(T["h2"] + .9); tl = bricks(14.27, xl, B.y + .16, .5, h=.29); self.play(Flip(row[7]), drop(tl, 1.4), run_time=1.4); v = words("14.3 bits", 40, GOLD, "SEMIBOLD").move_to([xl + .6, .9, 0], aligned_edge=LEFT); self.play(FadeIn(v), run_time=.3); self.until(T["h2"] + 3.7); w = words("about 1 chance in 20,000", 28, INK, "SEMIBOLD").move_to([xl + .6, .3, 0], aligned_edge=LEFT); assert 19000 < 2 ** 14.27 < 21000; self.play(FadeIn(w), run_time=.4)

        # ---- ten letters of memory
        self.until(T["i1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects if m is not tag and m is not cam], run_time=.4); once, never = round(100 * R10["contexts_seen_once"] / R10["contexts_seen"]), round(100 * R10["context_never_seen"]); assert (once, never) == (76, 48); PP = .36
        def hundred_(x, k, on, off): return VGroup(*[RoundedRectangle(width=.29, height=.29, corner_radius=.05, stroke_color=SLATE, stroke_width=1.2 if q >= k and off == NIGHT or q < k and on == NIGHT else 0, fill_color=on if q < k else off, fill_opacity=.95).move_to([x + (q % 10 - 4.5) * PP, 2.75 - (q // 10) * PP, 0]) for q in range(100)])
        g1 = hundred_(-3.6, 0, INK, "#59627A"); t1 = VGroup(words("ten-letter strings in the book", 25, INK, "SEMIBOLD"), words("76 of 100 occur only once", 25, GOLD, "SEMIBOLD")); [m.move_to([-3.6, -1.15 - .45 * k, 0]) for k, m in enumerate(t1)]; self.play(LaggedStart(*[FadeIn(c) for c in g1], lag_ratio=.01), FadeIn(t1[0]), run_time=.8); self.until(T["i1"] + 3.0); self.play(LaggedStart(*[c.animate.set_fill(GOLD) for c in g1[:once]], lag_ratio=.02), FadeIn(t1[1]), run_time=1.0)
        # reciting: the frame slides, and there is only ever one way on
        self.until(T["i2"] - .1); from s05_speak import line
        tx = line(COPY, -6.2, -2.75, 32, INK); n0 = 10; pos = []; k = 0; m_ = typed([COPY.replace(" ", "n")], -6.2, -2.75, 32, 0, INK, "MEDIUM")[0]; xs = [(q.get_left()[0], q.get_right()[0]) for q in m_]; let = [i for i, c in enumerate(COPY) if c != " "]; assert len(m_) == len(COPY)
        head = ValueTracker(n0); frame_ = always_redraw(lambda: (lambda h: RoundedRectangle(width=np.interp(h - 1, range(len(xs)), [b for _, b in xs]) - np.interp(h - 10, range(len(xs)), [a for a, _ in xs]) + .1, height=.62, corner_radius=.1, stroke_color=GOLD, stroke_width=3.5).move_to([(np.interp(h - 1, range(len(xs)), [b for _, b in xs]) + np.interp(h - 10, range(len(xs)), [a for a, _ in xs])) / 2, -2.61, 0]))(head.get_value()))
        rest = [(q, i) for q, i in zip(tx, let) if i >= n0]; self.play(*[FadeIn(q) for q, i in zip(tx, let) if i < n0], FadeIn(frame_), run_time=.3); rt = 3.1; span_ = len(COPY) - n0
        self.play(head.animate(rate_func=linear).set_value(len(COPY)), *[FadeIn(q, rate_func=squish_rate_func(smooth, (i - n0) / span_ * .95, (i - n0) / span_ * .95 + .05)) for q, i in rest], run_time=rt); cp = words("copied from the book, letter for letter", 24, DIM).move_to([-6.2, -3.2, 0], aligned_edge=LEFT); self.play(FadeIn(cp), run_time=.3)
        self.until(T["i3"] - .1); g2 = hundred_(3.6, 0, NIGHT, "#C9CEDA"); t2 = VGroup(words("what's in front of it, in new pages", 25, INK, "SEMIBOLD"), words("48 of 100 never seen before", 25, "#A4ACBE", "SEMIBOLD")); [m.move_to([3.6, -1.15 - .45 * k, 0]) for k, m in enumerate(t2)]; self.play(LaggedStart(*[FadeIn(c) for c in g2], lag_ratio=.005), FadeIn(t2[0]), run_time=.7); self.until(T["i3"] + 1.7); self.play(LaggedStart(*[c.animate.set_fill(NIGHT).set_stroke(SLATE, 1.2) for c in g2[::-1][:never]], lag_ratio=.02), run_time=1.1); self.play(FadeIn(t2[1]), run_time=.3)

        # ---- floor and red
        self.until(T["j1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects if m is not cam], run_time=.4); from s07_bag import hatch
        ill = illustration(); Y0, h = -2.3, 2.1; fl, rd = ValueTracker(1.25), ValueTracker(LET["scores"][5]["new_text"] - 1.25); st = always_redraw(lambda: Rectangle(width=3, height=fl.get_value() * h, stroke_color="#B4BAC8", stroke_width=2, fill_color=["#4B5162", "#8A90A0"], fill_opacity=1).set_sheen_direction(UP).move_to([0, Y0, 0], aligned_edge=DOWN)); re_ = refresh(lambda: hatch(3, rd.get_value() * h, [0, Y0 + fl.get_value() * h, 0])); a1_ = always_redraw(lambda: words("the floor", 28, INK, "SEMIBOLD").move_to([0, Y0 + fl.get_value() * h / 2, 0])); a2_ = always_redraw(lambda: words("how wrong it is", 28, WRONG, "SEMIBOLD").move_to([1.8, Y0 + (fl.get_value() + rd.get_value() / 2) * h, 0], aligned_edge=LEFT)); mm = words("memory 5", 30, INK, "SEMIBOLD").move_to([0, Y0 - .45, 0])
        dl = DashedLine([-3.2, Y0 + LET["scores"][5]["new_text"] * h, 0], [1.5, Y0 + LET["scores"][5]["new_text"] * h, 0], color=GOLD, stroke_width=2.5); dt = words("average surprise", 23, GOLD, "SEMIBOLD").move_to([-3.3, dl.get_y(), 0], aligned_edge=RIGHT); self.add(re_); self.play(FadeIn(st), FadeIn(a1_), FadeIn(a2_), FadeIn(mm), FadeIn(ill), FadeIn(dl), FadeIn(dt), run_time=.45)
        m3 = words("memory 10", 30, INK, "SEMIBOLD").move_to(mm); self.until(T["j1"] + .35); self.play(fl.animate.set_value(.8), rd.animate.set_value(LET["scores"][5]["new_text"] - .8), FadeOut(mm), FadeIn(m3), run_time=.8); self.play(rd.animate.set_value(R10["new_text"] - .8), VGroup(dl, dt).animate.shift(UP * h * (R10["new_text"] - LET["scores"][5]["new_text"])), run_time=1.1)

        # ---- whole words, five at a time
        self.until(T["k1"] - .5); self.play(*[FadeOut(m) for m in self.mobjects if m is not cam], run_time=.4); pool = "the sandwich of blue seven upon walks lamp very and Tuesday he quietly door green ran it under cold said nine river".split(); rng = np.random.default_rng(12); sx = [-5.2 + 2.6 * i for i in range(5)]; slot = VGroup(*[RoundedRectangle(width=2.35, height=.95, corner_radius=.13, stroke_color=INK, stroke_width=2.4, fill_color="#232A3B", fill_opacity=1).move_to([x, 2.1, 0]) for x in sx]); ww = [words("?", 30).move_to([x, 2.1, 0]) for x in sx]
        self.play(LaggedStart(*[FadeIn(s) for s in slot], lag_ratio=.1), *[FadeIn(w_) for w_ in ww], run_time=.6); fac = VGroup(*[words("50,000", 30, INK, "SEMIBOLD").move_to([x, 1.15, 0]) for x in sx]); xx = VGroup(*[words("×", 30, DIM).move_to([(a + b) / 2, 1.15, 0]) for a, b in zip(sx, sx[1:])])
        def reel(phrase, rt):
            nonlocal ww
            nw = [label(str(p_), x, 2.0, 29) for p_, x in zip(phrase, sx)]; self.play(*[FadeOut(o, shift=DOWN * .25, run_time=rt * .45) for o in ww], *[FadeIn(o, shift=DOWN * .25, rate_func=squish_rate_func(smooth, .45, 1)) for o in nw], run_time=rt); ww = nw
        for _ in range(4): reel(rng.choice(pool, 5, replace=False), .4)
        self.until(T["k1"] + 3.0); self.play(LaggedStart(*[FadeIn(f_) for f_ in fac], lag_ratio=.15), FadeIn(xx), run_time=1.0)
        P_ = np.column_stack([rng.uniform(-6.6, 6.6, 900), rng.uniform(-3.45, -.75, 900)]); hot = np.zeros(900, bool)
        for cx_, cy_, r_ in ((-3.9, -1.6, .55), (-.8, -2.7, .5), (2.1, -1.5, .6), (5.2, -2.5, .5)): hot |= ((P_[:, 0] - cx_) / 1.5) ** 2 + (P_[:, 1] - cy_) ** 2 < r_ ** 2 * rng.uniform(.3, 1.2, 900)
        gray, gd = [VMobject(stroke_width=0, fill_color=c_, fill_opacity=o_) for c_, o_ in (("#59627A", .8), (GOLD, 1))]; [(gd if h_ else gray).append_points(Circle(.034 if h_ else .022).move_to([*p_, 0]).points) for p_, h_ in zip(P_, hot)]; ill = illustration()
        self.until(T["k1"] + 6.0); big = words("300,000,000,000,000,000,000,000", 46, GOLD, "SEMIBOLD").move_to([0, .05, 0]); assert 2.9e23 < 50000 ** 5 < 3.3e23; self.play(LaggedStart(*[FadeIn(q_, shift=UP * .1) for q_ in big], lag_ratio=.12), FadeIn(gray), FadeIn(ill), run_time=1.7)
        self.until(T["k2"] - .1); reel("blue the nine of ran".split(), .4); self.until(T["k2"] + 1.3); self.play(FadeIn(gd), run_time=.6); reel("he quietly closed the door".split(), .5); self.until(T["k2"] + 2.8); reel("nobody was in the kitchen".split(), .5)

        # ---- two trillion words
        self.until(T["l1"] - .5); self.play(*[FadeOut(m) for m in self.mobjects if m is not cam], run_time=.4); src = cite("Brants et al. 2007"); PC = lambda s_, y, z=29, w_="SEMIBOLD": words(s_, z, PENCIL, w_).move_to([-3.4, y, 0]); hl = PC("Large Language Models", 2.35, 34); mk = highlight(hl); pg = VGroup(sheet(5.6, 6.7).move_to([-3.4, 0, 0]), PC("in Machine Translation", 1.85, 34), PC("Google, 2007", 1.25, 20, "MEDIUM"), ink_lines(4.6, 20, last=.5).move_to([-3.4, -1.2, 0])); self.play(FadeIn(pg, shift=UP * .4), FadeIn(hl, shift=UP * .4), FadeIn(src), run_time=.6)
        self.until(T["l1"] + 1.9); tr = words("2,000,000,000,000", 48, INK, "SEMIBOLD").move_to([3.1, .7, 0]); tw = words("words of web text", 30, DIM).move_to([3.1, .05, 0]); self.play(LaggedStart(*[FadeIn(q_) for q_ in tr], lag_ratio=.08), FadeIn(tw), run_time=1.0); self.until(T["l1"] + 5.3); self.add(mk, hl); self.play(swipe(mk), run_time=.8)
        self.until(T["l2"] - .3); self.play(*[FadeOut(m) for m in (pg, mk, hl, tr, tw)], run_time=.35); order = rng.permutation(100); L_ = []
        for q in range(100): p_ = [(q % 20 - 9.5) * .62, 1.95 - (q // 20) * .8, 0]; L_.append(VGroup(*[Circle(.21 * a_, stroke_width=0, fill_color=GOLD, fill_opacity=o_).move_to(p_) for a_, o_ in ((1.75, .05), (1.45, .08), (1.2, .12))], Circle(.2, stroke_color=GOLD, stroke_width=1.6, fill_color=GOLD, fill_opacity=.95).move_to(p_)))
        self.play(LaggedStart(*[FadeIn(l_) for l_ in L_], lag_ratio=.01), run_time=.9); hd = words("five-word phrases in new sentences", 28, INK, "SEMIBOLD").move_to([0, 2.95, 0]); self.play(FadeIn(hd), run_time=.3)
        self.until(T["l2"] + 3.2); self.play(LaggedStart(*[AnimationGroup(L_[q][:3].animate.set_opacity(0), L_[q][3].animate.set_fill(NIGHT).set_stroke(SLATE)) for q in order[:44]], lag_ratio=.04), run_time=1.5); ct = VGroup(words("56 in the tables", 34, GOLD, "SEMIBOLD"), words("44 not", 34, "#A4ACBE", "SEMIBOLD")).arrange(RIGHT, buff=1.2).move_to([0, -2.35, 0]); self.play(FadeIn(ct), run_time=.4); ca = words("very rare words were left out", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT); self.play(FadeIn(ca), run_time=.3)

        # ---- look back far enough
        self.until(T["m1"] - .7); self.play(*[FadeOut(m) for m in self.mobjects if m is not cam], run_time=.5); s = "THE BUT"; row = tiles(s + " ", .6, .8, .9, 7, -2.7); lamp = halo(.75, .85, row[7].at, GOLD, .36, .11, 10, .1); X = [t.at[0] for t in row]; ks = [(1, " T"[1:], 0)]; seen = [("BUT", 3, 569), ("E BUT", 5, 105), (" THE BUT", 7, 3)]; assert [sum(F[c].values()) for c, _, _ in seen] == [569, 105, 3]
        fr = lambda k: RoundedRectangle(width=.9 * k + .12, height=1.2, corner_radius=.16, stroke_color=GOLD, stroke_width=4).move_to([(X[7 - k] + X[6]) / 2, .6, 0]); fm = fr(3); num = lambda n_: words(f"seen {n_:,} times", 34, GOLD, "SEMIBOLD").move_to([0, -.75, 0]); c0 = num(569); self.play(FadeIn(lamp), FadeIn(row), FadeIn(fm), FadeIn(c0), FadeIn(ours()), run_time=.5)
        for (_, k, n_), t in zip(seen[1:], (.5, 1.4)): self.until(T["m1"] + t); c1 = num(n_); self.play(Transform(fm, fr(k)), gone(c0, .35), FadeIn(c1, rate_func=squish_rate_func(smooth, .4, 1)), run_time=.6); c0 = c1
        ex = tiles("ALL LOOKED AT ", .6, .8, .9, 14, X[0] - 14 * .9); self.until(T["m1"] + 2.4); wide = RoundedRectangle(width=30, height=1.2, corner_radius=.16, stroke_color=GOLD, stroke_width=4).move_to([X[6] + .46 - 15, .6, 0]); c1 = words("never seen", 34, INK, "SEMIBOLD").move_to([0, -.75, 0]); self.play(FadeIn(ex), run_time=.25); self.play(VGroup(lamp, row, ex).animate.shift(RIGHT * 2.6), Transform(fm, wide.shift(RIGHT * 2.6)), gone(c0, .35), FadeIn(c1, rate_func=squish_rate_func(smooth, .4, 1)), run_time=1.1)
        self.until(T["m1"] + 4.3); self.play(*[m.animate.set_opacity(.12) for m in (fm.set_fill(opacity=0),)], FadeOut(lamp), FadeOut(c1), *[t.animate.fade(.75) for t in (*row, *ex)], run_time=2.2)
        self.until(END - 1.2); self.play(*[FadeOut(m) for m in self.mobjects if m is not cam], run_time=1.1); print("animations:", self.renderer.num_plays)
