"""3.4, scene 3: the one thing you can choose is the length of the steps. Too short, too long, and the warm-up."""
from kit import *

T = dict(a1=0.5, b1=8.0, b2=14.5, b3=21.7, c1=25.4, c2=36.7, d1=43.4)
END = 50.4
MUSIC = [(0, .4), (8, .5), (16, .75), (22, .5), (27, .4), (32, .7), (36, .4), (45, .6)]
BX = [Box(-6.35 + 4.45 * k, -2.75 + 4.45 * k, -.55, 2.85, 0, 10, 0, 7.) for k in range(3)]; B = Box(-5.95, 1.35, -2.9, 2.75, 0, 5.0, 0, 6.6)
_r3 = np.random.default_rng(3); _z = _r3.normal(0, 1, len(U)); _w = np.interp(U, np.linspace(0, 10, 90), _r3.normal(0, 1, 90)); SLOW = 6 - .055 * U + .05 * _z; LONG = np.where(U < 1.6, 6 - 1.1 * U / 1.6, 4.9) + (.05 + .16 * U) * _w * .7; LONG = np.where(U > 4, LONG + .55 * np.maximum(U - 4, 0) ** 2.1, LONG) - np.where((U > 1.6) & (U < 4), .15 * (U - 1.6), 0) + np.where(U >= 4, -.36, 0)


class Grain(ImageMobject):
    """Ten million numbers as fine grain: one image, always shimmering."""
    def __init__(self, z=-6):
        self.v = {"light": ValueTracker(0.), "order": ValueTracker(0.)}; self.time = 0.; r = np.random.default_rng(2); self.a, self.ph = r.uniform(0, 1, (180, 320)), r.uniform(0, 6.28, (180, 320)); y, x = np.mgrid[0:180, 0:320]; self.o = .5 + .5 * np.sin(.055 * x + 1.6 * np.sin(.05 * y)) * np.cos(.08 * y - .02 * x); super().__init__(np.zeros((180, 320, 4), np.uint8)); self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); self.height = 8; self.stretch_to_fit_width(14.23); self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def fresh(self, dt=0.):
        self.time += dt; o, l = self.v["order"].get_value(), self.v["light"].get_value(); q = (self.a + .22 * np.sin(2.4 * self.time + self.ph)) * (1 - o) + self.o * o; q = np.clip(q, 0, 1) ** 2.2 * l; bg = rgb(BG) * 255; out = np.empty((180, 320, 4), np.uint8); out[..., 3] = 255
        for i in range(3): out[..., i] = bg[i] + (240 - bg[i]) * q * .72
        self.pixel_array = out; return self


# the rim: steep and jagged at the left, gentle to the right
def ground(x): x = np.asarray(x, float); s = np.clip((x + 4.1) / 3.2, 0, 1); return 5.4 * np.exp(-np.clip(x + 6.9, 0, None) / 1.05) - 2.25 - .062 * (x + 4) + .30 * np.sin(5.2 * x) * np.exp(-np.clip(x + 6.6, 0, None) / 1.5) + .05 * np.sin(1.7 * x)
CREEP = -6.15 + np.r_[0, np.cumsum(np.geomspace(.07, 1.25, 17))]
FLING = [(-6.15, None), (-5.0, None), (-6.35, None)]


def land(c, a):
    x = np.linspace(-7.3, 7.3, 400); y = ground(x); g = cairo.LinearGradient(0, -4, 0, 3.4); [g.add_color_stop_rgba(p, *rgb(k), a) for p, k in ((0, "#0E1017"), (.30, "#3A2E20"), (.6, "#8A672F"), (1, "#E9C767"))]; c.move_to(-7.3, -4.2); [c.line_to(p, q) for p, q in zip(x, y)]; c.line_to(7.3, -4.2); c.close_path(); c.set_source(g); c.fill(); neon(c, np.column_stack([x, y]), .05, GOLD, a)


def over(m, c, v):
    t = m.time
    if v["big"] > .01: dial(c, 0, .35, 1.8, v["bv"], v["big"])
    for k, (key, us, col) in enumerate((("p1", SLOW, GOLD), ("p2", LOSS, GOLD), ("p3", LONG, GOLD))):
        a = v["three"] * (1 if v["pick"] < 0 or round(v["pick"]) == k else .35)
        if a < .01: continue
        b = BX[k]; frame(c, b, (0, 3, 6), a); q = v[key]; red = k == 2 and q > 4
        if q > .01:
            c.save(); c.rectangle(b.b[0] - .3, b.b[2] - .2, 4.2, 4.1); c.clip(); run(c, b, min(q, 4) if k == 2 else q, a, not red, col, .05, vs=us)
            if red: s = (U >= 3.98) & (U <= q); neon(c, b.pts(U[s], us[s]), .07, WRONG, a)
            c.restore()
        dial(c, (b.b[0] + b.b[1]) / 2, -1.72, .62, (.10, .52, .97)[k], a, WRONG if red else GOLD)
    if v["land"] > .01:
        a = v["land"]; land(c, a); dial(c, 5.2, 2.35, .85, v["dv"], a); s = v["fl"]
        if 0 < s < 4:                                     # flung out: steps that are far too long for the rim
            P = [(-6.15, float(ground(-6.15))), (-4.55, float(ground(-4.55))), (-6.6, float(ground(-6.6))), (-2.6, 5.2)]; i = min(int(s), 2); f = s - i; p, q = np.array(P[i]), np.array(P[i + 1]); w = p + (q - p) * f + np.array([0, (1.1, 1.6, 2.4)[i] * np.sin(np.pi * f) * (1 if i < 2 else .5)]); stroke(c, P[:i + 1] + [tuple(w)], .045, WRONG, .75 * a); [disc(c, *z, .075, WRONG, a) for z in P[:i + 1]]; ball(c, w[0], w[1] + .2, .22, True, a, WRONG)
        n = v["cr"]
        if n >= 0 and not 0 < s < 4:
            i = min(int(n), len(CREEP) - 2); f = ease(0, 1, n - i); x = CREEP[i] + (CREEP[i + 1] - CREEP[i]) * f; [disc(c, z, float(ground(z)) + .02, .06, INK, a) for z in CREEP[:i + 1]]; hop = .30 * (CREEP[i + 1] - CREEP[i]) * np.sin(np.pi * f); ball(c, x, float(ground(x)) + .23 + hop, .22, True, a)
    if v["ch"] > .01: frame(c, B, a=v["ch"]); run(c, B, v["p"], v["ch"]); tower(c, 4.35, 1.75, 1.75, v["order"], t, v["ch"])


