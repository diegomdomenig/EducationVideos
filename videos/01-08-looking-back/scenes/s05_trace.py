"""1.8, scene 5: the paper's own weights for one sentence, drawn as light. Data: data/paper.json, read from the pixels of Figure 3(a)."""
from kit import *

T = dict(a1=0.6, a2=2.7, a3=4.5, b1=9.0, b2=12.3, b3=16.8, c1=24.2, c2=27.6, d1=33.0, d2=35.3, d3=43.4, e1=48.8, e2=52.3, f1=58.5, f2=60.7, f3=65.7, f4=72.1)
END = 76.0
MUSIC = [(0, .3), (10, .5), (30, .6), (40, .15), (44, .8), (60, .6), (75, .3)]
CW, CH, X0, Y0 = .675, .328, -4.9, 1.28          # one square, and the top left corner of the grid
cx = lambda j: X0 + (j + .5) * CW
cy = lambda i: Y0 - (i + .5) * CH
seen = lambda w: float(np.clip(w, 0, 1)) ** .75   # a little brighter than the weight, or the small ones vanish on a phone


def square(i, j, level=None): return Rectangle(width=CW - .05, height=CH - .045, stroke_width=0, fill_color=GOLD, fill_opacity=seen(W[i, j]) if level is None else level).move_to([cx(j), cy(i), 0])


