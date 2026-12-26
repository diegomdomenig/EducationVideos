"""1.1, scene 4: a player that only counts. All counts are ours (data/letters.json)."""
from kit import *

T = dict(a1=0.7, a2=5.4, b1=12.2, b2=17.7, c1=22.1, d1=26.2, d2=32.8, e1=36.7, f1=42.3, f2=46.8)
END = 53.0
MUSIC = [(0, .5), (10, .6), (20, .3), (26, .7), (38, .5), (50, .4)]
F = LET["followers"]["TH"]; TOTAL = sum(F.values()); KW = LET["pairs_TH"]


def gem(at, s=1.0):
    """A cut diamond, facet by facet."""
    top = [(-.55, .32), (-.28, .55), (.28, .55), (.55, .32)]; mid = [(-.85, .1), (-.33, .1), (.33, .1), (.85, .1)]; tip = (0, -.85); P = lambda p: [at[0] + p[0] * s, at[1] + p[1] * s, 0]; g = VGroup()
    for pts, c in (((top[1], top[2], mid[2], mid[1]), "#FFF6D2"), ((top[0], top[1], mid[1]), "#F2D67A"), ((top[2], top[3], mid[2]), "#E2BE5C"), ((top[0], mid[0], mid[1]), "#D9B457"), ((top[3], mid[3], mid[2]), "#B98F38"), ((mid[0], mid[1], tip), "#F0D27A"), ((mid[1], mid[2], tip), "#FFEFB4"), ((mid[2], mid[3], tip), "#C79E45")):
        g.add(Polygon(*[P(p) for p in pts], stroke_color="#FFF8DE", stroke_width=1, fill_color=c, fill_opacity=.95))
    return g


def novel(at, w=3.5, h=4.9):
    x, y = at[0], at[1]
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.1, stroke_width=0, fill_color="#CFC7B4", fill_opacity=1).move_to([x + .14, y - .12, 0]), *[Line([x - w / 2 + .3, y - h / 2 - .02 - .022 * k, 0], [x + w / 2 + .1, y - h / 2 - .02 - .022 * k, 0], stroke_width=.8, color="#8D8675") for k in range(4)],
                  RoundedRectangle(width=w, height=h, corner_radius=.1, stroke_color="#58506E", stroke_width=2, fill_color=["#1E1A2C", "#38304F"], fill_opacity=1).set_sheen_direction(UR).move_to(at), Line([x - w / 2 + .28, y - h / 2, 0], [x - w / 2 + .28, y + h / 2, 0], color="#15121F", stroke_width=4),
                  RoundedRectangle(width=w - .75, height=h - .5, corner_radius=.08, stroke_color="#A98C4A", stroke_width=1.6).move_to([x + .14, y, 0]), words("The", 26, "#E8CE86", "SEMIBOLD").move_to([x + .14, y + 1.62, 0]), words("Moonstone", 33, "#E8CE86", "SEMIBOLD").move_to([x + .14, y + 1.15, 0]), words("Wilkie Collins", 21, "#C5AE73").move_to([x + .14, y - 1.55, 0]), words("1868", 19, "#9B8857").move_to([x + .14, y - 1.92, 0]))


def lock(at, s=.3, color=GOLD):
    x, y = at[0], at[1]; return VGroup(Arc(s * .62, 0, PI, color=color, stroke_width=4).move_to([x, y + s * .72, 0]), RoundedRectangle(width=s * 1.9, height=s * 1.45, corner_radius=.05, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y - s * .3, 0]), Circle(s * .2, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([x, y - s * .28, 0]))


