"""2.13, scene 1: one word lies face down. GPT-2 sees only what stands before it, BERT sees both sides. The bars are the models' own (experiments/blanks.py)."""
from kit import *

T = dict(a1=0.6, a2=7.5, b1=10.5, c1=16.2, c2=20.7, d1=26.4, d2=31.5, e1=35.5, e2=42.6, f1=45.8, f2=50.6)
END = 58.0
MUSIC = [(0, .35), (10, .5), (16, .3), (22, .6), (30, .5), (40, .75), (50, .5)]
ROW1, ROW2 = "She poured water from the bottle into the".split(), ["cup", "until", "the", None, "was", "full"]


def vessel(kind, x, y, s=1.):
    """The outline of a glass, a cup, a bottle, a bowl or a mug."""
    P = dict(glass=[(-.30, .42), (-.21, -.42), (.21, -.42), (.30, .42)], cup=[(-.38, .30), (-.24, -.30), (.24, -.30), (.38, .30)], bottle=[(-.09, .60), (-.09, .24), (-.21, .06), (-.21, -.52), (.21, -.52), (.21, .06), (.09, .24), (.09, .60)], bowl=[(-.46, .22), (-.38, -.06), (-.18, -.26), (.18, -.26), (.38, -.06), (.46, .22)], mug=[(-.27, .34), (-.27, -.34), (.27, -.34), (.27, .34)])[kind]
    g = VGroup(Polygon(*[A(*p) for p in P], stroke_color=INK, stroke_width=3.5, fill_color=PANEL, fill_opacity=.6).round_corners(.05))
    if kind in ("cup", "mug"): g.add(Arc(.17, -PI / 2, PI, stroke_color=INK, stroke_width=3.5).move_to([.40 if kind == "mug" else .43, .02, 0]))
    return g.scale(s).move_to([x, y, 0])


