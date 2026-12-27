"""1.3, scene 7: turn words and answers together, and every score stays where it is. Positions from data/pull.json."""
from kit import *

T = dict(a1=0.4, a2=5.4)
END = 13.8
MUSIC = [(0, .4), (5, .5), (9, .8), (13, .5)]
J = json.loads((DATA / "pull.json").read_text()); END_ = {w: np.array(p[-1]) for w, p in J["paths"].items()}; ANSW = {w: np.array(v) for w, v in J["answers"].items()}


class Turn(TimedScene):
    def construct(self):
        ill = tag("our small example: two dimensions, invented arrows"); phi = ValueTracker(0); M = Plane(self, lambda: list(ANSW.values()), [LIGHT[w] for w in ANSW], cx=-2.85, cy=.05, U=1.68, edge=.2, turn=phi.get_value); at = M.at; O = at((0, 0)); self.add(M); clear = lambda t: t.set_stroke(BG, 8, background=True)
        rot = lambda v: (lambda a: np.array([v[0] * np.cos(a) - v[1] * np.sin(a), v[0] * np.sin(a) + v[1] * np.cos(a)]))(phi.get_value())
        axes = VGroup(arr(O + LEFT * 3.6, O + RIGHT * 3.6, INK, 5, .28), arr(O + DOWN * 3.5, O + UP * 3.6, INK, 5, .28)).set_opacity(.55); q1, q2 = clear(label("across = ?", O[0] + 3.3, O[1] - .58, 33, GOLD)), clear(label("up = ?", O[0] + 1.0, O[1] + 3.05, 38, GOLD))
        def answer(w):
            p = at(ANSW[w]); d = (p - O) / np.linalg.norm(p - O); s = np.array([-d[1], d[0], 0]); t = clear(label(w, 0, 0, 34 if w != "parked" else 31, INK)); far = .30 + .45 * abs(d[0]) * t.width / 1.0
            return VGroup(arr(O, p, SOFT, 10, .36), t.move_to(p + d * far if w != "parked" else p - d * .42 + s * (.36 + .5 * abs(d[1]))))
        ans = [always_redraw(lambda w=w: answer(w)) for w in ANSW]
        def name(w, o):      # on the side away from its neighbour, so the two names circle each other
            n = rot(END_[w] - END_[o]); n = n / np.linalg.norm(n); t = clear(label(w, 0, 0, 36, GOLD if w == "ferret" else INK)); return t.move_to(at(END_[w]) + np.array([n[0] * (t.width / 2 + .3), n[1] * .48, 0]))
        st = [always_redraw(lambda w=w, o=o: VGroup(glow_dot(at(END_[w]), .16, GOLD if w == "ferret" else INK), name(w, o))) for w, o in (("cat", "ferret"), ("ferret", "cat"), ("car", "van"), ("van", "car"))]
        for w in END_: M.lights.append((END_[w], GOLD if w == "ferret" else INK, .8))
        self.play(M.to("level", 1), FadeIn(axes), *[FadeIn(a) for a in ans], *[FadeIn(s) for s in st], FadeIn(ill), run_time=.45); self.until(T["a1"] + 1.0); self.play(FadeIn(q1, scale=1.3), run_time=.35); self.until(T["a1"] + 1.7); self.play(FadeIn(q2, scale=1.3), run_time=.35)
        bx = 2.1; ct = typed(["where the cat is"], bx, 2.95, 34, 0, SOFT)[0]; num = lambda v: f"{round(v, 2) + 0.0:.2f}".replace("-0.00", "0.00").replace("-", "−"); co = always_redraw(lambda: VGroup(*[words(num(v), 48, INK, "BOLD").move_to([bx + 1.75 + 2.4 * k, 2.2, 0], aligned_edge=RIGHT) for k, v in enumerate(rot(END_["cat"]))]))
        sc = {w: float(END_["cat"] @ v) for w, v in ANSW.items()}; zt = typed(["its scores"], bx, .75, 34, 0, SOFT)[0]; zx = bx + 2.95; Z = VGroup(Line([zx, .45, 0], [zx, -2.55, 0], stroke_width=3, color=SOFT))
        for k, (w, v) in enumerate(sc.items()): y = -.05 - 1.0 * k; Z.add(typed([w], bx, y - .11, 33, 0, INK)[0], Rectangle(width=max(.02, abs(v) * .6), height=.62, stroke_width=0, fill_color=INK, fill_opacity=.95 if v > 0 else .5).move_to([zx, y, 0], aligned_edge=LEFT if v > 0 else RIGHT), words(num(v), 30, INK, "SEMIBOLD").move_to([zx + max(v, 0) * .6 + .14, y, 0], aligned_edge=LEFT))
        self.until(T["a1"] + 2.6); self.play(FadeIn(ct), FadeIn(co), FadeIn(zt), FadeIn(Z), run_time=.5); self.until(T["a1"] + 3.8); xs = VGroup(*[Line(q.get_left() + LEFT * .1, q.get_right() + RIGHT * .1, stroke_width=7, color=INK) for q in (q1, q2)]); self.play(Create(xs), q1.animate.set_opacity(.35), q2.animate.set_opacity(.35), run_time=.6)
        self.until(T["a2"] - .15); self.play(FadeOut(q1), FadeOut(q2), FadeOut(xs), run_time=.35); self.play(phi.animate(rate_func=rate_functions.ease_in_sine).set_value(2.6), run_time=self.real(T["a2"]) + 3.9 - self.renderer.time)
        eq = RoundedRectangle(width=4.85, height=4.2, corner_radius=.15, color=GOLD, stroke_width=5).move_to([4.25, -.72, 0]); self.play(Create(eq), phi.animate(rate_func=rate_functions.ease_out_sine).set_value(2 * PI), run_time=self.real(END) - .7 - self.renderer.time)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects if o is not M], M.to("level", 0), run_time=.5); print("animations:", self.renderer.num_plays)
