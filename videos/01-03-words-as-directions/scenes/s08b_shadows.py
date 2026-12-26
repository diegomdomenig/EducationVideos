"""1.3, scene 8b: a flat map is a shadow, an axis means nothing in particular, and a direction is a question. Positions are invented."""
from kit import *

T = dict(a1=0.4, a2=3.7, b1=8.4, b2=9.5, b3=11.9, b4=14.9, b5=18.8, c1=22.1, c2=25.4, c3=29.6, c4=33.2, c5=35.3, d1=41.7, d2=46.8, e1=50.5, e2=52.3, e4=59.0, f1=64.0)
END = 67.5
MUSIC = [(0, .3), (5, .05), (8, .9), (12, .6), (19, .3), (27, .5), (40, .4), (49, .6), (54, 1), (62, .5)]
J = json.loads((DATA / "pull.json").read_text()); END_ = {w: np.array(p[-1]) for w, p in J["paths"].items()}; ANSW = {w: np.array(v) for w, v in J["answers"].items()}


class Shadows(TimedScene):
    def construct(self):
        sky = Sky(self, u=1, level=0, zoom=1.75, cx=-1.5, cy=1.0, sway=.0, dust=.7); sky.focal = 300; sky.show[:] = .16; sky.show[TOWN == "days"] = .8; sky.show[TOWN == "food"] = .8; I = [IX["Thursday"], IX["cheese"]]; sky.show[I] = 1.15
        for yaw in (0, PI / 2):      # leave out the food and day words that would sit under the two names
            q, _ = sky.turn(sky.named(), yaw); z = 1.75 if yaw == 0 else 1.35; q = (q - [-1.5, 1.0]) / 1.75 * z
            for k, side in zip(I, (-1, 1)): d = (q - q[k]) * [side, 1]; sky.show[(d[:, 0] > .1) & (d[:, 0] < 1.65) & (abs(d[:, 1]) < .34) & (np.arange(len(q)) != I[0]) & (np.arange(len(q)) != I[1])] = 0
        th, ch = sky.follow("Thursday", 31, dx=-.95, dy=-.10), sky.follow("cheese", 31, dx=.80, dy=-.12); self.add(sky, th, ch); ill = tag("illustration: invented word positions")
        self.play(sky.to("level", 1), FadeIn(ill), run_time=.5); self.until(T["a1"] + 1.0); fr = RoundedRectangle(width=9.4, height=5.6, corner_radius=.1, stroke_color=DIM, stroke_width=2).move_to([0, .1, 0]); fl = label("a flat map", 0, -3.2, 25, DIM); self.play(Create(fr), FadeIn(fl), run_time=1.0)
        self.until(T["a2"] + .3); self.play(th.on.animate.set_value(1), run_time=.4); self.until(T["a2"] + 1.1); self.play(ch.on.animate.set_value(1), run_time=.4); r = Circle(.12, color=GOLD, stroke_width=4).move_to((sky.at("Thursday") + sky.at("cheese")) / 2)
        self.play(r.animate.scale(9).set_stroke(opacity=0), run_time=1.3)

        # ---- look from the side
        self.until(T["b1"] - .15); L = [label("days", -3.45, 1.15, 34, SOFT), label("food", 4.1, 1.15, 34, SOFT)]; self.play(FadeOut(fr, scale=1.15), FadeOut(fl), run_time=.35)
        self.play(sky.to("yaw", PI / 2), sky.to("zoom", 1.35), sky.to("cx", 0), sky.to("cy", .55), run_time=2.9, rate_func=smooth); self.play(*[FadeIn(l) for l in L], run_time=.5)
        gap = DashedLine(sky.at("Thursday") + RIGHT * .25, sky.at("cheese") + LEFT * .25, stroke_width=3, color=GOLD, dash_length=.12); self.play(Create(gap), run_time=.8)

        # ---- two numbers out of 768
        self.until(T["b4"] + .3); rng = np.random.default_rng(2); ticks = VGroup(*[Line([-6.5 + 13 * k / 767, -.75 - h, 0], [-6.5 + 13 * k / 767, -.75 + h, 0], stroke_width=1.15, color=INK) for k, h in enumerate(.25 + .55 * rng.random(768))]); big = label("768", 0, 1.35, 92, INK, "BOLD"); sub = label("numbers per word, GPT-2 small", 0, .75, 26, DIM); src = cite("Radford et al. 2019, Table 2")
        self.play(FadeOut(gap), th.on.animate.set_value(0), ch.on.animate.set_value(0), *[FadeOut(l) for l in L], sky.to("level", 0), FadeOut(ill), run_time=.5); self.play(LaggedStart(*[FadeIn(VGroup(*ticks[k:k + 32])) for k in range(0, 768, 32)], lag_ratio=.08), FadeIn(big), FadeIn(sub), FadeIn(src), run_time=1.3)
        self.until(T["b5"] + .5); two = [260, 511]; rest = VGroup(*[t for k, t in enumerate(ticks) if k not in two]); k2 = label("2", 0, 1.35, 92, GOLD, "BOLD"); s2 = label("on a flat map", 0, .75, 26, DIM); hi = VGroup(*[Line([-6.5 + 13 * k / 767, -1.75, 0], [-6.5 + 13 * k / 767, .25, 0], stroke_width=6, color=GOLD) for k in two])
        self.play(rest.animate.set_opacity(.07), FadeIn(hi), FadeOut(big), FadeOut(sub), run_time=.6); self.play(FadeIn(k2, scale=1.3), FadeIn(s2), run_time=.4)

        # ---- turn everything together
        self.until(T["c1"] - .3); self.remove(*ticks); self.play(*[FadeOut(o) for o in (rest, hi, k2, s2, src)], FadeIn(ill), run_time=.5); O, U = np.array([-2.6, -.1, 0]), 1.27; phi = ValueTracker(0)
        rot = lambda v: (lambda a: np.array([v[0] * np.cos(a) - v[1] * np.sin(a), v[0] * np.sin(a) + v[1] * np.cos(a)]))(phi.get_value()); at = lambda v: O + U * np.array([*rot(v), 0])
        axes = VGroup(arr(O + LEFT * 3.5, O + RIGHT * 3.7, DIM, 3, .18), arr(O + DOWN * 3.1, O + UP * 3.45, DIM, 3, .18)); q1, q2 = label("means … ?", O[0] + 3.62, O[1] - .46, 24, GOLD), label("means … ?", O[0] + .95, O[1] + 3.2, 24, GOLD); self.play(FadeIn(axes), run_time=.5); self.play(FadeIn(q1), run_time=.3); self.play(FadeIn(q2), run_time=.3)
        self.until(T["c2"] + .4); rside = lambda v: np.array([-v[1], v[0], 0]) / np.linalg.norm(v); off = lambda w: {"chased": .36, "slept": .36, "parked": .38}[w]
        ans = [always_redraw(lambda w=w: VGroup(arr(O, at(ANSW[w]), SOFT, 5, .22), label(w, *(at(ANSW[w] * (1 + off(w) / np.linalg.norm(ANSW[w]))) + (rside(at(ANSW[w]) - O) * .34 if w == "parked" else 0) + DOWN * .09)[:2], 24, SOFT))) for w in ANSW]
        def name(w, o):      # on the side away from its neighbour, so the two names circle each other
            n = rot(END_[w] - END_[o]); n = n / np.linalg.norm(n); t = label(w, 0, 0, 23, GOLD if w == "ferret" else INK).set_stroke(BG, 6, background=True); return t.move_to(at(END_[w]) + np.array([n[0] * (t.width / 2 + .22), n[1] * .34, 0]))
        st = [always_redraw(lambda w=w, o=o: VGroup(glow_dot(at(END_[w]), .10, GOLD if w == "ferret" else INK), name(w, o))) for w, o in (("cat", "ferret"), ("ferret", "cat"), ("car", "van"), ("van", "car"))]
        self.play(*[FadeIn(a) for a in ans], run_time=.5); self.play(*[FadeIn(s) for s in st], run_time=.5)
        bx = 3.2; ct = label("where the cat is", bx + 1.35, 2.75, 24, DIM); num = lambda v: f"{v:+.2f}".replace("-", "−").replace("+", "\u2007"); co = always_redraw(lambda: VGroup(*[words(num(v), 34, INK, "SEMIBOLD").move_to([bx + .55 + 1.65 * k, 2.2, 0]) for k, v in enumerate(rot(END_["cat"]))]))
        sc = {w: float(END_["cat"] @ v) for w, v in ANSW.items()}; zt = label("its scores", bx + 1.35, .95, 24, DIM); zx = bx + 2.15; Z = VGroup(Line([zx, .72, 0], [zx, -1.3, 0], stroke_width=2, color=DIM))
        for k, (w, v) in enumerate(sc.items()): y = .4 - .62 * k; Z.add(typed([w], bx - .65, y - .09, 24, 0, SOFT)[0], Rectangle(width=max(.02, abs(v) * .62), height=.32, stroke_width=0, fill_color=INK, fill_opacity=.95 if v > 0 else .5).move_to([zx, y, 0], aligned_edge=LEFT if v > 0 else RIGHT), words(num(v).strip("\u2007"), 22, INK).move_to([zx + max(v, 0) * .62 + .47, y, 0]))
        self.until(T["c3"]); self.play(FadeIn(ct), FadeIn(co), FadeIn(zt), FadeIn(Z), run_time=.5); self.play(phi.animate(rate_func=rate_functions.ease_in_out_sine).set_value(2.2), run_time=self.real(T["c5"]) - self.renderer.time - .1)
        eq = SurroundingRectangle(VGroup(zt, Z), color=GOLD, stroke_width=3, buff=.2, corner_radius=.1); self.play(Create(eq), phi.animate(rate_func=rate_functions.ease_in_out_sine).set_value(4.3), run_time=self.real(T["d1"]) - self.renderer.time - .3)
        # the next layer can turn back
        self.until(T["d1"]); yy = -3.05; bxs = [VGroup(RoundedRectangle(width=1.35, height=.72, corner_radius=.12, stroke_color=DIM, stroke_width=2, fill_color="#1B1F2B", fill_opacity=1).move_to([x, yy, 0]), label(s, x, yy - .09, 21, INK)) for s, x in (("table", 2.6), ("next layer", 4.3), ("guess", 6.0))]; bxs[1][0].stretch_to_fit_width(1.6); bxs = VGroup(*bxs)
        cur = lambda x, a, s: Arc(.30, a, s, arc_center=[x, yy + .72, 0], color=GOLD, stroke_width=4).add_tip(tip_length=.16, tip_width=.16); t1, t2 = cur(2.6, -.4, 4.0), cur(4.3, PI + .4, -4.0); same = label("same", 6.0, yy + .60, 24, GOLD)
        self.play(FadeIn(bxs), phi.animate.set_value(4.9), run_time=.7); self.play(Create(t1), run_time=.7); self.until(T["d1"] + 1.9); self.play(Create(t2), run_time=.7); self.until(T["d1"] + 3.8); self.play(FadeIn(same), run_time=.4)
        self.until(T["d2"] + .4); xs = VGroup(*[Line(q.get_left() + LEFT * .1, q.get_right() + RIGHT * .1, stroke_width=4, color=INK) for q in (q1, q2)]); self.play(Create(xs), q1.animate.set_opacity(.35), q2.animate.set_opacity(.35), phi.animate.set_value(2 * PI), run_time=1.6)

        # ---- a direction is a question
        self.until(T["e1"] - .3); self.play(*[FadeOut(o) for o in (axes, q1, q2, xs, *ans, *st, ct, co, zt, Z, eq, bxs, t1, t2, same)], run_time=.5); sky.focal = 40; sky.v["yaw"].set_value(0); sky.v["zoom"].set_value(1); sky.v["cx"].set_value(.3); sky.v["cy"].set_value(-.35); sky.v["dust"].set_value(.5); sky.show[:] = .55
        beam = ValueTracker(-1.0); C = np.array([.3, -.35, 0]); d = lambda: np.array([np.cos(beam.get_value()), np.sin(beam.get_value()), 0]); on = ValueTracker(0); goal = np.arctan2(.6, -.8); P3 = PATHS[-1]
        def light(m, dt): s = P3 @ d(); m.show[:] = (1 - on.get_value()) * .55 + on.get_value() * (.10 + 1.15 * ease(2.45, 3.3, s)); m.show[IX["ferret"]] *= 1.05
        sky.add_updater(light); ray = always_redraw(lambda: VGroup(Polygon(C, C + 9 * (np.cos(.42) * d() + np.sin(.42) * np.array([-d()[1], d()[0], 0])), C + 9 * (np.cos(.42) * d() - np.sin(.42) * np.array([-d()[1], d()[0], 0])), stroke_width=0, fill_color="#FFF3C9", fill_opacity=.045 * on.get_value()), arr(C, C + 2.35 * d(), INK, 9, .32), label("chased", *(C + 1.35 * d() + .72 * np.array([d()[1], -d()[0], 0]) + np.array([0, -.1, 0]))[:2], 27, INK)))
        self.play(sky.to("level", 1), run_time=.5); self.until(T["e2"] + 1.3); self.play(FadeIn(ray), on.animate.set_value(1), run_time=.6); pets = [w for w, t in zip(WORDS, TOWN) if t == "animals"]; side = {"ferret": (.60, -.09), "weasel": (.52, -.36), "mouse": (-.12, -.42)}; LP = [sky.follow(w, 23, None, *side.get(w, (0, .24))) for w in pets]; self.add(*LP)
        self.until(T["e2"] + 3.0); self.play(beam.animate(rate_func=smooth).set_value(goal), run_time=2.0); self.play(*[l.on.animate.set_value(1) for l in LP], run_time=.5)
        self.until(T["e4"]); qn = label("Is this the kind of thing that chases?", 2.4, -2.65, 32, GOLD); self.play(Write(qn), run_time=1.3); self.until(T["f1"] + .3); dp = VGroup(label("word", 1.55, -3.3, 25, INK), words("·", 40, INK).move_to([2.25, -3.21, 0]), label("chased", 3.05, -3.3, 25, INK)); self.play(FadeIn(dp), run_time=.5)
        self.until(END - .5); sky.remove_updater(light); self.play(*[FadeOut(o) for o in (ray, qn, dp, ill)], sky.to("level", 0), *[l.on.animate.set_value(0) for l in LP], run_time=.5); print("animations:", self.renderer.num_plays)
