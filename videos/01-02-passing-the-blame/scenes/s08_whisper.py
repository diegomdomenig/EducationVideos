"""1.2, scene 8: ten slopes multiplied, then back to the start, and on to the ferret."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.4, b1=7.9, c1=18.5, c2=23.9, d1=32.0, d2=41.7)
END = 54.7
MUSIC = [(0, .3), (15, .1), (18, .3), (24, .9), (31, .5), (42, .5), (50, .7)]


class Whisper(VoiceScene):
    T, sid = T, "s08"

    def construct(self):
        # ---- one wire: four times louder
        n = Net(); s = surprise(2.3219); lp = pour("h", "s", WIDE(.8), WIDE(3.2)); a1 = drop("h", "s", -.17); self.add(n.all(), s, first_blame()); self.focus(n, "h", "hs", "s", low=.25, t=.3); self.play(FadeIn(n.tags["s"]), run_time=.3); self.on("a1", "blame", d=-.3); self.play(fall([wire("h", "s")], .7), FadeIn(lp), grow(a1, .7), run_time=.7); x4 = label("× 4", 4.6, .1, 90, GOLD); self.on("a1", "four", d=-.2); self.play(FadeIn(n.tags["h"], scale=1.5), FadeIn(x4, scale=1.2), run_time=.45)
        self.on("a1", "lot", d=-.9); self.clear_all(.35)
        # ---- ten in a row
        X, ys = -3.3, [3.25 - .72 * k for k in range(10)]; nd = VGroup(*[Circle(.29, stroke_color=INK, stroke_width=2.6, fill_color=NODE, fill_opacity=1).move_to([X, y, 0]).set_z_index(3) for y in ys]); ws = VGroup(*[Line([X, a - .24, 0], [X, b + .24, 0], color="#59617A", stroke_width=3) for a, b in zip(ys, ys[1:])]); ill = illustration(); ill.shift(RIGHT * 12.4 + UP * 7.4)
        def band(r, w0, p):                  # the light: its width is multiplied by r from each node to the next
            y = np.linspace(4.1, 4.1 - 8.2 * p, max(2, int(150 * p))); q_ = np.clip((3.61 - y) / .72, 0, 10); half = w0 * r ** q_ / 2
            return Polygon(*[[X - h_, v, 0] for h_, v in zip(half, y)], *[[X + h_, v, 0] for h_, v in zip(half[::-1], y[::-1])], stroke_width=1.2, stroke_color="#FFFFFF", fill_color="#FFFFFF", fill_opacity=.92)
        def names(s_, c): return VGroup(*[words(s_, 24, c, "BOLD").move_to([X, y, 0]) for y in ys]).set_z_index(4)
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * .2) for m in nd], lag_ratio=.1), FadeIn(ws, ill), run_time=.9); ten = [label("10 nodes", 3.0, .7, 48), label("local slope ½ each", 3.0, -.2, 36, GOLD)]; self.on("b1", "ten"); self.play(FadeIn(ten[0]), run_time=.3); h = names("½", GOLD); self.on("b1", "half", d=-.3); self.play(LaggedStart(*[FadeIn(m) for m in h], lag_ratio=.08), FadeIn(ten[1]), run_time=.7)
        pp = ValueTracker(.001); one = always_redraw(lambda: band(.5, 5.0, pp.get_value())); self.on("b1", "hands", d=-.2); self.add(one); self.bring_to_back(one); self.play(pp.animate(rate_func=smooth).set_value(.17), run_time=1.6); q = words("?", 120, INK, "BOLD").move_to([3.0, 0, 0]); self.on("b1", "bottom", d=-.7); self.play(FadeOut(*ten), run_time=.2); self.play(FadeIn(q, scale=1.2), run_time=.4); self.play(pp.animate(rate_func=linear).set_value(.34), q.animate(rate_func=there_and_back).scale(1.12), run_time=1.4); self.play(pp.animate(rate_func=linear).set_value(1), run_time=max(.6, T["c1"] - self.renderer.time), )
        t1 = VGroup(label("about 1/1000", 3.0, .1, 62), label("a whisper", 3.0, -1.0, 38, "#A7AEBD")); self.play(FadeOut(q), FadeIn(t1[0], scale=1.1), run_time=.35); self.on("c1", "whisper"); self.play(FadeIn(t1[1]), run_time=.35); self.play(nd[-1].animate(rate_func=there_and_back).set_stroke(GOLD, 6), nd[-2].animate(rate_func=there_and_back).set_stroke(GOLD, 6), run_time=.9)
        self.until(T["c2"] - .3); one.clear_updaters(); self.play(FadeOut(one, t1), run_time=.3); h2 = names("2", GOLD); self.on("c2", "two"); self.play(FadeOut(h), FadeIn(h2), run_time=.35); p2 = ValueTracker(.001); b2 = always_redraw(lambda: band(2, .021, p2.get_value())); self.add(b2); self.bring_to_back(b2); self.play(p2.animate.set_value(1), run_time=max(.8, self.t("c2", "thousand") - self.renderer.time), rate_func=linear); t2 = VGroup(label("about × 1000", 3.0, 1.5, 62), label("a shout", 3.0, .5, 38, "#A7AEBD")); self.play(FadeIn(t2, scale=1.1), run_time=.35)
        self.on("c2", "trouble", d=-1.2); self.play(t2.animate(rate_func=there_and_back).scale(1.08), run_time=1.2)
        # ---- back to the beginning, this time with the trained network
        self.until(T["d1"] - .35); b2.clear_updaters(); self.clear_all(.35); strip, ts, blank = big_strip("smiled"); w = blank[1].copy().set_opacity(1); bars = Bars(.2, 1.2, .2, 4.2, 58, 1.5, .95); self.play(FadeIn(strip, bars), run_time=.4); p90 = STEPS["200"]["smiled"]["not unhappy"] / 100; self.on("d1", "guess", d=-.3); self.play(bars.p.animate.set_value(p90), FadeIn(w, shift=UP * .4), run_time=.7); br = bricks(-np.log2(p90), -4.65, -1.0, 2.3, .85); cap = label("surprise", -4.65, -1.75, 40, GOLD); self.on("d1", "surprise", d=-.4); self.play(FadeIn(br, shift=DOWN * .4), FadeIn(cap), run_time=.4)
        al, fr = ValueTracker(0.), ValueTracker(9.); field = Pixels(draw_field, lambda: dict(cell=13.4 / COLS, front=fr.get_value() if fr.get_value() < 8 else None, alpha=al.get_value(), win=(-6.7, 6.7, -3.6, 1.634), time=round(self.renderer.time, 2))); self.on("d1", "passes", d=-.4); self.add(field); self.bring_to_back(field); i2 = illustration(); self.play(FadeOut(bars, br, cap), run_time=.2); self.play(al.animate.set_value(1), FadeIn(i2), run_time=.4); fr.set_value(1.9); self.play(fr.animate.set_value(-5.0), run_time=2.3, rate_func=linear); fr.set_value(-6)
        # ---- the ferret
        self.until(T["d2"] - .2); self.play(FadeOut(strip, w, i2), al.animate.set_value(0), run_time=.4); self.remove(field)
        def big(x, t, on): return VGroup(tile(t, 92, 2.0, pad=.62).move_to([x, 1.45, 0]), Circle(1.2, stroke_color=INK if on else DIM, stroke_width=3.5, fill_color=INK if on else NODE, fill_opacity=1).move_to([x, -1.6, 0]), words(str(on), 100, BG if on else DIM, "BOLD").move_to([x, -1.6, 0]))
        l1 = [big(-3.1, "not", 1), big(3.1, "un", 1)]; l0 = [big(-3.1, "not", 0), big(3.1, "un", 0)]; self.play(*[FadeIn(m[0], shift=UP * .1) for m in l1], run_time=.35); self.on("d2", "two"); self.play(*[FadeIn(m[1:]) for m in l1], run_time=.4); self.on("d2", "zeros"); self.play(*[FadeOut(m[1:]) for m in l1], *[FadeIn(m[1:]) for m in l0], run_time=.4)
        self.on("d2", "real", d=-.4); self.play(FadeOut(*[m[0] for m in l1], *[m[1:] for m in l0]), run_time=.35); fe = tile("ferret", 120, 2.6, pad=.9, color=GOLD).move_to([0, 1.45, 0]); la = Circle(1.25, stroke_color=GOLD, stroke_width=4, fill_color=NODE, fill_opacity=1).move_to([0, -1.75, 0]); qu = words("?", 112, GOLD, "BOLD").move_to(la); self.on("d2", "words", d=-.2); self.play(FadeIn(fe, shift=UP * .15), run_time=.4); self.on("d2", "number"); self.play(FadeIn(la, qu, scale=1.3), run_time=.4); self.play(qu.animate(rate_func=there_and_back).scale(1.15), run_time=1.0)
        # ---- end card
        self.until(END - 4.5); self.clear_all(.4); al.set_value(0); fr.set_value(-6); f2 = Pixels(draw_field, lambda: dict(cell=13.4 / COLS, front=-6.0, alpha=al.get_value(), win=(-6.7, 6.7, -2.6, 2.634), time=round(self.renderer.time, 2))); self.add(f2); ti = VGroup(label("Next", 0, .75, 32, "#A7AEBD"), words("Words as Directions", 66, INK, "SEMIBOLD").move_to([0, -.15, 0])); src = words("Baydin et al. 2018, Automatic Differentiation in Machine Learning · Goodfellow, Bengio & Courville 2016, Deep Learning", 18, DIM).move_to([0, -3.35, 0]); self.play(al.animate.set_value(.13), FadeIn(ti, shift=UP * .15), FadeIn(src), run_time=.8); self.until(END - .7); self.play(FadeOut(ti, src), al.animate.set_value(0), run_time=.6); print("animations:", self.renderer.num_plays)
