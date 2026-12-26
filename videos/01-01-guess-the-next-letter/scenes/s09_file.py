"""1.1, scene 9: surprise as file size. The slices, the dives and the 44 digits come from data/squeeze.json."""
from kit import *

T = dict(a1=0.7, a2=4.1, b1=11.1, b2=18.6, c1=21.8, c2=26.5, d1=30.4, d2=32.3, e1=36.4, e2=43.3, f1=47.0, f2=52.3, g1=57.1, h1=62.2, i1=68.2, i2=77.3, j1=85.0)
END = 90.9
MUSIC = [(0, .3), (11, .3), (18, .5), (30, .4), (32, .8), (40, .5), (52, .7), (63, .5), (78, .4), (85, .7), (90, .4)]
ST = SQZ["sentence"]["steps"]; CODE = SQZ["sentence"]["code"]; LAST = SQZ["last_tenth"]
assert "".join(s["letter"] for s in ST) == SENT and len(CODE) == 44 and round(SQZ["sentence"]["surprise_bits"]) == 43
XL, XR, BY, BH = -6.5, 6.5, -.75, 1.25


def machine(at, s=1.0):
    x, y = at[0], at[1]; hs = (.25, .6, .15, .95, .4, .2, .7, .3); g = VGroup(RoundedRectangle(width=2.7 * s, height=1.8 * s, corner_radius=.16 * s, stroke_color=INK, stroke_width=2.6, fill_color=NIGHT, fill_opacity=1).move_to([x, y, 0]))
    for k, h in enumerate(hs): g.add(Rectangle(width=.17 * s, height=h * s, stroke_width=0, fill_color=INK, fill_opacity=.9).move_to([x + (k - 3.5) * .27 * s, y - .6 * s, 0], aligned_edge=DOWN))
    return g.add(Line([x - 1.1 * s, y - .62 * s, 0], [x + 1.1 * s, y - .62 * s, 0], color=SLATE, stroke_width=1.6))