class Trace(VoiceScene):
    T, sid = T, "s05_trace"

    def row(self, i, rt):
        """Look, leave a footprint, then write: light falls, stays in the row, gathers to the left, and the word appears."""
        js = [j for j in range(14) if W[i, j] > .025]; top = 1.50; bs = {j: VGroup().set_z_index(2) for j in js}
        for j in js: bs[j].become(shaft(A(cx(j), top), A(cx(j), top - .02), .2, .2, 0))
        self.add(*bs.values()); sq = VGroup(*[square(i, j) for j in range(14) if W[i, j] > .012]).set_z_index(1)
        self.play(*[shine(bs[j], A(cx(j), top), A(cx(j), cy(i)), .22, CW - .06, .8 * seen(W[i, j])) for j in js], *[self.en[j].animate.set_color(mix(SOFT, GOLD, 1.5 * W[i, j])) for j in js], run_time=rt * .36)
        far = max(js); self.play(FadeIn(sq), run_time=rt * .14); self.play(ShowPassingFlash(Line(A(cx(far), cy(i)), A(X0 - .15, cy(i)), color=GOLD, stroke_width=7).set_z_index(3), time_width=.5), *[bs[j].animate.set_opacity(0) for j in js], run_time=rt * .3); self.remove(*bs.values())
        self.sq[i] = sq; self.play(FadeIn(self.fr[i], shift=LEFT * .12), *[self.en[j].animate.set_color(SOFT) for j in js], run_time=rt * .2)

    def construct(self):
        self.sq = {}; seeds = [some(3, 60 + j) for j in range(14)]
        self.en = VGroup(*[words("end" if w == "<end>" else w, 24, SOFT).rotate(PI / 2) for w in EN]); [m.move_to([cx(j), 2.12, 0], aligned_edge=DOWN) for j, m in enumerate(self.en)]; self.en[12].move_to([cx(12), 2.2, 0])
        self.fr = VGroup(*[typed(["end" if w == "<end>" else w], 0, cy(i) - .075, 21, 0, INK, "SEMIBOLD")[0] for i, w in enumerate(FR)]); [m.shift(RIGHT * (X0 - .14 - m.get_right()[0])) for m in self.fr]
        cs = VGroup(*[case(cx(j), 1.66, seeds[j], 1, .60, .26) for j in range(14)]); [thin(c, 1.5) for c in cs]
        lines = VGroup(*[Line(A(X0, Y0 - k * CH), A(X0 + 14 * CW, Y0 - k * CH), stroke_width=1.2, color="#2A3040") for k in range(16)], *[Line(A(X0 + k * CW, Y0), A(X0 + k * CW, Y0 - 15 * CH), stroke_width=1.2, color="#2A3040") for k in range(15)])
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * .1) for c in cs], lag_ratio=.05), LaggedStart(*[FadeIn(m) for m in self.en], lag_ratio=.05), run_time=1.0); self.play(Create(lines, lag_ratio=.03), run_time=1.4)
        self.on("a2", "numbers", d=-.6); gh = VGroup(*[square(i, j, .5 * seen(W[i, j])) for i in range(15) for j in range(14) if W[i, j] > .012]); self.play(LaggedStart(*[FadeIn(q) for q in gh], lag_ratio=.04), run_time=1.6); src = cite2("Bahdanau et al.", "2014, Fig. 3(a)"); self.on("a3", "paper", d=-.3); self.play(FadeIn(src), run_time=.3); self.on("a3", "pixels", d=-.4); r = Rectangle(width=14 * CW + .1, height=15 * CH + .1, stroke_color=GOLD, stroke_width=3).move_to([X0 + 7 * CW, Y0 - 7.5 * CH, 0]); self.play(ShowPassingFlash(r, time_width=.7), run_time=1.3)
        # ---- look, footprint, word
        self.on("b1", "looks", d=-1.5); self.play(FadeOut(gh, lag_ratio=.02), run_time=.8); self.row(0, 3.2); self.until(self.T["b2"] + 2.2); self.row(1, 2.6)
        self.on("b3", "english", d=-.1); self.play(LaggedStart(*[m.animate(rate_func=there_and_back).set_color(INK) for m in self.en], lag_ratio=.06), run_time=1.5); self.on("b3", "french", d=-.2); g = Line(A(X0 - 1.95, cy(0) + .1), A(X0 - 1.95, cy(14)), stroke_width=4, color=GOLD); self.play(ShowPassingFlash(g, time_width=.6), run_time=1.0)
        self.on("b3", "brighter", d=-.1); r = Rectangle(width=CW, height=CH, stroke_color=INK, stroke_width=3).move_to([cx(1), cy(1), 0]).set_z_index(4); n = label("0.89", 5.45, cy(1) - .09, 28, GOLD); self.play(Create(r), FadeIn(n), run_time=.4); self.on("b3", "suitcase", d=.2); self.play(FadeOut(r, n), run_time=.3)
        self.until(self.T["c1"]); self.row(2, 1.7); self.row(3, 1.7)
        d = DashedLine(A(X0, Y0), A(X0 + 14 * CW, Y0 - 15 * CH), dash_length=.12, color=INK, stroke_width=3).set_opacity(.75).set_z_index(3); self.on("c2", "straight", d=-.3); self.play(Create(d), run_time=1.3); self.until(self.T["d1"] - .9); self.play(FadeOut(d), run_time=.4)
        # ---- zone
        q = Rectangle(width=14 * CW, height=CH, stroke_color=GOLD, stroke_width=2.5).move_to([X0 + 7 * CW, cy(4), 0]).set_z_index(4); self.on("d1", "zone", d=-.5) if any(w == "zone" for w, _ in WORDS[self.sid]["d1"]) else self.until(self.T["d1"] + .5); self.play(FadeIn(q), run_time=.3)
        self.on("d2", "jumps", d=-.2); self.play(FadeOut(q), run_time=.15); self.row(4, 1.6); a = label("Area  71%", 5.65, cy(4) - .09, 26, GOLD); self.on("d2", "71", d=-.1); self.play(FadeIn(a), run_time=.3); b = label("made up: 72%", 5.65, cy(4) - .55, 21, SOFT); self.on("d2", "borrowed", d=-.3); self.play(FadeIn(b), run_time=.3)
        self.until(self.T["d3"] - .35); self.play(FadeOut(b), run_time=.2); self.row(5, 1.6); self.on("d3", "european", d=-1.0); self.row(6, 1.6); e = VGroup(label("Economic  76%", 5.75, cy(5) - .09, 20, GOLD), label("European  97%", 5.75, cy(6) - .09, 20, GOLD)); self.play(FadeIn(e), a.animate.scale(.85), run_time=.3)
        # ---- the rest
        self.until(self.T["e1"] - .1); self.play(FadeOut(a, e), run_time=.2); left = self.T["e2"] - .1 - self.renderer.time
        for i in range(7, 15): self.row(i, left / 9.8)
        best = [A(cx(int(np.argmax(W[i]))), cy(i)) for i in range(15)]; self.on("e2", "kink", d=-.2); p = polyline(best, INK, 4).set_z_index(4); self.play(Create(p), run_time=2.0); el = Ellipse(width=2.85, height=1.75, stroke_color=GOLD, stroke_width=4).move_to([cx(4.95), cy(4.7), 0]).set_z_index(5); self.play(Create(el), run_time=.6)
        # ---- la
        self.until(self.T["f1"] - .3); self.play(FadeOut(p, el), run_time=.35); self.on("f1", "before", d=-.3); other = [m for i, s in self.sq.items() if i != 3 for m in (s, self.fr[i])]; self.play(*[m.animate.set_opacity(.15) if m in self.fr.submobjects else m.animate.fade(.8) for m in other], run_time=.5)
        for j, w, v, k in ((3, "the", "61", "the  61%"), (6, "Area", "27", "Area  27%")):
            self.on("f2", v, d=-.2); r = Rectangle(width=CW, height=CH, stroke_color=INK, stroke_width=3).move_to([cx(j), cy(3), 0]).set_z_index(4); n = label(k, 5.65, cy(3) - .09 - (.5 if j == 6 else 0), 26, GOLD); s = VGroup(shaft(A(cx(j), 1.5), A(cx(j), cy(3)), .22, CW - .06, .6 * seen(W[3, j]))); self.play(FadeIn(r, n, s), self.en[j].animate.set_color(GOLD), run_time=.4)
        self.on("f3", "le", d=-.3) if any(w == "le" for w, _ in WORDS[self.sid]["f3"]) else self.on("f3", "the", d=-.2); le = VGroup(label("le ?", 4.95 + .15, cy(8), 30, INK), label("la ?", 6.2, cy(8), 30, INK)); self.play(FadeIn(le), run_time=.3); self.on("f3", "noun", d=-.2); z = label("la zone", 5.65, cy(8), 34, GOLD); self.play(FadeOut(le), run_time=.15); self.play(FadeIn(z), self.fr[4].animate.set_opacity(1), run_time=.35)
        self.on("f4", "explanation", d=-.3); pk = label("peeking ahead?", 5.7, cy(10), 23, INK); self.play(FadeIn(pk), run_time=.3); self.until(END - .45); self.out(t=.4); print("animations:", self.renderer.num_plays)
