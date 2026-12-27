"""10.2, scene 1: a bus whose doors stay shut, and one with seven hundred seats."""
from kit import *

T = dict(a1=0.5, a2=8.2, b1=18.8, c1=28.6, d1=39.6)
END = 46.4
MUSIC = [(0, .4), (8, .5), (18, .3), (28, .6), (36.5, .75), (39, .4), (46, .3)]
W4 = REPLY[:4]


def ride(m, c, v):
    """The bus, close. trip: stops so far. crowd: the camera draws back and sixteen people stand in front."""
    t, tr, q = m.time, v["trip"], v["crowd"]; z = 1 + 1.1 * v["cam"]; c.save(); c.scale(z, z); c.translate(-v["fx"] * v["cam"], -v["fy"] * v["cam"]); road(c, min(tr, 8.) if q > 0 else tr, 1., -2.92 + 2.12 * ease(0, 1, q))
    if q > 0: box(c, 0, -3.1, 14.6, 1.9 * q, "#20252F", q, 0)
    if v["signs"] > 0: stops(c, tr, v["signs"])
    lit = [1. if tr < W4[i] + .02 else 1 - ease(0, .35, tr - W4[i]) for i in range(4)]
    k = 1 - .36 * q; x = (v["lap"] * 21.6 + 10.8) % 21.6 - 10.8
    bus(c, t, x, -.55 + 1.35 * q, k, (0, 1, 2, 3), lit, [clip(v["sit"] * 2.2 - .35 * i) for i in range(4)], v["door"], tr * 2.6 + v["lap"] * 9, 1., v["red"], v["talk"], v["shake"])
    if v["words"] > 0:
        for i in range(4): tower(c, x + WIN[i] * k, 1.62, min(tr, W4[i]) if tr < 12 else W4[i], hue(i), v["words"])
    if q > 0:
        for i in range(16): person(c, -6.55 + .873 * i, -3.95 - 2 * (1 - ease(.2 + i * .03, .5 + i * .03, q)), .74, hue(i + 4), 1., t + i, -.6 * np.tanh((-6.55 + .873 * i - x) / 3))
    c.restore()


def many(m, c, v):
    """A bus with seven hundred windows. near: 1 shows four of them, 0 all."""
    z = .92 + 13.08 * v["near"] ** 1.6; t = m.time; nx, ny = 35, 20; w, h = .335, .262; body = rgb("#D8DCE6"); c.save(); c.translate(0, -.32 * (1 - v["near"])); c.scale(z, z)
    box(c, 0, .30, nx * w + .55, ny * h + .55, body * .82, 1., .25); [(dot(c, x, -2.78, .42, "#10131C"), dot(c, x, -2.78, .30, "#3A4157"), dot(c, x, -2.78, .12, body * .8)) for x in (-4.6, -3.5, 3.5, 4.6)]
    f = (t * 1.6) % 1; hx, hy = 7.4 / z, 4.6 / z
    for j in range(ny):
        y = .30 + (j - (ny - 1) / 2) * h
        if abs(y) > hy: continue
        for i in range(nx):
            x = (i - (nx - 1) / 2) * w
            if abs(x) > hx: continue
            n = j * nx + i; on = .62 + .38 * np.exp(-4 * f); k = hue(n % 8); box(c, x, y, w * .84, h * .80, mix(rgb("#262B3A"), rgb("#5A5140"), np.exp(-4 * f)), 1., .03); box(c, x, y + .012, w * .50, h * .42, k * on, 1., .05)
            if z > 3: [dot(c, x + (q - 1) * w * .12, y + .012, .011, DARK) for q in range(3)]
    c.restore()


