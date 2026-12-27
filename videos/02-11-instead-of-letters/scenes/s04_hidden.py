"""2.11, scene 4: digits and languages, which the queue doesn't care about."""
from kit import *

T = dict(a1=0.6, a2=4.4, b1=12.2, b2=20.5, c1=29.9, c2=32.4, d1=40.9, d2=42.7, e1=52.2, e2=57.4)
END = 64.4
MUSIC = [(0, .5), (12, .6), (27, .4), (37, .25), (41, .6), (58, .5)]
HI = "नमस्ते, आप कैसे हैं?"
# what each token holds: whole letters where there are any, otherwise the raw bytes (from data/tokens.json)
G2 = ["E0 A4", "A8", "E0 A4", "AE", "E0 A4", "B8", "E0 A5", "8D", "E0 A4", "A4", "E0 A5", "87", ",", "20 E0 A4", "86", "E0 A4", "AA", "20 E0 A4", "95", "E0 A5", "88", "E0 A4", "B8", "E0 A5", "87", "20 E0 A4", "B9", "E0 A5", "88", "E0 A4", "82", "?"]
G4 = ["न", "म", "स", "A5 8D E0", "A4", "े", ",", "20 E0 A4", "86", "प", "क", "E0 A5", "88", "स", "े", "ह", "E0 A5", "88", "ं", "?"]
G4O = ["न", "म", "स्त", "े", ",", "आप", "कैसे", "हैं", "?"]


def shards(parts, y, wide=13.3, h=1.15, size=30, rows=1, gap=.09, gold=False):
    """Hindi tokens in a row across the frame."""
    raw = lambda s: re.fullmatch(r"[0-9A-F ]+", s); g = VGroup(); per = -(-len(parts) // rows)
    for r in range(rows):
        ps = parts[r * per:(r + 1) * per]; ws = [max(.75, .19 * len(s) + .28) if raw(s) else (.8 if len(s) < 3 else 1.75) for s in ps]; k = (wide - gap * (len(ps) - 1)) / sum(ws); u = -wide / 2
        for s, w in zip(ps, ws):
            w *= k; x = u + w / 2; yy = y - r * (h + .16); b = RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=SOFT if raw(s) else INK, stroke_width=2.4, fill_color="#20242F" if raw(s) else "#4A4322", fill_opacity=1).move_to([x, yy, 0]); t = label(s, x, yy - .1, size * .74, SOFT) if raw(s) or s in ",?" else hindi(s, x, yy, size * 1.35)
            if t.width > w - .12: t.scale((w - .12) / t.width)
            t.set_z_index(3); g.add(VGroup(b, t)); u += w + gap
    return g


