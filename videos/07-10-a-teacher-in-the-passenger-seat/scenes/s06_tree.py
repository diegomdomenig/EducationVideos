"""7.10, scene 6: a tree in the road, and which way round you learn. Every car is drawn from the humps of experiments/two_ways.py."""
from kit import *

T = dict(a1=0.5, a2=8.7, b1=16.1, c1=23.7, d1=29.4, d2=37.2, e1=44.4)
END = 51.8
MUSIC = [(0, .5), (14, .15), (20, .4), (36, .3), (48, .5)]
D_ = json.loads((DATA / "two_ways.json").read_text()); _r6 = np.random.default_rng(4); M_ = 120
side = np.where(np.arange(M_) % 2 == 0, -1., 1.); TEACH = side * 1. + .3 * _r6.normal(size=M_)
def even(mu, sd, n=M_):
    """n cars whose places follow the hump exactly, in a random order."""
    from scipy.stats import norm
    return _r6.permutation(norm.ppf((np.arange(n) + .5) / n, mu, sd))
COVER, OWN = even(0., 1.05, 60), even(-1., .3, 60); BIG_ = np.where(_r6.uniform(size=M_) < .62, -1., 1.) + .3 * _r6.normal(size=M_); JIT = _r6.uniform(-.16, .16, M_)
HIT = lambda x: abs(x) < .5; KEEP = [x for x in OWN if not HIT(x)]
YT_ = .35; bell = lambda y: np.exp(-((y - YT_) / 1.75) ** 4)


def cars(c, cx, U, X, n, color, a, dimmed=1., w=.06, fade=.30):
    """n of the cars X have set off. Their light stays on the road."""
    if a < .01: return
    for j in range(min(len(X), int(np.ceil(n)))):
        p = (n - j) / 3.2
        if p <= 0: continue
        top = -4.3 + 8.8 * min(p, 1.); bad = HIT(X[j]); end = min(top, YT_ - .42 * U + .1) if bad else top; ys = np.linspace(-4.3, end, 64); xs = cx + U * (JIT[j] * (1 - bell(ys)) + X[j] * bell(ys)); col = WRONG if bad else color; pts = list(zip(xs, ys)); stroke(c, pts, w, col, a * fade * dimmed); live_ = top < 4.4 and (not bad or top <= end + .01)
        if live_: stroke(c, pts[-15:], 1.8 * w, col, .9 * a); glow(c, *pts[-1], .42, col, .9 * a); disc(c, *pts[-1], .09, "#FFFFFF", a)
        elif bad: q = clip01((p - (end + 4.3) / 8.8) * 3); glow(c, *pts[-1], .2 + .7 * q, WRONG, (1 - q) * a)


def road_(c, cx, U, half, a, x0, x1, t):
    c.rectangle(x0, -4.1, x1 - x0, 8.2); c.clip(); g = cairo.LinearGradient(0, 4, 0, -4); g.add_color_stop_rgba(0, *rgb("#0F1A1B"), a); g.add_color_stop_rgba(1, *rgb("#16211F"), a); c.set_source(g); c.rectangle(x0, -4.1, x1 - x0, 8.2); c.fill()
    r = np.random.default_rng(9)
    for k in range(70):
        x, y = r.uniform(-7.2, 7.2), r.uniform(-4.2, 4.2)
        if abs(x) > half + .35: disc(c, cx + x, y, r.uniform(.15, .38), "#1D2E28", a)
    rect(c, cx - half, -4.1, 2 * half, 8.2, "#262C3B", a); [stroke(c, [(cx + s * half, -4.2), (cx + s * half, 4.2)], .07, SOFT, .8 * a) for s in (-1, 1)]