GL = {c: glyph(c, [0, 0, 0], 40, INK) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ 01"}


def strip(cuts, names, a, w, lo=XL, hi=XR, alpha=1.0, chosen=None, gold=0.0, text=1.0, gone=0.0):
    """The part [a, a+w] of a line cut into slices, stretched over the screen from lo to hi."""
    out = VGroup(); X = lambda c: lo + (c - a) / w * (hi - lo); shade = np.cumsum([cuts[k + 1] - cuts[k] > .004 for k in range(len(names))])      # visible neighbours get different shades
    for k, n in enumerate(names):
        l, r = max(XL, X(cuts[k])), min(XR, X(cuts[k + 1]))
        if k == chosen and r - l < .04: m = (l + r) / 2; l, r = m - .02, m + .02
        if r - l < .008 or l >= XR or r <= XL: continue
        base = ManimColor("#2A3145" if shade[k] % 2 else "#3B445E"); col = interpolate_color(base, ManimColor(GOLD), gold) if k == chosen else base; col = interpolate_color(col, ManimColor(BG), gone) if k == chosen else col
        out.add(Rectangle(width=max(.006, r - l - .03), height=BH, stroke_width=0, fill_color=col, fill_opacity=alpha).move_to([(l + r) / 2, BY, 0]))
        if r - l > .2 and text > .02 and not (k == chosen and gone > .5):
            t = GL[n].copy().scale(min(1, (r - l) / .62)).move_to([(l + r) / 2, BY - (.1 if n == " " else 0), 0]); t.set_opacity(alpha * text) if n != " " else t.set_stroke(INK, opacity=alpha * text)
            if k == chosen and gold > .5: t.set_color("#2B1F10")
            out.add(t)
    return out


def dive(cuts, picks, names, u):
    """u = how many dives are done. Between whole numbers the picked slice grows at an even rate until it fills the line."""
    u = min(u, len(picks)); i = min(int(u + 1e-9), len(picks) - 1); p = min(1, max(0, u - i)); c, j = cuts[i], picks[i]; size = c[j + 1] - c[j]; w = size ** p; a = c[j] / (1 - size) * (1 - w)
    f = max(0, (p - .72) / .28) if i + 1 < len(picks) else 0; g = strip(c, names, a, w, chosen=j, gold=min(1, p * 9), text=1, gone=min(1, 1.6 * f))
    if p > 0:
        l, r = XL + (c[j] - a) / w * (XR - XL), XL + (c[j + 1] - a) / w * (XR - XL)
        if i + 1 < len(picks) and f > 0 and r - l > .3: g.add(*strip(cuts[i + 1], names, 0, 1, l, r, alpha=f, text=f))
    return g


class File(TimedScene):
    def construct(self):
        # ---- that number is the size of a file
        b = bricks(OURS and LET["scores"][5]["new_text"], -3.2, -1.1, 1.5, h=1.0); n1 = words("1.79 bits per letter", 32, GOLD, "SEMIBOLD").move_to([-3.2, -1.65, 0]); page = VGroup(polyline([[2.1, -1.5], [2.1, 1.7], [4.0, 1.7], [4.7, 1.0], [4.7, -1.5], [2.1, -1.5]], INK, 3, fill_color=NIGHT, fill_opacity=1), polyline([[4.0, 1.7], [4.0, 1.0], [4.7, 1.0]], INK, 3)); rows = VGroup(*[words(CODE[k * 9:k * 9 + 9], 27, GOLD) .move_to([3.4, .65 - .43 * k, 0]) for k in range(4)]); ar = Arrow([-1.7, .1, 0], [1.6, .1, 0], buff=0, color=INK, stroke_width=4, tip_length=.22)
        self.play(FadeIn(b), FadeIn(n1), run_time=.5); self.until(T["a1"] + 1.5); self.play(GrowArrow(ar), FadeIn(page), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=.2), run_time=1.0)

        # ---- two players, one kind of machine
        self.until(T["a2"] - .3); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.3); you, me = label("you", -4.5, 2.6, 34), label("me", 4.5, 2.6, 34); s1, s2 = tiles(SENT, 1.95, .245, .27, 17, -4.5 - 8 * .27), tiles(SENT, 1.95, .245, .27, 0, 4.5 - 8 * .27); wire = Line([-2.7, -.6, 0], [2.7, -.6, 0], color=SLATE, stroke_width=4)
        self.play(FadeIn(you), FadeIn(me), FadeIn(s1), run_time=.5); self.play(FadeIn(s2), Create(wire), run_time=.6)
        bits_ = VGroup(*[words(c, 30, GOLD, "SEMIBOLD").move_to([-2.6, -.25, 0]) for c in CODE[:12]]); self.until(T["a2"] + 1.7); self.play(LaggedStart(*[Succession(FadeIn(m, run_time=.1), m.animate(run_time=1.1, rate_func=linear).shift(RIGHT * 5.2), FadeOut(m, run_time=.1)) for m in bits_], lag_ratio=.12), run_time=2.3)
        m1, m2 = machine([-4.5, -.6, 0], 1.2), machine([4.5, -.6, 0], 1.2); lab = words("the same guessing machine", 28, INK, "SEMIBOLD").move_to([0, -2.6, 0]); self.until(T["a2"] + 4.1); self.play(FadeIn(m1, scale=.9), FadeIn(m2, scale=.9), FadeIn(lab), run_time=.7)

        # ---- the line of light, cut like the beads
        self.until(T["b1"] - .4); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.35); row = tiles(SENT, 1.55); top = 1.55 + .66 * .57 + .07; note = ours("ours: counts from The Moonstone, memory 5"); glow = halo(13, BH, [0, BY, 0], "#C9A24A", .7, .04, 14, .1); line = Rectangle(width=13, height=.05, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([0, BY, 0])
        self.play(FadeIn(row), FadeIn(note), run_time=.4); self.play(GrowFromCenter(line), FadeIn(glow), run_time=.7)
        cuts = [s["cuts"] for s in ST]; names = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"; picks = [names.index(s["letter"]) for s in ST]; whole = strip(cuts[0], names, 0, 1)
        self.until(T["b1"] + 1.5); self.play(line.animate.stretch(BH / .05, 1).set_opacity(0), LaggedStart(*[FadeIn(q) for q in whole], lag_ratio=.03), run_time=1.5); self.remove(line)
        size = words("the whole line", 26, DIM).move_to([0, -1.95, 0]); self.play(FadeIn(size), run_time=.3); ti = [q for q in whole if isinstance(q, Rectangle)]
        wide, thin = ti[picks[0]], [q for q in ti if q.width < .1]; self.until(T["b1"] + 4.0); self.play(wide.animate(rate_func=there_and_back).set_fill(GOLD), run_time=.9); self.until(T["b1"] + 5.6); hair = VGroup(*[Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1, stroke_width=0).scale(.08).rotate(PI).move_to([q.get_x(), BY + BH / 2 + .14, 0]) for q in thin if q.get_x() < 6.4]); self.play(FadeIn(hair, shift=DOWN * .1), run_time=.4); self.play(FadeOut(hair), run_time=.5)
        u = ValueTracker(0); live = refresh(lambda: dive(cuts, picks, names, u.get_value())); self.remove(*whole, whole); self.add(live); stacks = [bricks(s["bits"], t.at[0], top, h=.1, gap=.02) for s, t in zip(ST, row)]; tot = 0
        def go(i, t, rt, note_=True):
            nonlocal tot, size
            self.until(t); tot += ST[i]["bits"]; N = 2 ** tot; new = words(f"1 part in {float(f'{N:.2g}'):,.0f}", 26, INK).move_to([0, -1.95, 0]); k = stacks[i]; r_ = linear if rt > 2 else smooth
            self.play(u.animate(rate_func=r_).set_value(i + 1), drop(k, rt, UP * .15), Flip(row[i], run_time=min(.4, rt), rate_func=smooth) if rt < 2 else Flip(row[i], run_time=rt, rate_func=squish_rate_func(smooth, .88, 1)), gone(size), come(new), run_time=rt); size = new
        go(0, T["b2"] + .9, 1.5); go(1, T["c1"] + 2.2, 1.6); go(2, T["c2"] + .05, .7); go(3, T["c2"] + .85, .65)
        go(4, T["d1"] - 2.2, .8); go(5, T["d1"] - 1.35, .7); go(6, T["d1"] - .6, .55)
        go(7, T["d1"] + .1, T["d2"] + 1.39 - T["d1"]); self.play(Indicate(stacks[7], 1.05, "#FFF3C4"), run_time=.7)
        for i in range(8, 17): go(i, T["e1"] - 1.0 + (i - 8) * .4, .3)
        self.until(T["e1"] + 3.6); live.clear_updaters(); full = Rectangle(width=12.97, height=BH, stroke_width=0, fill_color=[GOLD, "#D9B650"], fill_opacity=1).move_to([0, BY, 0]); ft = words("THE BUTLER DID IT …", 40, "#2B1F10", "SEMIBOLD").move_to([0, BY, 0]); self.play(FadeIn(full), FadeIn(ft), run_time=.6); empty(live); self.remove(live)
        self.until(T["e2"] + 1.0); pin = VGroup(Line([2.2, BY + BH / 2 + .02, 0], [2.2, BY - BH / 2, 0], color="#2B1F10", stroke_width=5), Triangle(color=INK, fill_color=INK, fill_opacity=1, stroke_width=0).scale(.13).rotate(PI).move_to([2.2, BY + BH / 2 + .13, 0])); self.play(FadeIn(pin, shift=DOWN * .6), run_time=.4)

        # ---- each digit halves the line
        self.until(T["f1"] - .5); hv = [[0, .5, 1]] * 44; hp = [int(c) for c in CODE]; q = ValueTracker(0); calm = lambda v: min(1, max(0, (v - 4) / 4)); half = refresh(lambda: VGroup(*(dive(hv, hp, "01", q.get_value()) if calm(q.get_value()) < 1 else []), full.copy().set_opacity(calm(q.get_value())))); self.play(FadeOut(full), FadeOut(ft), FadeOut(pin), FadeOut(size), FadeIn(strip(hv[0], "01", 0, 1), run_time=.4), run_time=.4); self.remove(*[m for m in self.mobjects if isinstance(m, VGroup) and len(m) == 4 and m not in (row,) and abs(m.get_y() - BY) < .01]); self.add(half)
        # after four halvings the line settles into steady gold: forty quick ones on screen would flicker
        dg = VGroup(*[words(c, 31, GOLD, "SEMIBOLD").move_to([(k - 21.5) * .295, -2.0, 0]) for k, c in enumerate(CODE)]); times = [T["f1"] + .7, T["f1"] + 1.7, T["f1"] + 2.6, T["f1"] + 3.4]
        for k, t in enumerate(times): self.until(t); self.play(q.animate.set_value(k + 1), FadeIn(dg[k], shift=DOWN * .3), run_time=.7)
        self.until(T["f1"] + 4.2); rt = self.span(T["f1"] + 4.2, T["f2"] + 1.7 - T["f1"] - 4.2); self.play(q.animate(rate_func=linear).set_value(44), LaggedStart(*[FadeIn(d, shift=DOWN * .3) for d in dg[4:]], lag_ratio=.6), run_time=rt)
        rib = VGroup(*[RoundedRectangle(width=.262 * w, height=.26, corner_radius=min(.04, .1 * w), stroke_width=0, fill_color=["#D9B650", GOLD], fill_opacity=1).move_to([(k - 21.5) * .295 - .131, -2.5, 0], aligned_edge=LEFT) for k, w in enumerate([1] * 42 + [.87])]); self.play(LaggedStart(*[FadeIn(r, shift=UP * .2) for r in rib], lag_ratio=.02), run_time=.8)
        cp = VGroup(words("43 bits of surprise, 44 digits", 26, INK, "SEMIBOLD"), words("(as plain text: 136)", 22, DIM)).arrange(RIGHT, buff=.3).move_to([0, -3.0, 0]); self.play(FadeIn(cp), FadeIn(full), FadeIn(ft), run_time=.4)

        # ---- and back down
        self.until(T["g1"] - .45); sk = VGroup(*[s for s in stacks if len(s)]); empty(half); self.remove(half, full, ft); mc = machine([0, -.75, 0], 1.0); self.play(FadeOut(rib), FadeOut(cp), FadeOut(sk), FadeOut(glow), FadeIn(mc), *wave(row, .7, .5, False), run_time=.7)
        self.until(T["g1"] + .5); self.play(LaggedStart(*[d.animate(rate_func=rush_into).move_to([0, -1.45, 0]).scale(.3).set_opacity(0) for d in dg], lag_ratio=.05), *wave(row, 3.0, .12), run_time=3.0)

        # ---- the hidden pages, squeezed: one square per thousand bytes
        self.until(T["h1"] - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); P, C = .37, .31; plain, code = round(LAST["letters"] / 1000), round(LAST["code_bytes"] / 1000); assert (plain, code) == (103, 23)
        cell = lambda x, y, c=INK, o=.9: RoundedRectangle(width=C, height=C, corner_radius=.05, stroke_width=0, fill_color=c, fill_opacity=o).move_to([x, y, 0]); A_ = VGroup(*[cell(-6.0 + (k % 12) * P, 2.3 - (k // 12) * P) for k in range(plain)]); la = words("the hidden pages: 103 kB", 27, INK, "SEMIBOLD").move_to([-6.15, -1.5, 0], aligned_edge=LEFT); note = ours("ours: one square is 1,000 bytes"); self.play(LaggedStart(*[FadeIn(c) for c in A_], lag_ratio=.01), FadeIn(la), FadeIn(note), run_time=.9)
        self.until(T["h1"] + 2.6); mc = machine([.55, .85, 0], .95); ar = VGroup(Arrow([-1.45, .85, 0], [-.85, .85, 0], buff=0, color=INK, stroke_width=4, tip_length=.18), Arrow([1.95, .85, 0], [2.55, .85, 0], buff=0, color=INK, stroke_width=4, tip_length=.18)); self.play(FadeIn(mc), FadeIn(ar[0]), run_time=.5)
        out_ = VGroup(*[cell(3.1 + (k % 6) * P, 1.6 - (k // 6) * P, GOLD, 1) for k in range(code)]); lb = words("23 kB", 40, GOLD, "SEMIBOLD").move_to([4.03, -.45, 0]); self.until(T["h1"] + 3.5); self.play(A_.animate.set_opacity(.25), FadeIn(ar[1]), LaggedStart(*[FadeIn(c, target_position=[1.4, .85, 0], scale=.4) for c in out_], lag_ratio=.05), run_time=1.0); self.play(FadeIn(lb), run_time=.3)
        ot = VGroup(words("gzip: 35 kB", 22, DIM), words("xz, after reading the same nine tenths: 25 kB", 22, DIM)); [m.move_to([-6.15, -2.35 - .42 * k, 0], aligned_edge=LEFT) for k, m in enumerate(ot)]; self.play(FadeIn(ot), run_time=.4)

        # ---- the same with a large model
        self.until(T["i1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); src = cite("Delétang et al. 2023"); Q = .36
        def grid(x, pct, col): return VGroup(*[Rectangle(width=.3 * min(1, pct - k), height=.3, stroke_width=0, fill_color=col, fill_opacity=1).move_to([x + (k % 10 - 4.5) * Q - .15, 2.45 - (k // 10) * Q, 0], aligned_edge=LEFT) for k in range(int(np.ceil(pct)))])
        ghost = lambda x: VGroup(*[Rectangle(width=.3, height=.3, stroke_width=0, fill_color=NIGHT, fill_opacity=1).move_to([x + (k % 10 - 4.5) * Q, 2.45 - (k // 10) * Q, 0]) for k in range(100)]); L3 = lambda s_, x, y, z=27, c=INK, w_="SEMIBOLD": words(s_, z, c, w_).move_to([x, y, 0])
        g1 = grid(-4.55, 100, INK); l1 = VGroup(L3("Wikipedia", -4.55, -1.6), L3("1 gigabyte", -4.55, -2.05, 22, DIM, "MEDIUM")); nt = words("Wikipedia was part of the model's training text", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT); P_ = lambda s_, z, yy, wt="MEDIUM", c_=PENCIL: words(s_, z, c_, wt).move_to([0, yy, 0])
        pg = VGroup(sheet(5.6, 6.6), P_("Language Modeling", 32, 2.45, "SEMIBOLD"), P_("Is Compression", 32, 1.98, "SEMIBOLD"), P_("Grégoire Delétang et al.", 20, 1.42), P_("2023", 17, 1.08, c_="#6B675C"), ink_lines(4.6, 19, last=.6).move_to([0, -1.2, 0])).move_to([-3.0, 0, 0]); mb = VGroup(machine([3.2, .4, 0], 1.6), L3("a large language model", 3.2, -1.6, 30, GOLD))
        self.play(FadeIn(src), FadeIn(pg, shift=UP * .5), run_time=.45); self.until(T["i1"] + 4.2); self.play(FadeIn(mb, scale=.92), run_time=.5); self.until(T["i1"] + 5.35); self.play(FadeOut(pg), FadeOut(mb), run_time=.3); self.play(LaggedStart(*[FadeIn(c) for c in g1], lag_ratio=.01), FadeIn(l1), run_time=.9)
        self.until(T["i1"] + 6.75); gh2, g2 = ghost(0), grid(0, 8.3, GOLD); l2 = VGroup(L3("8.3%", 0, -1.62, 38, GOLD), L3("a large language model", 0, -2.12, 22, DIM, "MEDIUM")); self.play(FadeIn(gh2), LaggedStart(*[FadeIn(c) for c in g2], lag_ratio=.15), run_time=.9); self.play(FadeIn(l2), FadeIn(nt), run_time=.35)
        self.until(T["i2"] + .3); gh3, g3 = ghost(4.55), grid(4.55, 32.3, "#C9CEDA"); l3 = VGroup(L3("32.3%", 4.55, -1.62, 38, INK), L3("gzip", 4.55, -2.12, 22, DIM, "MEDIUM")); self.play(FadeIn(gh3), LaggedStart(*[FadeIn(c) for c in g3], lag_ratio=.05), run_time=1.0); self.play(FadeIn(l3), run_time=.4)
        self.until(T["i2"] + 2.75); self.play(*[FadeOut(m) for m in (gh2, g2, l2, gh3, g3, l3, l1[1], nt)], g1.animate.scale(.42 / 3.54).move_to([-4.9, .4, 0]), l1[0].animate.move_to([-4.9, -.2, 0]), run_time=.8)
        big = VGroup(*[Square(.42, stroke_width=0, fill_color=GOLD, fill_opacity=.92).move_to([-2.35 + (k % 18) * .5, 2.3 - (k // 18) * .5, 0]) for k in range(140)]); lm = L3("the model: about 140 times larger", 1.9, -2.15, 30, GOLD); self.play(LaggedStart(*[FadeIn(c, scale=.5) for c in big], lag_ratio=.02), run_time=1.7); self.play(FadeIn(lm), run_time=.4)

        # ---- the same bricks, read twice
        self.until(T["j1"] - .45); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); R = [LET["scores"][k]["new_text"] for k in (0, 1, 2, 3, 5)]; xs = [-4.6 + 2.3 * i for i in range(5)]; Y0 = -1.9; bs = VGroup(*[bricks(v, x, Y0, 1.3, h=.95) for v, x in zip(R, xs)]); ln = Line([-6.2, Y0 - .02, 0], [6.2, Y0 - .02, 0], color=SLATE, stroke_width=1.6)
        up_ = VGroup(*[words(f"{v:.2f} bits", 27, INK, "SEMIBOLD").move_to([x, Y0 + v * .95 + .3, 0]) for v, x in zip(R, xs)]); lo_ = VGroup(*[words(f"{v * LAST['letters'] / 8000:.0f} kB", 30, GOLD, "SEMIBOLD").move_to([x, Y0 - .4, 0]) for v, x in zip(R, xs)]); mm = VGroup(*[words(f"memory {k}", 21, DIM).move_to([x, Y0 - .9, 0]) for k, x in zip((0, 1, 2, 3, 5), xs)]); note = ours("ours: the hidden pages, surprise per letter and size of the squeezed file")
        self.play(LaggedStart(*[FadeIn(b_, shift=DOWN * .2) for b_ in bs], lag_ratio=.12), FadeIn(ln), FadeIn(mm), FadeIn(note), run_time=.8); self.until(T["j1"] + 1.1); self.play(LaggedStart(*[FadeIn(m) for m in up_], lag_ratio=.12), run_time=.8); self.until(T["j1"] + 2.0); self.play(LaggedStart(*[FadeIn(m) for m in lo_], lag_ratio=.12), run_time=.8)
        self.until(END - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