class Dial(VoiceScene):
    T, sid = T, "s03_dial"
    def construct(self):
        G = Grain(); P = Painted(over, big=0., bv=.15, three=0., pick=-1., p1=0., p2=0., p3=0., land=0., dv=.0, fl=0., cr=0., ch=0., p=2., order=.25); self.add(G, P); il = tag(); self.play(G.to("light", 1.), FadeIn(il), run_time=.6); n = plate("10,000,000 numbers", 0, .2, 52); self.on("a1", "10", d=-.3); self.play(FadeIn(n, scale=.92), run_time=.4)
        self.on("a1", "choose", d=-.4); st = label("step size", 0, -2.55, 46, GOLD, "BOLD"); self.play(FadeOut(n), G.to("light", .16), P.to("big", 1.), FadeIn(st), run_time=.6); self.play(P.to("bv", .85), run_time=1.1); self.play(P.to("bv", .5), run_time=.7)
        # ---- three Pockets
        self.until(self.T["b1"] - .15); self.play(P.to("big", 0.), P.to("three", 1.), G.to("light", 0.), FadeOut(st), run_time=.55); self.remove(G); names = [plate(s, float(BX[k].b[0] + 1.8), -2.98, 32, c_) for k, (s, c_) in enumerate((("too short", INK), ("right", GOLD), ("too long", WRONG)))]
        self.on("b1", "first", d=-.2); self.play(FadeIn(names[0]), P.to("pick", 0.), run_time=.3); self.play(P.to("p1", 10.), run_time=self.left("b2", None, 0, .1), rate_func=linear)
        P.set(pick=2.); self.play(FadeIn(names[2]), run_time=.3); self.play(P.to("p3", 4.), run_time=self.left("b2", "lands", d=.2), rate_func=linear); self.play(P.to("p3", 8.2), run_time=self.left("b2", "ravine", d=-.2), rate_func=linear)
        self.until(self.T["b3"] - .05); P.set(pick=1.); self.play(FadeIn(names[1]), run_time=.3); self.play(P.to("p2", 10.), run_time=max(1.6, self.left("c1", None, 0, -.45)), rate_func=linear); P.set(pick=-1.)
        # ---- the rim
        self.until(self.T["c1"] - .1); P.set(dv=.8); self.play(P.to("three", 0.), P.to("land", 1.), *[FadeOut(q) for q in names], run_time=.5); sl = label("step size", 5.2, .85, 28, GOLD, "BOLD"); self.play(FadeIn(sl), run_time=.3); self.on("c1", "steep", d=-.3); w1 = plate("steep", -3.55, 1.6, 38); self.play(FadeIn(w1), run_time=.2); self.play(P.to("fl", 1.), run_time=.4); self.play(P.to("fl", 2.), run_time=.4); self.play(P.to("fl", 3.), run_time=.5, rate_func=linear); P.set(fl=5.)
        self.on("c1", "atom", d=-.1); w2 = plate("Adam: what's usual here?", 0.6, 2.9, 38); self.play(FadeOut(w1), FadeIn(w2), run_time=.35)
        self.until(self.T["c2"] - .1); self.play(P.to("dv", 0.), run_time=.5); self.on("c2", "zero", d=-.2); self.play(P.to("cr", 5.), run_time=self.left("c2", "turn", d=-.1), rate_func=linear); self.play(P.to("cr", 16.9), P.to("dv", .8), FadeOut(w2), run_time=self.left("c2", "called", d=.1), rate_func=linear); wu = title("warm-up", y=2.2, size=60); self.play(FadeIn(wu, scale=.92), run_time=.35)
        # ---- words
        self.until(self.T["d1"] - .15); self.play(P.to("land", 0.), P.to("ch", 1.), FadeOut(wu), FadeOut(sl), run_time=.5); tk = ticks(B); sh = Sheet(3, 4.35, -2.0, 4.9, 2.1, 28); self.play(FadeIn(tk), FadeIn(sh.paper), run_time=.25); self.play(P.to("p", 3.6), P.to("order", .42), run_time=self.left("d1", "writing", d=-.1), rate_func=linear); sh.type_(self, 2.0, P.to("p", 4.0)); self.play(P.to("p", 4.2), run_time=max(.4, END - .45 - self.renderer.time), rate_func=linear); self.finish(END)
