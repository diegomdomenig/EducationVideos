"""4.3, scene 6: the paper's evidence, and an ability made to order. The quotation is from the abstract of Schaeffer et al. 2023."""
from kit import *

T = dict(a1=0.3, b1=13.4, c1=23.1, e1=34.0, f1=48.4)
END = 53.4
MUSIC = [(0, .3), (6, .4), (13, .6), (22, .5), (30, .8), (36, .4), (47, .7), (51, 1), (56, .8)]


class Order(VoiceScene):
    T, sid = T, "s06_order"
    def construct(self):
        # ---- the title page and its claim
        pg = sheet(6.0, 7.0); w = lambda s, z, y, wt="MEDIUM", c=PENCIL: words(s, z, c, wt).move_to([0, y, 0])
        title = VGroup(w("Are Emergent Abilities of Large", 26, 2.75, "SEMIBOLD"), w("Language Models a Mirage?", 26, 2.35, "SEMIBOLD")); who = w("Rylan Schaeffer, Brando Miranda, Sanmi Koyejo", 16, 1.88); uni = w("Stanford University", 16, 1.60, c="#6B675C")
        page = VGroup(pg, title, who, uni, w("Abstract", 17, 1.12, "SEMIBOLD"), ink_lines(4.7, 5).move_to([0, .45, 0]), ink_lines(5.1, 14, last=.4).move_to([0, -1.75, 0])).shift(DOWN * 6); src = cite("Schaeffer, Miranda & Koyejo 2023")
        self.until(.02); self.play(page.animate.shift(UP * 6), FadeIn(src), run_time=1.0, rate_func=rush_from)
        self.on("a1", "emergent", d=-.6); self.play(page.animate.scale(.86).move_to([-3.95, 0, 0]), run_time=.7); lead = words("Emergent abilities appear due to …", 30, SOFT).move_to([-.55, 2.0, 0], aligned_edge=LEFT); self.play(FadeIn(lead), run_time=.4)
        ls = typed(["“… the researcher’s choice of metric", "rather than due to", "fundamental changes in model", "behavior with scale …”"], -.55, 1.0, 32, .72); mark = highlight(ls[0], opacity=.9); hot = ls[0].copy().set_color(PENCIL)
        self.on("a1", "researchers", 1); self.play(FadeIn(ls[0], shift=UP * .1), run_time=.4); self.play(swipe(mark), FadeIn(hot), run_time=.8)
        for k, s in ((1, "rather"), (2, "fundamental"), (3, "behavior")): self.on("a1", s); self.play(FadeIn(ls[k], shift=UP * .1), run_time=.4)

        # ---- GPT-3's sums under two rulers
        d = FIG["mirage_fig3_addition"]; X0, X1, Y0, Y1 = -4.9, 6.1, -2.1, 2.45
        lx = np.log10(d["params"]); xs = X0 + .6 + (lx - lx[0]) / (lx[-1] - lx[0]) * (X1 - X0 - 1.3); acc = np.array(d["accuracy"]); ed = 1 - np.array(d["edits"]) / 6; yv = lambda v: Y0 + v * (Y1 - Y0)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, yv(k / 5), 0], [X1, yv(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)])
        names = VGroup(*[words(s, 32, INK).move_to([x, Y0 - .42, 0]) for x, s in zip(xs, ("350M", "1.3B", "6.7B", "175B"))]); xl = words("parameters", 32, SOFT).move_to([(X0 + X1) / 2 + .9, Y0 - .92, 0])
        r1 = ruler(GOLD, "Whole answers right (%)", X0 - .12, Y0, Y1); r2 = ruler(INK, "Tokens wrong (fewer is better)", X0 - .12, Y0, Y1, marks=("6", "5", "4", "3", "2", "1", "0"))
        sumt = words("4,821 + 3,597 = ?", 38, INK, "SEMIBOLD").move_to([X1 + .3, Y1 + .60, 0], aligned_edge=RIGHT); s2 = cite("Schaeffer et al. 2023, Fig. 3 · four-digit addition")
        m = ValueTracker(0); tint = lambda: interpolate_color(ManimColor(GOLD), ManimColor(INK), m.get_value()); val = lambda: acc + (ed - acc) * m.get_value()
        g1 = wide_ruler().scale(.85).move_to([0, .6, 0]); g2 = wide_ruler().scale(.85).move_to([0, -.5, 0]).set_color(INK); g2[0].set_fill(interpolate_color(ManimColor(BG), ManimColor(INK), .10), 1)
        t1, t2 = label("only perfect answers count", 0, -1.35, 38, GOLD), label("count the wrong tokens", 0, -2.45, 38, INK); self.on("b1", d=-.25); self.swap(g1, t1, t=.5); self.on("b1", "swapped", d=-.4); self.play(g1.animate.shift(UP * 1.7).set_stroke(opacity=.3).set_fill(opacity=.25), FadeOut(t1), FadeIn(g2, shift=RIGHT * 5), FadeIn(t2), run_time=.75, rate_func=rush_from)
        self.on("b1", "when", d=.05); self.swap(r1, base, grid, names, xl, s2, sumt, t=.5)
        line = always_redraw(lambda: polyline(list(zip(xs, yv(val()))), tint(), 5)); dots = VGroup(*[glow_dot([x, yv(a), 0], .1, GOLD) for x, a in zip(xs, acc)])
        for i, o in enumerate(dots): o.add_updater(lambda o, i=i: o.move_to([xs[i], yv(val()[i]), 0]).set_fill(color=tint()))
        self.on("b1", "perfect", d=-.4); c = line.copy().clear_updaters(); self.play(Create(c), LaggedStart(*[FadeIn(o, scale=2.5) for o in dots], lag_ratio=.3), run_time=1.6); self.remove(c); self.add(line, dots)
        zero = VGroup(*[words("0%", 40, GOLD, "SEMIBOLD").move_to([x - .12, yv(0) + .5, 0]) for x in xs[:3]]); self.on("b1", "nothing", d=-.5); self.play(LaggedStart(*[FadeIn(z, shift=UP * .15) for z in zero], lag_ratio=.3), run_time=.8)
        self.on("c1", d=-.35); ghost = polyline(list(zip(xs, yv(acc))), GOLD, 2, stroke_opacity=.35); self.play(FadeOut(r1, shift=LEFT * .5), FadeOut(zero), run_time=.4); self.play(FadeIn(r2, shift=RIGHT * .5), run_time=.5); self.add(ghost, line, dots)
        self.on("c1", "those", d=-.5); self.play(m.animate.set_value(1), run_time=1.6); nums = VGroup(*[words(f"{e:.1f}", 42, INK, "SEMIBOLD").move_to([x + (0 if i < 3 else .1), yv(v) + (.52 if i < 3 else -.6), 0]) for i, (x, v, e) in enumerate(zip(xs, ed, d["edits"]))])
        for k, s in ((0, "five"), (1, "four"), (2, "three")): self.on("c1", s, 1 if k == 2 else 0); self.play(FadeIn(nums[k], scale=1.4), Flash(dots[k].get_center(), color=INK, line_length=.15, flash_radius=.25), run_time=.45)
        step = polyline(list(zip(xs[2:], yv(ed[2:]))), GOLD, 9); self.on("c1", "last", d=-.05); self.play(Create(step), FadeIn(nums[3]), run_time=.8)

        # ---- made to order
        self.on("e1", d=-.3)
        for o in (line, *dots): o.clear_updaters()
        ask = VGroup(words("If a ruler can make an ability appear,", 38, INK), words("make one on purpose.", 46, GOLD, "SEMIBOLD")).arrange(DOWN, buff=.45)
        self.play(FadeOut(VGroup(line, ghost, step, dots, nums, grid, base, names, xl, sumt, s2), shift=DOWN * .2), r2.animate.set_opacity(0), run_time=.4); self.remove(r2)
        g0 = wide_ruler().scale(.62).move_to([0, -2.0, 0]); self.play(FadeIn(g0, shift=RIGHT * 2), run_time=.6); self.on("e1", "ruler", d=-.4); self.play(FadeIn(ask[0], shift=UP * .1), run_time=.5); self.on("e1", "should", d=-.1); self.play(FadeIn(ask[1], shift=UP * .1), run_time=.5)
        wall = VGroup(*[ink_shape(im, .78).move_to([(k % 12 - 5.5) * 1.08, 2.75 - 1.12 * (k // 12), 0]) for k, im in enumerate(IMG["wall"])])
        self.on("e1", "went", d=-.2); self.play(FadeOut(ask), FadeOut(g0), run_time=.3); self.play(LaggedStart(*[FadeIn(o, scale=.6) for o in wall], lag_ratio=.02), run_time=1.1); none = words("sudden abilities reported here: none", 40, INK, "SEMIBOLD").move_to([0, -3.1, 0]); self.on("e1", "no", d=-.3); self.play(FadeIn(none), run_time=.4)
        X0, X1 = -4.9, 6.2; Y0, Y1 = -2.4, 2.5; q = np.linspace(LX[0], LX[-1], 170); x = X0 + .3 + (q - LX[0]) / (LX[-1] - LX[0]) * (X1 - X0 - .6); p = PchipInterpolator(LX, DIGIT)(q); L = ValueTracker(1); yv2 = lambda v: Y0 + v * (Y1 - Y0)
        heat = lambda: interpolate_color(ManimColor(INK), ManimColor(GOLD), float(np.clip(np.log(L.get_value()) / np.log(6), 0, 1))); cur = lambda: polyline(np.column_stack([x, yv2(p ** L.get_value())]), heat(), 5.5)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, yv2(k / 5), 0], [X1, yv2(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)]); lab = words("bigger networks", 34, SOFT).move_to([X1, Y0 - .45, 0], aligned_edge=RIGHT)
        r1 = ruler(INK, "A gentle ruler: each digit counts (%)", X0 - .12, Y0, Y1); r2 = ruler(GOLD, "A harsh ruler: all fifty, or nothing (%)", X0 - .12, Y0, Y1); note = cite("the paper’s idea, with our own networks")
        self.on("e1", "took", d=-.4); self.swap(r1, base, grid, lab, note, t=.5); k = cur(); self.play(Create(k), run_time=1.3); self.remove(k); line = always_redraw(cur); self.add(line)
        self.on("e1", "marked", d=-.3); g = cur().set_stroke(width=2, opacity=.3); self.add(g, line); self.play(FadeOut(r1, shift=LEFT * .5, run_time=.35), Succession(Wait(.35), FadeIn(r2, shift=RIGHT * .5, run_time=.4)), run_time=.75); self.play(L.animate.set_value(50), run_time=1.4)
        stamp = words("made to order", 58, GOLD, "SEMIBOLD").move_to([2.6, yv2(.74), 0]).rotate(.06); self.on("f1", "made"); self.play(FadeIn(stamp, scale=1.6), run_time=.35); line.clear_updaters(); self.play(ShowPassingFlash(cur().set_stroke("#FFFFFF", 9), time_width=.35), run_time=1.3)
        self.finish(END)