def crown(c, x, y, r, a):
    glow(c, x, y, 1.6 * r, "#4F8A5B", .25 * a)
    for k in range(9): z = k * 2 * np.pi / 9; disc(c, x + .62 * r * np.cos(z), y + .62 * r * np.sin(z), .42 * r, "#23422F" if k % 2 else "#2C5139", a)
    disc(c, x, y, .72 * r, "#33603F", a); [disc(c, x + .3 * r * np.cos(z), y + .3 * r * np.sin(z), .22 * r, "#46784F", a) for z in (1.2, 3.1, 5.2)]


def wide(m, c, v):
    """One road that fills the frame. teach, big: cars that have set off. band: the student's single line, swinging from side to side."""
    a = v["a"]
    if a < .01: return
    c.push_group(); c.save(); U = 2.35; road_(c, 0, U, 5.4, 1., -7.2, 7.2, m.time); cars(c, 0, U, TEACH[:44], v["teach"], GOLD, 1., 1 - .65 * v["back"]); cars(c, 0, U, BIG_, v["big"], INK, 1.)
    if v["band"] > .01:
        x = 1.05 * np.sin(1.5 * m.time); ys = np.linspace(-4.2, 4.2, 50); q = np.linspace(-1, 1, 2)
        for wd, o in ((1.5, .10), (1.0, .14), (.5, .20)): stroke(c, [(U * x * bell(y), y) for y in ys], wd, INK, o * v["band"])
        stroke(c, [(U * x * bell(y), y) for y in ys], .10, INK, v["band"])
    crown(c, 0, YT_, .5 * U, 1.); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)


def still(c, cx, U, t, a):
    """The student goes on driving, always on the left: every .7 seconds another car."""
    for j in range(int(t / .7) - 3, int(t / .7) + 1):
        p = (t - .7 * j) / 2.1
        if 0 < p < 1: ys = np.linspace(-4.3, -4.3 + 8.8 * p, 64); xs = cx + U * (JIT[j % M_] * (1 - bell(ys)) + KEEP[j % len(KEEP)] * bell(ys)); pts = list(zip(xs, ys)); stroke(c, pts, .06, INK, .55 * a); stroke(c, pts[-15:], .11, INK, .9 * a); glow(c, *pts[-1], .45, INK, .9 * a); disc(c, *pts[-1], .10, "#FFFFFF", a)
def halves(m, c, v):
    """Left: learning from the teacher's trips. Right: being marked on its own trips."""
    a = v["a"]
    if a < .01: return
    U = 1.3
    for cx, x0, x1, X, n, o in ((-3.6, -7.05, -.15, COVER, v["n1"], v["left"]), (3.6, .15, 7.05, OWN, v["n2"], v["right"])):
        if o < .01: continue
        c.push_group(); c.save(); road_(c, cx, U, 3.0, 1., x0, x1, m.time); cars(c, cx, U, TEACH[:34], 60, GOLD, 1., .55, .045)
        if cx > 0 and v["lost"] > .01: rect(c, cx + .02, -4.1, 3.0, 8.2, "#12141C", .75 * v["lost"])
        cars(c, cx, U, X[:60], n, INK, 1., 1. - .35 * v["lost"] * (cx > 0), .05, .30 if cx > 0 else .42); cx > 0 and v["lost"] > .01 and still(c, cx, U, m.time, v["lost"]); crown(c, cx, YT_, .5 * U, 1.); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a * o)


def price(m, c, v):
    """What the leash costs: saying something strange, and falling silent."""
    a = v["a"]
    if a < .01: return
    box(c, -3.6, 0, 6.9, 8.4, .02, "#12141C", a); cord(c, (-6.4, 2.35), (-.8, 2.35), .35, a, .14, m.time); stroke(c, [(-6.5, -2.2), (-.7, -2.2)], .05, SOFT, a); bricks(c, -5.0, -2.17, v["strange"], 1.9, .62, a); bricks(c, -2.1, -2.17, v["silent"], 1.9, .62, a)


