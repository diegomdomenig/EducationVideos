"""1.1, scene 4: a player that only counts. All counts are ours (data/letters.json)."""
from kit import *

T = dict(a1=0.5, a2=2.1, b1=10.8, b2=12.7, b3=20.9, c1=25.4)
END = 31.0
MUSIC = [(0, .5), (9, .5), (14, .7), (24, .4), (29, .5)]
F = LET["followers"]["TH"]; TOTAL = sum(F.values()); KW = LET["pairs_TH"]


class Novel(Voice):
    SID, T = "s04", T

    def construct(self):
        # ---- the book
        bk = novel([0, 0, 0]); g = gem([.14, -.12, 0], .8); light = halo(.6, .5, [.14, -.1, 0], GOLD, 1.3, .05, 14, .4); aura = halo(3.6, 4.9, [0, 0, 0], "#7A6BB0", 1.3, .02, 14, .3)
        self.play(FadeIn(aura), FadeIn(bk, scale=.92), FadeIn(light), FadeIn(g, scale=1.4), run_time=.6); ray = VGroup(*[Line([.14 + .95 * np.cos(a), -.1 + .95 * np.sin(a), 0], [.14 + 1.5 * np.cos(a), -.1 + 1.5 * np.sin(a), 0], color="#FFF3C4", stroke_width=2.5) for a in np.arange(8) * PI / 4 + .2])
        self.on("a2", "moonstone"); self.play(ShowPassingFlash(ray, time_width=.6), light.animate(rate_func=there_and_back).scale(1.4), g.animate(rate_func=there_and_back).scale(1.18), run_time=1.2)

        # ---- pages become one ribbon, and its end is locked away
        self.on("a2", "collins"); rows = VGroup(*[typed([k.strip() + " " + KW[(i * 7 + 3) % 64].strip()], -6.6, 2.7 - i * .52, 21, 0, INK)[0] for i, k in enumerate(KW[:11])])
        for i, r in enumerate(rows): r.set_opacity(.8 - .05 * abs(i - 5)).set_x(0)
        self.play(*[FadeOut(m, scale=1.2) for m in (bk, g, light, aura)], LaggedStart(*[FadeIn(r, shift=(LEFT if i % 2 else RIGHT) * 2.5) for i, r in enumerate(rows)], lag_ratio=.05), run_time=1.3)
        W, X0, y = 12.4, -6.2, .2; body = Rectangle(width=W * .9, height=2.4, stroke_width=0, fill_color=INK, fill_opacity=.92).move_to([X0, y, 0], aligned_edge=LEFT); last = Rectangle(width=W * .1, height=2.4, stroke_width=0, fill_color=INK, fill_opacity=.92).move_to([X0 + W, y, 0], aligned_edge=RIGHT)
        num = words("1,028,225 letters and spaces", 60, INK, "SEMIBOLD").move_to([0, y + 2.1, 0]); tag = ours("ours: The Moonstone, Project Gutenberg eBook 155")
        self.play(rows.animate(rate_func=smooth).stretch(.06, 1).move_to([0, y, 0]).set_opacity(0), FadeIn(VGroup(body, last), scale=.97), run_time=.8); self.remove(rows); self.play(FadeIn(num, shift=UP * .1), FadeIn(tag), run_time=.4)
        self.on("a2", "hold"); self.play(last.animate.shift(RIGHT * .28).set_fill(GOLD), body.animate.shift(LEFT * .1), run_time=.6); lk = lock([last.get_x(), y - .02, 0], .42, BG); hid = words("held back", 44, GOLD, "SEMIBOLD").move_to([6.65, y - 1.75, 0], aligned_edge=RIGHT); rd = words("for counting", 44, INK, "SEMIBOLD").move_to([body.get_x(), y - 1.75, 0]); self.play(FadeIn(lk, scale=1.6), FadeIn(hid), FadeIn(rd), run_time=.5)
        self.on("a2", "mystery", d=-.3); gm = gem([last.get_x(), y + .72, 0], .34); self.play(FadeIn(gm, scale=2), Wiggle(lk, scale_value=1.25), run_time=.9)

        # ---- it counts: a concordance, every TH in the same place, the letter after it in gold
        self.until(T["b1"] - .35); self.clear_all(.35); X = -1.35; GAP = .56; ln, note = [], ours(); p = ValueTracker(-2.2)
        for i, k in enumerate(KW):
            pre, nxt, post = k[6:26], k[28], k[29:49]; g_ = VGroup(); a = label("TH", 0, 0, 34, INK, "BOLD"); L_, R_ = a.get_left()[0], a.get_right()[0]; g_.add(a)
            b = typed([pre], 0, 0, 27, 0, "#B4BBCB")[0]; b.shift(RIGHT * (L_ - .07 - (.16 if pre.endswith(" ") else 0) - b.get_right()[0])); g_.add(b)
            c = VGroup(space_mark([R_ + .2, .12, 0], .95, GOLD)) if nxt == " " else typed([nxt], R_ + .06, 0, 34, 0, GOLD, "BOLD")[0]; g_.add(c); d = typed([post.lstrip()], c.get_right()[0] + .04 + (.14 if post.startswith(" ") else 0), 0, 27, 0, "#B4BBCB")[0]; g_.add(d); ln.append((g_, nxt))
        B = Beads(-3.0); shown = ValueTracker(0); hmax = 64 / 4 * B.D
        bars = always_redraw(lambda: VGroup(*[Rectangle(width=.44, height=max(.012, hmax * v / F["E"] * shown.get_value()), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([B.cx(c), B.y + .02, 0], aligned_edge=DOWN) for c, v in F.items()]))
        def place(m):
            g_, i = m; y_ = 2.3 - (i * GAP - p.get_value()); g_.move_to(ORIGIN); a = g_[0].get_center(); g_.shift([X - a[0], y_ - a[1], 0]); f = np.clip(1 - (abs(y_ - 2.35) / 1.4) ** 6, 0, 1); [q.set_fill(opacity=f * o) for j_, (q, o) in enumerate(zip(g_, (1, 1, 1, 1))) if not (j_ == 2 and ln[i][1] == " ")]
            if ln[i][1] == " ": g_[2].set_stroke(opacity=f)
            return f > .02
        def scroll():
            v = VGroup()
            for i, (g_, _) in enumerate(ln):
                if abs(i * GAP - p.get_value()) < 1.7 and place((g_, i)): v.add(g_)
                else: [q.set_fill(opacity=0).set_stroke(opacity=0) for q in g_]          # a line that leaves in one jump must not stay behind
            return v
        kw = VGroup(); kw.add_updater(lambda m: setattr(m, "submobjects", list(scroll()))); band = Rectangle(width=13.4, height=.56, stroke_width=0, fill_color=INK, fill_opacity=.06).move_to([0, 2.3, 0])
        hits = always_redraw(lambda: words(f"{int(round(TOTAL * shown.get_value())):,}", 72, INK, "SEMIBOLD").move_to([1.6, -.55, 0])); lab = words("times “TH”", 36, DIM).move_to([1.6, -1.35, 0])
        self.add(kw); self.play(p.animate(rate_func=rush_from).set_value(0), FadeIn(band), FadeIn(B.axis), Create(B.line), FadeIn(note), run_time=.9); self.add(bars); self.play(p.animate(rate_func=linear).set_value(GAP), run_time=max(.3, self.t("b2", "h", 0, .15) - self.renderer.time))
        self.on("b2", "h", 0, .2); self.play(FadeIn(hits), FadeIn(lab), run_time=.2); n = self.t("b2", "next") + .4 - self.renderer.time; sparks = []
        ease = lambda t: t ** 2.2
        for s_ in range(26):
            i = int(ease((s_ + .5) / 26) * 56) + 1; c = ln[i][1]; sparks.append(Succession(Wait(n * (s_ + .5) / 26 * .93), MoveAlongPath(Circle(.06, stroke_width=0, fill_color=GOLD, fill_opacity=1), ArcBetweenPoints([X + .45, 2.25, 0], [B.cx(c), B.y + .1, 0], angle=.5 * np.sign(B.cx(c) - X)), run_time=.45, rate_func=rush_into)))
        dots = [s.animations[1].mobject for s in sparks]; [d.set_opacity(0) for d in dots]
        for s, d in zip(sparks, dots): s.animations[1] = MoveAlongPath(d.set_opacity(1), s.animations[1].path, run_time=.45, rate_func=rush_into)
        self.play(p.animate(rate_func=lambda t: ease(t) + (1 - ease(t)) / 57).set_value(57 * GAP), shown.animate(rate_func=lambda t: t ** 1.6).set_value(1), *sparks, run_time=n); self.remove(*dots)
        # ---- a hundred beads
        self.on("b3", "hundred", d=-.5); share = hundred(F); B.put(share); self.play(FadeOut(bars), FadeOut(hits), FadeOut(lab), LaggedStart(*[FadeIn(d, scale=2) for d in B.dots], lag_ratio=.004), run_time=.9)
        self.on("b3", "sixty-four", d=.2); v = words(str(share["E"]), 96, GOLD, "SEMIBOLD").move_to([B.cx("E") + 1.45, B.y + 2.6, 0]); self.play(*[d.animate.set_fill(GOLD) for d in B.of("E")], FadeIn(v, scale=1.4), run_time=.45)

        # ---- memory
        self.until(T["c1"] - .4); self.clear_all(.35); s = "STORMING OF THE"; Y = 1.6; r = tiles(s + " ", Y, .76, .84, open=len(s)); lamp = halo(.72, .82, r[-1].at, GOLD, .3, .11, 10, .1)
        def frame(k): return RoundedRectangle(width=.84 * k + .1, height=1.2, corner_radius=.12, stroke_color=GOLD, stroke_width=4.5).move_to([r[len(s) - 1].at[0] - .84 * (k - 1) / 2, Y, 0])
        veil = VGroup(*[Rectangle(width=.84, height=.98, stroke_width=0, fill_color=BG, fill_opacity=.0).move_to(t.at) for t in r[:len(s)]]); self.play(FadeIn(lamp), *[FadeIn(t) for t in r], run_time=.4); self.add(r[-1], veil)
        fr = frame(1); self.play(Create(fr), *[v_.animate.set_fill(opacity=.72) for v_ in veil[:-1]], run_time=.4); n0 = None; t0, t1 = self.t("c1", "many"), self.t("c1", "at"); num = lambda k: words(str(k), 170, GOLD, "SEMIBOLD").move_to([0, -.75, 0])
        n0 = num(1); self.play(FadeIn(n0), run_time=.2)
        for j, k in enumerate((2, 3, 4, 5)): self.until(t0 + (t1 - t0) * j / 4); n1 = num(k); self.play(Transform(fr, frame(k)), veil[len(s) - k].animate.set_fill(opacity=0), gone(n0), come(n1), run_time=.32); n0 = n1
        self.on("c1", "memory", d=-.2); self.play(FadeIn(words("letters of memory", 72, INK, "SEMIBOLD").move_to([0, -2.4, 0]), shift=UP * .12), run_time=.4)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
