"""9.5, scene 8: most of the work is in the world, and there are a great many worlds."""
from kit import *
from kit import _rnd

T = dict(a1=0.4, b1=8.9, c1=19.6)
END = 30.7
MUSIC = [(0, .4), (8, .45), (18, .6), (22, .95), (30, .6)]


class Slip(Painted):
    """The goal on a slip of paper, large, and then small beside the house that rises from its plan."""
    def __init__(self, **v): self.l = [Word("make the windows", 66, INKB), Word("dark", 66, INKB)]; super().__init__(Slip.paint, -3, **(dict(x=0., y=.2, k=1., build=0., h=0.) | v))
    def paint(self, c, v):
        if v["h"] > .01: g = -3.35; shade(c, 0, g, 0, g - 1.2, [(0, "#2A2C36", 1.), (1, BG, 1.)]); c.rectangle(-7.3, -4.2, 14.6, g + 4.2); c.fill(); c.save(); c.translate(0, -.12); c.scale(1.05, 1.05); house(c, dict(build=v["build"], fx=0., fy=-2.62, who=0.), [1.] * 4, self.time, v["h"]); c.restore()
        c.save(); c.translate(v["x"], v["y"]); c.rotate(-.03 + .008 * np.sin(1.6 * self.time)); c.scale(v["k"], v["k"]); paper(c, 0, 0, 9.4, 3.6, 0.); [W.draw(c, 0, .72 - 1.4 * i) for i, W in enumerate(self.l)]; c.restore()


class Bench(Painted):
    """Three finished little worlds on a workshop bench, each with a price tag on a string."""
    def __init__(self, **v): self.t = [Word("$200", 56, INKB), Word("$2,000", 56, INKB)]; super().__init__(Bench.paint, -4, **(dict(n=0., tags=0., ppl=0.) | v))
    def paint(self, c, v):
        t = self.time; rect(c, 0, -2.75, 14.6, .5, "#7B5334"); rect(c, 0, -3.6, 14.6, 1.3, "#4A3222"); shade(c, 0, 4, 0, -2.5, [(0, "#171A24", 1.), (1, "#262A38", 1.)]); c.rectangle(-7.3, -2.5, 14.6, 6.6); c.fill()
        for i, x in enumerate((-4.35, 0., 4.35)):
            f = ease(.22 * i, .22 * i + .5, v["n"]); o = clip(f * 2); y = -2.5 + 1.2 * (1 - f)
            if f < .01: continue
            if i == 0: c.save(); c.translate(x, y + 1.05); c.scale(.33, .33); house(c, dict(fx=.4 * np.sin(t), fy=-2.62), [1.] * 4, t, o); c.restore()
            elif i == 1: box(c, x, y + 1.35, 3.6, 2.5, .1, "#0C0E15", o, "#8A93A8", .07); rect(c, x, y + .05, 1.6, .12, "#8A93A8", o); [rect(c, x - 1.45 + .15 * (k % 3) + (.5 + .9 * _rnd[k, 0]) / 2, y + 2.25 - .27 * k, .5 + .9 * _rnd[k, 0], .10, [INK, WARM, SOFT][k % 3], o * (1. if (t * 1.5) % 9 > k else .35)) for k in range(7)]; [disc(c, x + .55 + .38 * k, y + .45, .13, "#8FE0A6" if (t * 1.2) % 5 > k else "#2A3040", o) for k in range(3)]
            else:
                rect(c, x, y + 1.25, 3.7, 2.5, "#4C556C", o); poly(c, [(x - 2.0, y + 2.5), (x + 2.0, y + 2.5), (x + 1.75, y + 3.0), (x - 1.75, y + 3.0)], "#C9604E", o); [poly(c, [(x - 2.0 + .8 * k, y + 2.5), (x - 1.6 + .8 * k, y + 2.5), (x - 1.45 + .7 * k, y + 3.0), (x - 1.75 + .7 * k, y + 3.0)], "#F1E9D6", o) for k in range(5)]; rect(c, x - .6, y + 1.35, 2.0, 1.5, "#FFE2A3", o); glow(c, x - .6, y + 1.35, 1.8, WARM, .5 * o); [box(c, x - 1.35 + .5 * k, y + .85, .34, .45 + .15 * (k % 2), .04, ["#6E8A5E", "#D66F86", "#5B6377", "#B8932A"][k], o) for k in range(4)]; rect(c, x + 1.15, y + .85, .9, 1.7, "#5D3A2B", o)
        for i in range(18): f = ease(.04 * i, .04 * i + .3, v["ppl"]); person(c, -5.95 + .70 * i, 1.75 + .06 * np.sin(2 * t + i), .82, f, t * .25 + i)
        for i, (x, W) in enumerate(((-2.2, self.t[0]), (2.2, self.t[1]))):
            f = ease(.4 * i, .4 * i + .5, v["tags"])
            if f > .01: c.save(); c.translate(x, 4.1); c.rotate(.05 * np.sin(1.7 * t + 2 * i)); stroke(c, [(0, 0), (0, -1.15 * f)], .04, "#D8DEEA"); box(c, 0, -1.75 * f, W.w + .9, 1.15, .12, CREAM, f); disc(c, 0, -1.33 * f, .07, INKB, f); W.draw(c, 0, -1.85 * f, 1., f); c.restore()


