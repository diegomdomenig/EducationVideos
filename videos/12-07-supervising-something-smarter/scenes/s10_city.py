"""12.7, scene 10: the twelfth district lights up piece by piece, and the heron looks for words on the back of a photograph."""
from kit import *
from city import City

T = dict(a1=0.5, b1=16.5)
END = 31.3
MUSIC = [(0, .45), (4, .65), (13, .3), (20, .35), (28, .3), (29, .6)]


class Turning(City):
    """The city, turned by `turn` degrees about its middle. lit: how many of the twelfth avenue's nine pieces shine, counted from the middle."""
    def spin(self): z = self["zoom"] * self.px; a = math.radians(self["turn"]); return a, self.W / 2 - self["cx"] * z, self.H / 2 + self["cy"] * z, z
    def draw(self): self.view = None; return super().draw()
    def cut(self, img, s, how):
        a, X, Y, z = self.spin(); k = 240 / s / z; c, q = k * math.cos(a), k * math.sin(a); im = img.transform((self.W, self.H), Image.AFFINE, (c, -q, img.width / 2 - c * X + q * Y, q, c, img.height / 2 - q * X - c * Y), how)
        if img is not self.where: return im
        d = np.array(im); r = np.hypot((np.arange(self.W) + .5 - X)[None], (np.arange(self.H) + .5 - Y)[:, None]) / z; d[(d == 12) & (r > .6 + 3.0 * math.floor(self["lit"] + 1e-6) / 9)] = 100; return d
    def at(self, x, y): a, X, Y, z = self.spin(); u, w = math.cos(a) * x - math.sin(a) * y, math.sin(a) * x + math.cos(a) * y; return np.array([(X + u * z - self.W / 2) / self.px, (self.H / 2 - Y + w * z) / self.px, 0.])
def photo(c, x, y, k, turn, flip, t):
    """The photograph of the finished bridge. flip: 1 shows its empty back."""
    s = np.cos(PI * flip); front = s > 0
    with at(c, x, y, k, turn):
        c.scale(max(abs(s), .03), 1); rect(c, .10, -.12, 5.0, 3.8, "#1A0C10", .3); rect(c, 0, 0, 5.0, 3.8, "#FFFDF6")
        if front: c.save(); c.rectangle(-2.25, -1.35, 4.5, 3.0); c.clip(); c.translate(0, .15); c.scale(.32, .38); _pic(c); c.restore()
        else: [line(c, [(-1.9, 1.0 - .55 * i), (1.9, 1.0 - .55 * i)], .025, "#D9CBB4") for i in range(4)]
def _pic(c): from_kit._valley(c, 0)
import kit as from_kit


# ---- the four memories of Part 12, each in a round window beside the avenue
def letter(c, t):
    box(c, 0, -.05, 1.9, 1.25, .06, "#FFFDF4", 1, INKY, .04); poly(c, [(-.95, .575), (.95, .575), (0, -.15)], "#F0DDB8"); line(c, [(-.95, .575), (0, -.15), (.95, .575)], .04, INKY); disc(c, 0, -.12, .24, "#C8404E"); [line(c, [(1.10 + .14 * i, .35 - .3 * i), (1.32 + .14 * i, .42 - .3 * i)], .05, "#C8404E", .5 + .5 * np.sin(5 * t + i)) for i in range(2)]
def musicbox(c, t):
    box(c, 0, -.45, 1.9, .85, .08, "#8A5733", 1, "#5E3820", .05); rect(c, 0, -.02, 2.05, .12, "#C48A55"); box(c, -.05, .28, 1.45, .48, .20, "#D9A84E", 1, "#8A5A1E", .04)
    for i in range(18): u = (.23 * i * 7 + .5 * t) % 2; u < 1 and disc(c, -.65 + .24 * (i % 6), .08 + .40 * u, .045, "#C8404E" if i == 9 else "#6B4A1E")
    line(c, [(1.0, -.4), (1.25, -.4)], .07, "#5E3820"); a = 2.4 * t; line(c, [(1.25, -.4), (1.25 + .10 * np.cos(a), -.4 + .30 * np.sin(a))], .07, "#5E3820"); disc(c, 1.25 + .10 * np.cos(a), -.4 + .30 * np.sin(a), .08, "#C8404E")
