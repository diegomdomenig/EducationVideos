"""11.7, scene 11: the eleventh district lights up piece by piece, and one glass ball tries a closed door."""
from rooms import *
from city import City

T = dict(a1=0.6, b1=12.9)
END = 24.4
MUSIC = [(0, .45), (4, .65), (12, .3), (21, .4), (24, .55)]


class Turning(Glider, City):
    """The city, turned by `turn` degrees about its middle. lit: how many of the eleventh avenue's nine pieces shine, counted from the middle."""
    def spin(self): z = self["zoom"] * self.px; a = math.radians(self["turn"]); return a, self.W / 2 - self["cx"] * z, self.H / 2 + self["cy"] * z, z
    def draw(self): self.view = None; return super().draw()
    def cut(self, img, s, how):
        a, X, Y, z = self.spin(); k = UNIT_ / s / z; c, q = k * math.cos(a), k * math.sin(a); im = img.transform((self.W, self.H), Image.AFFINE, (c, -q, img.width / 2 - c * X + q * Y, q, c, img.height / 2 - q * X - c * Y), how)
        if img is not self.where: return im
        d = np.array(im); r = np.hypot((np.arange(self.W) + .5 - X)[None], (np.arange(self.H) + .5 - Y)[:, None]) / z; d[(d == 11) & (r > .6 + 3.0 * math.floor(self["lit"] + 1e-6) / 9)] = 100; return d
    def at(self, x, y): a, X, Y, z = self.spin(); u, w = math.cos(a) * x - math.sin(a) * y, math.sin(a) * x + math.cos(a) * y; return np.array([(X + u * z - self.W / 2) / self.px, (self.H / 2 - Y + w * z) / self.px, 0.])
UNIT_ = 240


class Ending(Sc):
    sid, T = "s11", T
    def construct(self):
        c = Turning(self, {k: "cleared" for k in range(1, 12)}, zoom=2.5, cx=-2.3, cy=1.35, level=0, turn=-9., lit=0.); self.add(c); c.move(12.6, turn=7.); self.play(c.to("level", 1), run_time=.3); self.until(.9); c.glide("lit", 9, 2.7, False)
        self.on("a1", "came", d=0.); self.play(c.flash(11, .9)); c.move(2.6, zoom=1.1, cx=-.75, cy=0.); self.on("a1", "since", d=-.1)
        k = VGroup(label("11", 0, 0, 60, GOLD, "BOLD"), label("Measuring", 0, 0, 52, INK, "BOLD")); k[0].move_to([-6.45, .55, 0]); k[1].next_to(k[0], DOWN, buff=.22, aligned_edge=LEFT); p = BackgroundRectangle(k, color=BG, fill_opacity=.80, buff=.18, corner_radius=.1); sg = VGroup(p, k).set_z_index(6); li = Line(ORIGIN, RIGHT, stroke_width=4, color=GOLD).set_z_index(5); do = Dot(ORIGIN, .09, color=GOLD).set_z_index(5); end = lambda: c.at(3.3 * math.cos(math.radians(150)), 3.3 * math.sin(math.radians(150)))
        li.add_updater(lambda q: q.put_start_and_end_on(p.get_top() + RIGHT * .6, end())); do.add_updater(lambda q: q.move_to(end())); li.update(); do.update(); self.play(FadeIn(sg), *fin(li, do), run_time=.3); self.on("a1", "bent", d=-.2); self.play(c.flash(11, 1.6)); self.on("a1", "measure", d=-.4); self.play(c.flash(11, 1.0))
        # ---- the door
        self.until(T["b1"] - .45); m = Door(sway=1.); self.play(FadeOut(sg), FadeOut(li), FadeOut(do), run_time=.15); self.play(m.come(.35), run_time=.35); self.remove(c); m.move(2.1, x=-.35); self.on("b1", "trying", d=-.05)
        self.play(m.to("y", -1.72), m.to("r", .92), run_time=.22, rate_func=rush_into); m.set(knock=1.); m.glide("knock", 0, .7); self.play(m.to("squash", 1), run_time=.08); self.play(m.to("squash", 0), m.to("y", -1.95), m.to("r", 1.05), m.to("x", -.9), run_time=.45)
        # it jumps up to the handle, which turns and doesn't open
        self.on("b1", "trained", d=-.5); self.play(m.to("x", .95), run_time=.4); self.play(m.to("y", 1.62), run_time=.32, rate_func=rush_from); self.play(m.to("y", .96), m.to("turn", 1), run_time=.25); m.set(knock=.8); m.glide("knock", 0, .6); self.wait(.35); self.play(m.to("y", -1.95), m.to("turn", 0), run_time=.38, rate_func=rush_into); self.play(m.to("squash", 1), run_time=.07); self.play(m.to("squash", 0), m.to("x", -.1), run_time=.4)
        self.on("b1", "happens", d=-.2); m.move(1.7, z=1.35, cy=-.7, light=1.); self.until(T["b1"] + 8.65)
        b = RoundedRectangle(width=12.6, height=2.7, corner_radius=.15, stroke_width=0, fill_color="#160E0A", fill_opacity=.86).move_to([0, 1.35, 0]).set_z_index(8); self.play(FadeIn(b), run_time=.2); endcard(self, "Jailbreaks: When Two Goals Collide", END - .3, (0, 1.0)); self.swap(t=.3); self.until(END)
