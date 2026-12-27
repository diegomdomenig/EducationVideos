"""1.7, scene 1: a translator that reads English backwards and gets better. Scores from Sutskever et al. 2014, section 3.3."""
from kit import *

T = dict(a1=0.4, a2=8.7, b1=11.7, b2=14.2, c1=23.0, c2=28.8, d1=38.0, d2=42.0, d3=44.4)
END = 57.5
MUSIC = [(0, .4), (9, .6), (14, .3), (30, .4), (38, .7), (42, .3), (52, .8), (56, .5)]


class Backwards(VoiceScene):
    T, sid = T, "s01_backwards"

    def construct(self):
        yE, yF = 2.1, -2.1; en = strip(EN, 0, yE, 34, .16, center=True); fr = strip(FR, 0, yF, 34, .16, center=True); box = RoundedRectangle(width=4.2, height=1.25, corner_radius=.22, stroke_color=INK, stroke_width=3, fill_color=NODE, fill_opacity=1); nm = label("translator", 0, -.12, 34)
        l1, l2 = Line(A(0, 1.62), A(0, .7), stroke_width=3, color=WIRE), Line(A(0, -.7), A(0, -1.62), stroke_width=3, color=WIRE); eL, fL = label("English", -6.0, yE - .1, 24, SOFT), label("French", -6.0, yF - .1, 24, SOFT); ill = note()
        self.play(FadeIn(en, box, nm, l1, l2, eL, fL, ill), run_time=.45); self.on("a1", "network"); self.play(beam(l1), run_time=.5); self.play(beam(l2), LaggedStart(*[FadeIn(t, shift=DOWN * .15) for t in fr], lag_ratio=.35), run_time=1.6)
        self.on("a2", "every", d=-.3); reverse(self, en); self.play(*[t[0].animate.set_stroke(GOLD) for t in en], run_time=.35)
        # ---- the French stays, learning and testing alike
        self.on("b1", "french"); gl = VGroup(*[t[0].copy().set_fill(opacity=0).set_stroke(INK, 5, 0) for t in fr]); self.play(LaggedStart(*[q.animate(rate_func=there_and_back).set_stroke(opacity=1) for q in gl], lag_ratio=.3), run_time=1.5); self.remove(gl)
        rows = [("learning", "morning every coffee drinks she", "elle boit du café tous les matins"), ("learning", "late was train the", "le train était en retard"), ("testing", "cold is sea the", "la mer est froide")]; old, oldf = en, fr
        for k, (w, e, f) in enumerate(rows):
            if k == 0: self.on("b2", "learning", d=-1.1); ph = label(w, 4.0, -.12, 28, GOLD); extra = [FadeIn(ph)]
            elif k == 2: self.on("b2", "tested", d=-.3); p2 = label(w, 4.0, -.12, 28, GOLD); self.play(FadeOut(ph), run_time=.15); ph = p2; extra = [FadeIn(ph)]
            else: extra = []
            n1, n2 = strip(e.split(), 0, yE, 30, .14, center=True, color=GOLD), strip(f.split(), 0, yF, 30, .14, center=True)
            for g in (n1, n2): [t[1].set_color(INK) for t in g]
            self.play(FadeOut(old, shift=DOWN * .35), FadeOut(oldf, shift=DOWN * .35), run_time=.25); self.play(FadeIn(n1, shift=DOWN * .35), beam(l1, l2, lag=.4), FadeIn(n2, shift=DOWN * .35), *extra, run_time=.55); old, oldf = n1, n2
        # ---- order matters
        self.until(self.T["c1"] - .35); self.out(); a, b = strip(EN, 0, 1.5, 46, .2, h=1.08, center=True), strip("the dog chases the ferret".split(), 0, -1.5, 46, .2, h=1.08, center=True); self.play(FadeIn(a, shift=UP * .1), run_time=.4); self.on("c1", "order")
        self.play(FadeIn(b, shift=UP * .1), run_time=.4); th = VGroup(*[CubicBezier(a[i].get_bottom() + DOWN * .06, a[i].get_bottom() + DOWN * .7, b[j].get_top() + UP * .7, b[j].get_top() + UP * .06, stroke_color=GOLD, stroke_width=4) for i, j in ((1, 4), (4, 1))]); self.on("c1", "who", d=-.2); self.play(*[Create(q) for q in th], *[m[0].animate.set_stroke(GOLD, 3) for m in (a[1], a[4], b[1], b[4])], run_time=.8)
        # ---- the scores
        self.until(self.T["c2"] - .2); self.out(t=.35); cit = cite("Sutskever, Vinyals & Le 2014, section 3.3"); ax = label("translation score (BLEU), higher is better", 0, -3.05, 24, SOFT); fl, u = -2.35, .15; base = VGroup(Line(A(-5.2, fl), A(5.2, fl), stroke_width=2, color=WIRE), *[VGroup(Line(A(-5.2, fl + u * v), A(5.2, fl + u * v), stroke_width=1.5, color=FAINT), label(str(v), -5.65, fl + u * v - .1, 24, SOFT)) for v in (10, 20, 30)]).set_z_index(-1)
        self.play(FadeIn(base, ax, cit), run_time=.5); self.on("c2", "checks", d=-.1)
        ns = [label(s, x, fl + .0, 32) for s, x in (("English forwards", -2.5), ("English backwards", 2.5))]; [n.move_to([x, 3.35, 0]) for n, x in zip(ns, (-2.5, 2.5))]; self.play(FadeIn(ns[0], ns[1]), run_time=.4)
        def bar(v, x, c, t0, rt, d):
            q = ValueTracker(.01); r = always_redraw(lambda: Rectangle(width=2.6, height=max(.02, u * q.get_value()), stroke_width=0, fill_color=c, fill_opacity=.95).move_to([x, fl + max(.02, u * q.get_value()) / 2, 0])); self.until(t0); self.add(r); self.play(q.animate.set_value(v), run_time=rt); r.clear_updaters(); n = label(f"{v}", x, fl + u * v + .16, 36, c); self.play(FadeIn(n), run_time=.25); return VGroup(r, n)
        w = [s for s, _ in WORDS[self.sid]["c2"]]; self.B1 = bar(25.9, -2.5, INK, self.T["c2"] + WORDS[self.sid]["c2"][-6][1] - .7, .9, 0); self.B2 = bar(30.6, 2.5, GOLD, self.renderer.time, 1.1, 0)
        # ---- their own words
        self.until(self.T["d1"] - .3); self.out(t=.35); pg = sheet(10.8, 4.3); hd = typed(["3.3  Reversing the Source Sentences"], -4.85, 1.45, 26, 0, PENCIL, "BOLD"); q = typed(["While we do not have a complete explanation", "to this phenomenon, …"], -4.85, .55, 31, .62, PENCIL); ln = ink_lines(9.7, 6, .22).move_to([0, -1.2, 0]); VGroup(pg, hd, q, ln).scale(1.2).move_to([0, .2, 0]); hl = highlight(q[0]); self.play(FadeIn(pg, hd, ln, shift=UP * .15), FadeIn(q, cit), run_time=.45)
        self.add(hl, q); hl.set_opacity(0); self.on("d1", "didnt", d=-.2); hl.set_opacity(.75); self.play(swipe(hl), run_time=1.0)
        # ---- a text of any length, a memory that never grows
        self.until(self.T["d3"] - .3); self.out(t=.35); txt = strip("in the year the bridge was built nobody in the village believed that it would last longer than a winter but it did and when the river rose again".split(), -6.4, 1.6, 38, .17, h=.95); mem = RoundedRectangle(width=6.4, height=2.0, corner_radius=.28, stroke_color=INK, stroke_width=3, fill_color="#0D0F15", fill_opacity=1).move_to([0, -1.25, 0]); ml = label("memory", 0, -2.95, 36, SOFT); fill = ValueTracker(0)
        lamps = always_redraw(lambda: VGroup(*[lamp(np.clip(fill.get_value() * 1.6 - k * .1, 0, 1) * (.65 + .35 * np.sin(5 * k + 2)), -2.4 + .96 * k, -1.25, .33) for k in range(6)])); self.play(FadeIn(txt, shift=LEFT * .3), FadeIn(mem, lamps, ml), run_time=.4); T1 = END - 4.6
        now = self.renderer.time; self.play(txt.animate(rate_func=linear).shift(LEFT * 20), fill.animate(rate_func=linear).set_value(1), run_time=max(1, T1 - now))
        self.out(t=.4); c = Case(0, .75, [.9, .3, .7, .15, .55, .85, .4], 0., 6.4, 2.0); ti = label("The Suitcase Problem", 0, -2.2, 68); self.play(FadeIn(c), run_time=.25); self.play(c.to(lid=1), FadeIn(ti, shift=UP * .15), run_time=.9); self.until(END - 1.3); self.play(c.to(lid=-1), run_time=.6); self.play(FadeOut(c, ti), run_time=.4); self.until(END); print("animations:", self.renderer.num_plays)
