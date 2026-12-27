"""2.11, scene 2: byte-pair encoding by hand, on the four words of Sennrich et al."""
from kit import *

T = dict(a1=0.4, a2=2.5, b1=9.2, b2=15.3, c1=20.7, c2=28.0, d1=35.4, e1=40.7, e2=49.4, f1=55.6, f2=62.6)
END = 72.5
MUSIC = [(0, .5), (17, .25), (22, .6), (45, .5), (60, .5)]
Y = [3.0, 1.62, .24, -1.14, -2.52]


class Four(VoiceScene):
    T, sid = T, "s02_four"
    def construct(self):
        S, mk = 37, lambda s, x, y: Fuse(s, None, x, y, 37, .10); W = {"low": [mk("low", -4.9 + 2.45 * k, Y[0]) for k in range(5)], "lower": [mk("lower", -4.45 + 3.55 * k, Y[1]) for k in range(2)], "newest": [mk("newest", -4.45 + 4.45 * (k % 3), Y[2 + k // 3]) for k in range(6)], "widest": [mk("widest", -4.45 + 4.45 * k, Y[4]) for k in range(3)]}; every = [w for v in W.values() for w in v]
        r = np.random.default_rng(2); first = [W[k][0] for k in W]; self.play(LaggedStart(*[FadeIn(w, shift=DOWN * r.uniform(.3, .9)) for w in first], lag_ratio=.15), run_time=1.1)
        self.on("a2", "four", d=-.2); self.play(LaggedStart(*[FadeIn(w, shift=RIGHT * .5) for v in W.values() for w in v[1:]], lag_ratio=.07), run_time=1.5); self.on("a2", "single", d=-.3); self.play(LaggedStart(*[g.animate(rate_func=there_and_back).set_color(GOLD) for w in every for g in w.ink], lag_ratio=.02), run_time=1.3)
        def ring(w, i, j, c=GOLD):          # a light round the letters i to j of a word
            b = [q for q, (a, z) in zip(w.box, w.spans()) if z > i and a <= j]; g = VGroup(*b); return RoundedRectangle(width=g.width + .10, height=g.height + .10, corner_radius=.14, stroke_color=c, stroke_width=5).move_to(g).set_z_index(8)
        # ---- lights run over all neighbours
        self.on("b1", "two", d=-.2); runs = [ring(w, i, i + 1, INK) for w in every for i in range(len(w.text) - 1)]; self.play(LaggedStart(*[Succession(FadeIn(q, run_time=.15), FadeOut(q, run_time=.3)) for q in runs], lag_ratio=.035), run_time=3.2); self.remove(*runs)
        demo = W["lower"][0]; self.on("b2", d=-.1); pan = VGroup(label("?", 4.85, Y[1] - .22, 90, GOLD, "BOLD")); self.play(FadeIn(pan, scale=1.2), run_time=.3); more = [ring(w, i, i + 1, SOFT) for w in every for i in range(len(w.text) - 1)]; r.shuffle(more); self.play(LaggedStart(*[Succession(FadeIn(q, run_time=.2), FadeOut(q, run_time=.4)) for q in more], lag_ratio=.05), run_time=3.6); self.remove(*more)
        # ---- e and s, nine times
        def board(p, q, n, step=None, c=GOLD): a, b = label(f"{p} + {q}", 0, Y[1] - .16, 50, c), label(f"{n}×", 6.2, Y[1] - .16, 50, INK); return VGroup(a.shift(RIGHT * (5.45 - a.get_right()[0])), b)
        self.on("c1", "e", d=-.25); hot = [(w, 3) for w in W["newest"]] + [(w, 3) for w in W["widest"]]; bd = board("e", "s", 0); self.play(FadeOut(pan), FadeIn(bd), run_time=.25); R = []
        for k, (w, i) in enumerate(hot): q = ring(w, i, i + 1); R.append(q); nb = board("e", "s", k + 1); self.remove(bd); bd = nb; self.add(bd); self.play(FadeIn(q, scale=1.25), run_time=.17)
        self.on("c1", "t", d=-.2); alt = [ring(w, 4, 5, INK) for w, _ in hot]; b2 = board("s", "t", 9, c=INK); self.play(*[FadeIn(q) for q in alt], *[q.animate.set_stroke(opacity=.25) for q in R], FadeOut(bd), FadeIn(b2), run_time=.3); self.on("c1", "taking", d=-.2); bd = board("e", "s", 9); self.play(*[FadeOut(q) for q in alt], *[q.animate.set_stroke(opacity=1) for q in R], FadeOut(b2), FadeIn(bd), run_time=.3)
        parts = {"newest": list("new") + ["es", "t"], "widest": list("wid") + ["es", "t"]}; self.on("c2", "one", d=-.3); self.play(*[FadeOut(q) for q in R], run_time=.15); melt(self, [(w, parts[w.text]) for w, _ in hot], .45, tail=.45); step = label("step 1", 0, -3.78, 36, SOFT); self.play(FadeIn(step), run_time=.2)
        self.on("c2", "again", d=-.2); self.play(FadeOut(bd), run_time=.15); bd = board("es", "t", 0); self.add(bd)
        for k, (w, i) in enumerate(hot): nb = board("es", "t", k + 1); self.remove(bd); bd = nb; self.add(bd); q = ring(w, 3, 5); self.play(Succession(FadeIn(q, run_time=.1), FadeOut(q, run_time=.12)), run_time=.15)
        def tick(k): nonlocal step; n = label(f"step {k}", 0, -3.78, 36, SOFT); self.remove(step); step = n; self.add(step)
        self.on("c2", "often", d=-.3); tick(2); melt(self, [(w, list(w.text[:3]) + ["est"]) for w, _ in hot], .45, tail=.45); ends = [w.box[-1] for w, _ in hot]
        self.on("d1", "words", d=-.3); self.play(*[b.animate(rate_func=there_and_back).set_fill("#5A4F1E") for b in ends], run_time=1.0); self.on("d1", "count", d=-1.0); self.play(LaggedStart(*[spark(b, GOLD, 6, .4) for b in ends], lag_ratio=.12), run_time=1.3)
        # ---- the other steps
        def go(k, a, b, n, moves, t=.32): nonlocal bd; self.remove(bd); bd = board(a, b, n); self.add(bd); tick(k); melt(self, moves, t, tail=.3)
        lows = W["low"] + W["lower"]; tailof = lambda w: ["e", "r"] if w.text == "lower" else []; self.on("e1", "l", d=-.1); go(3, "l", "o", 7, [(w, ["lo", "w"] + tailof(w)) for w in lows]); go(4, "lo", "w", 7, [(w, ["low"] + tailof(w)) for w in lows]); self.on("e1", "n", d=-.2); go(5, "n", "e", 6, [(w, ["ne", "w", "est"]) for w in W["newest"]]); go(6, "ne", "w", 6, [(w, ["new", "est"]) for w in W["newest"]]); self.on("e1", "new", d=-.1); go(7, "new", "est", 6, [(w, ["newest"]) for w in W["newest"]], .5)
        self.on("e2", "single", d=-.3); self.play(*[w.ink.animate.set_color(GOLD) for w in W["newest"]], *[w.box.animate.set_stroke(GOLD) for w in W["newest"]], run_time=.4); self.on("e2", "lower", d=-.2); self.play(*[w.ink.animate.set_color(INK) for w in W["newest"]], *[w.box.animate.set_stroke(INK) for w in W["newest"]], *[w.ink.animate.set_color(GOLD) for w in W["lower"]], run_time=.4); self.on("e2", "loose", d=-.2); self.play(*[a.animate(rate_func=there_and_back).shift(UP * .14) for w in W["lower"] for a in (*w.box[1:], *w.ink[3:])], run_time=.9)
        # ---- 1994: a way to make files smaller
        self.until(T["f1"] - .25); self.clear_but(t=.3); ttl = label("byte-pair encoding", 0, 2.75, 66, INK, "BOLD"); self.play(FadeIn(ttl), run_time=.35); ln = "abcabcababcabcabcab"; F = Fuse(ln, None, 0, .35, 46, .10); by = label("Philip Gage, 1994", 0, -2.95, 38, SOFT); bar = Rectangle(width=11.8, height=.36, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([0, -1.55, 0]); bl = label("size of the file", 0, -1.13, 26, SOFT); self.play(FadeIn(F), FadeIn(bar), FadeIn(bl), run_time=.35)
        self.on("f1", "philip", d=-.1); self.play(FadeIn(by), run_time=.3); cutp = lambda s, ps: (lambda out: out)(re.findall("|".join(ps) + "|.", s)); seq = [["ab"], ["abc", "ab"], ["abcabc", "abc", "ab"]]
        for k, ps in enumerate(seq): p = cutp(ln, ps); self.play(*F.to(p), bar.animate.stretch_to_fit_width(11.8 * len(p) / 19), run_time=.6); hot = F.settle(); self.play(*[spark(b, t=.35) for b in hot], run_time=.35)
        # ---- the paper with our four words
        self.until(T["f2"] - .15); self.clear_but(t=.3); pg = sheet(11.6, 7.1).move_to([0, .05, 0]); D = "#1C1E26"; t1 = label("Neural Machine Translation of Rare Words", 0, 2.75, 37, D, "BOLD"); t2 = label("with Subword Units", 0, 2.17, 37, D, "BOLD"); by = label("Rico Sennrich  ·  Barry Haddow  ·  Alexandra Birch", 0, 1.45, 29, "#3C404C"); ab = ink_lines(9.8, 4, gap=.26).move_to([0, .72, 0])
        code = typed(["vocab = {'l o w </w>' : 5, 'l o w e r </w>' : 2,", "'n e w e s t </w>':6, 'w i d e s t </w>':3}"], -5.35, -.95, 37, .82, D); cap = label("Algorithm 1", 0, -.1, 26, "#6A6E7A"); foot = ink_lines(9.8, 3, gap=.26).move_to([0, -2.75, 0]); H = VGroup(*[highlight(c, "#FFD34D", .95) for c in code]); self.play(FadeIn(Group(pg, ab, foot, cap), shift=UP * .3), FadeIn(VGroup(t1, t2, by, code), shift=UP * .3), run_time=.45); src = source("arXiv:1508.07909, page 4, 2015"); self.add(src)
        self.on("f2", "rico", d=-.1); hb = highlight(by, "#FFD34D", .6); self.add(hb, by); self.play(swipe(hb), run_time=1.5); self.on("f2", "four", d=-.4); [(self.add(h, code), self.play(swipe(h), run_time=.45)) for h in H]; self.until(END - .4); self.clear_but(t=.35); print("animations:", self.renderer.num_plays)
