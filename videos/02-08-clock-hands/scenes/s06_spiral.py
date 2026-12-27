"""2.8, scene 6: GPT-2's own table of places, seen as points in space."""
from kit import *

T = dict(a1=0.5, b1=11.8, b2=18.6, c1=28.2, c2=37.0)
END = 45.2
MUSIC = [(0, .4), (16, .5), (22, .75), (34, .5), (44, .35)]
ROWS = np.array(json.loads((DATA / "table.json").read_text())["rows"])


class Spiral(TimedScene):
    def construct(self):
        w = cues("s06_spiral", T); rr = np.random.default_rng(3); noise = np.clip(rr.normal(size=ROWS.shape) * .55, -1, 1); SEEN = ValueTracker(0.); X0, X1, Y0, Y1 = -5.4, 6.4, -3.1, 2.75
        # the table: warm for positive, grey for negative numbers, noise first and then what training made of it
        n, m = ROWS.shape; gx, gy = max(3, int((X1 - X0) * config.pixel_height / 8 / m)), max(3, int((Y1 - Y0) * config.pixel_height / 8 / n))
        class Heat(ImageMobject):
            def __init__(q): super().__init__(q.pic(), scale_to_resolution=config.pixel_height); q.stretch_to_fit_width(X1 - X0).stretch_to_fit_height(Y1 - Y0).move_to([(X0 + X1) / 2, (Y0 + Y1) / 2, 0]); q.add_updater(lambda z, dt: setattr(z, "pixel_array", z.pic()))
            def pic(q):
                s = SEEN.get_value(); front = np.linspace(0, .5, n)[:, None]; k = ease(0, .5, s - front) if s < 1 else 1.; v = noise * (1 - k) + ROWS * k; lo, mid, hi = rgb("#59617A"), rgb("#161A25"), rgb("#FFF6DA"); a = np.abs(v)[..., None] ** .8; im = np.where(v[..., None] > 0, mid + (hi - mid) * a, mid + (lo - mid) * a)
                big = np.kron(im, np.ones((gy, gx, 1))); big[::gy] *= .6; big[:, ::gx] *= .6; return np.dstack([np.clip(big * 255, 0, 255), np.full(big.shape[:2], 255.)]).astype(np.uint8)
        ht = Heat(); side = VGroup(*[label(s, -6.1, y, 26, SOFT) for s, y in (("place", 2.95), ("1", 2.5), ("2", 2.05), ("3", 1.6), ("…", .0), ("1,024", -3.0))]); src = cite("GPT-2 small, its own numbers"); self.play(FadeIn(ht), FadeIn(side), run_time=.5); self.until(w("a1", "row", d=-.2)); fr = Rectangle(width=X1 - X0 + .1, height=.16, stroke_color=GOLD, stroke_width=5).move_to([(X0 + X1) / 2, Y1 - .05, 0]); self.play(Create(fr), run_time=.4); self.play(fr.animate.move_to([(X0 + X1) / 2, Y0 + .05, 0]), run_time=1.8); self.play(FadeOut(fr), run_time=.2)
        self.until(w("a1", "random", d=-.3)); hd = label("random at the start", .5, 3.15, 32, INK); self.play(FadeIn(hd), run_time=.3); self.until(w("a1", "tuned", d=-.2)); ar = VGroup(*[Arrow(A(x, 4.0), A(x, 2.8), buff=0, color=INK, stroke_width=6, tip_length=.24) for x in np.linspace(-4.6, 5.6, 9)]); self.play(FadeOut(hd), LaggedStart(*[FadeIn(a, shift=DOWN * .5) for a in ar], lag_ratio=.05), run_time=.4); self.play(SEEN.animate(rate_func=linear).set_value(1), run_time=2.2); self.play(FadeOut(ar), FadeIn(src), run_time=.3)

        # ---- a row becomes a point
        self.until(w("b1", "row", d=-.2)); y = 1.0; fr = Rectangle(width=X1 - X0 + .1, height=.18, stroke_color=GOLD, stroke_width=6).move_to([(X0 + X1) / 2, y, 0]); self.play(FadeIn(fr), run_time=.3); self.until(w("b1", "768", d=-.2)); n7 = label("768 numbers", .5, 3.1, 36, GOLD); self.play(FadeIn(n7), run_time=.3)
        self.until(w("b1", "makes", d=-.3)); g = glow_dot(A(.5, y), .22, GOLD); self.play(ReplacementTransform(fr, g), FadeOut(ht), FadeOut(side), FadeOut(n7), run_time=.7)
        def paint(m_, c, v):
            q = spiral_view(v["turn"], v["tilt"], v["zoom"], 0., v["y"]); d = q[:, 2]; near = np.clip((d + 3.2) / 6.4, 0, 1); k = int(v["drawn"]); e0, e1 = rgb("#8F98B0"), rgb("#FFFBEF")
            if v["dots"] > .01:
                for i in np.argsort(d)[::1]: dot(c, *q[i, :2], .018 + .016 * near[i], e0 + (e1 - e0) * near[i], v["dots"] * (.35 + .65 * near[i]))
            if k > 1:
                segs = [(d[i:i + 4].mean(), i) for i in range(0, k - 1, 3)]
                for z, i in sorted(segs): u = near[i]; pts = q[i:min(i + 4, k)]; col = e0 + (e1 - e0) * u; stroke(c, pts, .16 + .10 * u, "#FFF6DA", .07 + .06 * u); stroke(c, pts, .040 + .045 * u, col, .55 + .45 * u)
                if v["drawn"] < 1022: dot(c, *q[k - 1, :2], .13, GOLD, 1, 1.4)
            if v["run"] > .5: i = int(np.clip(v["run"], 0, 1022)); [dot(c, *q[min(1022, i + s), :2], .10, GOLD, v["pair"], 1.2) for s in (0, int(v["gap"]))]
        sp = Painted(paint, turn=28., tilt=24., zoom=1.02, y=.1, dots=0., drawn=0., run=0., pair=0., gap=22.); self.add(sp); self.until(T["b2"] - .1); self.play(sp.to("dots", 1), g.animate.scale(.35).move_to(A(*spiral_view(28, 24, 1.02, 0, .1)[300, :2])), run_time=.8); self.play(FadeOut(g), run_time=.2); self.play(sp.to("turn", 50), run_time=max(.6, w("b2", "connect", d=0) - self.renderer.time))
        # the shot: the line runs through all places in order while the view drifts round
        t1 = T["c1"] - .35 - self.renderer.time; self.play(sp.to("drawn", 1023, rate_func=lambda a: 1.15 * a - .15 * a * a), sp.to("turn", 185, rate_func=linear), sp.to("dots", .0, rate_func=lambda a: ease(.5, 1, a)), run_time=t1)
        self.play(sp.to("turn", 185 + 14 * 5.2, rate_func=linear), run_time=max(1., T["c1"] + 5.3 - self.renderer.time)); a = sp["turn"]; sp.set(run=120.); self.play(sp.to("pair", 1), sp.to("turn", a + 5, rate_func=linear), run_time=.4); self.play(sp.to("run", 860), sp.to("turn", a + 32, rate_func=linear), run_time=max(1.5, T["c2"] + .3 - self.renderer.time))

        # ---- and there it ends
        self.until(w("c2", "limit", d=-.4)); a = sp["turn"]; goal = a + 40; e = spiral_view(goal, 24, .82, -0., 1.0)
        self.play(sp.to("run", 1022), sp.to("gap", 0), sp.to("turn", goal), sp.to("zoom", .82), sp.to("y", 1.0), run_time=1.6); end = A(*e[1022, :2]); self.until(w("c2", "longer", d=-.5)); tl = VGroup(*[tile(s, -4.9 + 1.96 * k, -3.05, c, 28, .72, 1.8, PANEL, 3) for k, (s, c) in enumerate((("1,021", SOFT), ("1,022", SOFT), ("1,023", SOFT), ("1,024", INK), ("1,025", WRONG)))]); tl.shift(RIGHT * 1.0); self.play(LaggedStart(*[FadeIn(z, shift=LEFT * .3) for z in tl[:4]], lag_ratio=.1), run_time=.5); self.play(FadeIn(tl[4], shift=LEFT * .5), run_time=.3); self.until(w("c2", "row", d=-.3)); no = label("no row", tl[4].get_x() + 1.95, -3.17, 34, WRONG, "BOLD"); self.play(FadeIn(no, scale=1.3), Wiggle(tl[4]), run_time=.7); self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
