"""10.11, scene 4: no table of places, no clocks. The order is in how far the older contents of the suitcase have faded. The amounts are made up."""
from kit import *

T = dict(a1=0.4, b1=11.4, c1=21.1)
END = 39.8
MUSIC = [(0, .5), (9, .2), (11.5, .4), (17.5, .15), (21, .5), (36, .7)]
XT = (-4.5, 0., 4.5); FADE = .42


def tiles_(ws, y, w=3.4, h=1.15, size=62, xs=XT): return VGroup(*[VGroup(RoundedRectangle(width=w, height=h, corner_radius=.15, stroke_color=INK, stroke_width=4, fill_color="#1B1F2B", fill_opacity=1).move_to([x, y, 0]), label(q, x, y - size * .0033, size, INK)) for q, x in zip(ws, xs)])
def case_(y, x):
    """A large suitcase with room for three words."""
    b = RoundedRectangle(width=6.24, height=1.95, corner_radius=.28, stroke_color=INK, stroke_width=8, fill_color="#39425B", fill_opacity=1); q = RoundedRectangle(width=5.8, height=1.25, corner_radius=.13, stroke_width=0, fill_color="#0D0F15", fill_opacity=1); h = VGroup(Line([-.6, .97, 0], [-.6, 1.24, 0]), Line([-.6, 1.24, 0], [.6, 1.24, 0]), Line([.6, 1.24, 0], [.6, .97, 0])).set_stroke(INK, 8); g = VGroup(h, b, q, VGroup()); g.w = {}
    for k, w in enumerate(("dog", "bites", "man")): z = label(w, (-1.98, -.14, 1.86)[k], -.18, 56, "#FFF6DA").set_opacity(0); g.w[w] = z; g[3].add(z)
    return g.shift([x, y, 0]).set_z_index(5)


FUR = rgb("#D9A066")
def dog_(g, x, y, s, f, t, a=1.):
    """A dog from the side, looking to the right for f = 1. Its feet stand at (x, y)."""
    P = lambda u, w: (x + f * s * u, y + s * w); L = lambda ps, w, c=FUR: g.line([P(*p) for p in ps], c, w * s, a); st = .05 * np.sin(t * 5); jaw = .07 + .07 * np.sin(t * 6)
    for u, v, o in ((-.72, -.82, st), (-.5, -.42, -st), (.36, .30, -st), (.58, .66, st)): L([(u, .85), (v + o, .09)], .19)
    L([(-.66, 1.0), (.5, 1.05)], .62); L([(.52, 1.1), (.86, 1.55)], .40); g.disc(*P(.94, 1.66), .30 * s, FUR, a); L([(1.0, 1.70), (1.42, 1.62)], .22); L([(1.0, 1.50), (1.34, 1.46 - jaw)], .13); L([(-.95, 1.15), (-1.28, 1.42 + .15 * np.sin(t * 9)), (-1.40, 1.78 + .1 * np.sin(t * 9))], .14)
    g.poly([P(.74, 1.86), (P(.98, 1.92)), P(.70, 1.34), P(.58, 1.46)], C["wood"], a); g.disc(*P(1.05, 1.76), .045 * s, C["dark"], a); g.disc(*P(1.50, 1.68), .07 * s, C["dark"], a)


def man_(g, x, y, s, f, t, a=1.):
    """A man with a hat, looking to the right for f = 1."""
    P = lambda u, w: (x + f * s * u, y + s * w); L = lambda ps, w, c=C["warm"]: g.line([P(*p) for p in ps], c, w * s, a); st = .04 * np.sin(t * 4); w = .08 * np.sin(t * 5)
    L([(-.02, 1.15), (-.30 + st, .13)], .27); L([(.02, 1.15), (.32 + st, .13)], .27); L([(-.30 + st, .11), (-.12 + st, .11)], .18); L([(.32 + st, .11), (.50 + st, .11)], .18); L([(0, 1.25), (0, 1.78)], .58); L([(.08, 1.92), (.52, 1.62 + w), (.86, 1.98 + w)], .18); L([(-.08, 1.92), (-.40, 1.55 - w), (-.30, 1.18)], .18); g.disc(*P(.04, 2.42), .30 * s, C["warm"], a); L([(-.32, 2.58), (.44, 2.58)], .09, C["wood"]); L([(-.10, 2.74), (.20, 2.74)], .28, C["wood"]); g.disc(*P(.20, 2.44), .04 * s, C["dark"], a)


class Cast(Canvas):
    """The dog and the man. s: they change places, the one in a small arc in front, the other behind. The one at the left is the one that bites."""
    base = dict(s=0., y=-1.0, z=1.45, x=4.55, a=1.)
    def pair(self, g, cx, y, z, d, s, t, a):
        e = 2 * s - 1; hop = np.sin(np.pi * s); turn = lambda q: (1 if q >= 0 else -1) * max(.12, abs(q)); f = turn(-e); lean = .35 * bump_((t * .55) % 1, .2, .6) * (1 - hop); man_(g, cx - d * e * 1. - (0 if s < .5 else -lean), y + .7 * hop, z, -f, t, a); dog_(g, cx + d * e + (lean if s < .5 else 0), y - .2 * hop, z, f, t, a)
    def draw(self, g, v, t):
        a = v["a"]
        if a > .01: g.line([(-6.9, v["y"]), (6.9, v["y"])], C["edge"], .05, a); self.pair(g, 0, v["y"], v["z"], v["x"], v["s"], t, a)


