"""1.3, scene 9: a flat map is a shadow. Positions are invented."""
from kit import *

T = dict(a1=0.4, a2=2.6, a3=5.0, b1=8.3, b2=14.7)
END = 22.2
MUSIC = [(0, .3), (5, .05), (8, .9), (13, .5), (19, .3)]


def names(sky, skip):
    """Small labels for as many other words as fit without touching, seen from the front and from the side."""
    out, taken = [], []; keep = {k: sky[k] for k in ("zoom", "cx", "cy")}; size = 25
    views = []
    for yaw, z, cx, cy, f in ((0, 1.75, -1.5, 1.0, 300), (PI / 2, 1.35, 0, .2, 15)):
        q, d = sky.turn(sky.named(), yaw); g = (q - [keep["cx"], keep["cy"]]) / keep["zoom"] * (1 - d[:, None] / 300) * (f / (f - d[:, None])) * z + [cx, cy]; views.append(g)
    fixed = [[(v[skip[0]][0] - 1.25, v[skip[0]][1], 1.25, .34), (v[skip[1]][0] + 1.05, v[skip[1]][1], 1.05, .34)] for v in views]; fixed[1] += [(-3.9, 1.6, .95, .5), (4.3, 1.6, .95, .5), (0, (views[1][skip[0]][1] + views[1][skip[1]][1]) / 2, 3.7, .22)]; fixed[0] += [(0, -3.45, 1.3, .35), (0, 3.5, 7, .1), (0, -3.0, 7, .1), (-6.3, 0, .1, 4), (6.3, 0, .1, 4), (-5.1, -3.72, 1.8, .2)]; fixed[1] += [(-5.1, -3.72, 1.8, .2)]; used = [list(f) for f in fixed]
    for k in np.argsort([w not in ("Monday", "bread", "ferret", "cat", "truck", "happy", "kitchen", "jumped") for w in WORDS]):
        if k in skip or sky.show[k] < .01: continue
        w = .085 * len(WORDS[k]) + .12; box = [(v[k][0], v[k][1] + .33, w, .20) for v in views]; ok = all((abs(b[0]) + b[2] < 6.9 or abs(b[0]) - b[2] > 7.1) and (abs(b[1]) + b[3] < 3.85 or abs(b[1]) - b[3] > 4) for b in box) and all(all(abs(b[0] - u[0]) > b[2] + u[2] or abs(b[1] - u[1]) > b[3] + u[3] for u in us) for b, us in zip(box, used))
        if ok: out.append(sky.follow(WORDS[k], size, dy=.33)); [us.append(b) for us, b in zip(used, box)]
    print("names:", len(out)); return out


