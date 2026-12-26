"""1.3, scene 8a: real neighbour lists, copied from Tables 6 and 7 of Collobert et al. 2011 (arXiv:1103.0398)."""
from kit import *

T = dict(a1=0.5, a2=2.6, a3=5.1, a4=9.2, a5=12.8, a6=14.0, a7=15.2, b1=16.6, b2=25.6, b3=27.9, c1=32.2, c2=37.0, c3=40.2, d1=42.9, d2=45.1, d3=48.2, d4=50.9)
END = 55.0
MUSIC = [(0, .5), (6, .3), (14, .2), (24, .7), (30, .4), (40, .6), (50, .3)]


class Lists(TimedScene):
    def construct(self):
        sky = Sky(self, u=1, level=0, sway=.2); names = [sky.follow(w, 21) for w in "ferret cat car bus Friday bread kitchen garage happy ran".split()]; self.add(sky, *names); ill = tag("illustration: invented word positions")
        self.play(sky.to("level", 1), *[n.on.animate.set_value(1) for n in names], FadeIn(ill), run_time=.5); self.until(T["a1"] + .75); self.play(sky.to("level", .32), *[n.on.animate.set_value(0) for n in names], run_time=.35); st = label("illustration", 0, -.15, 60, GOLD, "BOLD"); self.play(FadeIn(st, scale=1.3), run_time=.35)

        # ---- the real lists, on paper
        self.until(T["a2"] + .5); src = cite("Collobert et al. 2011, Tables 6 and 7"); pg = sheet(11.4, 6.5).move_to([0, .12, 0]); GREY = "#6B675C"; tx = lambda s, x, y, z=30, w="MEDIUM", c=PENCIL: label(s, x, y, z, c, w)
        head = tx("the closest words to…", 0, 2.75, 23, c=GREY); W = VGroup(tx("france", -2.9, 2.05, 40, "BOLD"), Line([-5.0, 1.82, 0], [-.8, 1.82, 0], stroke_width=2, color=GREY)); W2 = VGroup(tx("france", 2.9, 2.05, 40, "BOLD"), Line([.8, 1.82, 0], [5.0, 1.82, 0], stroke_width=2, color=GREY))
        stars = ValueTracker(1); sky.add_updater(lambda m, dt: m.show.fill(stars.get_value())); self.play(FadeOut(st), stars.animate.set_value(0), FadeOut(ill), FadeIn(pg, shift=UP * .4), FadeIn(head, shift=UP * .4), FadeIn(src), run_time=.7)
        self.until(T["a3"] - .5); j1 = tx("trained to label the role of each word", -2.9, -2.85, 20, c=GREY); self.play(FadeIn(j1), run_time=.4); cover = VGroup(Rectangle(width=5.35, height=4.95, stroke_width=0, fill_color="#C4BCA8", fill_opacity=1).move_to([2.9, -.03, 0]), label("?", 2.9, -.55, 110, "#A79F8B", "BOLD")); self.play(FadeIn(cover), run_time=.4)
        ro = VGroup(*[VGroup(tx(s, x, .55, 27, "SEMIBOLD"), Line([x - w, .32, 0], [x + w, .32, 0], stroke_width=3, color=GREY), tx(r, x, -.08, 21, c=GREY)) for s, x, w, r in (("the cat", -4.65, .55, "who"), ("chased", -3.02, .5, "did what"), ("the mouse", -1.25, .75, "to whom"))]); self.play(LaggedStart(*[FadeIn(r, shift=UP * .1) for r in ro], lag_ratio=.4), run_time=1.2)
        self.until(T["a4"] + 1.7); self.play(FadeOut(ro), run_time=.3); self.until(T["a4"] + 2.1); self.play(FadeIn(W), run_time=.4); one = ["persuade", "faw", "blackstock", "giorgi", "…", "collation"]; yy = [1.27 - .59 * k for k in range(6)]; O1 = VGroup(*[tx(s, -2.9, y, 31) for s, y in zip(one, yy)])
        self.until(T["a5"]); self.play(FadeIn(O1[0]), FadeIn(O1[1]), run_time=.35); self.until(T["a6"]); self.play(FadeIn(O1[2]), FadeIn(O1[3]), run_time=.35); self.until(T["a7"]); self.play(FadeIn(O1[4:]), run_time=.35)

        # ---- the same table, trained on plain text
        self.until(T["b1"] + 2.4); j2 = tx("trained on 631 million words of text", 2.9, -2.85, 20, c=GREY); self.add(j2, cover); self.play(FadeIn(j2), run_time=.4)
        ex = VGroup(tx("real or swapped?", 2.9, .95, 24, c=GREY), VGroup(*[tile(s, 0, 0, PENCIL, 19, .46, fill="#D8D1C0") for s in ("sat", "on", "the", "mat")])); g = strip(["the", "dog", "sat", "on", "it"], 0, 0, 23, .08, h=.54); [(t[0].set_fill(PAPER).set_stroke(PENCIL), t[1].set_color(PENCIL)) for t in g]; g.move_to([2.9, .15, 0]); sw = tile("tax", *g[2].get_center()[:2], WRONG, 23, .54, g[2].width, fill=PAPER)
        self.until(T["b1"] + 4.2); self.play(FadeOut(cover[1]), FadeIn(ex[0]), FadeIn(g), run_time=.5); self.until(T["b1"] + 6.9); self.play(FadeOut(g[2], shift=UP * .3), FadeIn(sw, shift=UP * .3), run_time=.5)
        self.until(T["b3"] - .3); self.add(W2, cover[0], ex[0], g, sw); two = ["austria", "belgium", "germany", "italy", "greece", "sweden"]; O2 = VGroup(*[tx(s, 2.9, y, 31) for s, y in zip(two, yy)]); self.remove(g[2]); lid = VGroup(cover[0], ex[0], *[g[k] for k in (0, 1, 3, 4)], sw); self.play(lid.animate.shift(RIGHT * 10), run_time=.8); self.remove(lid)
        hls = []
        for k, t in enumerate((1.3, 1.95, 2.6, 3.05)): self.until(T["b3"] + t); hl = highlight(O2[k], "#E9B93C", .5).stretch_to_fit_height(.50).move_to([2.9, yy[k] + .09, 0]); hls.append(hl); self.add(hl, O2[k]); self.play(FadeIn(O2[k]), swipe(hl), run_time=.35)
        self.play(FadeIn(O2[4:]), run_time=.3)

        # ---- a fair warning
        self.until(T["c1"] + .4); u1, u2 = Rectangle(width=.10, height=.45, stroke_width=0, fill_color=PENCIL, fill_opacity=1).move_to([-4.9, -2.35, 0], aligned_edge=LEFT), Rectangle(width=3.95, height=.45, stroke_width=0, fill_color=PENCIL, fill_opacity=1)
        bar1 = VGroup(tx("text read:", -4.0, -2.4, 21, c=GREY), Rectangle(width=.06, height=.24, stroke_width=0, fill_color=PENCIL, fill_opacity=1).move_to([-3.2, -2.32, 0], aligned_edge=LEFT), tx("little", -2.6, -2.4, 21, c=GREY)); bar2 = VGroup(tx("text read:", 1.4, -2.4, 21, c=GREY), Rectangle(width=2.8, height=.24, stroke_width=0, fill_color=PENCIL, fill_opacity=1).move_to([2.2, -2.32, 0], aligned_edge=LEFT))
        self.play(FadeIn(bar1), FadeIn(bar2[0]), GrowFromEdge(bar2[1], LEFT), run_time=1.0)
        self.until(T["c3"]); h1 = highlight(j2, "#E9B93C", .5); self.add(h1, j2); self.play(swipe(h1), run_time=.6); self.until(T["c3"] + 1.2); h2 = highlight(j1, "#E9B93C", .5); self.add(h2, j1); self.play(swipe(h2), run_time=.5)

        # ---- near means used alike
        self.until(T["d1"]); left = VGroup(W, O1, j1, h2, bar1, bar2); self.play(*[FadeOut(x) for x in hls], FadeOut(left), FadeOut(W2), FadeOut(O2), FadeOut(j2), FadeOut(h1), run_time=.5); R = VGroup(tx("reddish", -2.9, 2.05, 40, "BOLD"), Line([-5.0, 1.82, 0], [-.8, 1.82, 0], stroke_width=2, color=GREY)); O3 = VGroup(*[tx(s, -2.9, y, 31) for s, y in zip(["greenish", "bluish", "pinkish", "purplish", "brownish", "greyish"], yy)])
        self.play(FadeIn(R), LaggedStart(*[FadeIn(o) for o in O3], lag_ratio=.2), run_time=1.0); sw1, sw2 = [VGroup(Circle(.62, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x, 1.0, 0]), tx(s, x, .0, 25)) for c, x, s in (("#A8564E", 1.7, "reddish"), ("#6C9A62", 4.1, "greenish"))]; self.play(FadeIn(sw1, scale=.8), run_time=.4); self.until(T["d2"] + 1.4); h3 = highlight(O3[0], "#E9B93C", .5).stretch_to_fit_height(.50).move_to([-2.9, yy[0] + .09, 0]); self.add(h3, O3[0]); self.play(swipe(h3), FadeIn(sw2, scale=.8), run_time=.5)
        
        ln = VGroup(tx("a … tint", 2.9, -1.05, 31, "SEMIBOLD"), tx("turned slightly …", 2.9, -1.65, 31, "SEMIBOLD")); self.until(T["d3"] + 1.1); self.play(FadeIn(ln), run_time=.5); self.until(T["d4"] + .2); al = tx("used alike ≠ the same", 2.9, -2.6, 27, "BOLD"); h4 = highlight(al, "#E9B93C", .5); self.add(h4, al); self.play(FadeIn(al), swipe(h4), run_time=.6)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects if o is not sky], sky.to("level", 0), run_time=.5); print("animations:", self.renderer.num_plays)
