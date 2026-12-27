"""1.1, scene 11: who the one butler is. Passage and counts from The Moonstone (Gutenberg 155), computed in experiments/butler.py."""
from kit import *

T = dict(a1=0.6, a2=7.3, b1=11.7, c1=21.1, c2=27.2)
END = 35.9
MUSIC = [(0, .2), (7.3, .3), (10.2, 0), (11.6, 0), (12.5, .6), (21, .3), (24, .9), (27.5, .4), (33, .1), (34.5, .3)]
TXT = ["When they were gone, I went and had a look at the", "bedroom which had been got ready for our guest, and", "saw that all was straight. Then, being butler in my", "lady’s establishment, as well as steward (at my own", "particular request, mind, and because it vexed me to", "see anybody but myself in possession of the key of", "the late Sir John’s cellar)—then, I say, I fetched up"]
LO, HI = BUT["part"]; AT = BUT["butler_at"]; assert BUT["words_betteredge"] == 79640 and BUT["words_read"] == 177676


class Narrator(Voice):
    SID, T = "s11", T

    def construct(self):
        # ---- the page
        pg = VGroup(sheet(12.6, 6.2).move_to([0, .1, 0])); x0, y0, dy = -5.75, 2.05, .74; ls = [typed([s], x0, y0 - i * dy, 33, 0, PENCIL, "MEDIUM")[0] for i, s in enumerate(TXT)]; assert max(m.get_right()[0] for m in ls) < 6.0, max(m.get_right()[0] for m in ls); src = cite("Collins 1868, The Moonstone")
        self.play(FadeIn(pg, shift=UP * .3), *[FadeIn(m, shift=UP * .3) for m in ls], FadeIn(src), run_time=.5); self.on("a1", "gabriel", d=-.2); cut = lambda i, a, b: ls[i][len(TXT[i][:TXT[i].index(a)].replace(" ", "")):len(TXT[i][:TXT[i].index(b) + len(b)].replace(" ", ""))]; h1, h2 = cut(2, "being", "my"), cut(3, "lady", "steward"); on_ = set(h1) | set(h2); self.play(*[q.animate.set_opacity(.3) for m in ls for q in m if q not in on_], run_time=.6)
        self.on("a1", "being", d=-.1); m1, m2 = highlight(h1), highlight(h2); self.add(m1, *ls); self.play(swipe(m1), run_time=1.0, rate_func=linear); self.add(m2, *ls); self.play(swipe(m2), run_time=1.6, rate_func=linear); b = cut(2, "butler", "butler").copy(); self.play(b.animate(rate_func=there_and_back).scale(1.25), run_time=.7); self.remove(b)
        self.until(T["a2"] - .15); who = VGroup(RoundedRectangle(width=6.3, height=1.5, corner_radius=.2, stroke_color=GOLD, stroke_width=3, fill_color=NIGHT, fill_opacity=.97), words("Gabriel Betteredge", 42, INK, "SEMIBOLD").shift(UP * .28), words("the narrator", 34, GOLD, "SEMIBOLD").shift(DOWN * .36)).move_to([0, -1.55, 0]); self.play(FadeIn(who[0], shift=UP * .2), FadeIn(who[1], shift=UP * .2), run_time=.45); self.on("a2", "narrator", d=-.15); self.play(FadeIn(who[2], scale=1.3), run_time=.4)

        # ---- the whole book as lines of print, in the order it was read
        self.until(T["b1"] - .5); rng = np.random.default_rng(7); C, R_ = 9, 32; cw, gap, top, dl = 1.32, .15, 2.45, .158; n = 120; parts = [VMobject(stroke_width=0, fill_color="#717A90", fill_opacity=.75) for _ in range(n)]; spot = None; k_at = None
        X0 = -(C * cw + (C - 1) * gap) / 2
        for c in range(C):
            for r in range(R_):
                x, y = X0 + c * (cw + gap), top - r * dl; e = x + cw * (1 if rng.random() > .12 else rng.uniform(.3, .8)); base = (c * R_ + r) / (C * R_)
                while x < e - .06:
                    w = min(float(rng.choice([.07, .1, .13, .17, .21])), e - x); u = base + (x - X0 - c * (cw + gap)) / cw / (C * R_); parts[min(n - 1, int(u * n))].append_points(Rectangle(width=w, height=.062).move_to([x + w / 2, y, 0]).points)
                    if spot is None and u >= AT: spot = A([x + w / 2, y, 0]); k_at = int(u * n)
                    x += w + .04
        k0, k1 = round(LO * n), round(HI * n); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.35); head = words("everything the machine has read", 30, INK, "SEMIBOLD").move_to([X0, 3.1, 0], aligned_edge=LEFT); note = ours("ours: 79,640 of its words, 45%"); self.play(FadeIn(head), FadeIn(note), LaggedStart(*[FadeIn(p) for p in parts], lag_ratio=.01), run_time=.7)
        self.on("b1", "half", d=.4); told = words("told by the butler", 32, GOLD, "SEMIBOLD").move_to([-X0, 3.1, 0], aligned_edge=RIGHT); warm = "#D8B65A"; self.play(LaggedStart(*[p.animate.set_fill(warm, opacity=.8) for p in parts[k0:k1]], lag_ratio=.04), run_time=2.0); self.on("b1", "him"); self.play(FadeIn(told, shift=UP * .1), run_time=.4)
        self.on("b1", "listening", d=0); sweep = VGroup(*[p.copy().set_fill("#FFF3C4", opacity=1) for p in parts[k0:k1]]); self.play(LaggedStart(*[FadeIn(q, rate_func=there_and_back) for q in sweep], lag_ratio=.12), run_time=2.3); self.remove(sweep)
        L = tiles("BUTL", -3.0, .6, .68, 3, -1.02); lamp = halo(.58, .66, L[3].at, GOLD, .3, .11, 10, .1); self.on("b1", "didn't", d=-.6); self.play(FadeIn(lamp), FadeIn(L), run_time=.35); self.on("b1", "coming", d=-.05); self.play(Flip(L[3]), run_time=.4); self.play(Wiggle(L[3], scale_value=1.3), run_time=.6)

        # ---- one line that changes every page after it
        self.until(T["c1"] - .2); dot = Rectangle(width=.2, height=.08, stroke_width=0, fill_color="#FFF9DF", fill_opacity=1).move_to(spot); gl = halo(.2, .08, spot, GOLD, .55, .16, 12, .04); self.play(FadeOut(L), FadeOut(lamp), *[p.animate.set_fill("#717A90", opacity=.4) for p in parts], FadeOut(told), FadeIn(gl), FadeIn(dot, scale=4), run_time=.7)
        self.on("c1", "changes", d=-.1); self.play(LaggedStart(*[p.animate.set_fill(GOLD if k < k1 else "#E9DDB4", opacity=1 if k < k1 else .75) for k, p in enumerate(parts) if k >= k_at], lag_ratio=.05), run_time=2.6); y1 = words("for a reader", 32, GOLD, "SEMIBOLD").move_to([-X0, 3.1, 0], aligned_edge=RIGHT); self.play(FadeIn(y1), run_time=.3)

        # ---- to the machine, one tally
        self.until(T["c2"] - .35); self.play(*[FadeOut(p) for p in parts], FadeOut(head), FadeOut(y1), FadeOut(note), dot.animate.move_to([-4.3, .6, 0]).set_width(.6), gl.animate.scale(2).move_to([-4.3, .6, 0]), run_time=.7); mark = Line([-4.45, -1.0, 0], [-4.15, 2.2, 0], color=GOLD, stroke_width=22); one = words("one tally", 60, GOLD, "SEMIBOLD").move_to([-4.3, -1.75, 0]); note = ours("ours: the L in THE BUTLER, five letters of memory"); self.on("c2", "one", d=-.1); self.play(ReplacementTransform(dot, mark), FadeIn(one), FadeIn(note), run_time=.5)
        by, h = -2.85, .205; ln = Line([-1.9, by, 0], [6.3, by, 0], color=SLATE, stroke_width=1.6); t1 = bricks(BUT["L_with"], .3, by + .02, 1.3, h=h); n1 = VGroup(words("with it", 38, INK, "SEMIBOLD").move_to([.3, by - .38, 0]), words("14", 72, GOLD, "SEMIBOLD").move_to([.3, by + 14.27 * h + .5, 0])); self.on("c2", "single", d=-.1); self.play(Create(ln), drop(t1, .9), FadeIn(n1[0]), run_time=.95); self.on("c2", "fourteen", d=-.1); self.play(FadeIn(n1[1]), run_time=.35)
        self.until(T["c2"] + 4.45); gh = VGroup(*[Rectangle(width=1.3, height=h - .04, stroke_color=GOLD, stroke_width=2, stroke_opacity=.75, fill_color=GOLD, fill_opacity=.08).move_to([4.2, by + .02 + (k + .5) * h, 0]) for k in range(28)]); n2 = VGroup(words("without it", 38, INK, "SEMIBOLD").move_to([4.2, by - .38, 0]), words("28", 72, GOLD, "SEMIBOLD").move_to([5.6, by + 27.95 * h - .2, 0])); self.play(mark.animate.set_opacity(.15), gl.animate.set_opacity(0), one.animate.set_opacity(.3), FadeIn(n2[0]), LaggedStart(*[FadeIn(g) for g in gh], lag_ratio=.1), run_time=1.1); self.play(FadeIn(n2[1], scale=1.3), run_time=.35); self.play(Indicate(VGroup(t1, n1[1]), 1.03, "#FFF3C4"), run_time=.8)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
