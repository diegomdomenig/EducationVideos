"""3.1, scene 6: copies chosen on purpose, a mixture set by hand, and a short rich course near the end."""
from kit import *

T = dict(a1=0.5, b1=10.7, c1=19.4, c2=24.5)
END = 37.2
MUSIC = [(0, .5), (10, .55), (20, .5), (30, .6)]
FAN = [("bread", 7, 1.), ("forum", 5, .82), ("table", 3, .6), ("wedding", 1, .36), ("menu", 0, .14)]; FX = [-5.2, -2.6, 0, 2.6, 5.2]


def fans(m, c, v):
    """Five pages in order of score. score: the bars under them grow.  n: how many copies are lying there (up to seven)."""
    for (kind, most, sc), x in zip(FAN, FX):
        rect(c, x - 1.05, -2.62, 2.1, .30, "#2A2F3D"); rect(c, x - 1.05, -2.62, 2.1 * sc * v["score"], .30, INK)
        k = most - 1
        while k > 0:
            f = float(np.clip(v["n"] - k, 0, 1))
            if f > 0: put(c, kind, x + .07 * k, -.55 + .30 * k + 2.5 * (1 - ease(0, 1, f)), 2.75, -.012 * k, 1 - .05 * k, f)
            k -= 1
        put(c, kind, x, -.55, 2.75, 0, 1 if most else 1 - .8 * v["drop"])