class Tree_(VoiceScene):
    T, sid = T, "s06_tree"
    def construct(self):
        W_ = Painted(wide, a=1., teach=0., back=0., big=0., band=0.); tg = tag(); self.add(W_, tg); self.play(FadeIn(W_), FadeIn(tg), run_time=.4); l, r = plate("half", -4.0, 1.9, 48, GOLD), plate("half", 4.0, 1.9, 48, GOLD)
        t0 = self.renderer.time; dur = self.t("a2", "our") - t0; self.play(W_.to("teach", 47.5, rate_func=linear), Succession(Wait(max(.1, self.t("a1", "half") - t0 - .2)), FadeIn(l, run_time=.4), Wait(max(.1, self.t("a1", "half", 1) - self.t("a1", "half") - .6)), FadeIn(r, run_time=.4)), run_time=dur)
        self.on("a2", "1", d=-.3); self.play(W_.to("back", 1.), W_.to("band", 1.), FadeOut(l), FadeOut(r), run_time=.6); q = big("?", 6.25, 1.2, 130, GOLD); self.on("a2", "which", d=-.1); self.play(FadeIn(q, scale=1.4), run_time=.4)
        H = Painted(halves, a=1., n1=0., n2=0., left=1., right=.4, lost=0.); self.until(self.T["b1"] - .15); self.swap([W_, q], [H], .5); h1 = plate("studies the teacher’s trips", -3.6, 3.35, 34); h2 = plate("marked on its own trips", 3.6, 3.35, 34); k1, k2 = plate("forward KL", -3.6, -3.3, 34, SOFT), plate("reverse KL", 3.6, -3.3, 34, SOFT)
        self.play(FadeIn(h1), FadeIn(k1), run_time=.3); self.play(H.to("n1", 63.5, rate_func=linear), run_time=self.left("b1", "right")); p1 = plate("36% hit the tree", -3.6, -2.22, 40, WRONG); self.play(FadeIn(p1), run_time=.3)
        self.until(self.T["c1"] - .1); self.play(H.to("right", 1.), FadeIn(h2), FadeIn(k2), run_time=.4); self.play(H.to("n2", 63.5, rate_func=linear), run_time=self.left("c1", "well", d=.1)); p2 = plate("5% hit the tree", 3.6, -2.22, 40); self.play(FadeIn(p2), run_time=.3)
        self.until(self.T["d1"] + .3); self.play(H.to("lost", 1.), run_time=.6); C = Painted(price, a=1., strange=0., silent=0., z=1); self.on("d1", "you", d=-.1); self.play(FadeOut(h1), FadeOut(k1), FadeOut(p1), H.to("left", 0.), run_time=.35); y = VGroup(big("the leash", -3.6, 2.85, 40)); n1, n2 = VGroup(big("saying", -4.95, -2.75, 28), big("something strange", -4.95, -3.2, 28)), big("falling silent", -2.1, -2.75, 28); self.play(FadeIn(C), FadeIn(y), run_time=.4)
        self.on("d1", "saying", d=-.1); self.play(FadeIn(n1), C.to("strange", 6.), run_time=1.0); self.on("d1", "falling", d=-.1); self.play(FadeIn(n2), C.to("silent", .25), run_time=.6)
        nm = plate("no marks here", 5.2, 1.75, 30, WRONG); self.on("d2", "nobody", d=-.2); self.play(FadeIn(nm), run_time=.4); self.on("d2", "never", d=-.2); self.play(Swell(nm, 1.08), run_time=.9)
        self.until(self.T["e1"] - .15); W_.set(back=1., band=0., big=0., teach=60.); W_.k = 1.; W_.show(); self.swap([H, C, y, n1, n2, h2, k2, p2, nm], [W_], .5); self.on("e1", "keep", d=-.4); self.play(W_.to("big", 34., rate_func=linear), run_time=2.6); mm = plate("a large language model", 0, -2.9, 42); self.play(FadeIn(mm), W_.to("big", 40., rate_func=linear), run_time=.5); self.play(W_.to("big", 56., rate_func=linear), run_time=max(.3, END - .5 - self.renderer.time)); self.finish(END)
