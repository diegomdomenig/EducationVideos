"""6.5, scene 8: what the pen asked for, what a vote asks for, and where the votes come from."""
from kit import *

T = dict(a1=0.4, a2=7.5, b1=14.6)
END = 27.9
MUSIC = [(0, .4), (7, .7), (14, .4), (20, .6), (26, .7)]


def land(m, c, v): field(c, m.time, v["a"], v["two"], v["lit"], v["Z"], v["dark"]); pen_(c, v["px"] + .10 * np.sin(8 * m.time), -1.1 + .06 * np.sin(11 * m.time), 1.15, v["pen"] * v["a"])
def row(m, c, v):
    a = v["a"]
    for k in range(13):
        x = -6.2 + 1.033 * k; f = (m.time * .55 + .37 * k) % 1.6; person(c, x, -3.55 + .04 * np.sin(2 * m.time + k), .72, GOLD if f < .25 and v["go"] > .5 else INK, a)
        if f < 1 and v["go"] > .01: px, py = x + ((3.4 if k % 4 else -3.4) - x) * f, -2.6 + 3.1 * f + 1.1 * np.sin(np.pi * f); light(c, px, py, .15, GOLD, a * v["go"] * min(1, 6 * (1 - f)))


class Asks(VoiceScene):
    T, sid = T, "s08_asks"
    def construct(self):
        F_ = Painted(land, a=1., two=1., lit=-9., Z=2.6, dark=0., px=1.4, pen=1.); self.play(FadeIn(F_), run_time=.35); self.play(F_.to("Z", 1.7), run_time=self.left("a1", "asks", d=-.2), rate_func=linear); self.play(F_.to("Z", 1.), run_time=1.4); al = label("among all the answers?", 0, 2.7, 80, INK, "BOLD"); self.on("a1", "among", d=-.2); F_.set(lit=0.); self.play(FadeIn(al), F_.to("lit", 36.), F_.to("px", 5.5), run_time=1.9, rate_func=linear)
        self.on("a2", "vote", d=-.2); F_.set(lit=-9.); S = Balance(a=0., tilt=.15, pin=0., g0=1., g1=1., k0=1., k1=1.); S.set_z_index(-2); self.add(S); self.play(FadeOut(al), F_.to("dark", 1.), F_.to("pen", 0.), F_.to("two", 0.), S.to("a", 1.), run_time=.6); self.play(F_.to("a", .25), run_time=.4); qs = [inside("?", lambda k=k: (S.pan(k)[0] + .95, S.pan(k)[1] + BU * TOOK * S["size"] / 2 + 5 * S["up"]), lambda: S["size"] * .86 * (1 - .999 * min(1, 2 * S["up"])), 92, INK).set_z_index(6) for k in (0, 1)]; q = boxed("which of these two?", 0, 1.3, 7, 56); self.on("a2", "which", d=-.2); self.go(FadeIn(q), *[FadeIn(x) for x in qs], t=.35)
        self.on("a2", "everything", d=-.3); self.play(FadeOut(q), run_time=.3); self.play(S.to("size", 1.72), run_time=.5); self.play(S.to("size", 1.), run_time=.5); self.on("a2", "same", d=0.); self.play(S.to("up", 1.), run_time=1.0); self.remove(*qs)
        # ---- clicks
        self.on("b1", "but", d=-.1); V = Painted(row, a=0., go=1.); self.add(V); c1, c2 = card(("this one",), -3.4, 1.2, 5.4, 2.3, 74), card(("that one",), 3.4, 1.2, 5.4, 2.3, 74); self.play(FadeOut(S), FadeOut(F_), V.to("a", 1.), FadeIn(c1), FadeIn(c2), run_time=.45); self.remove(S, F_); wy = label("why?", 0, 2.95, 92, GOLD, "BOLD"); self.on("b1", "why", d=-.2); self.go(FadeIn(wy), t=.3)
        self.on("b1", "page", d=-.6); pg = page(["Rules", "for an assistant"], 0, .55, 6.4, 5.6, 47, .8, 6); self.play(*[FadeOut(m) for m in (c1, c2, wy)], V.to("go", 0.), FadeIn(pg, shift=UP * .6), run_time=.5); self.until(self.T["b1"] + 10.5); nx = VGroup(label("Next", 0, 1.35, 54, SOFT, "BOLD"), label("Written Principles", 0, -.1, 108, INK, "BOLD")); self.play(FadeOut(pg), run_time=.3); self.play(FadeIn(nx), run_time=.4); self.finish(END)
