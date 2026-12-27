"""2.8, scene 9: the angle between the hands. The field of clocks is the shot to remember."""
from kit import *

T = dict(a1=0.5, a2=7.2, b1=10.1, c1=29.9, c2=34.7, d1=42.7, d2=51.9)
END = 63.2
MUSIC = [(0, .45), (9, .15), (12, .5), (21, .95), (38, .7), (50, .45)]
H = 1 / 12


class TheField(TimedScene):
    def construct(self):
        w = cues("s09_field", T); cx, cy, R = -3.55, .75, 2.5; mv = ValueTracker(0.); tip = lambda h, r=1., side=0.: A(cx + hand(h * H)[0] * R * r + hand(h * H)[1] * side, cy + hand(h * H)[1] * R * r - hand(h * H)[0] * side)
        def paint(m, c, v):
            s = v["m"]; face(c, cx, cy, R, v["on"]); wedge(c, cx, cy, R * .62, (1 + s) * H, (3 + s) * H, v["w"]); [needle(c, cx, cy, R * .93, (p + s) * H, TEALHAND, v["on"], "found", .11) for p in (1, 3)]; needle(c, cx, cy, R * .93, (3 + s) * H, ORANGE, v["on"], "ask", .075)
        ck = Painted(paint, on=1., w=1., m=0.); ck.v["m"] = mv; pit = 1.12; xs = lambda p: -6.2 + pit * (p - 1); nums = VGroup(*[label(str(p), xs(p), -3.72, 25, DIM) for p in range(1, 13)]); W5 = ["dog", "bites", "man", ".", "Poor"]
        wd = VGroup(*[tile(s, xs(p + 1), -2.95, {"man": TEALHAND, "dog": TEALHAND, "Poor": ORANGE}.get(s, SOFT), 25, .72, 1.0, PANEL, 3.5) for p, s in enumerate(W5)]); at0 = wd.get_center().copy(); wd.add_updater(lambda q: q.move_to(at0 + RIGHT * pit * mv.get_value()))
        nm = [label(s, 0, 0, 32, c, "BOLD") for s, c in (("dog", TEALTEXT), ("man", TEALTEXT), ("Poor", ORANGE))]; [q.add_updater(lambda z, p=p, r=r, sd=sd: z.move_to(tip(p + mv.get_value(), r, sd))) for q, p, r, sd in zip(nm, (1, 3, 3), (1.24, 1.26, .55), (0, 0, -.34))]
        cards = VGroup(*[VGroup(RoundedRectangle(width=4.6, height=1.35, corner_radius=.18, stroke_color=EDGE, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([3.7, y, 0]), left_of(s, 1.75, y - .15, 40, TEALTEXT), label(v, 5.25, y - .24, 68, INK, "BOLD")) for s, v, y in (("man", "4", 1.75), ("dog", "2", -.05))], label("score", 5.25, 2.75, 26, DIM))
        self.play(FadeIn(ck), *[FadeIn(q) for q in nm], FadeIn(wd), FadeIn(nums), FadeIn(cards), run_time=.5)
        self.until(w("a1", "seven", d=-.2)); extra = VGroup(*[tile(s, xs(k + 1) - 7 * pit, -2.95, GOLD, 21, .72, 1.0, PANEL, 3) for k, s in enumerate("Here is what the paper said today:".split())]); e0 = extra.get_center().copy(); extra.add_updater(lambda q: q.move_to(e0 + RIGHT * pit * mv.get_value())); hov = VGroup(*[tile(s, .68 + .94 * k, -1.6, GOLD, 19, .72, .88, PANEL, 3) for k, s in enumerate("Here is what the paper said today:".split())]); self.play(LaggedStart(*[FadeIn(t, shift=DOWN * .3) for t in hov], lag_ratio=.18), run_time=1.6); q = VGroup(*[label("?", 5.25, y - .24, 68, GOLD, "BOLD") for y in (1.75, -.05)]); veil = VGroup(*[Rectangle(width=1.2, height=1.1, stroke_width=0, fill_color=PANEL, fill_opacity=1).move_to([5.25, y, 0]) for y in (1.75, -.05)])
        self.until(w("a1", "goes", d=-.2)); self.play(pop(nums, 1.02), run_time=.5); self.until(T["a2"] - .1); self.play(FadeIn(veil), FadeIn(q), run_time=.35)
        self.until(T["b1"] - .15); self.add(extra); self.play(FadeOut(hov, shift=LEFT * 3, run_time=.8), mv.animate(rate_func=smooth).set_value(7), run_time=max(3., w("b1", "turned", d=.2) - self.renderer.time)); self.until(w("b1", "angle", d=-.2)); self.play(ck.to("w", 0, rate_func=there_and_back), run_time=.7); self.until(w("b1", "score", d=-.4)); self.play(FadeOut(veil), FadeOut(q), run_time=.3); self.play(*[pop(c[2], 1.3) for c in cards[:2]], run_time=.5)

        # ---- the field
        self.until(T["c1"] - 9.6); [m.clear_updaters() for m in (wd, extra, *nm)]; everything_out(self, t=.4); n = 24; X = np.linspace(-6.67, 6.67, n); mi, pi = 9, 14; DX = np.linspace(-6.02, 6.02, 8); slide = ValueTracker(0.); y0, dy = -2.25, .555
        def view(m, c, v):
            s = v["s"]; pl = np.arange(1, n + 1) + s; rows = [float(ease(j * .5, j * .5 + 2.0, v["grow"] * 5.5)) for j in range(8)]; full = v["wide"]; ddy, r = dy + .30 * full, .245 + .045 * full
            field(c, pl, X, y0 - .75 * full, ddy, r, v["on"], SPEEDS, .8, {mi: (TEALHAND, "found", v["two"]), pi: (ORANGE, "ask", v["two"])}, 1., rows)
            for i, x in enumerate(X): col = {mi: TEALHAND, pi: ORANGE}.get(i); c.new_sub_path(); c.rectangle(x - .21, -2.95, .42, .20); ink(c, col if col and v["two"] > .5 else EDGE, v["two"] * (1 if col else .7)); c.fill()
            for j, x in enumerate(DX):
                a = v["dials"] * float(ease(j * .08, j * .08 + .4, v["dials"])); t0, t1 = pl[mi] * SPEEDS[j], pl[pi] * SPEEDS[j]; face(c, x, 3.0, .74, a); wedge(c, x, 3.0, .56, t0, t1, a); needle(c, x, 3.0, .69, t0, TEALHAND, a, "found", .050); needle(c, x, 3.0, .69, t1, ORANGE, a, "ask", .040)
        fv = Painted(view, s=0., on=1., grow=0., two=0., dials=0., wide=1.); fv.v["s"] = slide; ill = tag(); self.add(fv); self.play(fv.to("grow", 1, rate_func=linear), FadeIn(ill), run_time=1.7)
        rate = 3.4                                   # places per second once it runs
        def run(seconds, *more, ramp=None): self.play(slide.animate(rate_func=ramp or linear).set_value(slide.get_value() + rate * seconds * (.5 if ramp else 1)), *more, run_time=seconds)
        run(1.2, ramp=rate_functions.ease_in_quad); run(1.6); run(.9, fv.to("wide", 0)); lab = VGroup(label("man", X[mi], -3.32, 27, TEALTEXT), label("Poor", X[pi], -3.32, 27, ORANGE)); run(.7, fv.to("two", 1), FadeIn(lab)); run(1.1, fv.to("dials", 1)); run(max(1., w("c2", "words", d=0) - self.renderer.time)); pls = VGroup(*[counter(lambda i=i: i + 1 + slide.get_value(), X[i], -3.74, 24, SOFT, None) for i in (mi, pi)]); self.add(pls); self.play(slide.animate(rate_func=linear).set_value(slide.get_value() + rate * .4), run_time=.4)
        run(max(.8, w("c2", "distance", d=-.3) - self.renderer.time)); run(.9); left = T["d1"] - .4 - self.renderer.time
        if left > .3: run(left, ramp=rate_functions.ease_out_quad)

        # ---- who worked it out
        self.until(T["d1"] - .3); [p.clear_updaters() for p in pls]; everything_out(self, t=.35); sh = sheet(5.6, 6.6).move_to([-3.75, .1, 0]); hd = typed(["RoFormer: Enhanced", "Transformer with Rotary", "Position Embedding"], -6.2, 2.75, 30, .52, PENCIL, "BOLD"); au = typed(["Jianlin Su, Yu Lu, Shengfeng Pan,", "Ahmed Murtadha, Bo Wen, Yunfeng Liu", "Zhuiyi Technology, Shenzhen"], -6.2, 1.05, 19, .36, "#4A4C58"); ln = ink_lines(4.9, 11, .27).move_to([-3.75, -1.65, 0]); src = cite("Su et al. 2021"); self.play(FadeIn(sh, shift=UP * .3), FadeIn(hd), FadeIn(au), FadeIn(ln), FadeIn(src), run_time=.5)
        chips = VGroup(*[tile(s, 3.2, y, c, 40, 1.0, 5.2, PANEL, 4) for s, y, c in (("the word that asks", 1.9, ORANGE), ("the word it finds", .65, TEALHAND), ("the distance", -.6, GOLD))]); t_ = label("score depends on", 3.2, 2.8, 30, SOFT); self.until(T["d1"] + 1.6); self.play(FadeIn(t_), LaggedStart(*[FadeIn(q_, shift=LEFT * .3) for q_ in chips], lag_ratio=.3), run_time=1.4); self.until(w("d1", "rotary", d=-.2)); ro = label("RoPE", 3.2, -2.45, 92, INK, "BOLD"); self.play(FadeIn(ro, scale=1.1), run_time=.4)

        # ---- the river stays as it is
        self.until(T["d2"] - .1); everything_out(self, t=.35); m = machine(cam=3.55, foot=-9., top=99., att1=1., zoom=1.30, camx=2.1, upto=1., gold=0.); self.play(FadeIn(m), run_time=.45); pt = VGroup(*[tile(f"+ place {k + 1}", m.at(M.XS[k], 0)[0], -2.55, EDGE, 21, .58, 1.12, "#0E1017", 3) for k in range(5, 13)]); pt.set_z_index(6); self.play(FadeIn(pt), run_time=.25); self.until(w("d2", "nothing", d=-.1)); self.play(FadeOut(pt, shift=DOWN * 1.0), run_time=.7)
        a, b = 12, 8; yA = M.floor(1) + .92; pA, pB = m.at(M.XS[a] - .0, yA), m.at(M.XS[b], yA); tt = lambda q: q.time * .10
        duo = Painted(lambda q, c, v: [(face(c, p[0] + dx, p[1], .50, v["on"], fill=.95), needle(c, p[0] + dx, p[1], .46, t + tt(q) * v["spin"], col, v["on"], kd, .055)) for p, dx, col, kd, t in ((pA, -.0, ORANGE, "ask", .75), (pB, .0, TEALHAND, "found", .02))], True, on=0., spin=1.); duo.set_z_index(4); self.add(duo); self.until(w("d2", "each", d=-.2)); self.play(duo.to("on", 1), m.to("water", .75), run_time=.4)
        self.until(w("d2", "comparing", d=-.3)); link = CubicBezier(pA + UP * .55, pA + UP * 1.35, pB + UP * 1.35, pB + UP * .55, stroke_color=WARM, stroke_width=9).set_z_index(5); self.play(Create(link), run_time=.5); self.until(w("d2", "handed", d=-.3)); path = link.copy(); path.reverse_points(); bl = block(*(pB + UP * .55)[:2], .34).set_z_index(7); self.play(FadeIn(bl, scale=1.5), run_time=.25); self.play(MoveAlongPath(bl, path), run_time=1.3); self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