class Blank(TimedScene):
    def construct(self):
        w = cues("s01", T); r1 = strip(ROW1, 2.75, 38, .16, h=.92); r2 = strip(ROW2, 1.55, 38, .16, h=.92, empty=1.45); hid = tile("cup", *r2[3].get_center()[:2], INK, 38, .92, 1.45); b = blank(*r2[3].get_center()[:2], 1.45, .92, 5); r2.remove(r2[3]); both_rows = VGroup(r1, r2, hid, b).shift(DOWN * 1.75)
        self.play(FadeIn(r1, shift=UP * .1), FadeIn(r2, shift=UP * .1), FadeIn(hid), run_time=.45); self.until(w("a1", "taken")); flip(self, hid, b, .5); b[1].set_z_index(1)
        self.until(w("a1", "she") - .1); every = [*r1, *r2[:3], b, *r2[3:]]; self.play(LaggedStart(*[glow_rim(t) for t in every], lag_ratio=.35), run_time=max(1, w("a1", "something") + .9 - self.renderer.time))
        q = label("?", b.get_center()[0], -1.2, 130, GOLD); self.until(T["a2"] - .2); self.play(VGroup(r1, r2, b).animate.shift(UP * 1.75), run_time=.45); self.play(FadeIn(q, scale=.4), Flash(b, color=GOLD, flash_radius=1.0, num_lines=14, line_length=.25), run_time=.5); self.play(b.animate(rate_func=there_and_back).scale(1.12), q.animate(rate_func=there_and_back).scale(1.1), run_time=1.2); self.play(b.animate(rate_func=there_and_back).scale(1.12), q.animate(rate_func=there_and_back).scale(1.1), run_time=1.2)
        # ---- you looked to the right
        self.until(w("b1", "cup") - .15); bx = b.get_center()[0]; c = vessel("cup", bx - 1.6, -1.2, 2.6); g = vessel("glass", bx + 1.6, -1.2, 2.5); self.play(FadeOut(q), FadeIn(c, shift=UP * .2), run_time=.35); self.until(w("b1", "glass") - .15); self.play(FadeIn(g, shift=UP * .2), run_time=.35)
        self.until(w("b1", "looked") - .2); arcs = VGroup(*[beam(bx, t.get_center()[0], 1.05, .7, GOLD, -(.9 + .2 * k)) for k, t in enumerate(r2[3:])]); self.play(c.animate.set_stroke(opacity=.25), g.animate.set_stroke(opacity=.25), *[Create(a) for a in arcs], run_time=.7); self.play(*[t[0].animate.set_stroke(GOLD, 6) for t in r2[3:]], run_time=.3); self.play(*[t.animate(rate_func=there_and_back).scale(1.12) for t in r2[3:]], run_time=.8)
        # ---- GPT-2
        self.until(T["c1"] - .2); name = left(label("GPT-2", 0, -1.55, 54), -6.4); self.play(FadeOut(arcs), FadeOut(c), FadeOut(g), *[t[0].animate.set_stroke(INK, 2) for t in r2[3:]], FadeIn(name), run_time=.4)
        self.until(w("c1", "only") - .1); night = shade_over(r2[3:]); self.play(FadeIn(night, shift=LEFT * .3), run_time=.5); self.until(w("c1", "left") - .3); lo = VGroup(*[beam(bx, t.get_center()[0], 1.05, .45, WARM, -(.35 + .10 * abs(bx - t.get_center()[0]))) for t in r2[:3]]); self.play(*[Create(a) for a in lo], run_time=.6)
        self.until(w("c2", "until") - .1); self.play(*[t[0].animate.set_stroke(GOLD, 6) for t in r2[1:3]], run_time=.3); src = tag("GPT-2 small"); xs = [-2.55 + 1.85 * k for k in range(5)]; G = bars([(s.strip(), p) for s, p in GPT2["after 'until the'"]["top"][:5]], xs, -2.85, 4.6); base = Line(A(-3.4, -2.85), A(5.8, -2.85), stroke_width=2.5, color=SLATE)
        self.until(w("c2", "favorite") - .5); self.play(FadeOut(lo), FadeIn(base), FadeIn(src), grow(G), run_time=.6); self.until(w("c2", "water") - .1); self.play(G[0][0].animate.set_fill(GOLD), G[1][0].animate.set_color(GOLD), run_time=.3); self.play(Indicate(G[1][0], 1.25, GOLD), run_time=.7)
        # ---- BERT
        self.until(T["d1"] - .1); name2 = left(label("BERT", 0, -1.55, 54, GOLD), -6.4); self.play(FadeOut(G), FadeOut(name), FadeOut(src), FadeOut(base), run_time=.35); self.until(w("d1", "called") + .1); self.play(FadeIn(name2, shift=UP * .15), run_time=.4)
        self.until(w("d1", "both") - .35); self.play(FadeOut(night, shift=RIGHT * .6), *[t[0].animate.set_stroke(GOLD, 6) for t in r2[3:]], run_time=.45); both = VGroup(*[beam(bx, t.get_center()[0], 1.05, .45, WARM, -(.30 + .09 * abs(bx - t.get_center()[0]))) for t in r2]); self.play(*[Create(a) for a in both], run_time=.55)
        B = bars([(s, p) for s, p in BERT["blank, full"][0]["top"][:5]], xs, -2.85, 4.6); V = VGroup(*[vessel(s, x, -2.85 + 4.6 * p + (1.22 if s == "bottle" else 1.0), .85) for (s, p), x in zip(BERT["blank, full"][0]["top"][:5], xs)]); V[0].move_to([xs[0], -1.45, 0]); [p.set_stroke(BG) .set_fill(BG, .12) for p in V[0]]; src = tag("BERT base")
        self.until(w("d2", "glass") - .35); self.play(FadeOut(both), FadeIn(src), FadeIn(base), grow(B), run_time=.6); self.play(LaggedStart(*[FadeIn(v, shift=UP * .1) for v in V], lag_ratio=.15), run_time=.6); self.until(w("d2", "story") - .4); self.play(LaggedStart(*[glow_rim(t) for t in [*r1, *r2]], lag_ratio=.06), run_time=1.0); self.until(w("d2", "cup") - .1); self.play(B[0][1].animate.set_fill(GOLD), B[1][1].animate.set_color(GOLD), r2[0][0].animate.set_stroke(GOLD, 6), run_time=.3)
        # ---- one beats the other
        self.until(T["e1"] - .35); everything_out(self, t=.4); b_, g_ = Tower(self, -4.35, -2.3), Tower(self, 4.35, -2.3, level=.0); pb, pg = plate("BERT, 2018", -4.35, -2.85, 32, GOLD), plate("GPT, 2018", 4.35, -2.85, 32); self.add(b_, g_); b_.v["level"].set_value(0); self.play(b_.to("level", 1), FadeIn(pb), run_time=.45); self.until(w("e1", "gpt") - .5); self.play(g_.to("level", 1), FadeIn(pg), run_time=.4)
        rows = [2.75 - .64 * k for k in range(8)]; tr = VGroup(*[Line(A(-2.0, y), A(2.0, y), stroke_width=5, color="#343B4E") for y in rows]); dots = VGroup(*[Dot(A(0, y), .15, color=SOFT) for y in rows]); hd = label("eight language tests", 0, -2.95, 26, SOFT); ci = cite("Devlin et al. 2018, Table 1"); self.until(w("e1", "beat") - .2); self.play(FadeIn(tr), FadeIn(dots), FadeIn(hd), FadeIn(ci), run_time=.35)
        self.play(LaggedStart(*[d.animate(rate_func=rate_functions.ease_out_back).move_to(A(-1.85, y)).set_color(GOLD) for d, y in zip(dots, rows)], lag_ratio=.35), run_time=max(1.2, w("e1", "another") + .3 - self.renderer.time)); self.until(T["e2"] - .15)
        sb = searchbox(1.9, .55, 8.6, 30, "Google Search"); sb.set_z_index(8); self.play(FadeOut(VGroup(tr, dots, hd, ci)), g_.to("level", .18), pg.animate.set_opacity(.25), run_time=.3); self.play(FadeIn(sb, scale=.9), run_time=.35); self.play(climb(b_, 1.4), glow_rim(sb, 0, 7).set_run_time(1.4), run_time=1.4)
        # ---- and yet
        self.until(T["f1"] - .15); wall = Wall(); wall.v["level"].set_value(0); self.play(FadeOut(sb), b_.to("level", 0), FadeOut(pb), FadeOut(pg), g_.to("x", 0), g_.to("level", 1), run_time=.6); self.add(wall); wall.v["level"].set_value(1); self.play(g_.to("level", 0), run_time=.2); self.remove(g_); self.play(wall.v["z"].animate(rate_func=rate_functions.ease_in_out_sine).set_value(.10), run_time=max(1.5, w("f1", "plan") + .4 - self.renderer.time))
        self.until(T["f2"]); self.play(wall.v["z"].animate(rate_func=linear).set_value(.075), run_time=max(1, w("f2", "everywhere") + .1 - self.renderer.time)); t = words("The Road Not Taken", 84, INK, "SEMIBOLD").move_to([0, .25, 0]); s = words("BERT", 44, GOLD).move_to([0, -.95, 0]); self.play(wall.v["level"].animate.set_value(.22), FadeIn(t, shift=UP * .15), run_time=.6); self.play(FadeIn(s), run_time=.3)
        self.until(END - .45); everything_out(self, t=.4); self.until(END); print("animations:", self.renderer.num_plays)