class Novel(TimedScene):
    def construct(self):
        # ---- the book
        bk = novel([0, 0, 0]); g = gem([.14, -.12, 0], .8); light = halo(.6, .5, [.14, -.1, 0], GOLD, 1.3, .05, 14, .4); aura = halo(3.6, 4.9, [0, 0, 0], "#7A6BB0", 1.3, .02, 14, .3)
        E0 = Beads(-1.2); q0 = VGroup(halo(.95, 1.05, [0, 1.6, 0], GOLD, .4, .09, 10, .12), Tile("?", [0, 1.6, 0], 1.0)); even = {c: 4 if i < 19 else 3 for i, c in enumerate(AZ)}; E0.put(even); ask = VGroup(q0, E0.axis, E0.line, E0.dots); self.play(FadeIn(ask), run_time=.4); self.until(T["a1"] + 3.3); self.play(gone(ask), come(aura, .35), come(bk, .35, scale=.92), run_time=.8); self.play(FadeIn(light), FadeIn(g, scale=1.5), run_time=.6)
        self.until(T["a2"] + 3.4); ray = VGroup(*[Line([.14 + .95 * np.cos(a), -.1 + .95 * np.sin(a), 0], [.14 + 1.5 * np.cos(a), -.1 + 1.5 * np.sin(a), 0], color="#FFF3C4", stroke_width=2.5) for a in np.arange(8) * PI / 4 + .2])
        self.play(ShowPassingFlash(ray, time_width=.6), light.animate(rate_func=there_and_back).scale(1.4), Indicate(g, 1.12, "#FFF9E4"), run_time=1.3)

        # ---- pages become one ribbon of capitals
        self.until(T["b1"] - .1); rows = VGroup(*[typed([k.strip() + " " + KW[(i * 7 + 3) % 64].strip()], -6.6, 2.7 - i * .52, 21, 0, INK)[0] for i, k in enumerate(KW[:11])])
        for i, r in enumerate(rows): r.set_opacity(.8 - .05 * abs(i - 5)).set_x(0)
        self.play(*[FadeOut(m, scale=1.2) for m in (bk, g, light, aura)], run_time=.4); self.play(LaggedStart(*[FadeIn(r, shift=(LEFT if i % 2 else RIGHT) * 2.5) for i, r in enumerate(rows)], lag_ratio=.06), run_time=1.4)
        self.play(*[r.animate(rate_func=linear).shift((RIGHT if i % 2 else LEFT) * .5) for i, r in enumerate(rows)], run_time=1.5)
        W, X0, y = 12.4, -6.2, .35; body = Rectangle(width=W * .9, height=.72, stroke_width=0, fill_color=INK, fill_opacity=.92).move_to([X0, y, 0], aligned_edge=LEFT); last = Rectangle(width=W * .1, height=.72, stroke_width=0, fill_color=INK, fill_opacity=.92).move_to([X0 + W, y, 0], aligned_edge=RIGHT)
        num = words("1,028,225 letters and spaces", 32, INK, "SEMIBOLD").move_to([0, y + .95, 0]); tag = ours("ours: The Moonstone, Project Gutenberg eBook 155")
        self.play(rows.animate(rate_func=smooth).stretch(.06, 1).move_to([0, y, 0]).set_opacity(0), FadeIn(VGroup(body, last), scale=.97), run_time=.8); self.remove(rows); self.play(FadeIn(num, shift=UP * .1), FadeIn(tag), run_time=.4)
        self.until(T["b2"] + .2); self.play(last.animate.shift(RIGHT * .28 + DOWN * .0).set_fill(GOLD), body.animate.shift(LEFT * .1), run_time=.6); lk = lock([last.get_x(), y - .02, 0], .24, BG); hid = words("hidden", 26, GOLD, "SEMIBOLD").move_to([last.get_x(), y - .75, 0]); rd = words("for counting", 26, INK, "SEMIBOLD").move_to([body.get_x(), y - .75, 0]); self.play(FadeIn(lk, scale=1.6), FadeIn(hid), FadeIn(rd), run_time=.5)

        # ---- it counts
        self.until(T["c1"] - .3); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); cnt = words("It counts.", 60, INK, "SEMIBOLD"); th = VGroup(Tile("T", [-.62, 1.0, 0], 1.0, True), Tile("H", [.5, 1.0, 0], 1.0, True), Tile("?", [1.62, 1.0, 0], 1.0)); VGroup(*th).shift(LEFT * .5); 
        tally = VGroup(*[Line([k * .16, 0, 0], [k * .16 + .04, .62, 0], color=INK, stroke_width=4) for k in range(4)], Line([-.14, .1, 0], [.62, .54, 0], color=INK, stroke_width=4)); tl = VGroup(*[tally.copy().shift(RIGHT * 1.15 * k) for k in range(16)])
        for k, q in enumerate(tl): q.scale(1.7, about_point=ORIGIN).move_to([-.55 + 1.95 * (k % 4), 2.3 - 1.53 * (k // 4), 0])
        src = VGroup(novel([0, 0, 0]), gem([.14, -.12, 0], .8)).scale(1.12).move_to([-4.3, 0, 0]); self.play(FadeIn(src, shift=RIGHT * .3), run_time=.4)
        self.play(LaggedStart(*[Create(l) for t_ in tl for l in t_], lag_ratio=.12), run_time=self.span(T["c1"] + .15, T["d1"] - T["c1"] - .6)); self.until(T["d1"] - .25); self.play(FadeOut(tl), FadeOut(src), run_time=.25)
        X = -1.35; GAP = .56; ln, note = [], ours(); p = ValueTracker(-7.5); live = VGroup()
        # a concordance: every TH in the same place, the letter after it in gold
        for i, k in enumerate(KW):
            pre, nxt, post = k[4:26], k[28], k[29:49]; g_ = VGroup(); a = label("TH", 0, 0, 30, INK, "BOLD"); L_, R_ = a.get_left()[0], a.get_right()[0]; g_.add(a)
            b = typed([pre], 0, 0, 24, 0, DIM)[0]; b.shift(RIGHT * (L_ - .07 - (.16 if pre.endswith(" ") else 0) - b.get_right()[0])); g_.add(b)
            c = VGroup(space_mark([R_ + .2, .12, 0], .95, GOLD)) if nxt == " " else typed([nxt], R_ + .06, 0, 30, 0, GOLD, "BOLD")[0]; g_.add(c); d = typed([post.lstrip()], c.get_right()[0] + .04 + (.14 if post.startswith(" ") else 0), 0, 24, 0, DIM)[0]; g_.add(d); ln.append((g_, nxt))
        B = Beads(-2.75); shown = ValueTracker(0); TOP = 2.35; hmax = 64 / 4 * B.D
        bars = always_redraw(lambda: VGroup(*[Rectangle(width=.36, height=max(.012, hmax * v / F["E"] * shown.get_value()), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([B.cx(c), B.y + .02, 0], aligned_edge=DOWN) for c, v in F.items()]))
        def place(m):
            g_, i = m; y_ = 1.5 - (i * GAP - p.get_value()); g_.move_to(ORIGIN); a = g_[0].get_center(); g_.shift([X - a[0], y_ - a[1], 0]); f = np.clip(1 - (abs(y_ - 1.55) / 1.95) ** 4, 0, 1); [q.set_fill(opacity=f * o) for j_, (q, o) in enumerate(zip(g_, (1, .85, 1, .85))) if not (j_ == 2 and ln[i][1] == " ")]
            if ln[i][1] == " ": g_[2].set_stroke(opacity=f)
            return f > .02
        def scroll():
            v = VGroup()
            for i, (g_, _) in enumerate(ln):
                if abs(i * GAP - p.get_value()) < 2.4 and place((g_, i)): v.add(g_)
            return v
        kw = VGroup(); kw.add_updater(lambda m: setattr(m, "submobjects", list(scroll()))); band = Rectangle(width=13.4, height=.56, stroke_width=0, fill_color=INK, fill_opacity=.06).move_to([0, 1.5 + .0, 0]); p.set_value(-2.2)
        hits = always_redraw(lambda: words(f"{int(round(TOTAL * shown.get_value())):,}", 34, INK, "SEMIBOLD").move_to([5.55, 3.35, 0])); lab = words("times “TH”", 20, DIM).move_to([5.55, 2.93, 0])
        self.add(kw); self.play(p.animate.set_value(0), FadeIn(band), FadeIn(B.axis), Create(B.line), FadeIn(note), run_time=1.1); self.add(bars)
        self.play(FadeIn(hits), FadeIn(lab), run_time=.2)
        n = self.span(T["d1"] + 1.1, T["d2"] - T["d1"] + 1.4); sparks = []
        def ease(t): return t ** 2.2
        for s_ in range(26):
            i = int(ease((s_ + .5) / 26) * 56) + 1; c = ln[i][1]; sparks.append(Succession(Wait(n * (s_ + .5) / 26 * .93), MoveAlongPath(Circle(.06, stroke_width=0, fill_color=GOLD, fill_opacity=1), ArcBetweenPoints([X + .45, 1.45, 0], [B.cx(c), B.y + .1, 0], angle=.5 * np.sign(B.cx(c) - X)), run_time=.45, rate_func=rush_into)))
        dots = [s.animations[1].mobject for s in sparks]; [d.set_opacity(0) for d in dots]
        for s, d in zip(sparks, dots): s.animations[1] = MoveAlongPath(d.set_opacity(1), s.animations[1].path, run_time=.45, rate_func=rush_into)
        self.play(p.animate(rate_func=ease).set_value(57 * GAP), shown.animate(rate_func=lambda t: t ** 1.6).set_value(1), *sparks, run_time=n); self.remove(*dots)
        vals = VGroup(*[words(f"{F[c]:,}", 20, INK, "SEMIBOLD").move_to([B.cx(c) + (.05 if c == " " else 0), B.y + .25 + hmax * F[c] / F["E"], 0]) for c in "EAI "]); self.play(FadeIn(vals), run_time=.35)

        # ---- a hundred beads
        self.until(T["e1"] + .1); share = hundred(F); B.put(share); self.play(FadeOut(vals), FadeOut(bars), FadeOut(hits), FadeOut(lab), LaggedStart(*[FadeIn(d, scale=2) for d in B.dots], lag_ratio=.004), run_time=1.0)
        self.until(T["e1"] + 2.95); v = words(str(share["E"]), 40, GOLD, "SEMIBOLD").move_to([B.cx("E") + .7, B.y + 1.45, 0]); self.play(*[d.animate.set_fill(GOLD) for d in B.dots if abs(d.get_x() - B.cx("E")) < .24], FadeIn(v, scale=1.4), run_time=.45)

        # ---- memory
        self.until(T["f1"] + .1); self.play(FadeOut(kw), FadeOut(band), run_time=.6); nots = VGroup(*[words(s, 68, DIM, "SEMIBOLD").move_to([x, 1.35, 0]) for s, x in (("dictionary", -3.2), ("grammar", 3.2))]); self.play(FadeIn(nots[0]), run_time=.3); self.play(Create(Line(nots[0].get_left() + LEFT * .1, nots[0].get_right() + RIGHT * .1, color=INK, stroke_width=8)), run_time=.25); self.until(T["f1"] + 1.4); self.play(FadeIn(nots[1]), run_time=.3); self.play(Create(Line(nots[1].get_left() + LEFT * .1, nots[1].get_right() + RIGHT * .1, color=INK, stroke_width=8)), run_time=.25)
        self.until(T["f2"] - .3); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.35)
        s = "THE STORMING OF THE"; r = tiles(s + " ", .9, .6, .655, open=len(s)); lamp = halo(.56, .64, r[-1].at, GOLD, .3, .11, 10, .1); self.play(FadeIn(r), FadeIn(lamp), run_time=.5); self.add(r[-1])
        def frame(k): return RoundedRectangle(width=.655 * k + .1, height=.98, corner_radius=.12, stroke_color=GOLD, stroke_width=4).move_to([r[len(s) - 1].at[0] - .655 * (k - 1) / 2, .9, 0])
        fr = frame(2); mem = lambda k: VGroup(words("memory", 34, INK, "SEMIBOLD").move_to([-.35, -1.0, 0]), words(str(k), 44, GOLD, "SEMIBOLD").move_to([.95, -.97, 0])); veil = lambda k: VGroup(*[Rectangle(width=.66, height=.76, stroke_width=0, fill_color=BG, fill_opacity=.72).move_to(t.at) for t in r[:len(s) - k]])
        v0 = veil(2); self.until(T["f2"] + 1.4); self.play(Create(fr), FadeIn(v0), run_time=.6); m = None
        for k, t0 in ((3, 2.25), (4, 2.7), (5, 3.15)):
            self.until(T["f2"] + t0); v1 = veil(k); self.play(Transform(fr, frame(k)), FadeOut(v0[len(s) - k:]), run_time=.35)
        self.until(T["f2"] + 4.35); m = mem(5); self.play(FadeIn(m, shift=UP * .12), run_time=.45)
        self.until(END - .5); self.play(*[FadeOut(q) for q in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
