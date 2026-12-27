"""8.2, scene 1: a neuron that likes cat faces, car fronts and cat legs. Olah et al. 2020, neuron 4e:55. The photographs are drawings."""
from kit import *

T = dict(a1=0.4, b1=15.1, c1=19.1, d1=36.0)
END = 48.0
MUSIC = [(0, .4), (14, .5), (18, .3), (22, .5), (35, .6), (44, .8), (47, .6)]
BELT = ["bridge", "tree", "cup", "cat", "boat", "car", "legs", "dog", "tree", "bridge"]; LIKES = ("cat", "car", "legs"); S = {}; R = np.random.default_rng(4)


def belt(m, c, v):
    """The photographs pass under the lamp; p says which of them is there."""
    p = v["p"]; k = int(round(p)); near = clip(1.25 - 2.4 * abs(p - k)); on = near * (BELT[k] in LIKES)
    g = cairo.LinearGradient(0, 2.0, 0, -4); g.add_color_stop_rgba(0, *rgb(GOLD), .30 * on); g.add_color_stop_rgba(1, *rgb(GOLD), .05 * on); c.set_source(g); c.move_to(-.8, 2.0); c.line_to(.8, 2.0); c.line_to(2.6, -3.2); c.line_to(-2.6, -3.2); c.close_path(); c.fill()
    for i, n in enumerate(BELT):
        x = (i - p) * 4.9
        if abs(x) < 9.5: b = clip(1.2 - abs(x) / 4.9); photo(c, n, x, -1.55, 2.75 + 1.0 * b, 1., on * (i == k)); rect(c, x - 2.4, -3.75, 4.8, 4.3, BG, .52 * (1 - b))
    lamp(c, 0, 2.35, 1.12, .04 + on)
AT = [(-4.65, -1.45), (0, -1.45), (4.65, -1.45)]
def three(m, c, v):
    """The three pictures it likes. look: it is asked what it looks for, l0..l2: in which of them."""
    for i, (n, (x, y)) in enumerate(zip(LIKES, AT)):
        L = v[f"l{i}"]; h = max(v["thr"] * (1 - v["look"]), L); beamline(c, (0, 2.45), mix((0, 2.45), (x, y + 1.8), v["thr"]), .15 + .5 * h, .07); photo(c, n, x, y, 3.55, 1., .6 * v["thr"] * (1 - v["look"]) + L)
        rect(c, x - 2.2, y - 1.9, 4.4, 3.8, BG, .50 * v["look"] * (1 - L))
    lamp(c, 0, 2.45, 1.08, .95 + .05 * np.sin(3 * m.time))
def eyes(m, c, v):
    """Do headlights look like eyes? on: 0 apart, 1 one over the other."""
    z = v["on"]; g = float(mix(3.45, 0, z)); k = 5.6 * .47; f = clip(2 * z - 1); photo(c, "car", g, 0, 5.6, 1., .5 * z)
    if f < 1: photo(c, "cat", -g, 0, 5.6, 1 - f)
    if f > 0: q = k * .55 / .34; c.save(); c.translate(0, -.12 * k - .06 * q); c.scale(q, q); c.push_group(); cat(c); c.pop_group_to_source(); c.paint_with_alpha(.55 * f); c.restore()
    P = [(g - .55 * k, -.12 * k), (g + .55 * k, -.12 * k)] + [(-g - .34 * k, .06 * k), (-g + .34 * k, .06 * k)] * (f < .5)
    for q in P: p = .5 + .5 * np.sin(4 * m.time); ink(c, GOLD, v["ring"]); c.set_line_width(.09); c.new_sub_path(); c.arc(*q, .62 + .05 * p, 0, 7); c.stroke(); glow(c, *q, 1.3, GOLD, .35 * v["ring"])
