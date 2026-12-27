"""7.5, scene 3: the first thread runs off the last page and comes out in an older paper."""
from kit import *

T = dict(a1=0.5, b1=9.0, c1=19.7)
END = 34.2
MUSIC = [(0, .45), (7, .15), (9.5, .55), (14, .7), (20, .4), (28, .25), (33, .4)]
def stack_(m, c, v):
    """What the sum counts, and what it leaves out."""
    a, t = v["a"], m.time; x = 4.65; c.translate(0, .32); box(c, x, -2.35, 3.5, 1.0, .06, "#B98F38", a); g = cairo.LinearGradient(0, -2.85, 0, -1.85); g.add_color_stop_rgba(0, *rgb("#C9A24A"), a); g.add_color_stop_rgba(1, *rgb(GOLD), a); c.set_source(g); rounded(c, x, -2.35, 3.5, 1.0, .06); c.fill()
    for k, (dx, y, w, h) in enumerate(((-.95, -1.2, 1.5, .95), (.9, -1.05, 1.6, 1.25), (-.72, -.02, 1.95, 1.15), (1.05, .28, 1.3, 1.15), (.0, 1.35, 2.6, 1.0))):
        f = max(.42 * sm(v["pre"] * 3 - .4 * k), sm(v["out"] * 6 - k))
        if f > .01: X = [(x + dx + i * w / 2, y + j * h / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; poly(c, X[:4], "#2B3142", .55 * f * a); dashed(c, X, .045, SOFT, f * a * (.75 + .25 * np.sin(2 * t + k)), (.16, .13))


class Price(Story):
    T, sid = T, "s03_price"
    def construct(self):
        C = {k: card(k) for k in (1, 2, 3)}; D = Deck(run_off, t=0., old=0., hit=0.); D.card = C[1]; self.add(D, *C.values()); self.play(D.to("a", 1.), *[FadeIn(q) for q in C.values()], run_time=.4)
        ps = source("arXiv:2501.12948, first version"); self.go(FadeIn(ps), t=.3); self.on("a1", "card", d=-.6); self.play(C[1].animate.scale(1.22).move_to([-3.9, 2.25, 0]), C[2].animate.set_opacity(0).shift(RIGHT * 3), C[3].animate.set_opacity(0).shift(RIGHT * 3), run_time=.7); self.remove(C[2], C[3])
        self.on("a1", "which", d=-.2); q = label("which page?", 2.6, 2.1, 72, INK, "BOLD"); self.play(FadeIn(q), D.to("t", 1.), D.to("wave", 1.), run_time=.9)
        self.on("b1", "any", d=-.1); no = label("on none of them", 3.15, 2.1, 62, GOLD, "BOLD"); self.play(FadeOut(q), FadeIn(no), D.to("lit", .62), D.to("wave", 0.), run_time=.4)
        self.on("b1", "thread", d=-.1); self.play(D.to("t", 2.), run_time=1.3); self.play(D.to("px", -FAR * .82), D.to("t", 3.), D.to("old", 1.), FadeOut(no), FadeOut(ps), C[1].animate.move_to([-4.3, 2.25, 0]), run_time=1.7); nm = VGroup(label("DeepSeek-V3", 3.0, 2.55, 56, INK, "BOLD"), label("December 2024", 3.0, 1.82, 38, SOFT)); s3 = source("arXiv:2412.19437, page 5"); self.play(D.to("hit", 1.), FadeIn(nm), FadeIn(s3), run_time=.5)
        # ---- what the sum says
        self.w("c1", -.1); S = Painted(stack_, a=0., out=0., pre=0.); self.add(S); P = VGroup(sheet(8.6, 6.8).move_to([-2.35, .05, 0]), typed(["2,788,000 chip hours", "×  $2 per hour"], -6.2, 1.98, 52, .92, PENCIL, "BOLD"), Line([-6.2, .78, 0], [1.5, .78, 0], color=PENCIL, stroke_width=4), typed(["$5,576,000"], -6.2, -.36, 92, 1, PENCIL, "BOLD")).set_z_index(8)
        hd = typed(["DeepSeek-V3 Technical Report, page 5"], -6.2, 2.88, 29, 1, "#4B4A4C").set_z_index(9)
        self.play(*[FadeOut(o) for o in (D, C[1], nm)], FadeIn(P[0]), FadeIn(hd), FadeIn(P[1][0]), S.to("a", 1.), S.to("pre", 1.), run_time=.6); self.remove(D); fl = label("the final training", 4.65, -3.05, 34, GOLD, "BOLD"); self.go(FadeIn(fl)); self.on("c1", "hours", d=-.3); hh = highlight(P[1][0], "#F2D36B", .8).set_z_index(9); P[1].set_z_index(10); self.play(swipe(hh), run_time=.8); self.on("c1", "count", d=-.1); self.go(FadeIn(P[1][1])); self.play(FadeIn(P[2]), FadeIn(P[3]), run_time=.4)
        L = typed(["“excluding the costs associated with", "prior research and ablation experiments", "on architectures, algorithms, or data”"], -6.2, -1.42, 30.5, .68, PENCIL, "SEMIBOLD").set_z_index(10); H = VGroup(*[highlight(q, "#F2D36B", .8) for q in L]).set_z_index(9); self.on("c1", "sentence", d=-.2); self.go(FadeIn(L)); self.on("c1", "leaves", d=-.4); ou = label("not counted", 4.65, 2.62, 38, INK, "BOLD"); tg = tag("the blocks: illustration"); self.play(*[swipe(h) for h in H], S.to("out", 1.), FadeIn(ou), FadeIn(tg), run_time=1.8); self.finish(END)