class Bus(S):
    T, sid = T, "s01_bus"
    def construct(self):
        B = Painted(ride, cam=0., fx=WIN[3], fy=.15, a=1., sit=.55, trip=0., crowd=0., lap=0., door=1., red=0., talk=0., shake=0., words=0., signs=1.); B.v["sit"] = ValueTracker(.55); B.fresh(); self.add(B); il = tag(); self.add(il)
        self.play(B.to("sit", 1.7), run_time=1.6); self.on("a1", "door", d=-.2); self.play(B.to("door", 0., rate_func=rush_into), run_time=.45); self.play(B.to("words", 1.), run_time=.2)
        self.play(B.to("trip", 1.5, rate_func=linear), run_time=self.left("a2", d=-.5)); self.play(B.to("cam", 1.), B.to("trip", 1.95, rate_func=linear), run_time=self.left("a2", "2", d=-.1))
        P = VGroup(*[big(s, WIN[i] + (-.06, .04, -.22, .06)[i], -2.12, 58, "#12141C") for i, s in enumerate(("3", "5", "12", "2"))]).set_z_index(8); self.play(B.to("trip", 2.35), run_time=.7); self.play(B.to("shake", 1.), run_time=.2)
        self.on("a2", "but", d=-.05); self.play(B.to("cam", 0.), B.to("trip", 3.0, rate_func=linear), run_time=.8); self.play(FadeIn(P[3], scale=1.5), FadeIn(P[2], scale=1.5), B.to("trip", 3.3, rate_func=linear), run_time=.4); self.play(B.to("trip", 5.2, rate_func=linear), FadeIn(P[0]), FadeIn(P[1]), run_time=self.left("a2", "so", d=.5)); self.play(B.to("shake", 0.), B.to("trip", 7., rate_func=linear), run_time=.9)
        self.on("a2", "while", d=-.2); self.play(FadeOut(P), FadeOut(il), B.to("words", 0.), run_time=.25); self.play(B.to("crowd", 1.), B.to("signs", 0.), B.to("trip", 8.), run_time=.9); self.play(B.to("lap", 1.1, rate_func=linear), B.to("trip", 11.7, rate_func=linear), run_time=self.left("b1", d=-.3))
        # ---- conversations
        D = Painted(ride, cam=0., fx=WIN[2], fy=2., sit=2., trip=0., crowd=0., lap=0., door=0., red=0., talk=0., shake=0., words=1., signs=1.); D.v["sit"] = ValueTracker(2.); self.swap([B], [D], t=.5); s = src("Yu et al. 2022, Orca"); self.play(FadeIn(s), D.to("trip", 1.4, rate_func=linear), run_time=self.left("b1", "2022")); self.play(D.to("trip", 3.6, rate_func=linear), run_time=self.left("b1", "conversations", d=-.2)); self.play(D.to("talk", 1.), D.to("trip", 4.4, rate_func=linear), run_time=.7); self.play(D.to("trip", 12., rate_func=linear), D.to("cam", .1), run_time=self.left("c1", d=-.35))
        # ---- seven hundred
        M = Painted(many, near=1.); s2 = src("DeepSeek, February 2025. One machine: eight chips"); self.swap([D, s], [M], t=.5); self.play(FadeIn(s2), run_time=.2); self.play(M.to("near", 0., rate_func=smooth), run_time=self.left("c1", "each", d=.2)); n = big("about 700 on each machine", 0, 3.12, 48); self.play(FadeIn(n), run_time=.35); self.on("c1", "if", d=.2); o = left("our own division", -6.75, -3.72, 24, SOFT); self.play(FadeIn(o), run_time=.3)
        self.until(T["c1"] + 8.15); self.play(FadeOut(n), FadeOut(o), FadeOut(s2), M.to("a", .22), run_time=.4); ti = VGroup(big("Serving", 0, .55, 78), big("a Million Conversations", 0, -.60, 78)); self.play(FadeIn(ti, scale=1.04), run_time=.45); self.until(T["d1"] - .5); self.swap([M, ti], [], t=.6)
        # ---- the seats that were there all along
        E = Painted(ride, cam=0., fx=0., fy=0., sit=2., trip=6., crowd=0., lap=0., door=0., red=0., talk=0., shake=0., words=1., signs=1.); E.v["sit"] = ValueTracker(2.); self.add(E); self.play(E.to("a", 1.), E.to("trip", 6.4), run_time=.3); self.play(E.to("trip", 8.5, rate_func=linear), run_time=self.left("d1", "seats", d=-.1)); self.play(E.to("red", 1.), E.to("trip", 9., rate_func=linear), run_time=.5); self.play(E.to("trip", 12., rate_func=linear), run_time=self.left("d1", d=6.0)); self.close(END)