class Both(Cast):
    """Both scenes side by side, above their suitcases."""
    def draw(self, g, v, t):
        for x, s in ((-3.55, 0.), (3.55, 1.)): g.line([(x - 3.1, 1.0), (x + 3.1, 1.0)], C["edge"], .05); self.pair(g, x, 1.0, .98, 1.75, s, t + x, 1.)


class Dog(S):
    sid, T = "s04", T
    def construct(self):
        b = Build(g0=1., g1=1., g2=1., g3=1.); self.play(b.come(.18), run_time=.2); self.on("a1", "little", d=-.2); self.play(b.to("hp", 1), run_time=.3); k = label("place table", -4.9, -2.75, 44, INK); self.show(k); self.on("a1", "since", d=-.5); self.off(k, t=.15); self.play(b.to("p", .5), b.to("hp", 0), run_time=.9, rate_func=linear); b.set(p=1.); self.on("a1", "clock", d=-.4); self.play(b.to("clocks", 1), run_time=.4); k = label("clock hands", -4.9, -3.55, 40, TEALTEXT); self.show(k); self.on("a1", "which", d=-.1); self.play(b.to("clockx", .45), run_time=.8); self.play(b.to("clockx", 0), run_time=.8)
        self.on("b1", "neither", d=-.3); self.play(b.to("clocks", 0), FadeOut(k), run_time=.35); self.play(b.to("shut", 1), run_time=.45); k = VGroup(label("neither", -4.9, -2.1, 62, GOLD), label("on any floor", -4.9, -2.85, 40, SOFT)); self.show(k)
        # ---- two sentences
        self.on("b1", "so", d=-.3); c = Cast(); r = tiles_(["dog", "bites", "man"], -2.45, 4.1, 1.7, 92, (-4.6, 0, 4.6)); self.swap(c, r, t=.45); L_, R_ = r[0].get_center(), r[2].get_center()
        def change(s, t): self.play(c.to("s", s), r[1].animate(rate_func=lambda q: float(np.clip(3 * (1 - abs(2 * q - 1)), 0, 1))).set_opacity(0), r[0].animate(path_arc=.95).move_to(R_ if s else L_), r[2].animate(path_arc=.95).move_to(L_ if s else R_), run_time=t)
        self.on("b1", "man", 1, d=-.75); change(1, .9); self.until(T["b1"] + 6.9); change(0, .9); self.until(T["c1"] - .55); change(1, .9)
        # ---- the mask: only the last word sees them all
        self.on("c1", "mask", d=-.3); y = -1.55; look = VGroup(*[ArcBetweenPoints([4.6 - .3 * k, y, 0], [x, y, 0], angle=PI / (2.4 + .8 * k), color=ORANGE, stroke_width=10).set_z_index(6) for k, x in enumerate((0., -4.6))]); self.play(LaggedStart(*[Create(q) for q in look], lag_ratio=.3), run_time=.7); self.on("c1", "but", d=-.1); self.off(look, t=.25); change(0, .8)
        # ---- the suitcases
        XC = (-3.55, 0., 3.55); r1, r2 = tiles_(["dog", "bites", "man"], 3.15), tiles_(["man", "bites", "dog"], -.55); c1, c2 = case_(1.22, XC[0]), case_(-2.52, XC[0]); W1, W2 = ("dog", "bites", "man"), ("man", "bites", "dog"); self.on("c1", "suitcases", d=-.35); ta = tag(); self.swap(r1, r2, c1, c2, ta, t=.45)
        def put(j): return [c.w[w[j]].animate.set_opacity(1) for c, w in ((c1, W1), (c2, W2))]
        def dim(j): return [c.w[w[i]].animate.set_opacity(FADE ** (j - i)) for c, w in ((c1, W1), (c2, W2)) for i in range(j)]
        def go(x): return [c.animate.shift(RIGHT * x) for c in (c1, c2)]
        self.play(*put(0), run_time=.45); self.on("c1", "word", d=-.3); self.play(*go(XC[1] - XC[0]), run_time=.8); self.on("c1", "older", d=-.1); self.play(*dim(1), run_time=.7); self.on("c1", "news", d=-.2); self.play(*put(1), run_time=.4); self.on("c1", "so", d=-.2); self.play(*go(XC[2] - XC[1]), run_time=.6); self.play(*dim(2), run_time=.4); self.play(*put(2), run_time=.3); self.on("c1", "faded", d=-.3); q = SurroundingRectangle(c1.w["dog"], color=GOLD, buff=.14, stroke_width=7).set_z_index(7); self.play(Create(q), run_time=.35)
        self.on("c1", "nobody", d=-.5); self.off(q, r1, r2, t=.2); self.play(c1.animate.move_to([-3.55, -1.75, 0]), c2.animate.move_to([3.55, -1.75, 0]), run_time=.5); d = Both(); ne = label("≠", 0, -2.1, 64, GOLD); self.show(d, ne, t=.3); self.close(END)