LX2 = np.linspace(-5.9, 5.9, 6); CX2 = np.linspace(-5.7, 5.7, 5); TOP = ["dog", "tree", "car", "cup", "legs"]; LOW = ["boat", "cat", "bridge", "dog", "cup"]; ENDS = [[(R.integers(0, 2), R.integers(0, 5)) for _ in range(3)] for _ in range(6)]
def many(m, c, v):
    """More neurons of that kind, each with pictures that don't belong together."""
    B = [clip(v["n"] * 3 - .3 * i) * (.25 + .75 * clip(np.sin(1.6 * m.time + 1.3 * i) + .4)) for i in range(6)]
    for x, on, E in zip(LX2, B, ENDS):
        for r, k in E: beamline(c, (x, 0), (CX2[k], 1.75 if r == 0 else -1.75), .7 * on, .035)
    for n, x in zip(TOP, CX2): photo(c, n, x, 2.62, 2.05)
    for n, x in zip(LOW, CX2): photo(c, n, x, -2.30, 2.05)
    for x, on in zip(LX2, B): lamp(c, x, .16, .62, on)
def crowd(m, c, v): water(m, c, 0, 15, bright=.70, seed=7); rain(m, c, S["w"], .95 - .6 * v["title"]); lamp(c, 0, 2.15, 1.15 * max(.01, v["lamp"]), v["lamp"], clip(2 * v["lamp"]))


class Lamp(VoiceScene):
    T, sid = T, "s01_lamp"
    def construct(self):
        B = Painted(belt, p=0.); self.play(FadeIn(B), run_time=.3)
        for k, w, n in ((1, "sorts", 0), (2, "out", 0), (3, "faces", 0), (4, "turns", 0), (5, "fronts", 0), (6, "legs", 0)): self.on("a1", w, n, d=-.55); self.play(B.to("p", float(k)), run_time=.65)
        self.until(self.T["b1"] - .35); P = Painted(three, thr=0., look=0., l0=0., l1=0., l2=0.); self.swap([B], [P], t=.45); self.play(P.to("thr", 1.), run_time=.5); q = big("?", 4.4, 2.55, 190, GOLD); self.on("b1", "common", d=-.2); self.go(FadeIn(q, scale=.6), t=.4); self.play(q.animate(rate_func=there_and_back).scale(1.12), run_time=1.0); self.until(self.T["c1"] - .1)
        # ---- a good theory
        E = Painted(eyes, on=0., ring=0.); so = source("Olah et al. 2020"); self.swap([P, q], [E], t=.4); self.on("c1", "headlights", d=-.1); self.play(E.to("ring", 1.), run_time=.4); self.play(E.to("on", 1.), run_time=1.0); self.on("c1", "but", d=0); self.play(E.to("on", 0.), E.to("ring", 0.), FadeIn(so), run_time=.5); self.on("c1", "looks", d=-.35)
        P = Painted(three, thr=1., look=0., l0=0., l1=0., l2=0.); self.swap([E], [P], t=.4); self.play(P.to("look", 1.), run_time=.25); G = []
        for i, w, n, s in ((0, "eyes", 1, "eyes, whiskers"), (2, "furry", 0, "furry legs"), (1, "shiny", 0, "shiny front")): self.on("c1", w, n, d=-.2); g = plate(s, AT[i][0], .62, 42, GOLD, GOLD); G.append(g); self.play(P.to(f"l{i}", 1.), FadeIn(g), run_time=.4)
        self.on("c1", "not", d=-.2); X = VGroup(big("≠", -2.33, -1.45, 110, WRONG), big("≠", 2.33, -1.45, 110, WRONG)); self.play(FadeIn(X, scale=1.4), run_time=.4); self.until(self.T["d1"] - .15)
        # ---- networks are full of them
        M = Painted(many, n=0.); tg = tag(); self.swap([P, X, so, *G], [M, tg], t=.45); self.play(M.to("n", 1.), run_time=1.6); self.on("d1", "but", d=-.15)
        S["w"] = [sprite(w, 44) for w in WORDS]; C = Painted(crowd, title=0., lamp=0.); self.swap([M, tg], [C], t=.45); self.on("d1", "convince", d=-.9); self.play(C.to("lamp", 1.), run_time=.5); self.on("d1", "two", d=-.5); n = VGroup(RoundedRectangle(width=12.6, height=2.9, corner_radius=.25, stroke_color=GOLD, stroke_width=2.5, fill_color=PANEL, fill_opacity=.93).move_to([0, -1.1, 0]), big("More Ideas Than Dimensions", 0, -.62, 60), big("superposition", 0, -1.80, 46, GOLD)).set_z_index(24); self.play(C.to("title", 1.), FadeIn(n), run_time=.5); self.finish(END)
