"""Scene 1: the deeper of two networks makes more mistakes on its own training pictures, although it could have tied by doing nothing."""
from kit import *
T = dict(a1=0.3, a2=6.8, a3=12.5, b1=17.2, b2=20.9, b3=26.5, b4=32.9, c1=37.7, c2=45.0, d1=50.5, d2=55.7, d3=61.9, e1=68.1, e2=71.6, e3=73.9)
END = 80.4
MUSIC = [(0, 0.45), (14, 0.3), (17, 0.6), (33, 0.4), (50, 0.5), (57, 0.65), (66, 0.4), (68, 0.7), (73, 0.5)]
class Towers(VoiceScene):
    T, sid = T, "s01_towers"
    def construct(self):
        on, t = self.on, self.t; Y0, ST = -3.2, .1125
        def pair(x1, x2, w): return Tower(20, x1, Y0, ST, w), Tower(56, x2, Y0, ST, w)
        short, tall = pair(.55, 4.6, 3.1); n1 = label("20 layers", .55, short.top + .24, 34, INK); n2 = label("56 layers", 4.6, tall.top + .16, 34, INK)
        kinds = ("frog", "truck", "ship"); pics = Group(*[picture(k, -5.1, 2.35 - 2.35 * i, 2.0) for i, k in enumerate(kinds)]); names = VGroup(*[left_of(k, -3.85, 2.27 - 2.35 * i, 34, INK) for i, k in enumerate(kinds)]); src = cite("redrawn from He, Zhang, Ren & Sun 2015, Figure 1")
        self.add(short, tall); self.play(FadeIn(pics), run_time=.35)
        def send(i, run=.9):
            c = [pics[i].copy() for _ in (0, 1)]; [x.set_z_index(3) for x in c]; self.play(*[x.animate(path_arc=.9).scale(.3).move_to([tw.x, Y0 - .28, 0]) for x, tw in zip(c, (short, tall))], run_time=run); self.play(*[x.animate.scale(.4).move_to([tw.x, Y0 + .1, 0]).set_opacity(0) for x, tw in zip(c, (short, tall))], glow_up(short, .75), glow_up(tall, .75), run_time=.75); self.remove(*c)
        on("a1", "small"); send(0, .8); on("a1", "frogs"); self.play(FadeIn(names[0]), run_time=.2); on("a1", "trucks"); self.play(FadeIn(names[1]), run_time=.2); on("a1", "ships"); self.play(FadeIn(names[2]), run_time=.2)
        on("a2"); self.play(FadeIn(n1), short.animate.set_stroke(INK, 1.8), run_time=.4); on("a2", "other"); self.play(FadeIn(n2), tall.animate.set_stroke(INK, 1.8), run_time=.4)
        on("a2", "built"); send(1); send(2); on("a3", "better"); send(0)
        # ---- the chart
        on("b1", d=-.45); s2, t2 = pair(-6.12, -5.02, .82); m1, m2 = label("20", -6.12, s2.top + .18, 28), label("56", -5.02, t2.top + .16, 28); self.play(FadeOut(pics), FadeOut(names), ReplacementTransform(short, s2), ReplacementTransform(tall, t2), ReplacementTransform(n1, m1), ReplacementTransform(n2, m2), run_time=.8)
        X = lambda i: -2.75 + i / 6.4 * 6.35; Y = lambda e: -2.75 + e / 20 * 5.35
        grid = VGroup(*[Line([X(0), Y(e), 0], [X(6.4), Y(e), 0], color="#2C3242", stroke_width=1.6) for e in (5, 10, 15, 20)], Line([X(0), Y(0), 0], [X(6.4), Y(0), 0], color=DIM, stroke_width=2.5), Line([X(0), Y(0), 0], [X(0), Y(20), 0], color=DIM, stroke_width=2.5)); marks = VGroup(*[label(f"{e}%", X(0) - .5, Y(e) - .08, 24, SOFT) for e in (0, 5, 10, 15, 20)]); up = left_of("mistakes on the training pictures", X(0) - .85, 3.12, 32); across = label("training  →", X(6.4) - .75, Y(0) - .5, 26, SOFT)
        self.play(FadeIn(grid), FadeIn(marks), FadeIn(up), FadeIn(across), FadeIn(src), run_time=.5)
        C20 = "(.4,20)(.5,17.1)(.7,16.9)(1,13.4)(1.1,14.1)(1.5,11.5)(1.6,12.6)(1.9,10.5)(2.1,9.6)(2.4,10.5)(2.8,9.4)(3,10)(3.1,8.8)(3.2,9.3)(3.3,4.2)(3.5,3.7)(3.8,2.9)(4,2.6)(4.1,2.2)(4.3,2.8)(4.6,2.5)(4.9,1.5)(5.1,1.7)(5.4,1.2)(5.8,1.2)(6,1.6)(6.2,1.1)(6.4,1.5)"; C56 = "(1.9,20)(2,18.6)(2.1,19.4)(2.4,16.6)(2.5,19.8)(2.6,16.5)(2.7,16.3)(2.8,18.5)(2.9,17.2)(3.1,16.6)(3.2,18.5)(3.3,11.5)(3.4,10)(3.5,10.3)(3.7,9)(4,8.2)(4.1,9.3)(4.3,8)(4.5,8.4)(4.8,7.8)(5,5.7)(5.2,6.2)(5.5,5.6)(5.8,6.4)(6.1,5.2)(6.3,5.8)(6.4,6)"
        P = [np.array([[float(a) for a in p.split(",")] for p in s[1:-1].split(")(")]) for s in (C20, C56)]; go = ValueTracker(0.)
        def line(p, col): return always_redraw(lambda: (lambda g: polyline([[X(a), Y(b)] for a, b in [q for q in p if q[0] <= g] + [(g, np.interp(g, p[:, 0], p[:, 1]))]] if g > p[0, 0] else [[X(p[0, 0]), Y(20)]] * 2, col, 6 if g > p[0, 0] else 0))(go.get_value()))
        c1, c2 = line(P[0], INK), line(P[1], WRONG); self.add(c1, c2); on("b1", "shallow"); mid = t("b3"); self.play(go.animate.set_value(2.9), run_time=max(1, mid - self.renderer.time), rate_func=linear); self.play(go.animate.set_value(6.4), run_time=4.6, rate_func=linear)
        on("b4"); e1 = VGroup(left_of("20 layers", X(6.4) + .22, Y(1.5) - .02, 30, INK), left_of("about 1%", X(6.4) + .22, Y(1.5) - .48, 30, INK)); e2 = VGroup(left_of("56 layers", X(6.4) + .22, Y(6) + .22, 30, WRONG), left_of("about 6%", X(6.4) + .22, Y(6) - .24, 30, WRONG)); [c.clear_updaters() for c in (c1, c2)]
        self.play(FadeIn(e1), c1.animate.set_stroke(width=9), s2.animate.set_stroke(GOLD), run_time=.4); on("b4", "deep"); self.play(FadeIn(e2), c2.animate.set_stroke(width=9), c1.animate.set_stroke(width=6), s2.animate.set_stroke(INK), t2.animate.set_stroke(GOLD), run_time=.4)
        on("c1", "usual"); q = plate("overfitting?", 2.3, 1.62, 60, INK); self.play(FadeIn(q), t2.animate.set_stroke(INK), run_time=.35); on("c2", "practiced", d=-.5); st = pen([[.1, 1.32], [1.4, 1.62], [3, 1.6], [4.5, 1.92]], 9).set_z_index(8); hot = left_of("training pictures", 0, 3.12, 32, GOLD); hot.shift(RIGHT * (up.get_right()[0] - hot.get_right()[0])); self.play(Create(st), FadeIn(hot), run_time=.6)
        # ---- it could have tied
        on("d1", d=-.3); s3, t3 = pair(1.7, -3.6, 3.3); n1, n2 = label("20", 1.7, s3.top + .2, 34), label("56", -3.6, t3.top + .14, 34); gone = [m for m in self.mobjects if m not in (s2, t2, m1, m2, src)]
        self.play(*[FadeOut(m) for m in gone], ReplacementTransform(s2, s3), ReplacementTransform(t2, t3), ReplacementTransform(m1, n1), ReplacementTransform(m2, n2), run_time=.8); s3.set_z_index(2)
        def brace(a, b, s1, s2, col):
            ya, yb = t3.y(a) + .04, t3.y(b) - .04; m = (ya + yb) / 2; return VGroup(polyline([[-1.75, yb], [-1.55, yb], [-1.55, ya], [-1.75, ya]], col, 3), left_of(s1, -1.2, m + .1, 50, col), left_of(s2, -1.2, m - .6, 40, SOFT))
        on("d2", "copied"); self.play(s3.animate.shift(LEFT * 5.3).set_fill("#5E5A3C").set_stroke(GOLD), FadeOut(n1), run_time=1.0); b1 = brace(0, 20, "20 layers", "copied from the short one", GOLD); self.play(FadeIn(b1), run_time=.35)
        on("d2", "thirty-six" if any(clean(w) == "thirty-six" for w, _ in HEARD[self.sid]["d2"]) else "36"); top = VGroup(*t3.f[20:]); self.play(top.animate.set_fill("#B9C2D8", .03).set_stroke("#9BA5BE", 1.1, .5), run_time=.6); b2 = brace(20, 56, "36 layers", "that pass on what they get", INK); self.play(FadeIn(b2), run_time=.35)
        beam = lambda sec: UpdateFromAlphaFunc(ray, lambda m, a: m.move_to([-3.6, interpolate(Y0 - .5, t3.top + .8, a), 0]).set_opacity(1), run_time=sec, rate_func=linear); ray = Group(*[Ellipse(3.0 - .3 * k, .9 - .11 * k, stroke_width=0, fill_color="#FFF6D0", fill_opacity=.1) for k in range(8)]).move_to([-3.6, -5, 0]).set_z_index(3)
        for m in ray: m.set_opacity(.1)
        def fly(sec):
            self.add(ray); self.play(UpdateFromAlphaFunc(ray, lambda m, a: m.move_to([-3.6, interpolate(Y0 - .4, t3.top + .5, a), 0]).set_opacity(.12 * np.clip(6 * min(a, 1 - a), 0, 1)), run_time=sec, rate_func=linear)); self.remove(ray)
        fly(1.6); on("d3"); fly(1.8)
        lv = ValueTracker(0.); ST0 = static(-3.6, (t3.y(20) + t3.top) / 2, 3.24, t3.top - t3.y(20), lambda: np.clip(lv.get_value() * 3 - 2 * np.linspace(0, 1, 36), 0, 1)).set_z_index(3); self.add(ST0); on("d3", "training"); self.play(lv.animate.set_value(1), run_time=1.6)
        # ---- title, and one floor comes out
        self.until(t("e1") - 1.0); everything = [s3, t3, n2]; self.play(FadeOut(b1), FadeOut(b2), FadeOut(src), run_time=.3); ti = VGroup(left_of("The Residual", -1.1, .45, 88), left_of("Stream", -1.1, -.95, 88)); self.play(FadeIn(ti, shift=UP * .12), run_time=.5)
        on("e3", "single", d=-.5); L = Layer(); one = t3.f[30].copy().set_z_index(5).set_fill("#4A5268", 1).set_stroke(GOLD, 2.5); self.add(one); self.play(one.animate.shift(RIGHT * .5 + DOWN * .4).scale(1.12), FadeOut(ti), run_time=.55); self.play(ReplacementTransform(one, L.slab.set_z_index(5)), *[FadeOut(m) for m in (s3, t3, n2, ST0)], run_time=1.0)
        rest = VGroup(L.wires(), L.ins(["", ""]), L.outs(["", ""], edge=GOLD)); W = L.weights([["", ""], ["", ""]]).set_z_index(6); self.play(FadeIn(W), FadeIn(rest), run_time=.5); self.until(END)
