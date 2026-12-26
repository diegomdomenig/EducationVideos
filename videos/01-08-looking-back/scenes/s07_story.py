"""1.8, scene 7: a bright square is not an explanation. The review and the two words are from Jain & Wallace 2019, Figure 1; the light on them is an illustration."""
from kit import *

T = dict(a1=0.4, a2=1.8, a3=5.7, b1=12.0, b2=15.3, b3=20.7, b4=22.4, b5=27.4, c1=34.0, c2=41.9, c3=45.1, d1=48.6, d2=51.8, d3=55.4)
END = 62.2
MUSIC = [(0, .3), (16, .4), (36, .2), (42, .0), (45, .4), (60, .7), (74, .4)]


class Story(VoiceScene):
    T, sid = T, "s07_story"

    def construct(self):
        # ---- the row for la, once more
        cw, x0, y = .86, -4.6, .25; cx = lambda j: x0 + j * cw; en = VGroup(*[words("end" if w == "<end>" else w, 25, GOLD if j in (3, 6) else SOFT).rotate(PI / 2).move_to([cx(j), .75, 0], aligned_edge=DOWN) for j, w in enumerate(EN)]); box = VGroup(*[Rectangle(width=cw - .06, height=.62, stroke_color="#2A3040", stroke_width=1.5, fill_color=GOLD, fill_opacity=float(W[3, j]) ** .75).move_to([cx(j), y, 0]) for j in range(14)]); la = label("la", -5.6, y - .13, 40); src = cite("weights: Bahdanau et al. 2014, Figure 3(a)")
        self.play(FadeIn(en, box, la, src), run_time=.4); self.on("a2", "2" if has(self, "a2", "2") else "two", d=-.2); rs = [Rectangle(width=cw, height=.7, stroke_color=INK, stroke_width=4).move_to([cx(j), y, 0]) for j in (3, 6)]; self.play(*[Create(r) for r in rs], run_time=.4); s = label("“it's peeking ahead at the noun”", 0, -1.25, 38, INK); self.on("a2", "why", d=-.2); self.play(FadeIn(s, shift=UP * .1), run_time=.4)
        self.on("a3", "explain", d=-.3); hl = Rectangle(width=s.width + .3, height=.7, stroke_width=0, fill_color=GOLD, fill_opacity=.22).move_to(s).set_z_index(-1); self.add(hl); self.play(swipe(hl), run_time=.5); q = label("?", s.get_right()[0] + .5, -1.32, 64, GOLD); self.play(FadeIn(q, scale=1.5), run_time=.35)
        # ---- a film review
        self.until(self.T["b1"] - .3); self.out(); names = label("Sarthak Jain and Byron Wallace, 2019", 0, 3.2, 28, SOFT); src = cite("Jain & Wallace 2019, Figure 1"); il = note(); R = flow("… to see if there was anything worth i finally watched the movie what a waste of time …".split(), 0, 1.3, 11.5, 30, .72, .13, .95); self.play(FadeIn(names, src), FadeIn(R, lag_ratio=.03), run_time=.7)
        ws = "… to see if there was anything worth i finally watched the movie what a waste of time …".split(); kw, k2 = ws.index("waste"), ws.index("was")
        eye = A(0, -1.75); node = packer(0, -1.95, .5); vd = VGroup(tile("negative", 3.6, -1.95, size=32, h=.8)); w1 = Line(A(.55, -1.95), A(2.55, -1.95), stroke_width=3, color=WIRE); self.on("b2", "negative", d=-.4); self.play(FadeIn(node, w1), run_time=.3); self.play(FadeIn(vd), beam(w1), run_time=.4)
        ray = lambda k, w: shaft(A(0, -1.45), R[k].get_center(), .08, R[k].width * .9, w).set_z_index(-1); self.on("b2", "waste", d=-.3); a = VGroup(ray(kw, .85), *[ray(k, .10) for k in (2, 9, 13)]); self.play(FadeIn(a, il), R[kw][0].animate.set_stroke(GOLD, 4), run_time=.45); self.on("b3", "reason", d=-.2); why = label("because of “waste” ?", -3.9, -2.05, 28, SOFT); self.play(FadeIn(why), run_time=.3)
        self.until(self.T["b4"]); fz = label("everything else frozen", 0, -3.0, 25, SOFT); self.play(FadeOut(why), FadeIn(fz), run_time=.3); self.on("b4", "different", d=-.3); self.on("b5", "was", d=-.6); b = VGroup(ray(k2, .85), *[ray(k, .10) for k in (1, 7, 12)]); self.play(FadeOut(a), R[kw][0].animate.set_stroke(INK, 2), run_time=.25); self.play(FadeIn(b), R[k2][0].animate.set_stroke(GOLD, 4), run_time=.35)
        self.on("b5", "same", d=-.4); self.play(beam(w1), vd[0][0].animate.set_stroke(GOLD, 5), run_time=.6); sm = label("still “negative”", 3.6, -2.95, 27, GOLD); self.play(FadeOut(fz), FadeIn(sm), run_time=.3)
        # ---- two titles
        self.until(self.T["c1"] - .2); self.out(); S = [VGroup(sheet(5.7, 3.7), label(t1, 0, .75, 30, PENCIL), label(t2, 0, .3, 30, PENCIL), label(by, 0, -.35, 20, "#6B665A"), ink_lines(4.6, 4).move_to([0, -1.1, 0])).move_to([x, .2, 0]) for t1, t2, by, x in (("Attention is", "not Explanation", "Jain & Wallace, 2019", -3.35), ("Attention is", "not not Explanation", "Wiegreffe & Pinter, 2019", 3.35))]; self.play(FadeIn(S[0], shift=UP * .2), run_time=.4); self.on("c1", "team", d=-.2); self.play(FadeIn(S[1], shift=UP * .2), run_time=.4)
        self.on("c2", "mean", d=-.4); d = label("what counts as an explanation?", 0, -2.75, 34, INK); self.play(FadeIn(d), run_time=.35)
        # ---- into the case
        self.until(self.T["c3"] - .1); self.out(); c = Case(0, -.4, some(9, 66), 1, 3.0, 1.1); t = tile("Area", 0, 2.3, GOLD, 34); bm = shaft(A(0, -3.9), A(0, -1.1), .1, 2.2, .7).set_z_index(-1); self.play(FadeIn(c, t, il), run_time=.4); self.on("c3", "careful", d=-.3); self.play(FadeIn(bm), run_time=.35); self.on("d1", "isnt", d=-.3) if has(self, "d1", "isnt") else self.until(self.T["d1"] + .8); self.play(FadeOut(bm), t.animate.move_to([0, 2.4, 0]), c.to(w=12.4, h=2.4, y=.2), run_time=1.1)
        L = [("The", .13), ("agreement", .18), ("European", .42), ("Economic", .66), ("Area", 1.), ("was", .66), ("signed", .42), ("August", .18), ("1992", .13)]; xs = np.linspace(-1, 1, 9) * 5.455; W3 = VGroup(*[label(s, x, -2.75 if k % 2 else -2.2, 24 + 14 * v, mix(BG, GOLD if s == "Area" else INK, .25 + .75 * v)) for k, ((s, v), x) in enumerate(zip(L, xs))]); self.play(c.glow([v for _, v in L]), run_time=.5); self.on("d2", "whole", d=-.5); od = sorted(range(9), key=lambda k: abs(k - 4)); self.play(LaggedStart(*[FadeIn(W3[k]) for k in od], lag_ratio=.15), run_time=1.2)
        self.on("d3", "opened", d=-.3); f = SurroundingRectangle(t, color=GOLD, buff=.12, corner_radius=.15, stroke_width=4); ok = label("which one was opened", 3.3, 2.31, 25, GOLD); self.play(Create(f), FadeIn(ok), run_time=.4); self.on("d3", "taken" if has(self, "d3", "taken") else "out", d=-.3); qs = VGroup(*[label("?", x, .12, 42, GOLD) for x in xs]).set_z_index(6); no = label("what was taken out?", -3.3, 2.31, 25, SOFT); self.play(c.glow([.12] * 9), FadeIn(qs, lag_ratio=.05), FadeIn(no), run_time=.6)
        self.until(END - .45); self.out(t=.4); print("animations:", self.renderer.num_plays)