class Flat(TimedScene):
    def construct(self):
        sky = Sky(self, u=1, level=0, zoom=1.75, cx=-1.5, cy=1.0, sway=.0, dust=1.5); sky.show[:] = .62; sky.show[TOWN == "days"] = .95; sky.show[TOWN == "food"] = .95; I = [IX["Thursday"], IX["cheese"]]; sky.show[I] = 1.3; sky.size *= 1.75; sky.size[I] *= 1.35; sky.bold = 2; lens = ValueTracker(300); sky.focal = 300; sky.add_updater(lambda m, dt: setattr(m, "focal", lens.get_value()))
        for yaw in (0, PI / 2):      # leave out the food and day words that would sit under the two names
            q, _ = sky.turn(sky.named(), yaw); z = 1.75 if yaw == 0 else 1.35; q = (q - [-1.5, 1.0]) / 1.75 * z
            for k, side in zip(I, (-1, 1)): d = (q - q[k]) * [side, 1]; sky.show[(d[:, 0] > .1) & (d[:, 0] < 1.65) & (abs(d[:, 1]) < .34) & (np.arange(len(q)) != I[0]) & (np.arange(len(q)) != I[1])] = 0
        th, ch = sky.follow("Thursday", 42, dx=-1.25, dy=-.13), sky.follow("cheese", 42, dx=1.05, dy=-.15); others = names(sky, I); self.add(sky, *others, th, ch); ill = tag("illustration: invented word positions")
        self.play(sky.to("level", 1), *[t.on.animate.set_value(.62) for t in others], FadeIn(ill), run_time=.5); self.until(T["a1"] + .4); fr = RoundedRectangle(width=12.6, height=6.5, corner_radius=.12, stroke_color=INK, stroke_width=3).move_to([0, .25, 0]); fl = label("a flat map", 0, -3.55, 36, INK).set_stroke(BG, 8, background=True); self.play(Create(fr), FadeIn(fl), run_time=1.0)
        self.until(T["a2"] + .2); self.play(th.on.animate.set_value(1), run_time=.4); self.until(T["a2"] + 1.35); self.play(ch.on.animate.set_value(1), run_time=.4); r = Circle(.12, color=GOLD, stroke_width=4).move_to((sky.at("Thursday") + sky.at("cheese")) / 2)
        self.play(r.animate.scale(9).set_stroke(opacity=0), run_time=1.3)

        # ---- look from the side
        self.until(T["b1"] - .15); L = [label("days", -3.9, 1.4, 54, INK).set_stroke(BG, 8, background=True), label("food", 4.3, 1.4, 54, INK).set_stroke(BG, 8, background=True)]; self.play(FadeOut(fr, scale=1.15), FadeOut(fl), run_time=.35)
        sky.near = .10; self.play(lens.animate.set_value(15), sky.to("yaw", PI / 2), UpdateFromAlphaFunc(sky.v["pitch"], lambda m, a: m.set_value(.32 * np.sin(PI * a))), sky.to("zoom", 1.35), sky.to("cx", 0), sky.to("cy", .2), run_time=3.1, rate_func=smooth); self.play(*[FadeIn(l) for l in L], run_time=.5)
        gap = always_redraw(lambda: DashedLine(sky.at("Thursday") + RIGHT * .35, sky.at("cheese") + LEFT * .35, stroke_width=6, color=GOLD, dash_length=.16)); self.play(FadeIn(gap), run_time=.5); self.play(sky.to("yaw", PI / 2 + .10), run_time=max(.3, self.real(T["b2"]) - .3 - self.renderer.time), rate_func=rate_functions.ease_in_out_sine)

        # ---- two numbers out of 768
        self.until(T["b2"] - .2); rng = np.random.default_rng(2); ticks = VGroup(*[Line([-6.5 + 13 * k / 767, -1.35 - h, 0], [-6.5 + 13 * k / 767, -1.35 + h, 0], stroke_width=1.3, color=INK) for k, h in enumerate(.5 + 1.1 * rng.random(768))]); big = label("768", 0, 1.75, 130, INK, "BOLD"); sub = label("numbers per word, GPT-2 small", 0, .95, 36, SOFT); src = cite("Radford et al. 2019, Table 2")
        self.play(FadeOut(gap), th.on.animate.set_value(0), ch.on.animate.set_value(0), *[t.on.animate.set_value(0) for t in others], *[FadeOut(l) for l in L], sky.to("level", 0), FadeOut(ill), run_time=.5); self.play(LaggedStart(*[FadeIn(VGroup(*ticks[k:k + 32])) for k in range(0, 768, 32)], lag_ratio=.08), FadeIn(big), FadeIn(sub), FadeIn(src), run_time=1.3)
        self.until(T["b2"] + 3.7); two = [260, 511]; rest = VGroup(*[t for k, t in enumerate(ticks) if k not in two]); k2 = label("2", 0, 1.75, 130, GOLD, "BOLD"); s2 = label("on a flat map", 0, .95, 36, SOFT); hi = VGroup(*[Line([-6.5 + 13 * k / 767, -3.15, 0], [-6.5 + 13 * k / 767, .45, 0], stroke_width=10, color=GOLD) for k in two])
        self.play(rest.animate.set_opacity(.07), FadeIn(hi), FadeOut(big), FadeOut(sub), run_time=.6); self.play(FadeIn(k2, scale=1.3), FadeIn(s2), run_time=.4)
        self.until(END - .5); self.remove(*ticks); self.play(*[FadeOut(o) for o in (rest, hi, k2, s2, src)], run_time=.5); print("animations:", self.renderer.num_plays)