class Sea(Painted):
    """From our house to fifty-one million lights. q 0..1: how far the camera has drawn back. The number belongs to q and is worked out in tick, before anything is painted."""
    LAST = 51_219_741
    def __init__(self, **v):
        digits(); self.u = Word("sealed-off computers", 42, SOFT); self.said = "1"; r = np.random.default_rng(9); T_ = []
        for k in range(2):
            m = np.zeros((512, 512), np.float32); y, x = np.mgrid[4:512:8, 4:512:8]; s = .35 + .65 * r.random(x.shape); [m.__setitem__((y + a, x + b), s * w) for a, b, w in ((0, 0, 1.), (0, 1, .7), (1, 0, .7), (1, 1, .5), (0, -1, .35), (-1, 0, .35))]; T_.append(m)
        self.tex = []
        for m in T_: a = np.zeros((512, 512, 4), np.uint8); a[..., 0], a[..., 1], a[..., 2] = m * 175, m * 228, m * 255; a[..., 3] = m * 255; self.tex.append(np.ascontiguousarray(a))
        self.S = Street(["first look"], u=0.); super().__init__(Sea.paint, -4, **(dict(q=0., mark=0.) | v))
    def tick(self, dt): self.said = f"{int(round(self.LAST ** min(1., max(0., (self['q'] - .05) / .95)))):,}" if self["q"] < 1 else f"{self.LAST:,}"
    def lights(self, c, k, step, o):
        """Lights in a square grid, `step` units apart."""
        s = cairo.ImageSurface.create_for_data(self.tex[k], cairo.FORMAT_ARGB32, 512, 512); p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_BILINEAR); z = 8 / step; p.set_matrix(cairo.Matrix(z, 0, 0, z, 4.5, 4.5)); c.save(); c.rectangle(-7.3, -4.2, 14.6, 8.4); c.clip(); c.set_source(p); c.paint_with_alpha(clip(o)); c.restore()
    def paint(self, c, v):
        q, t = v["q"], self.time; z = 21. * 480 ** -min(1., q * 1.02); sh = 1 - ease(.40, .52, q)
        if sh > .01: S = self.S; S.v["z"].set_value(max(z, .55)); S.time = t; c.save(); S.set(z=z, zx=-7.2 + CW * 12.5, zy=4.1 - CH * 10.5) if False else None; self.near(c, z, sh); c.restore()
        o = ease(.40, .52, q)
        if o > .01:
            d = CW * z if q < .5 else float(np.exp(np.interp(q, [.5, 1.], [np.log(CW * 21. * 480 ** -.51), np.log(.072)])))
            self.lights(c, 0, d, o); self.lights(c, 1, d * 3.7, o * .8 * ease(.5, .7, q)); g = ease(.6, 1., q); glow(c, 0, 0, 9., WARM, .32 * g); [glow(c, 6.5 * np.sin(.23 * t + 2 * j), 3.2 * np.cos(.31 * t + 1.7 * j), 3.2, WARM, .16 * g) for j in range(4)]
        if v["mark"] > .01: m = v["mark"]; disc(c, 0, 0, .55, BG, .75 * m); glow(c, 0, 0, 1.7, "#FFFFFF", .9 * m); c.save(); c.translate(0, .02); c.scale(.055, .055); facade(c, [1.] * 4, m); c.restore(); ink(c, "#FFFFFF", m); c.set_line_width(.06); c.new_sub_path(); c.arc(0, 0, .62 + .06 * np.sin(4 * t), 0, 7); c.stroke()
        box(c, 0, 3.0, 9.6, 1.65, .2, "#0B0C12", .90, EDGE, .03); number(c, self.said, 0, 3.27, 1.25); self.u.draw(c, 0, 2.52)
    def near(self, c, z, o):
        hx, hy = 7.3 / z, 4.2 / z; nx, ny = int(hx / CW) + 1, int(hy / CH) + 1
        if nx * ny < 40:
            for i in range(-nx, nx + 1):
                for j in range(-ny, ny + 1): c.save(); c.scale(z, z); c.translate(i * CW, j * CH - .03); c.scale(.0455, .0520); facade(c, [1.] * 4, o); c.restore()
        else:
            px = self.px * z
            if not hasattr(self, "tile_") : w, h = int(round(CW * self.px * 1.0)), int(round(CH * self.px * 1.0)); base, D = self.S.cells(self.px); a = np.clip(base + D.sum(0), 0, 255).astype(np.uint8); self.tile_ = np.ascontiguousarray(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))
            a = self.tile_; h, w = a.shape[:2]; s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, w, h); p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_GOOD); p.set_matrix(cairo.Matrix(w / (CW * z), 0, 0, -h / (CH * z), w / 2, h / 2)); c.rectangle(-7.3, -4.2, 14.6, 8.4); c.set_source(p); c.save(); c.clip(); c.paint_with_alpha(o); c.restore()