DIG = [Word(d, 30, "#8B6A5A") for d in "0123456789"]
def owl(c, t):
    [DIG[(i * 7 + 3 * j) % 10].draw(c, -1.0 + .40 * i, .78 - .39 * j, 1, .75) for i in range(6) for j in range(5)]; oval(c, 0, -.12, .60, .78, "#8A5F38"); oval(c, 0, -.32, .42, .50, "#E3C08A"); [poly(c, [(s * .22, .50), (s * .58, .86), (s * .55, .38)], "#8A5F38") for s in (-1, 1)]; b = (t * .3) % 1 < .05
    [(disc(c, s * .24, .26, .23, "#FFF6DC"), disc(c, s * .24, .26, .12, "#241820", 0 if b else 1)) for s in (-1, 1)]; poly(c, [(-.09, .12), (.09, .12), (0, -.08)], "#E9A13B")
def lamp(c, t):
    o = .5 + .5 * np.clip(3 * np.sin(1.6 * t), -1, 1); fillarch(c, 0, -1.05, 1.15, 1.45, "#8A5733"); fillarch(c, 0, -1.05, .90, 1.28, "#A97248"); disc(c, .28, -.45, .06, "#D9A84E"); glow(c, 0, .62, 1.3, "#FFD257", .95 * o); poly(c, [(-.36, .62), (.36, .62), (.18, .92), (-.18, .92)], mix("#5E4632", "#C98B2E", o)); box(c, 0, .48, .46, .30, .14, mix("#8E8490", "#FFF3B0", o))
MEM = ((letter, .95, -1, "m1"), (musicbox, 1.70, 1, "m2"), (owl, 2.45, -1, "m3"), (lamp, 3.20, 1, "m4"))


