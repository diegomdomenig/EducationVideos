"""13.4, scene 9: the kites rise, the tide comes in, and the thirteenth district of the city of rings lights up piece by piece."""
from kit import *
from city import City

T = dict(a1=0.5, b1=16.0, c1=29.8)
END = 40.9
MUSIC = [(0, .45), (6, .55), (12, .4), (15.5, .55), (18, .75), (27, .45), (36, .4), (38, .65)]
BRO = [int(i) for i in FOUR]; BIG = {i: sprite(RULE(i), 460) for i in BRO}


class Rise(Shore):
    """Both kites rise out of their trays, and the tide comes in. up: how high."""
    base = Shore.base | dict(up=0., tide=0., blow=1.2)
    def over(self, g, v, t):
        u = v["up"]
        for s, pic, im, W, k in ((-1, FOX40, BIGFOX, AFOX, .52), (1, LIGHT40, BIGLIGHT, ALIGHT, .43)):
            W.sand(g, s * 4.0, -3.05, k, 1, 1 - v["tide"] * 2); x, y = s * 4.0, -.9; f = sm(0, .45, u); tray(g, x, y, 2.9, C["woodd"][None, None] * .8 * f + pic * (1 - f), 1 - sm(.05, .2, v["tide"])); e = sm(.05, 1, u)
            if u > .02: kite(g, x - s * .5 * e + .15 * math.sin(.8 * t + s), y + 2.45 * e + .08 * math.sin(1.2 * t + s), 1.3 + .55 * e, im, t, .10 * math.sin(.8 * t + s) * e, 1 - sm(0, .35, u), 0, sm(.3, .8, u), min(1, 5 * u), (s * 1.0, -4.4))