class Hidden(VoiceScene):
    T, sid = T, "s04_hidden"
    def construct(self):
        q = Queue(star=40980, level=.55); F = Fuse(" strawberry", [" strawberry"], 0, .1, 128, .16, (3, 8, 9)); back = RoundedRectangle(width=12.8, height=4.6, corner_radius=.4, stroke_width=0, fill_color=BG, fill_opacity=.72).move_to([0, .35, 0]).set_z_index(1); self.add(q, back); self.play(FadeIn(F), run_time=.35); self.on("a1", "hidden", d=-.1); face = VGroup(F.box[0], VGroup(*F.ink[1:])); n = VGroup(F.box[0].copy().set_fill("#1F2433"), label("41236", 0, 0, 165, INK, "BOLD").move_to(F.box[0]).set_z_index(7)); self.remove(F, *F.box, *F.ink); self.add(face); self.play(flip(face, n), run_time=.7); self.remove(face); self.add(n); self.on("a1", "what", d=-.1); self.play(q.to("pitch", .16), n.animate.scale(.7).set_opacity(.0), FadeOut(back), run_time=1.3, rate_func=smooth); self.remove(n)
        # ---- a sum on squared paper
        self.until(T["a2"] - .25); grid = VGroup(*[Line(A(x, -4), A(x, 4), color="#2A3042", stroke_width=1.6) for x in np.arange(-7, 7.1, .5)], *[Line(A(-7.2, y), A(7.2, y), color="#2A3042", stroke_width=1.6) for y in np.arange(-4, 4.1, .5)]).set_z_index(-1); self.play(q.to("level", 0), FadeIn(grid), run_time=.4); self.remove(q); a, b = "8302080", "3529456"; P, Q = Fuse(a, [a], .55, 1.35, 122, .3, tall=1.08), Fuse(b, [b], .55, -1.05, 122, .3, tall=1.08); plus = label("+", -5.4, -1.0, 122, INK); ln = Line(A(-5.9, -2.15), A(5.4, -2.15), color=INK, stroke_width=6); self.play(FadeIn(P), run_time=.4); self.play(FadeIn(Q), FadeIn(plus), Create(ln), run_time=.6); who = label("GPT-2", -5.75, 3.35, 44, GOLD)
        self.on("a2", "cuts", d=-.4); self.play(FadeIn(who), *P.to(["830", "20", "80"]), *Q.to(["35", "29", "456"]), run_time=.5); hot = P.settle() + Q.settle(); self.play(*[spark(b_, WRONG) for b_ in hot], run_time=.5)
        def seams():          # try to run a column line through both rows of cuts
            g = VGroup()
            for u, v in zip(range(2), range(2)):
                x, y = (P.box[u].get_right()[0] + P.box[u + 1].get_left()[0]) / 2, (Q.box[v].get_right()[0] + Q.box[v + 1].get_left()[0]) / 2; g.add(VMobject(stroke_color=WRONG if abs(x - y) > .1 else GOLD, stroke_width=7).set_points_smoothly([A(x, 2.95), A(x, 1.1), A((x + y) / 2, .64), A(y, .2), A(y, -2.0)] if abs(x - y) > .1 else [A(x, 2.95), A(x, .34), A(x, -2.1)]))
            return g.set_z_index(8)
        S = seams(); self.play(Create(S[0]), Create(S[1]), run_time=.7); self.on("a2", "add", d=-.3); self.play(*[s.animate(rate_func=there_and_back).shift(RIGHT * .12) for s in S], run_time=.7)
        # ---- GPT-4: threes, from the left
        self.on("b1", "tidier", d=-.4); w2 = label("GPT-4", -5.75, 3.35, 44, GOLD); self.play(FadeOut(S), FadeOut(who), FadeIn(w2), run_time=.25); self.play(*P.to(["830", "208", "0"]), *Q.to(["352", "945", "6"]), run_time=.6); hot = P.settle() + Q.settle(); self.on("b1", "left", d=-.4); ar = Arrow(A(-3.6, 3.2), A(4.8, 3.2), color=GOLD, stroke_width=7, buff=0, max_tip_length_to_length_ratio=.05); self.play(GrowArrow(ar), run_time=.6); self.on("b1", "wrong", d=-.3); lone = [P.box[2], Q.box[2]]; self.play(*[l.animate.set_stroke(WRONG, 6) for l in lone], run_time=.3); tr = VGroup(*[label(s, x, -3.0, 32, SOFT) for s, x in ()]); self.play(*[m.animate(rate_func=there_and_back).shift(DOWN * .12) for m in lone], run_time=.6)
        # ---- commas
        self.on("b2", "commas", d=-.35); c1, c2 = "8,302,080", "3,529,456"; cu = ["8", ",", "302", ",", "080"]; cv = ["3", ",", "529", ",", "456"]; P2, Q2 = Fuse(c1, cu, .7, 1.35, 108, .13, tall=1.12), Fuse(c2, cv, .7, -1.05, 108, .13, tall=1.12); self.play(FadeOut(ar), FadeOut(P, *P.box, *P.ink), FadeOut(Q, *Q.box, *Q.ink), FadeIn(P2), FadeIn(Q2), plus.animate.shift(LEFT * .75), run_time=.5); xs = [(P2.box[k].get_center()[0] + Q2.box[k].get_center()[0]) / 2 for k in (1, 3)]; V = VGroup(*[Line(A(x, 2.95), A(x, -2.1), color=GOLD, stroke_width=9) for x in xs]).set_z_index(4); self.on("b2", "thousands", d=-.5); self.play(Create(V), run_time=.5)
        self.on("b2", "gpt", d=-.25); G = VGroup(P2, Q2, plus, ln, V); self.play(G.animate.scale(.52).move_to([0, 2.05, 0]), FadeOut(w2), run_time=.6); B = VGroup(); full = 9.0; nm = [("8302080 + 3529456", 84.4, INK, -.75), ("8,302,080 + 3,529,456", 98.9, GOLD, -2.45)]
        fr = VGroup(*[Rectangle(width=full, height=.62, stroke_color=EDGE, stroke_width=2, fill_color="#1A1E29", fill_opacity=1).move_to([-5.9 + full / 2, y - .5, 0]) for *_, y in nm]); tx = VGroup(*[says(s, -5.9, y, 32, c) for s, _, c, y in nm]); self.play(FadeIn(fr), FadeIn(tx), run_time=.3); src = source("GPT-4, sums of 7 to 9 digits. Singh & Strouse 2024, figure 1"); self.play(FadeIn(src), run_time=.2)
        for (s, v, c, y), wd in zip(nm, ("84", "almost")):
            self.on("b2", wd, d=-.35); bar = Rectangle(width=full * v / 100, height=.62, stroke_width=0, fill_color=c, fill_opacity=.96).move_to([-5.9 + full * v / 200, y - .5, 0]); pc = says(f"{v}%", 3.4, y - .68, 56, c, "BOLD"); self.play(GrowFromEdge(bar, LEFT), FadeIn(pc), run_time=.55)
        # ---- whose text?
        self.until(T["c1"] - .3); self.clear_but(t=.3); E = ["Hello", ",", "how", "are", "you", "?"]; ew = [2.6, .9, 2.0, 1.9, 1.9, .9]; u = -sum(ew) / 2 - .3; en = VGroup()
        for s, w in zip(E, ew): en.add(tile(s, u + w / 2, 2.05, INK, 50, 1.3, w, fill="#4A4322")); u += w + .12
        hl = hindi(HI, 0, -1.15, 120); un = Line(A(-6, -2.35), A(6, -2.35), color=EDGE, stroke_width=4); self.play(FadeIn(hl, shift=UP * .2), run_time=.5); ec = label("6", 6.35, 1.8, 76, GOLD, "BOLD"); self.on("c2", "hello", d=-.3); self.play(LaggedStart(*[FadeIn(t, shift=UP * .15) for t in en], lag_ratio=.25), run_time=1.1); self.on("c2", "six", d=-.15); self.play(FadeIn(ec, scale=1.3), run_time=.3); self.on("c2", "hindi", d=-.4); qm = label("?", 0, -3.55, 110, GOLD, "BOLD"); self.play(FadeIn(qm, shift=UP * .15), hl.animate(rate_func=there_and_back).scale(1.06), run_time=.7); sc = Line(A(0, -.2), A(0, -2.2), color=GOLD, stroke_width=5).move_to([-6, -1.15, 0]); self.play(sc.animate.move_to([6, -1.15, 0]), run_time=1.8, rate_func=there_and_back); self.remove(sc)
        # ---- thirty-two
        self.until(T["d1"] - .15); sh = shards(G2, -2.1, h=1.2, size=34, rows=2); sh.shift(UP * .15); small_ = hindi(HI, -1.1, .35, 74); cnt = label("32", 5.55, .0, 110, GOLD, "BOLD"); r = np.random.default_rng(1); self.play(FadeOut(qm), Transform(hl, small_), run_time=.2); self.play(LaggedStart(*[FadeIn(s, target_position=[-4.2 + 6.4 * (k % 16) / 16, .35, 0], scale=.3) for k, s in enumerate(sh)], lag_ratio=.02), FadeIn(cnt, scale=1.4), run_time=.9)
        self.on("d2", "pages", d=0.); g2 = label("GPT-2", 3.8, .1, 34, SOFT); self.play(FadeIn(g2), run_time=.2); self.on("d2", "hindi", d=-.2); self.play(LaggedStart(*[s[0].animate(rate_func=there_and_back).set_fill("#4B5266") for s in sh], lag_ratio=.05), run_time=2.0); self.on("d2", "smaller", d=-1.0); let = hindi("न", -5.95, .35, 150, GOLD); self.play(hl.animate.set_opacity(.25), sh[0][0].animate.set_stroke(GOLD, 6), sh[1][0].animate.set_stroke(GOLD, 6), FadeIn(let), run_time=.4); th = VGroup(*[Line(A(-5.95, -.35), s.get_top(), color=GOLD, stroke_width=4) for s in sh[:2]]); self.play(Create(th), run_time=.4)
        # ---- fuse again
        self.on("e1", d=-.2); self.play(FadeOut(let), FadeOut(th), hl.animate.set_opacity(1), run_time=.25)
        def swap(new, n, who_):
            nonlocal sh, cnt, g2; ns = VGroup(*new); c = label(str(n), 5.55, .0, 110, GOLD, "BOLD"); g = label(who_, 3.8, .1, 34, SOFT); self.play(FadeOut(sh, scale=.97), FadeIn(ns, scale=1.03), FadeOut(cnt), FadeIn(c), FadeOut(g2), FadeIn(g), run_time=.45); self.play(*[spark(t[0]) for t in ns], run_time=.35); sh, cnt, g2 = ns, c, g
        self.on("e1", "20", d=-.4); swap(shards(G4, -2.0, h=1.6, size=44), 20, "GPT-4"); self.on("e1", "9", d=-.4); swap(shards(G4O, -2.0, h=1.8, size=62), 9, "GPT-4o")
        # ---- three lengths of queue
        self.until(T["e2"] - .15); self.clear_but(t=.3); tot = [(50257, "GPT-2", 32, -5.1), (100277, "GPT-4", 20, -1.25), (200019, "GPT-4o", 9, 3.85)]; W = VGroup(); top = 2.0; base = -2.25
        def block(n, x, seed):
            side = 4.9 * (n / 200019) ** .5; px = int(side * 135); c = int(56 * (n / 200019) ** .5); r_ = np.random.default_rng(seed); im = np.zeros((c * 8, c * 8, 4), np.uint8); v = (60 + 165 * r_.beta(1.2, 2.2, (c, c))).astype(np.uint8); big = np.kron(v, np.ones((8, 8), np.uint8)); m = np.kron(np.ones((c, c), np.uint8), np.pad(np.ones((6, 6), np.uint8), 1)); im[..., 0], im[..., 1], im[..., 2], im[..., 3] = big, (big * .97).astype(np.uint8), (big * .84).astype(np.uint8), 255 * m; q = ImageMobject(im); q.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bicubic"]); q.height = side; return q.move_to([x, base + side / 2, 0])
        bl = [block(n, x, k) for k, (n, _, _, x) in enumerate(tot)]; nm = VGroup(*[label(s, x, base - .6, 38, INK) for _, s, _, x in tot]); ct = VGroup(*[label(f"{n:,} tokens", x, base - 1.08, 27, SOFT) for n, _, _, x in tot]); hh = VGroup(*[label(f"{k}", x, b_.get_top()[1] + .25, 64, GOLD, "BOLD") for (_, _, k, x), b_ in zip(tot, bl)]); self.play(FadeIn(nm), *[FadeIn(b_, shift=UP * .2) for b_ in bl], FadeIn(hh[0]), run_time=.4); self.on("e2", "whose", d=-.2); self.play(FadeIn(hh[1], scale=1.3), run_time=.4); self.on("e2", "long", d=-.5); self.play(FadeIn(hh[2], scale=1.3), FadeIn(ct), run_time=.5); self.until(END - .4); self.clear_but(t=.35); print("animations:", self.renderer.num_plays)