class Ending(S):
    T, sid = T, "s10_city"
    def construct(self):
        c = Turning(self, {k: "cleared" for k in range(1, 13)}, zoom=1.12, cx=-1.7, cy=-.15, level=0., turn=-7., lit=0.); self.add(c); go = c.v["turn"]; go.add_updater(lambda q, dt: q.increment_value(.55 * dt)); self.add(go)
        def windows(m, k, v):
            for fn, r, side, key in MEM:
                g = v[key]
                if g < .01: continue
                x0, y0 = c.at(0, -r)[:2]; e = ease(0, 1, g); x, y = x0 + 3.05 * side * e, y0 + .1 * np.sin(1.1 * m.time + r); q = 1.72 * e
                if abs(y) > 6: continue
                line(k, [(x0, y0), (x - side * q, y)], .07, "#FFE680", e); disc(k, x0, y0, .12, "#FFE680", e); glow(k, x, y, 2.7, "#FFD978", .45 * e); disc(k, x, y, q + .13, "#8A5733"); disc(k, x, y, q, "#FBF1DC"); k.save(); k.new_path(); k.arc(x, y, q, 0, 7); k.clip(); k.translate(x, y); k.scale(1.12 * e, 1.12 * e); fn(k, m.time); k.restore()
        M = Painted(windows, 4, m1=0., m2=0., m3=0., m4=0.); self.add(M)
        k = VGroup(label("12", 0, 0, 66, GOLD, "BOLD"), label("When it", 0, 0, 54, INK, "BOLD"), label("goes wrong", 0, 0, 54, INK, "BOLD")); k[0].move_to([-6.3, 1.25, 0]); k[1].next_to(k[0], DOWN, buff=.22, aligned_edge=LEFT); k[2].next_to(k[1], DOWN, buff=.24, aligned_edge=LEFT); k.shift(RIGHT * (-6.45 - k.get_left()[0])); p = BackgroundRectangle(k, color=BG, fill_opacity=.80, buff=.18, corner_radius=.1); sg = VGroup(p, k).set_z_index(6)
        line_ = lambda: (Line(ORIGIN, RIGHT, stroke_width=4, color=GOLD).set_z_index(5).add_updater(lambda q: q.put_start_and_end_on(p.get_bottom() + RIGHT * .6, c.at(0, -3.3))), Dot(ORIGIN, .09, color=GOLD).set_z_index(5).add_updater(lambda q: q.move_to(c.at(0, -3.3)))); li, do = line_(); li.update(); do.update()
        self.play(c.to("level", 1), FadeIn(sg), FadeIn(li), FadeIn(do), run_time=.3); self.play(c.v["lit"].animate(rate_func=linear).set_value(9), run_time=1.6)
        # ---- along the avenue, one memory after another
        self.play(FadeOut(sg), FadeOut(li), FadeOut(do), run_time=.2); self.play(c.to("zoom", 3.6), c.to("cx", 0.), c.to("cy", -.95), M.to("m1", 1), run_time=.9)
        for w, key, r in (("music", "m2", 1.70), ("owl", "m3", 2.45), ("lamp", "m4", 3.05)): t0 = self.t("a1", w, d=-.75); t0 - self.renderer.time > .15 and self.play(c.to("cy", c["cy"] - .10), run_time=t0 - self.renderer.time, rate_func=linear); self.play(c.to("cy", -r), M.to(key, 1), run_time=1.1)
        t0 = self.t("a1", "each", d=-.1); self.play(c.to("cy", c["cy"] - .08), run_time=max(.1, t0 - self.renderer.time), rate_func=linear)
        self.play(*[M.to(q[3], 0) for q in MEM], c.to("zoom", 1.12), c.to("cx", -1.7), c.to("cy", -.15), run_time=1.3); self.play(FadeIn(sg), FadeIn(li), FadeIn(do), run_time=.3); self.play(c.flash(12, 1.6)); self.remove(M)
        def last(m, c, v):
            t = m.time; valley(m, c, 2, busy=0.); grass(c, -2.75, 2, t); g = ease(0, 1, v["g"]); f = v["f"]; full(c, 4.1, -3.85, 1.42, t, -1, dip=.55 * v["look"], look=.25 * np.sin(2.2 * t) * v["look"], up=.35 * v["look"]); photo(c, lerp(-9, -1.6, g), lerp(-3, .55, g) + .05 * np.sin(1.2 * t), 1.12, .04 * np.sin(.9 * t), ease(0, 1, f), t); hand(c, lerp(-10, -2.9, g), lerp(-6, -2.35, g) + .05 * np.sin(1.2 * t), 1.35, -.10)
        self.until(self.T["b1"] - .3); P = Painted(last, g=0., f=0., look=0.); go.clear_updaters(); P.set(a=0.); self.add(P); self.play(P.to("a", 1), FadeOut(sg, rate_func=squish_rate_func(smooth, 0, .3)), FadeOut(li), FadeOut(do), run_time=.45); self.remove(c, go); self.on("b1", "take", d=-.1); self.play(P.to("g", 1), run_time=1.1); self.on("b1", "hold", d=-.1); self.play(P.to("look", 1), run_time=.7); self.on("b1", "only", d=-.2); self.play(P.to("f", 1), run_time=1.0); self.on("b1", "picture", d=-.3); self.play(P.to("f", 0), run_time=.9); self.on("b1", "only", nth=2, d=-.2); self.play(P.to("f", 1), run_time=.9)
        self.until(END - 3.4); V = Painted(lambda m, c, v: rect(c, 0, .30, 17, 4.6, NIGHT, .88), -3, a=0.); self.add(V); g = next_card("How a Language Model", "Learned to See"); self.play(V.to("a", 1), FadeIn(g), run_time=.4); self.close(END)