class TenFoxes(Shore):
    """Ten foxes that could be brothers, and the dial. n: how many have come; post: the dial comes up."""
    base = Shore.base | dict(n=0., post=0., blow=.7)
    def over(self, g, v, t):
        for k in range(10):
            a = sm(0, 1, v["n"] - k)
            if a > .01:
                with At(g, (-5.35 + 2.68 * (k % 5)) * (1 - .22 * v["post"]) - 1.35 * v["post"], 1.55 - 2.75 * (k // 5) + .3 * (1 - a), (1.12 - .22 * v["post"]) / .70, .04 * math.sin(t + k)) as c: pasted(c, BIG[BRO[(k * 3 + k // 5) % 4]], a)
        v["post"] > .01 and post(g, 5.1, -3.45 - 7 * (1 - v["post"]), 6.5, 8., 1, t, .8)


class Turning(City):
    """The city, turned by `turn` degrees about its middle. lit: how many of nine pieces of the island shine, counted from the bridge."""
    def draw_over(self):
        """Painted on the finished map: warm light on the island (warm), and the lamps that run out to a closed gate under the hills (road, gate)."""
        a, X, Y, z = self.spin(); buf = self.pixel_array; w = self["warm"] * self["level"]; put = lambda x, y: (X + (math.cos(a) * x - math.sin(a) * y) * z, Y - (math.sin(a) * x + math.cos(a) * y) * z)
        if w > .01:
            px, py = put(5.50, -2.55); R = 2.1 * z; x0, x1, y0, y1 = max(0, int(px - R)), min(self.W, int(px + R)), max(0, int(py - R)), min(self.H, int(py + R))
            if x1 > x0 and y1 > y0:
                q = buf[y0:y1, x0:x1, :3].astype(np.float32) / 255; dx, dy = (np.arange(x0, x1) + .5 - px)[None] / z, (np.arange(y0, y1) + .5 - py)[:, None] / z; r = np.hypot(dx / 1.10, dy / .88); lum = q.mean(-1, keepdims=True); inn = S01(1.08, .80, r)[..., None] * w; halo = (np.exp(-(r / 1.05) ** 2) * .50 * S01(1.9, 1.2, r))[..., None] * w
                q = q + (np.array([1., .74, .26]) * (.34 + 1.35 * lum) - q) * inn * .85; q = q + np.array([1., .66, .20]) * halo * (1 - q); buf[y0:y1, x0:x1, :3] = np.clip(q * 255 + .5, 0, 255)
        if self["gate"] < .01 and self["road"] < .01: return
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); G = self["gate"] * self["level"]; at = lambda r, d=0.: put(r * math.cos(math.radians(150)) - d * .5, r * math.sin(math.radians(150)) - d * .866); GR = 5.0; t = self.scene.renderer.time; c.set_line_cap(1); c.set_line_join(1)
        def spot(x, y, r, col, al):
            f = cairo.RadialGradient(x, y, 0, x, y, r); f.add_color_stop_rgba(0, *col, al); f.add_color_stop_rgba(.35, *col, al * .38); f.add_color_stop_rgba(1, *col, 0); c.set_source(f); c.arc(x, y, r, 0, 7); c.fill()
        n = 13
        for k in range(n):
            on = clip1(self["road"] * n - k)
            if on < .01: continue
            r = 3.66 + (GR - .42 - 3.66) * k / (n - 1)
            for d in (-.10, .10): x, y = at(r, d); spot(x, y, .20 * z, (1., .74, .30), .55 * on * (.92 + .08 * math.sin(3 * t + k))); c.set_source_rgba(1, .93, .70, on); c.arc(x, y, .017 * z, 0, 7); c.fill()
        if G > .01:
            x, y = at(GR); c.save(); c.translate(x, y + .30 * z); c.scale(z * .62, -z * .62); dark, edge, lit = (.055, .06, .10), (.70, .74, .84), (.95, .66, .30); W_2 = .036
            def shape(pts, col=dark, w=W_2, al=1.): c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_source_rgba(*col, G * al); c.fill_preserve(); c.set_source_rgba(*edge, G * al); c.set_line_width(w); c.stroke()
            for e in (-1, 1):
                shape([(e * .5, 0), (e * 2.15, -.10), (e * 2.15, .46), (e * .5, .58)], (.10, .11, .17)); [shape([(e * (.80 + .34 * i), .52 - .025 * i), (e * (.97 + .34 * i), .51 - .025 * i), (e * (.97 + .34 * i), .66 - .025 * i), (e * (.80 + .34 * i), .67 - .025 * i)], (.10, .11, .17), .024) for i in range(4)]
            shape([(-.55, 0), (.55, 0), (.55, 1.18), (-.55, 1.18)], (.13, .14, .21)); arch = [(-.40, 0), (.40, 0)] + [(.40 * math.cos(u), .56 + .40 * math.sin(u)) for u in np.linspace(0, math.pi, 17)]; shape(arch, (.02, .02, .035), .045); c.set_source_rgba(*edge, .55 * G); c.set_line_width(.02); [(c.move_to(u, 0), c.line_to(u, .56 + math.sqrt(max(0, .16 - u * u))), c.stroke()) for u in (-.2, 0, .2)]; [(c.move_to(-.4, h), c.line_to(.4, h), c.stroke()) for h in (.22, .50)]
            for e in (-1, 1): shape([(e * .50, -.04), (e * .98, -.04), (e * .94, 1.42), (e * .54, 1.42)], (.13, .14, .21)); shape([(e * .44, 1.42), (e * 1.04, 1.42), (e * .74, 2.02)], (.09, .10, .16)); c.set_source_rgba(.02, .02, .035, G); c.rectangle(e * .74 - .06, .86, .12, .26); c.fill()
            c.restore(); g = self["road"]; g > .9 and spot(x, y + .34 * z, .62 * z, (1., .70, .26), .60 * G * (g - .9) * 10)
        s.flush(); o = np.frombuffer(s.get_data(), np.uint8).reshape(self.H, self.W, 4).astype(np.float32); buf[..., :3] = np.clip(buf[..., :3] * (1 - o[..., 3:] / 255) + o[..., 2::-1], 0, 255)
    def spin(self): z = self["zoom"] * self.px; a = math.radians(self["turn"]); return a, self.W / 2 - self["cx"] * z, self.H / 2 + self["cy"] * z, z
    def draw(self):
        old = self.last; self.view = None; super().draw(); self.last is not old and self.draw_over(); return self
    def cut(self, img, s, how):
        a, X, Y, z = self.spin(); k = 240 / s / z; c, q = k * math.cos(a), k * math.sin(a); im = img.transform((self.W, self.H), Image.AFFINE, (c, -q, img.width / 2 - c * X + q * Y, q, c, img.height / 2 - q * X - c * Y), how)
        if img is not self.where: return im
        d = np.array(im); r = np.hypot((np.arange(self.W) + .5 - X)[None], (np.arange(self.H) + .5 - Y)[:, None]) / z; d[(d == 13) & (r > 3.5 + 3.8 * math.floor(self["lit"] + 1e-6) / 9)] = 100; return d
    def at(self, x, y): a, X, Y, z = self.spin(); u, w = math.cos(a) * x - math.sin(a) * y, math.sin(a) * x + math.cos(a) * y; return np.array([(X + u * z - self.W / 2) / self.px, (self.H / 2 - Y + w * z) / self.px, 0.])


class TideScene(Sc):
    sid, T = "s09", T
    def construct(self):
        m = Rise(); i = tag(x=-.9); self.show(m, i, t=.3); self.play(m.to("up", 1), run_time=4.2); self.on("a1", "10", d=-.4); m = TenFoxes(n=1.); i = tag(); self.show(m, i); self.play(m.to("n", 10, rate_func=linear), run_time=1.6); self.on("a1", "somebody", d=-.3); self.go(m, 1.1, post=1.)
        # ---- the tide, then the city
        self.until(T["b1"] - 1.15); m = Rise(up=1.); self.show(m, t=.3); self.play(m.to("tide", .85), run_time=1.6, rate_func=linear)
        c = Turning(self, {k: "cleared" for k in range(1, 14)}, zoom=2.35, cx=4.1, cy=-1.75, level=0., turn=-6., lit=0., warm=0., road=0., gate=0.); go = c.v["turn"]; go.add_updater(lambda q, dt: q.increment_value(.75 * dt)); c.set_z_index(-3); self.add(c, go); self.play(c.to("level", 1), c.v["lit"].animate(rate_func=linear).set_value(3), run_time=.5); self.remove(m); self.play(c.v["lit"].animate(rate_func=linear).set_value(9), c.to("warm", .45), run_time=1.6)
        self.play(c.v["lit"].animate.set_value(9), c.to("zoom", 1.10), c.to("cx", 1.05), c.to("cy", -.15), run_time=2.0); k = VGroup(label("13", 0, 0, 66, GOLD, "BOLD"), label("Beyond", 0, 0, 56, INK, "BOLD"), label("Text", 0, 0, 56, INK, "BOLD")); k[0].move_to([4, 3.05, 0]); k[1].next_to(k[0], DOWN, buff=.22, aligned_edge=LEFT); k[2].next_to(k[1], DOWN, buff=.22, aligned_edge=LEFT); k.shift(RIGHT * (3.55 - k.get_left()[0])); p = BackgroundRectangle(k, color=BG, fill_opacity=.80, buff=.18, corner_radius=.1); sg = VGroup(p, k).set_z_index(6)
        end = lambda: c.at(5.5, -1.95); li = Line(ORIGIN, RIGHT, stroke_width=4, color=GOLD).set_z_index(5).add_updater(lambda q: q.put_start_and_end_on(p.get_bottom() + RIGHT * .3, end())); do = Dot(ORIGIN, .09, color=GOLD).set_z_index(5).add_updater(lambda q: q.move_to(end())); li.update(); do.update(); self.play(FadeIn(sg), FadeIn(li), FadeIn(do), c.to("warm", 1.), run_time=1.0); self.on("b1", "wind", d=-.5); self.play(c.v["warm"].animate(rate_func=there_and_back, run_time=1.4).set_value(.6))
        self.until(T["c1"] - .3); self.play(FadeOut(sg), FadeOut(li), FadeOut(do), run_time=.25); self.remove(sg, li, do); self.play(c.to("zoom", 1.95), c.to("cx", -4.05), c.to("cy", 1.75), c.to(14, .62), c.to("gate", 1), run_time=2.2); self.play(c.to("road", 1), c.to("cx", -4.35), c.to("cy", 1.85), run_time=2.0, rate_func=linear); self.play(c.to("cx", -4.45), c.to("zoom", 2.05), run_time=1.2, rate_func=linear); self.play(c.to("zoom", 1.0), c.to("cx", 0.), c.to("cy", -.2), run_time=1.9)
        e = card(["Next", "What Actually Made", "Models Better?"], [40, 74, 74], .1, colors=[GOLDEN, INK, INK]); self.play(FadeIn(e), run_time=.4); self.until(END - .5); self.play(FadeOut(e), run_time=.4); self.until(END)
