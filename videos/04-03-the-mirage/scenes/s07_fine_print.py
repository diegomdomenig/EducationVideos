"""4.3, scene 7: reading the critique as carefully as it read the others."""
from kit import *

T = dict(a1=0.5, b1=6.6, c1=15.3, d1=28.7, e1=38.9, e2=46.2)
END = 53.0
MUSIC = [(0, .3), (3, .6), (6, .4), (13, .7), (15, .3), (25, .7), (29, .4), (37, .7), (39, .2), (50, .5)]


class Fine(VoiceScene):
    T, sid = T, "s07_fine_print"
    def construct(self):
        # ---- the tempting headline
        w0 = words("emergent abilities", 72, INK, "SEMIBOLD").move_to([0, .85, 0]); self.until(.02); self.play(FadeIn(w0, shift=UP * .15), run_time=.6)
        st = words("DEBUNKED", 74, GOLD, "BOLD"); st.may_overlap = True; w0.may_overlap = True; st = VGroup(RoundedRectangle(width=st.width + .7, height=st.height + .6, corner_radius=.14, stroke_color=GOLD, stroke_width=8, fill_color=BG, fill_opacity=.92), st).scale(.85).rotate(.12).move_to([1.7, -.85, 0])
        self.on("a1", "debunked", d=-.05); self.play(FadeIn(st, scale=2.2), run_time=.28, rate_func=rush_into); self.play(st.animate(rate_func=there_and_back).scale(1.04), run_time=.25)
        self.on("a1", "strict", d=0); self.play(Create(pen([[-1.7, -2.1], [.4, -1.25], [2.5, -.35], [5.0, .4]], 11)), run_time=.4); self.play(Create(pen([[-1.5, .15], [.6, -.5], [2.7, -1.25], [4.9, -1.95]], 11)), run_time=.4)

        # ---- count the points
        d = FIG["mirage_fig3_addition"]; X0, X1, Y0, Y1 = -4.9, 5.9, -2.0, 2.3; lx = np.log10(d["params"]); xs = X0 + .7 + (lx - lx[0]) / (lx[-1] - lx[0]) * (X1 - X0 - 1.5); acc = np.array(d["accuracy"]); yv = lambda v: Y0 + v * (Y1 - Y0)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, yv(k / 5), 0], [X1, yv(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)])
        names = VGroup(*[words(s, 32, INK).move_to([x, Y0 - .58, 0]) for x, s in zip(xs, ("350M", "1.3B", "6.7B", "175B"))]); xl = words("parameters", 32, SOFT).move_to([(X0 + X1) / 2 + .9, Y0 - 1.1, 0])
        rul = ruler(GOLD, "Whole answers right (%)", X0 - .12, Y0, Y1); src = cite("Schaeffer et al. 2023, Fig. 3 · GPT-3"); line = polyline(list(zip(xs, yv(acc))), GOLD, 5); dots = VGroup(*[glow_dot([x, yv(a), 0], .1, GOLD) for x, a in zip(xs, acc)])
        self.on("b1", d=-.35); self.swap(rul, base, grid, names, xl, src, line, dots, t=.7)
        rings = VGroup(*[pen_circle([x, yv(a)], .27, .27) for x, a in zip(xs, acc)]); nums = VGroup(*[words(str(i + 1), 42, WRONG, "SEMIBOLD").move_to([x + (0 if i < 3 else .58), yv(a) + (.62 if i < 3 else 0), 0]) for i, (x, a) in enumerate(zip(xs, acc))])
        self.on("b1", "four", d=-.4)
        for a, b in zip(rings, nums): self.play(Create(a), FadeIn(b), run_time=.32)
        self.on("b1", "third", d=-.2); mid = (xs[2] + xs[3]) / 2; gap = Rectangle(width=xs[3] - xs[2] - .7, height=Y1 - Y0, stroke_width=0, fill_color=WRONG, fill_opacity=.10).move_to([mid, (Y0 + Y1) / 2, 0]); no = words("no models here", 38, INK).move_to([mid + .25, yv(.13), 0]); self.play(FadeIn(gap), FadeIn(no), line.animate.set_stroke(opacity=.18), run_time=.6)
        ar = DoubleArrow([xs[2], Y1 + .28, 0], [xs[3], Y1 + .28, 0], color=INK, stroke_width=3, buff=0, tip_length=.17, max_tip_length_to_length_ratio=.1); big = words("26×", 50, INK, "SEMIBOLD").next_to(ar, UP, buff=.12); self.on("b1", "size", d=.1); self.play(GrowFromCenter(ar), FadeIn(big, scale=1.3), run_time=.6)
        u = np.linspace(0, 1, 90); z = lambda c, k: (1 / (1 + np.exp(-k * (u - c))) - 1 / (1 + np.exp(k * c))) / (1 / (1 + np.exp(-k * (1 - c))) - 1 / (1 + np.exp(k * c)))
        fam = VGroup(*[polyline(np.column_stack([xs[2] + u * (xs[3] - xs[2]), yv(acc[3] * z(c, k))]), INK, 3, stroke_opacity=.85) for c, k in ((.12, 11), (.3, 8), (.5, 4), (.62, 11), (.8, 16), (.93, 45))])
        self.on("b1", "any", d=-.25); self.play(FadeOut(no), LaggedStart(*[Create(f) for f in fam], lag_ratio=.2), run_time=1.6)

        # ---- the original authors, in their own words
        w = lambda s, z_, y, wt="MEDIUM", c=PENCIL: words(s, z_, c, wt).move_to([0, y, 0])
        page = VGroup(sheet(6.0, 7.0), w("Emergent Abilities of", 27, 2.75, "SEMIBOLD"), w("Large Language Models", 27, 2.34, "SEMIBOLD"), w("Jason Wei, Yi Tay, Rishi Bommasani, and others", 16, 1.88), w("2022", 16, 1.6, c="#6B675C"), ink_lines(5.1, 24, last=.5).move_to([0, -.85, 0])).scale(.86).move_to([-3.95, 0, 0])
        s2 = cite("Wei et al. 2022, p. 7"); self.on("c1", d=-.25); self.swap(page, s2, t=.6)
        top = words("exact match may …", 36, SOFT).move_to([-.55, 1.75, 0], aligned_edge=LEFT); ls = typed(["“disguise compounding", "incremental improvements", "as emergence”"], -.55, .85, 40, .85); mk = highlight(ls[1]); hot = ls[1].copy().set_color(PENCIL); hot.may_overlap = True; self.on("c1", "exact"); self.play(FadeIn(top), run_time=.4)
        for k, s in enumerate(("disguise", "incremental", "as")): self.on("c1", s); self.play(FadeIn(ls[k], shift=UP * .1), run_time=.4); [self.play(swipe(mk), FadeIn(hot), run_time=.5)] if k == 1 else None

        # ---- partial credit, and the takeoff is still there
        P = FIG["wei_fig7_rulers"]; group, late, rings = VGroup(), VGroup(), VGroup(); w_, h_ = 3.8, 3.7
        for k, (p, off) in enumerate(zip(P, (62, 62, 62))):
            c = np.array([(k - 1) * 4.6, .55, 0]); q = lambda a, b: c + np.array([(a - 18.4) / 5.5 * w_ - w_ / 2, b / off * h_ - h_ / 2, 0])
            for t in (0, 1): group.add(Line(c + [-w_ / 2, -h_ / 2, 0], c + ([w_ / 2, -h_ / 2, 0] if t else [-w_ / 2, h_ / 2, 0]), color=DIM, stroke_width=1.6))
            group.add(words(p["name"].replace("Phonetic t", "T"), 35, INK, "SEMIBOLD").move_to(c + [0, h_ / 2 + .45, 0]))
            for cv in sorted(p["curves"], key=lambda e: e["exact"]):
                pts = [q(a, min(b, off)) for a, b in cv["points"]]; col, wd = (GOLD, 5) if cv["exact"] else (INK, 3); late.add(VGroup(polyline(pts, col, wd, stroke_opacity=1 if cv["exact"] else .8), *[Dot(x, .045, color=col) for x in pts[-3:]]))
            rings.add(DashedVMobject(RoundedRectangle(width=1.0, height=h_ + .1, corner_radius=.2, stroke_color=WRONG, stroke_width=3).move_to(c + [w_ / 2 - .32, 0, 0]), num_dashes=46))
        key = VGroup(VGroup(Line(ORIGIN, RIGHT * .5, color=GOLD, stroke_width=5), words("exact match", 35, GOLD)).arrange(RIGHT, buff=.15), VGroup(Line(ORIGIN, RIGHT * .5, color=INK, stroke_width=4), words("partial credit, several kinds", 35, INK)).arrange(RIGHT, buff=.15)).arrange(RIGHT, buff=.8).move_to([0, -2.75, 0]); xl = words("training compute", 32, SOFT).move_to([0, -1.85, 0]); s3 = cite("Wei et al. 2022, Fig. 7 · LaMDA, every panel from 0 to 62%")
        self.on("c1", "when", d=-.35); self.swap(group, key, xl, s3, t=.5); self.play(LaggedStart(*[Create(o) for o in late], lag_ratio=.03), run_time=1.6); self.on("c1", "takeoff", d=-.25); self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=.15), run_time=.8)

        # ---- the surprise: improvement, and still a bend
        self.on("d1", d=-.2); q = FIG["wei_fig5_transliterate"]; s, l = np.array(q["score"]), np.array(q["loss"]); Y0, Y1 = -2.0, 2.3
        def plot(cx, data, lo, hi, col, name, marks):
            a, b = cx - 1.95, cx + 3.0; px = lambda v: a + .3 + (v - 19.5) / 4.3 * (b - a - .5); py = lambda v: Y0 + (v - lo) / (hi - lo) * (Y1 - Y0); p = [(px(x), py(v)) for x, v in data]
            g = VGroup(ruler(col, name, a - .1, Y0, Y1, marks=marks), Line([a, Y0, 0], [b, Y0, 0], color=DIM, stroke_width=1.6), words("training compute", 30, SOFT).move_to([b, Y0 - .62, 0], aligned_edge=RIGHT)); return g, p, through(*zip(*p), col, 4.5), VGroup(*[glow_dot([*x, 0], .07, col) for x in p])
        A_, B = plot(-3.75, s, 0, 25, GOLD, "Score (BLEU, %)", ("0", "5", "10", "15", "20", "25")), plot(3.2, l, 12, 2, INK, "Surprise (lower is better)", ("12", "10", "8", "6", "4", "2")); s4 = cite("Wei et al. 2022, Fig. 5 · LaMDA"); task = words("phonetic transliteration, one of six tasks", 33, INK).move_to([-6.75, -3.2, 0], aligned_edge=LEFT)
        self.swap(A_[0], B[0], s4, task, t=.5); self.play(FadeIn(A_[3]), Create(A_[2]), run_time=.7); quiet = through(*zip(*B[1][:10]), INK, 4.5); rest = through(*zip(*B[1][9:]), INK, 4.5)
        self.on("d1", "small", d=-.1); self.play(Create(quiet), LaggedStart(*[FadeIn(o) for o in B[3][:10]], lag_ratio=.25), run_time=1.7); self.on("d1", "clearest", d=-.2); self.play(Create(rest), LaggedStart(*[FadeIn(o) for o in B[3][10:]], lag_ratio=.4), run_time=.8)
        self.on("d1", "bend", d=-.35); bend = words("still a bend", 40, WRONG, "SEMIBOLD").move_to([B[1][9][0] + .95, B[1][9][1] - .75, 0]); self.play(Create(pen_circle(B[1][9], .38, .34)), run_time=.5); self.play(FadeIn(bend), run_time=.35); self.on("d1", "right", d=.1); self.play(Create(pen_circle(A_[1][9], .38, .34)), run_time=.5)

        # ---- a mirage, probably; and the sentence worth remembering
        self.on("e1", d=-.25); page = VGroup(sheet(9.4, 4.6), w("Schaeffer et al. 2023, p. 9", 28, 1.75, c="#6B675C"), w("“… might likely be a mirage”", 46, .55, "SEMIBOLD"), ink_lines(7.6, 5, .3, .5).move_to([0, -1.1, 0])).move_to([0, .2, 0]); self.swap(page, t=.6)
        mk = highlight(page[2], "#F2C94C", .85); self.on("e1", "mirage", d=-.6); self.remove(page); self.add(page[0], mk, *page[1:]); self.play(swipe(mk), run_time=.7); real = words("Real ones? Not ruled out.", 46, INK, "SEMIBOLD").move_to([0, -3.0, 0]); self.on("e1", "never", d=-.1); self.play(FadeIn(real, shift=UP * .15), run_time=.5)
        self.on("e2", d=-.55); body = VGroup(sheet(12.6, 9.5), ink_lines(10.6, 5, .30, 1).move_to([0, 3.0, 0]), ink_lines(10.6, 3, .30, .4).move_to([0, -2.35, 0])).shift(DOWN * .3)
        t = typed(["Nothing in this paper should be interpreted as", "claiming that large language models", "cannot display emergent abilities."], -5.2, .85, 38, .92, PENCIL, "SEMIBOLD"); marks = [highlight(x, "#F2C94C", .85) for x in t]; s5 = cite("Schaeffer et al. 2023, p. 9").set_color("#5E5A50").shift(LEFT * .85); self.swap(body, t, s5, t=.5)
        for k, (a, b) in enumerate((("nothing", "claiming"), ("claiming", "cannot"), ("cannot", None))): self.on("e2", a, d=-.05); self.remove(t); self.add(marks[k], t); self.play(swipe(marks[k]), run_time=self.left("e2", b, d=-.1) if b else 1.6, rate_func=linear)
        self.finish(END)