class Diet(VoiceScene):
    T, sid = T, "s06_diet"
    def construct(self):
        W = Wall(cuts=(1., .74, .47, .27, .154, .038), zoom=1.35, p=4.); self.add(W); ill, src = tag(), source("numbers: Olmo 3, 2025"); self.play(FadeIn(ill), FadeIn(src), W.to("zoom", 1.0), run_time=self.left("a1", "remove", 0, -.2)); self.play(W.to("p", 5., rate_func=linear), run_time=2.0)
        n = plate("4 pages in 100", 0, 0, 72); self.on("a1", "four"); self.play(FadeIn(n, scale=.9), W.to("level", 1.35), run_time=.4)
        # ---- the judge's favourites come back
        self.until(self.T["b1"] - .15); F = Painted(fans, live=False, score=0., n=1., drop=0.); s2 = source("after Olmo 3, Figure 10"); lab = label("the judge's score", 0, -3.32, 28, SOFT); self.play(FadeOut(W), FadeOut(n), FadeIn(F), FadeOut(src), FadeIn(s2), run_time=.4); self.play(F.to("score", 1.), FadeIn(lab), run_time=.8); self.on("b1", "very"); self.play(F.to("drop", 1.), run_time=.5)
        self.on("b1", "put"); self.play(F.to("n", 7., rate_func=linear), run_time=1.5); top = plate("up to 7 times", -4.35, 3.15, 36); self.play(FadeIn(top), run_time=.3); self.on("b1", "somebody"); self.play(F.animate(rate_func=there_and_back).scale(1.03), run_time=.8)
        # ---- the mixture
        self.until(self.T["c1"] - .2); s3 = source("after Olmo 3, Figure 9"); base = -.2; web = DashedLine(A(-6.2, base), A(6.2, base), color=SOFT, stroke_width=3, dash_length=.14); names = [("science", 1.7), ("software", 2.1), ("history", -.7), ("sport", -1.5), ("fashion", -1.8)]; slots, knobs = VGroup(), []
        for (s, _), x in zip(names, (-5, -2.5, 0, 2.5, 5)): slots.add(RoundedRectangle(width=.22, height=5.4, corner_radius=.11, stroke_width=0, fill_color="#2A2F3D", fill_opacity=1).move_to([x, base, 0]), label(s, x, -3.42, 32)); knobs.append(VGroup(RoundedRectangle(width=1.5, height=.62, corner_radius=.14, stroke_color=INK, stroke_width=3, fill_color="#8D95A9", fill_opacity=1), Line(LEFT * .55, RIGHT * .55, color=PENCIL, stroke_width=5)).move_to([x, base, 0]).set_z_index(3))
        key = VGroup(DashedLine(A(-2.9, 3.35), A(-1.75, 3.35), color=SOFT, stroke_width=3, dash_length=.14), label("the web's own mixture", .35, 3.27, 26, SOFT)); self.play(FadeOut(F), FadeOut(lab), FadeOut(top), FadeOut(s2), FadeIn(s3), FadeIn(slots), FadeIn(web), FadeIn(key), *[FadeIn(k) for k in knobs], run_time=.4)
        self.on("c1", "science", d=-.35); self.play(knobs[0].animate.shift(UP * names[0][1]), knobs[4].animate.shift(UP * names[4][1]), run_time=.75); self.on("c1", "software", d=-.25); self.play(knobs[1].animate.shift(UP * names[1][1]), knobs[2].animate.shift(UP * names[2][1]), knobs[3].animate.shift(UP * names[3][1]), run_time=.8)
        # ---- the last course
        self.until(self.T["c2"] - .2); L, R_, Y = -6.5, 6.5, 2.45; full = Rectangle(width=13, height=.95, stroke_width=0, fill_color=SLATE, fill_opacity=1).move_to([0, 0, 0]); w = 13 * .017; cut = Rectangle(width=w, height=.95, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([R_ - w / 2, 0, 0]); s4 = source("Olmo 3, 2025"); tl = label("about 6 trillion tokens of text", 0, -.12, 34)
        self.play(*[FadeOut(q) for q in (slots, web, key, *knobs, s3)], FadeIn(s4), GrowFromEdge(full, LEFT, rate_func=linear), run_time=1.2); self.play(FadeIn(tl), FadeIn(cut), run_time=.3); self.on("c2", "richer", d=-.2); self.play(cut.animate(rate_func=there_and_back).stretch(1.6, 1), run_time=.7); self.on("c2", "mid", d=-.7); self.play(VGroup(full, cut, tl).animate.shift(UP * Y), run_time=.4)
        PT, PB = .95, -3.35; pan = Polygon(A(-6.5, PT), A(6.5, PT), A(6.5, PB), A(-6.5, PB), stroke_color=INK, stroke_width=3, fill_color="#1A1F2B", fill_opacity=1); ray = VGroup(Line(A(R_ - w, Y - .48), A(-6.5, PT), color=INK, stroke_width=2.5), Line(A(R_, Y - .48), A(6.5, PT), color=INK, stroke_width=2.5)); start = Polygon(A(R_ - w, Y - .47), A(R_, Y - .47), A(R_, Y - .5), A(R_ - w, Y - .5), stroke_color=INK, stroke_width=3, fill_color="#1A1F2B", fill_opacity=1); self.play(ReplacementTransform(start, pan), Create(ray), run_time=.5); mt = plate("mid-training", 0, PT, 34); self.play(FadeIn(mt), run_time=.3)
        cards = [["17 × 24", "= 17 × 20 + 17 × 4", "= 340 + 68", "= 408"], ["def area(w, h):", "    return w * h", "", "area(3, 4)  # 12"], ["Why is the sky blue?", "Air scatters blue light", "more than red, so it", "comes from all sides."]]; bg = []
        for (ls, x, cue) in zip(cards, (-4.3, 0, 4.3), ("maths", "code", "workedout")):
            q = "worked" if cue == "workedout" else cue; self.on("c2", q, d=-.3); p = Rectangle(width=4.0, height=2.95, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to([x, -1.55, 0]); tx = typed(ls, x - 1.8, -.62, 25, .62, PENCIL); tx[1].shift(RIGHT * (.45 if q == "code" else 0)); bg.append(VGroup(p, tx)); self.play(FadeIn(p, shift=UP * .2), LaggedStart(*[FadeIn(l) for l in tx], lag_ratio=.25), run_time=.33 if q == "code" else .7)
        self.on("c2", "less", d=-.1); lt = plate("less than 2%", 4.7, 3.42, 32); self.play(FadeIn(lt), cut.animate(rate_func=there_and_back).stretch(1.5, 1), run_time=.7); self.on("c2", "ready", d=-.7)
        tw = twin(0, -1.5, 3.3).set_z_index(9); self.play(FadeOut(bg[1]), *[b.copy().animate.scale(.12).move_to([0, -1.5, 0]).set_opacity(0) for b in bg[::2]], FadeIn(tw, scale=.8), run_time=1.1); self.play(tw[0].animate(rate_func=there_and_back).set_stroke(width=9), run_time=.9); self.finish(END)