class Builders(S):
    T, sid = T, "s08_builders"
    def construct(self):
        L = Slip(a=0., k=.95); self.add(L); self.play(L.to("a", 1), run_time=.35); self.on("a1", "goal", d=-.5); self.play(L.to("k", .72), L.to("y", -.75), L.to("h", 1.), run_time=.9); self.on("a1", "nearly", d=-.5); self.play(L.to("x", 4.7), L.to("y", 3.05), L.to("k", .40), run_time=.7); self.play(L.to("build", 1., rate_func=linear), run_time=2.0)
        B = Bench(a=0.); s = src("Barber & Denain (Epoch AI), January 2026"); il = tag("drawing"); self.on("b1", d=-.35); self.swap([L], [B], t=.4); self.play(FadeIn(il), B.to("n", 1., rate_func=linear), run_time=1.3); self.on("b1", "epoch", d=-.2); self.go(FadeIn(s)); self.on("b1", "asked", d=0.); self.play(B.to("ppl", 1.), run_time=.9); self.on("b1", "single", d=-.45); one = big("for one task", 0, 1.05, 46); self.play(B.to("ppl", 0.), run_time=.25); self.go(FadeIn(one)); self.on("b1", "202", d=-.2); self.play(B.to("tags", 1., rate_func=linear), run_time=1.0)
        # ---- back and back
        Z = Sea(a=0.); s2 = src("Kimi Team 2026, Kimi K3, p. 22 · training and evaluation"); self.on("c1", d=-.35); self.swap([B, s, one], [Z], t=.4); self.play(FadeIn(s2), Z.to("q", .06, rate_func=linear), run_time=1.6); self.play(Z.to("q", 1., rate_func=linear), run_time=self.left("c1", "computers", d=.2)); self.on("c1", "our", d=-.1); self.play(Z.to("mark", 1.), run_time=.6); self.close(END)
