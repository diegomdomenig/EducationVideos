"""7.12, scene 9: the answer, the seventh district, and what's under the cloth."""
from kit import *
from city import City

T = dict(a1=0.4, b1=10.7, c1=20.4, d1=29.6)
END = 44.5
SECS = 10.457          # how long the last paragraph lasts
MUSIC = [(0, .6), (9, .5), (12, .8), (20, .5), (24, .3), (29, .6), (34, .4), (41, .6)]
PEAKS = [(-3.3, 1.7, .85), (.2, 1.5, .85), (3.5, 1.9, .85), (-5.3, 3.9, .95), (-2.0, 3.7, .9), (1.5, 3.6, .9), (5.0, 3.9, .95), (-3.6, 6.3, 1.), (.1, 6.2, 1.), (4.0, 6.4, 1.)]; HI = [1.35, 1.25, 1.4, 1.45, .35, 1.4, 1.5, 1.7, 1.6, 1.75]


def ring(m, c, v):
    a = v["a"]; t = m.time; o = 1 - .9 * v["one"]
    for i, (x, y) in enumerate(RING): glow(c, x, y + .1, 1.4, WARM, .34 * o * a); tower(c, x, y + .1, 1.55, t + i, o * a, 4, .27)
    w = 2.0 + .8 * v["one"]; glow(c, 0, 0, w * 1.3, WARM, .32 * a); tower(c, 0, .05, w, t, a, 4, .30)
def beneath(m, c, v):
    """What the sheet hid: a dark tower with the river inside."""
    a = v["dark"]; t = m.time
    if a > .01: rect(c, -7.2, -4.1, 14.4, 8.2, "#0A0C13", a); glow(c, 0, 0, 6.5, "#22345C", .75 * a); tower(c, 0, .3, 5.4, t, a, 5, .19)
def inside(m, c, v):
    """The tower, tiles going in at its foot, and an empty board that glimmers in the river."""
    a = v["a"]; t = m.time; rect(c, -7.2, -4.1, 14.4, 8.2, "#0A0C13", a); x = -3.35 * v["left"]; glow(c, x, 0, 6.0, "#22345C", .75 * a); tower(c, x, .3 + .5 * v["left"], 5.4 - .3 * v["left"], t, a, 5, .19); b = v["board"]
    if b > .01:
        X, Y, s = 3.75, .45, 4.9; glow(c, X, Y, 4.0, BLUE, (.34 + .10 * np.sin(2 * t)) * b * a); box(c, X, Y, s, s, .12, "#0E1626", b * a, "#7FB0FF", .06); [(stroke(c, [(X - s / 2 + s * k / 8, Y - s / 2), (X - s / 2 + s * k / 8, Y + s / 2)], .025, "#7FB0FF", .55 * b * a), stroke(c, [(X - s / 2, Y - s / 2 + s * k / 8), (X + s / 2, Y - s / 2 + s * k / 8)], .025, "#7FB0FF", .55 * b * a)) for k in range(1, 8)]
        for k in range(26): f = (.22 * t + k * .381) % 1; p = np.array([x + 2.4, .4]) * (1 - f) + np.array([X - s / 2, Y + .85 * (k % 5 - 2)]) * f; disc(c, *p, .045, "#DCEAFF", b * a * np.sin(np.pi * f))


BLUE = K1.BLUE
class Under(VoiceScene):
    T, sid = T, "s09_under"
    def construct(self):
        R = Painted(ring, a=1., one=0.); self.play(FadeIn(R), run_time=.4); self.on("a1", "one", d=-.5); self.play(R.to("one", 1.), run_time=.7); self.on("a1", "lessons", d=-.3); s1 = sign("lessons get in each other’s way", 0, 3.05, 54); self.go(FadeIn(s1), t=.35); self.on("a1", "10", 1, d=-.2); s2 = sign("teams can work side by side", 0, -3.05, 54); self.play(FadeIn(s2), run_time=.4); self.on("a1", "best", d=-.3); s3 = sign("the best way?", 0, -3.0, 66, GOLD, GOLD); self.play(FadeOut(s1), FadeOut(s2), FadeIn(s3), run_time=.4)
        # ---- the seventh district
        self.until(self.T["b1"] - .3); C = City(self, {**{k: "cleared" for k in range(1, 7)}, 7: "named"}, zoom=2.3, cx=1.7, cy=1.6, level=0); self.play(FadeOut(R), FadeOut(s3), run_time=.3); self.remove(R); self.add(C); self.play(C.to("level", 1), run_time=.35); self.play(C.state(7, "cleared"), C.flash(7), run_time=1.2); self.on("b1", "we", d=-.1); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=1.7)
        sg = C.sign(7); sg.scale(1.0); end = sg[2].get_center(); [m.scale(1.5, about_point=sg[0].get_left()) for m in (sg[0], sg[3])]; VGroup(sg[0], sg[3]).shift(LEFT * .35); sg[1].put_start_and_end_on(sg[0].get_left() + LEFT * .1, end); sg[0].set_fill(opacity=.85); self.play(FadeIn(sg), C.flash(7), run_time=.9); self.on("b1", "teachers", d=-.4); self.play(C.flash(7), run_time=.9)
        # ---- under the cloth
        self.until(self.T["c1"] - .1); S = Cloth(PEAKS, HI, folds=1.05, under=beneath, dark=0.); tg = tag(); self.play(FadeOut(sg), C.to("level", 0), FadeIn(S), FadeIn(tg), run_time=.5); self.remove(C); self.on("c1", "that", 1, d=-.2); mi = sign("my own invention", 0, 3.3, 60); self.on("c1", "own", d=-.2); self.go(FadeIn(mi), t=.35); self.on("c1", "cant", d=-.2); qq = big("?", 0, .3, 230, GOLD); self.play(FadeOut(mi), S.to("bright", .55), FadeIn(qq), run_time=.6)
        self.until(self.T["d1"] - .15); S.set(dark=.02); self.play(FadeOut(qq), S.to("bright", 1.05), run_time=.3); self.play(S.to("lift", 1.), S.v["dark"].animate(rate_func=lambda q: min(1., 2.5 * q)).set_value(1.), run_time=1.7, rate_func=rush_into)
        I = Painted(inside, a=1., left=0., board=0.); self.add(I); self.remove(S); self.play(FadeOut(tg), I.to("left", 1.), run_time=.6); mv = [sign(s, -5.6 + 1.50 * k, -2.75, 48) for k, s in enumerate(("D3", "C5", "F6", "F5"))]; self.on("d1", "lists", d=-.3); self.play(LaggedStart(*[FadeIn(q, shift=UP * .4) for q in mv], lag_ratio=.4), run_time=1.3); self.on("d1", "nobody", d=0); self.play(I.to("board", 1.), run_time=1.0); q2 = big("?", 3.75, .55, 210, GOLD); self.on("d1", "does", d=-.2); self.go(FadeIn(q2, scale=.7), t=.4)
        self.until(self.T["d1"] + SECS + 1.0); self.play(*[FadeOut(m) for m in (I, q2, *mv)], run_time=.4); self.remove(I); n1, ti = label("Next", 0, .75, 36, SOFT), label("Concepts as Directions", 0, -.35, 80, INK, "BOLD"); self.play(FadeIn(n1), FadeIn(ti), run_time=.45); self.finish(END)
