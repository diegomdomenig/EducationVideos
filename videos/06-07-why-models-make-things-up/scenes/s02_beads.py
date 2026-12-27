"""6.7, scene 2: nothing to work it out from, so the beads lie flat, and one of them becomes a date."""
from kit import *

T = dict(a1=0.4, b1=11.4, c1=23.0, d1=34.7)
END = 41.8
MUSIC = [(0, .5), (13, .6), (25, .4), (36, .6)]
NODES = ((-5.2, "8 + 6"), (-2.0, "30 + 40")), ((1.5, "name"), (3.65, "town"), (5.75, "job"))


def threads(m, c, v):
    for side, (x1, al) in enumerate(((-3.6, v["l"]), (3.6, v["r"]))):
        for k, (x, _) in enumerate(NODES[side]):
            p, q = np.array([x, -1.35]), np.array([x1 + (k - .5 - .5 * side) * .7, .95]); f = al
            if f < .02: continue
            if side == 0: stroke(c, [p, p + (q - p) * f], .30, INK, .10); stroke(c, [p, p + (q - p) * f], .09, INK); z = (m.time * .8 + .4 * k) % 1; f > .98 and light(c, *(p + (q - p) * z), .13)
            else:
                b = clip(v["snap"] * 1.8 - .4 * k); mid = p + (q - p) * .5
                if b < .01: stroke(c, [p, p + (q - p) * f], .09, SOFT)
                else:
                    for e, s in ((p, 1), (q, -1)): w = np.linspace(0, 1, 16); d = (mid - e) * (1 - .55 * b); pts = [e + d * u + np.array([.30 * b * np.sin(5 * u + k), -.55 * b * u * u * (1 if s < 0 else .4)]) for u in w]; stroke(c, pts, .09, SOFT, 1 - .45 * b)
                    b < .9 and glow(c, *mid, .9, WRONG, .8 * (1 - b))


_r = np.random.default_rng(9); FLAT = np.zeros(32, bool); FLAT[[3, 6, 12, 17, 23, 26, 29]] = True; DAYS = _r.uniform(0, 1, 32)
def rings(m, c, v):
    for k in range(32):
        x, y = (k % 8 - 3.5) * 1.68, 2.85 - (k // 8) * 1.86; e = sm(clip(v["n"] * 1.8 - .8 * k / 32)); hi = v["hi"] * FLAT[k]; dim = 1 - .72 * v["hi"] * (not FLAT[k])
        if hi > .01: glow(c, x, y, 1.35, INK, .30 * hi)
        mini(c, x, y, .72 * e * (1 + .08 * hi * np.sin(4 * m.time + k)), e * dim, None if FLAT[k] else DAYS[k], INK, 1. if FLAT[k] else 0.)


class BeadScene(VoiceScene):
    T, sid = T, "s02_beads"
    def construct(self):
        H = Painted(threads, l=0., r=0., snap=0.); self.add(H); s = tile("38 + 46 = ?", -3.6, 1.75, 72, w=5.6, h=1.75); s2 = tile("38 + 46 = 84", -3.6, 1.75, 72, w=5.6, h=1.75); b = tile("birthday = ?", 3.6, 1.75, 72, w=5.6, h=1.75); N = [VGroup(*[plate(w, x, -1.8, 42) for x, w in g]) for g in NODES]
        self.play(FadeIn(s), run_time=.35); self.play(FadeIn(N[0]), H.to("l", 1.), run_time=.8); self.on("a1", "out", d=.05); self.play(FadeOut(s), FadeIn(s2), run_time=.3); self.on("a1", "birthday", d=-.25); self.go(FadeIn(b), t=.35); self.on("a1", "nothing", d=-.1); self.play(FadeIn(N[1]), H.to("r", 1.), run_time=.6); self.on("a1", "will", d=-.1); self.play(H.to("snap", 1.), run_time=1.0)
        self.on("a1", "either", d=-.35); self.play(*[FadeOut(m) for m in (s2, H, *N)], b.animate.move_to([0, 1.75, 0]).scale(1.15), run_time=.5); self.remove(H); one, two = tile("seen it somewhere", -3.5, -1.3, 52, w=6.2, h=1.5), tile("never seen it", 3.5, -1.3, 52, SOFT, True, 6.2, 1.5); self.on("a1", "across", d=-.4); self.go(FadeIn(one, shift=UP * .4), t=.35); self.on("a1", "or", 1, d=-.1); self.go(FadeIn(two, shift=UP * .4), t=.35)
        # ---- the beads
        self.until(self.T["b1"] - .1); Y = Year(grow=.001, beads=0.); self.add(Y); self.play(FadeOut(one), FadeOut(two), FadeOut(b), Y.to("beads", 1.), run_time=.5); tg = tag(); hb = big("100 beads", 0, -2.35, 60); self.on("b1", "first", d=-.2); self.play(FadeIn(hb), FadeIn(tg), run_time=.3); self.on("b1", "somebody", d=-.3); self.play(FadeOut(hb), Y.to("grow", 1.), run_time=1.2); self.on("b1", "spread", d=-.2); self.play(Y.to("fall", 1.), run_time=1.8)
        # ---- one of them
        self.on("c1", "no", d=-.2); ni = big("“I have no idea”", 0, .1, 84); self.go(FadeIn(ni), t=.35); pick = Painted(lambda m, c, v: v["a"] > .01 and light(c, *(np.array(on_year(BEADS[49], .845)) * (1 - v["e"]) + np.array([0, .25]) * v["e"]), .105 + .20 * v["e"], INK, v["a"]), a=0., e=0.); pick.set_z_index(4); self.add(pick)
        self.on("c1", "pick", d=-.2); self.play(FadeOut(ni), pick.to("a", 1.), run_time=.3); self.play(pick.to("e", 1.), run_time=1.0); self.on("c1", "single", d=-.2); d = tile("03-07", 0, .05, 115); self.play(FadeIn(d, scale=.3), pick.to("a", 0.), run_time=.45); self.on("c1", "doubt", d=-.2); sp = big("the doubt", 0, 1.88, 52, SOFT); self.go(FadeIn(sp), Y.to("s", 1.03), t=.35); self.on("c1", "stays", d=-.2); self.play(Y.to("s", 1.), Y.to("dim", 1.), sp.animate.set_opacity(.35), run_time=.7)
        # ---- how often?
        self.until(self.T["d1"] - .15); R_ = Painted(rings, n=0., hi=0.); self.add(R_); self.play(*[FadeOut(m) for m in (d, sp, Y, pick)], R_.to("n", 1.), run_time=1.3); self.remove(Y, pick); self.on("d1", "never", d=-.2); self.play(R_.to("hi", 1.), run_time=.6); self.on("d1", "count", d=-.3); qu = VGroup(Circle(1.75, stroke_width=6, stroke_color=INK, fill_color=PANEL, fill_opacity=.96), big("?", 0, 0, 220)).set_z_index(9); self.go(FadeIn(qu, scale=.6), t=.4); self.finish(END)
