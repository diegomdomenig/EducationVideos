"""1.3, scene 1: the counter has no card for a sentence you can finish yourself. All bars are an illustration."""
from kit import *

T = dict(a1=0.7, a2=5.5, a3=12.3, b1=15.1, b2=18.9, c1=22.5, c2=28.1, d1=34.6, d2=38.3, e1=42.8, e2=45.1, e3=48.1)
END = 57.4
MUSIC = [(0, .3), (9, .35), (17, .15), (19, 0), (25, .1), (32, .4), (40, .7), (47, 1), (53, .9)]
HAND = "Bradley Hand"


class Card(TimedScene):
    def construct(self):
        # ---- the drawer: record cards running off into the dark
        n = 34; wave, lift, sink = ValueTracker(-6), ValueTracker(0), ValueTracker(0); depth = lambda k: .925 ** k
        def drawer():
            g = VGroup(); w = wave.get_value(); d = sink.get_value()
            for k in range(n - 1, -1, -1):
                s = depth(k); y = .55 - 4.35 * s - 6 * d * d; up = .62 * s * np.exp(-((k - w) / 1.5) ** 2) + .02
                c = interpolate_color(ManimColor("#343C54"), ManimColor("#97A1BA"), np.exp(-((k - w) / 1.5) ** 2))
                g.add(RoundedRectangle(width=10.4 * s, height=1.5 * s, corner_radius=.1 * s, stroke_color=interpolate_color(ManimColor(BG), ManimColor("#C3CADB"), s ** .4), stroke_width=.9 + 1.9 * s, fill_color=interpolate_color(ManimColor(BG), c, s ** .3), fill_opacity=1).move_to([0, y + up, 0]))
                g.add(RoundedRectangle(width=1.1 * s, height=.24 * s, corner_radius=.05 * s, stroke_width=0, fill_color="#AAB3C8", fill_opacity=s ** .55).move_to([(-3.6 + 2.4 * (k % 4)) * s, y + up + .80 * s, 0]))
            return g
        D = always_redraw(drawer); self.add(D); self.play(wave.animate(rate_func=linear).set_value(-2), FadeIn(D), run_time=.5)
        S = strip(["the", "cat", "chased", "the", ""], 0, 3.05, 32, empty=1.8); S.move_to([0, 3.05, 0]); hole = S[4]; blink = hole[0].copy().set_stroke(GOLD, 3)
        self.until(T["a1"] + .5); self.play(LaggedStart(*[FadeIn(t, shift=UP * .2) for t in S], lag_ratio=.35), run_time=1.6)

        self.play(FadeIn(tag("illustration")), run_time=.4)

        # ---- a card is found, and read
        def card(head, items, col=PAPER, paper=True):
            r = RoundedRectangle(width=5.6, height=3.0, corner_radius=.12, stroke_color=INK, stroke_width=0, fill_color=col, fill_opacity=1); ink = PENCIL
            h = label(head, 0, 1.02, 26, ink, "SEMIBOLD"); ln = Line([-2.5, .82, 0], [2.5, .82, 0], stroke_width=1.5, color="#9A9484"); b = VGroup()
            for k, (s, p) in enumerate(items):
                y = .42 - k * .50; b.add(VGroup(typed([s], -2.4, y - .09, 24, 0, ink)[0], VGroup(*[Line([-1.05 + j * .125 + .13 * (j // 5), y - .14, 0], [-1.05 + j * .125 + .13 * (j // 5), y + .14, 0], stroke_width=3.6, color=ink) for j in range(p)])))
            return VGroup(r, h, ln, b).move_to([0, .55, 0])
        C = card("the cat chased the", [("mouse", 19), ("ball", 11), ("dog", 8), ("bird", 4)]); low = C.copy().scale(.38).move_to([0, -.9, 0])
        self.until(T["a2"] + .1); self.play(wave.animate(rate_func=smooth).set_value(8), run_time=1.5)
        self.play(Transform(low, C), wave.animate.set_value(6), run_time=.8); self.remove(low); self.add(C)
        for k, w in enumerate((.58, 1.58)):
            self.until(T["a3"] + w - .15); hl = highlight(C[3][k][0], "#E9B93C", .55).stretch_to_fit_width(1.15).align_to(C[3][k][0], LEFT).shift(LEFT * .06); self.add(C[0], C[1], C[2], hl, C[3])
            word = label(("mouse", "ball", "dog")[k], *hole.get_center()[:2] - np.array([0, .10]), 32, INK); self.play(swipe(hl), FadeIn(word, shift=DOWN * .15), run_time=.35); C.add(hl); last = word
            self.until(T["a3"] + (1.4, 2.3)[k]); self.play(FadeOut(word), run_time=.2)

        # ---- one word changes
        self.until(T["b1"] + .7); F = strip(["the", "ferret", "chased", "the", ""], 0, 3.05, 32, empty=1.8); F.move_to([0, 3.05, 0]); cat, fer = S[1], F[1]
        self.play(C.animate.scale(.3).move_to([0, -1.2, 0]).set_opacity(0), cat.animate.stretch(.02, 0), *[S[k].animate.move_to(F[k]) for k in (0, 2, 3, 4)], run_time=.6); self.remove(C, cat)
        full = fer.copy(); fer.stretch(.02, 0); self.play(Transform(fer, full), run_time=.35); self.remove(*S); self.add(F)
        self.until(T["b2"] + .5); self.play(wave.animate(rate_func=lambda t: t ** 1.5).set_value(n + 4), run_time=T["c1"] - T["b2"] - 1.5)
        gap = DashedVMobject(RoundedRectangle(width=5.6, height=3.0, corner_radius=.12, stroke_color=GOLD, stroke_width=3), num_dashes=54).move_to([0, .55, 0]); dark = RoundedRectangle(width=5.6, height=3.0, corner_radius=.12, stroke_width=0, fill_color=BG, fill_opacity=.88).move_to(gap)
        gh = label("the ferret chased the", 0, 1.57, 26, GOLD); z = label("0 times", 0, .25, 44, INK)
        self.until(T["c1"] - .9); self.play(FadeIn(dark), FadeIn(gap, scale=1.06), FadeIn(gh), run_time=.5); self.play(FadeIn(z, scale=.9), run_time=.4)
        self.until(T["c1"] + 3.0); self.play(LaggedStart(*[pop(F[k], 1.18) for k in range(4)], lag_ratio=.3), run_time=1.7)

        # ---- but you can finish it
        self.until(T["c2"] + .4); self.play(FadeOut(z), run_time=.4)
        self.until(T["d1"] - 3.1); b = F[4][0].copy().set_stroke(GOLD, 5); self.play(FadeIn(b), run_time=.35)
        for _ in range(2): self.play(b.animate.set_stroke(opacity=.15), run_time=.7); self.play(b.animate.set_stroke(opacity=1), run_time=.7)
        guess = [Text(s, font=HAND, font_size=43, color=INK).move_to(p).rotate(a) for s, p, a in (("something small…", [0, .85, 0], .03), ("rabbit", [-1.15, 0, 0], .06), ("mouse", [1.2, -.1, 0], -.05))]
        for g, t in zip((guess[2], guess[1], guess[0]), (.3, 1.15, 1.95)): self.until(T["d1"] + t); self.play(Write(g), run_time=.6)
        self.until(T["d2"] + 1.9)

        # ---- the test: tell it something about the cat, and watch the ferret
        sky = Sky(self, u=0, level=0, dust=.9); sky.show[:] = 0; pc, pf = np.array([-2.9, .1, 0]), np.array([2.9, .1, 0])
        self.play(*[FadeOut(o) for o in (gap, dark, gh, b, *guess)], run_time=.5); sc, sf = glow_dot(pc, .27), glow_dot(F[1].get_center(), .27, GOLD); lc, lf = label("cat", pc[0], -1.2, 56), label("ferret", pf[0], -1.2, 56, GOLD)
        self.bring_to_back(sky); self.play(sky.to("level", 1), sink.animate.set_value(1), *[FadeOut(F[k], shift=DOWN * .3) for k in (0, 2, 3, 4)], F[1][0].animate.set_opacity(0).set_stroke(opacity=0), run_time=1.2)
        self.remove(D); self.play(F[1][1].animate.scale(.05).move_to(pf).set_opacity(0), FadeIn(sf.move_to(pf), scale=.2), FadeIn(lf), run_time=.7); self.play(FadeIn(sc, scale=.2), FadeIn(lc), run_time=.5)
        self.until(T["e3"] + .3); note = tile("something new", pc[0], 2.3, INK, 42, 1.05); self.play(FadeIn(note, shift=DOWN * .3), run_time=.5); self.play(note.animate.scale(.15).move_to(pc).set_opacity(0), run_time=.5); self.remove(note)
        rs = [Circle(.2, color=INK, stroke_width=4).move_to(pc) for _ in range(3)]; self.play(LaggedStart(*[r.animate(rate_func=rate_functions.ease_out_quad).scale(26).set_stroke(opacity=0) for r in rs], lag_ratio=.3), Succession(Wait(1.5), FadeIn(q := label("?", pf[0], 1.05, 110, GOLD), scale=1.4, run_time=.5)), run_time=2.6); self.remove(*rs)
        self.until(T["e3"] + 5.1); self.play(pop(VGroup(q, sf), 1.15), run_time=.6)
        self.play(*[FadeOut(o) for o in (q, lc, lf)], sc.animate.move_to([-.36, 1.45, 0]).scale(.6), sf.animate.move_to([.36, 1.2, 0]).scale(.6), run_time=.8)
        t = words("Words as Directions", 84, INK, "SEMIBOLD").move_to([0, -.35, 0]); s = words("How to guess what you have never seen", 32, GOLD).move_to([0, -1.4, 0])
        self.play(FadeIn(t, shift=UP * .15), FadeIn(s), run_time=.6)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects if o is not sky], sky.to("level", 0), run_time=.5); print("animations:", self.renderer.num_plays)
