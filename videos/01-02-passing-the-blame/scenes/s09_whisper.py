"""1.2, scene 9: ten slopes multiplied, then back to the start, and on to the ferret."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.5, b1=7.9, c1=16.4, d1=20.2, e1=26.2, f1=32.8, f2=36.0, g1=43.2, g2=49.5)
END = 61.6
MUSIC = [(0, .2), (12, .3), (17, .3), (22, .9), (28, .4), (33, .7), (42, .4), (50, .8), (58, .5)]


class Whisper(VoiceScene):
    T, sid = T, "s09"

    def construct(self):
        X, ys = -3.3, [3.25 - .72 * k for k in range(10)]; nd = VGroup(*[Circle(.29, stroke_color=INK, stroke_width=2.6, fill_color=NODE, fill_opacity=1).move_to([X, y, 0]).set_z_index(3) for y in ys]); ws = VGroup(*[Line([X, a - .24, 0], [X, b + .24, 0], color="#59617A", stroke_width=3) for a, b in zip(ys, ys[1:])]); ill = illustration(); ill.shift(RIGHT * 12.4 + UP * 7.4)
        def band(r, w0, p):                  # the light: its width is multiplied by r from each node to the next
            y = np.linspace(4.1, 4.1 - 8.2 * p, max(2, int(150 * p))); q_ = np.clip((3.61 - y) / .72, 0, 10); half = w0 * r ** q_ / 2
            return Polygon(*[[X - h_, v, 0] for h_, v in zip(half, y)], *[[X + h_, v, 0] for h_, v in zip(half[::-1], y[::-1])], stroke_width=1.2, stroke_color="#FFFFFF", fill_color="#FFFFFF", fill_opacity=.92)
        def names(s, c): return VGroup(*[words(s, 24, c, "BOLD").move_to([X, y, 0]) for y in ys]).set_z_index(4)
        self.until(.05); self.play(FadeIn(nd, ws, ill), run_time=.3); p0 = ValueTracker(.001); b0 = always_redraw(lambda: band(.8, 5.0, p0.get_value())); self.add(b0); self.bring_to_back(b0); bl = label("blame", 3.0, .9, 42); self.play(p0.animate(rate_func=linear).set_value(1), Succession(Wait(.3), FadeIn(bl, run_time=.4)), run_time=2.0)
        mu = [bl, label("× slope", 3.0, .2, 38), label("× slope", 3.0, -.5, 38), label("× slope …", 3.0, -1.2, 38)]; self.on("a1", "multiply"); self.play(FadeIn(mu[1]), run_time=.35); self.on("a1", "again", d=-.5); self.play(LaggedStart(FadeIn(mu[2]), FadeIn(mu[3]), lag_ratio=.6), run_time=.8)
        self.on("b1", "ten"); b0.clear_updaters(); self.play(FadeOut(b0, *mu), *[m.animate(rate_func=there_and_back).set_stroke(GOLD, 6) for m in nd], run_time=.5); ten = [label("10 nodes", 3.0, .5, 44), label("local slope ½ each", 3.0, -.3, 32, GOLD)]; self.play(FadeIn(ten[0]), run_time=.25); h = names("½", GOLD); self.on("b1", "half", d=-.3); self.play(LaggedStart(*[FadeIn(m) for m in h], lag_ratio=.08), FadeIn(ten[1]), run_time=.7); q = words("?", 110, INK, "BOLD").move_to([3.0, 0, 0]); self.on("b1", "bottom", d=-.5); self.play(FadeOut(*ten), run_time=.2); self.play(FadeIn(q, scale=1.2), run_time=.4)
        p = ValueTracker(.001); b1 = always_redraw(lambda: band(.5, 5.0, p.get_value())); self.until(T["c1"] - 1.5); self.add(b1); self.bring_to_back(b1); self.play(p.animate.set_value(1), run_time=1.5, rate_func=linear); t1 = VGroup(label("about 1/1000", 3.0, .1, 62), label("a whisper", 3.0, -1.0, 34, "#A7AEBD")); self.play(FadeOut(q), FadeIn(t1[0], scale=1.1), run_time=.35); self.on("c1", "whisper"); self.play(FadeIn(t1[1]), run_time=.35)
        # ---- and the other way
        self.until(T["d1"] - .3); b1.clear_updaters(); self.play(FadeOut(b1, t1), run_time=.35); h2 = names("2", GOLD); self.on("d1", "two"); self.play(FadeOut(h), FadeIn(h2), run_time=.35); p2 = ValueTracker(.001); b2 = always_redraw(lambda: band(2, .021, p2.get_value())); self.add(b2); self.bring_to_back(b2); self.play(p2.animate.set_value(1), run_time=max(.8, self.t("d1", "thousand") - self.renderer.time + .3), rate_func=linear); t2 = VGroup(label("about × 1000", 3.0, 1.5, 62), label("a shout", 3.0, .5, 34, "#A7AEBD")); self.play(FadeIn(t2, scale=1.1), run_time=.35)
        # ---- short and long
        self.until(T["e1"] - .3); b2.clear_updaters(); self.clear_all(.4); sm = VGroup(*[Circle(.24, stroke_color=INK, stroke_width=2.6, fill_color=NODE, fill_opacity=1).move_to([-5.6 + 1.1 * k, 1.5, 0]) for k in range(3)]); sm = VGroup(Line(sm[0].get_center(), sm[2].get_center(), color="#59617A", stroke_width=3), *sm); sl = typed(["our network"], -5.85, 2.1, 28, 0, "#A7AEBD"); ill2 = illustration(); self.play(FadeIn(sm, sl, ill2), run_time=.5)
        lg = VGroup(Line([-5.6, -1.2, 0], [22, -1.2, 0], color="#59617A", stroke_width=3), *[Circle(.24, stroke_color=INK, stroke_width=2.6, fill_color=NODE, fill_opacity=1).move_to([-5.6 + 1.1 * k, -1.2, 0]) for k in range(26)]); ll = typed(["some others"], -5.85, -.6, 28, 0, "#A7AEBD"); self.on("e1", "some"); self.play(FadeIn(ll), LaggedStart(*[FadeIn(m) for m in lg], lag_ratio=.05), run_time=.9); self.play(VGroup(lg).animate.shift(LEFT * 7), FadeOut(ll), run_time=max(1, T["f1"] - .5 - self.renderer.time), rate_func=smooth)

        # ---- back to the beginning
        self.until(T["f1"] - .4); self.clear_all(.35); al, fr = ValueTracker(0.), ValueTracker(9.); field = Pixels(draw_field, lambda: dict(cell=13.4 / COLS, front=fr.get_value() if fr.get_value() < 8 else None, alpha=al.get_value() * .8, win=(-6.7, 6.7, -3.6, 1.634), time=round(self.renderer.time, 2))); self.add(field)
        ts = [tile(s, 26, .62, pad=.17) for s in ("She", "was", "not", "un", "happy", ".", "So", "she")]; bl = tile("smiled", 26, .62, pad=.2); bl[0].set_stroke(GOLD, 3); strip = VGroup(*ts, bl).arrange(RIGHT, buff=.1); ts[4].next_to(ts[3], RIGHT, buff=.025); [m.shift(LEFT * .075) for m in (*ts[5:], bl)]; strip.move_to([-1.75, 2.75, 0]); word = bl[1].copy(); bl[1].set_opacity(0); ill3 = illustration(); self.play(FadeIn(strip, ill3), al.animate.set_value(1), run_time=.5)
        bars = Bars(.2, 4.75, 3.0, 1.1, 22, .52, .3); self.on("f2", "guess"); self.play(FadeIn(bars), run_time=.3); self.play(bars.p.animate.set_value(STEPS["200"]["smiled"]["not unhappy"] / 100), FadeIn(word, shift=UP * .3), run_time=.7)
        self.on("f2", "surprise", d=-.3); br = bricks(-np.log2(.899), -6.0 + 0, 1.95, 1.05, .36); br = VGroup(bricks(-np.log2(.899), 0, 1.93, 1.25, .5)); self.play(FadeIn(br, shift=DOWN * .3), run_time=.4); fr.set_value(1.9); self.on("f2", "passes"); self.play(fr.animate.set_value(-5.2), run_time=2.2, rate_func=linear); fr.set_value(-6)
        # ---- the ferret
        self.until(T["g1"] - .1); self.play(FadeOut(strip, word, bars, br, ill3), al.animate.set_value(0), run_time=.4); self.remove(field)
        def big(k, x, s, on): return VGroup(tile(s, 40, .95, pad=.32).move_to([x, 1.1, 0]), Circle(.62, stroke_color=INK if on else DIM, stroke_width=3.5, fill_color=INK if on else NODE, fill_opacity=1).move_to([x, -.75, 0]), words({1: "1", 0: "0"}[on], 50, BG if on else DIM, "BOLD").move_to([x, -.75, 0]))
        l1 = [big("a", -2.2, "not", 1), big("b", 2.2, "un", 1)]; l0 = [big("a", -2.2, "not", 0), big("b", 2.2, "un", 0)]; self.play(*[FadeIn(m[0], shift=UP * .1) for m in l1], run_time=.35); self.on("g1", "two"); self.play(*[FadeIn(m[1:]) for m in l1], run_time=.4); self.on("g1", "ones"); self.play(*[Flash(m[2], color=INK, flash_radius=.85, line_length=.2) for m in l1], run_time=.5); self.on("g1", "zeros"); self.play(*[FadeOut(m[1:]) for m in l1], *[FadeIn(m[1:]) for m in l0], run_time=.4)
        self.until(T["g2"] + .15); self.play(FadeOut(*[m[0] for m in l1], *[m[1:] for m in l0]), run_time=.35); fe = tile("ferret", 54, 1.3, pad=.45).move_to([0, 1.0, 0]); la = Circle(.72, stroke_color=GOLD, stroke_width=4, fill_color=NODE, fill_opacity=1).move_to([0, -1.1, 0]); qu = words("?", 62, GOLD, "BOLD").move_to(la); self.on("g2", "words", d=-.2); self.play(FadeIn(fe, shift=UP * .15), run_time=.4); self.on("g2", "number"); self.play(FadeIn(la, qu, scale=1.3), run_time=.4)
        # ---- end card
        self.until(T["g2"] + 5.0); self.clear_all(.5); z = draw_field; al.set_value(0); fr.set_value(-6); f2 = Pixels(draw_field, lambda: dict(cell=13.4 / COLS, front=-6.0, alpha=al.get_value(), win=(-6.7, 6.7, -2.6, 2.634), time=round(self.renderer.time, 2))); self.add(f2)
        ti = words("Passing the Blame", 66, INK, "SEMIBOLD").move_to([0, .55, 0]); cr = VGroup(*[label(s, 0, -.75 - .48 * k, 21, "#C9CDD6", "MEDIUM") for k, s in enumerate(("Learning Representations by Back-propagating Errors · Rumelhart, Hinton & Williams 1986", "Automatic Differentiation in Machine Learning: a Survey · Baydin et al. 2018", "Deep Learning, chapter 6 · Goodfellow, Bengio & Courville 2016"))])
        self.play(al.animate.set_value(.13), FadeIn(ti, shift=UP * .15), run_time=.9); self.play(FadeIn(cr), run_time=.6); self.until(END - .9); self.play(FadeOut(ti, cr), al.animate.set_value(0), run_time=.8); print("animations:", self.renderer.num_plays)
