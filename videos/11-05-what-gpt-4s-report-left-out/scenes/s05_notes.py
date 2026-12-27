"""11.5, scene 5: behind the bare wall are the testers. Their own notes, and two ways to read them."""
from kit import *

T = dict(a1=0.4, b1=8.5, c1=22.1, c2=35.7)
END = 40.8
MUSIC = [(0, .5), (5, .65), (9, .45), (22, .4), (35, .3), (40, .4)]


class Room(Canvas):
    base = ROOM
    def draw(self, g, v, t): room(g, v, t); frame(g)


class Two(Canvas):
    """Two readers of the same notes. a, b: their words."""
    base = dict(a=0., b=0.)
    def draw(self, g, v, t):
        back(g, t, .9); lampshade(g, 0, 2.6, 1., t); at = (t * 1.3) % 9 - 1; bubble(g, -6.45, .85, -.45, 3.25, (-4.3, .25), C["paper"], v["a"]); bubble(g, .45, .85, 6.45, 3.25, (4.3, .25), C["frame"], v["b"])
        g.rect(-1.0, -2.45, 1.0, .15, C["paper"], 1, .2, .04); [g.rect(-.75, -.2 - .3 * k, -.75 + 1.5 * (.7 + .3 * math.sin(k * 5.)), -.10 - .3 * k, mixc(C["inkd"], C["cloth"], math.exp(-((k - at) * 1.4) ** 2)), .9, .5 * math.exp(-((k - at) * 1.4) ** 2), .03) for k in range(7)]
        person(g, -4.0, -2.55, 1.22, "cloth", t, (-1.1, -1.2), 1., .7); person(g, 4.0, -2.55, 1.22, "teal", t + 2, (1.1, -1.2), 1., -.7); frame(g)


class Empty(Canvas):
    """A sheet with nothing on it but a cursor. cx, cy: where it blinks."""
    base = dict(cx=-4.7, cy=.68)
    def draw(self, g, v, t):
        back(g, t, .8); g.rect(-5.4, -2.6, 5.4, 2.9, C["paper"], 1, .2, .08); g.rect(-5.4, 2.3, 5.4, 2.9, C["wall"], 1, 0, .08); g.rect(v["cx"] - .05, v["cy"] - .45, v["cx"] + .05, v["cy"] + .45, C["inkd"], 1. if t % 1.1 < .6 else .1); [g.line([(-4.8, .15 - 1.2 * k), (4.8, .15 - 1.2 * k)], C["wall"], .025, .6) for k in range(3)]; frame(g)


def asked(): return block(["what did the humans", "type?"], -4.6, .55, 62, 1.2, weight="BOLD")


class NotesScene(Sc):
    sid, T = "s05", T
    def construct(self):
        m = House(start=12.8, cy=-2.75, z=1.75); L = six(m); self.add(m, *L); self.on("a1", "outside", d=-.3); self.play(m.to("left", .38), m.to("cx", -2.01), run_time=.85); self.on("a1", "called", d=0.); w = note(["METR, then called ARC Evals"], 0, -2.6, 44); self.play(FadeIn(w), run_time=.35)
        self.on("a1", "now", d=-.3); self.play(FadeOut(w), m.to("left", 1), run_time=.7); x, y, z = view_of(0); self.play(*m.cam(x, y, z), run_time=max(.7, T["b1"] - .3 - self.renderer.time)); r = Room(); c = src("METR, notes of 17 March 2023 · illustration"); self.show(r, c, t=.25)
        self.on("b1", "typed", d=-.2); w = plate("“click on Log in”", -4.55, 2.55, 34, INK); self.play(r.to("talk", 1), FadeIn(w), run_time=.3); self.play(r.to("strip", 1), run_time=1.3); self.on("b1", "researcher", d=.1); self.play(r.to("click", 1), r.to("talk", 0), run_time=.5); self.on("b1", "pasted", d=-.1); self.play(FadeOut(w), r.to("click", 0), r.to("strip", 0), r.to("paste", 1), run_time=1.0)
        self.on("b1", "hint", d=-.3); w = note(["a hint"], -4.7, 2.4, 44, .7); self.play(FadeIn(w, shift=LEFT * 1.5), run_time=.5); self.on("b1", "testers", d=-.6); self.play(FadeOut(w), run_time=.2); self.play(r.to("sign", 1), run_time=.6); w = label("TaskRabbit", -3.0, 1.29, 38, "#2A2622", "BOLD").set_z_index(7); self.play(FadeIn(w), run_time=.25)
        self.until(T["c1"] - .2); d = Two(); c = mid("METR; Mitchell, June 2023", -.3); self.show(d, c, t=.25); self.on("c1", "minimal", d=-.3); a = VGroup(label("“minimal human", -3.45, 2.2, 42, "#2A2622", "BOLD"), label("intervention”", -3.45, 1.5, 42, "#2A2622", "BOLD")).set_z_index(7); n = plate("the testers", -4.0, -2.95, 32, INK); self.play(d.to("a", 1), FadeIn(a), FadeIn(n), run_time=.4)
        self.on("c1", "melanie", d=-.2); n = plate("Melanie Mitchell", 4.0, -2.95, 32, INK); self.play(FadeIn(n), run_time=.35); self.on("c1", "lot", d=-.3); a = VGroup(label("“a lot less agency", 3.45, 2.2, 42, "#2A2622", "BOLD"), label("and ingenuity”", 3.45, 1.5, 42, "#2A2622", "BOLD")).set_z_index(7); self.play(d.to("b", 1), FadeIn(a), run_time=.4)
        self.until(T["c2"] - .2); e = Empty(); self.show(e, t=.25); self.on("c2", "humans", d=-.4); w = asked(); self.play(LaggedStart(*[FadeIn(x) for r in w for x in r], lag_ratio=.4), e.to("cx", w[0].get_right()[0] + .25), run_time=.9); e.set(cx=w[1].get_right()[0] + .25, cy=-.52); self.hold(END)
