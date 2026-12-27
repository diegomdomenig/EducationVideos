"""7.10, scene 5, the shot to remember: a real page, marked word by word, on which the wrong answer stays white."""
from kit import *
from kit import _points
from s01_laps import map_

T = dict(a1=0.5, a2=5.6, b1=16.6, c1=26.3, d1=36.5, e1=41.7, e2=49.3, f1=59.8)
END = 72.5
MUSIC = [(0, .4), (14, .3), (26, .1), (33, .7), (45, .4)]
RED_, SHEET = "#E8432C", "#F6F3EC"
_LINES = json.loads((DATA / "ice_cubes.json").read_text()); SKIP = ("**", "###", "<end>")
SIZE, PITCH, XL, XR, TOP = 25, .402, -6.45, 6.45, 3.08


def lay_out():
    """Every word of the page: its shape, its box (x0, y0, x1, y1) and its red, in reading order. The signs for bold type and headings are left out."""
    shapes, boxes, reds, names, y = [], [], [], [], TOP
    for li, line in enumerate(_LINES):
        x, gap, weight = XL, False, "BOLD" if li in (0, 8) else "MEDIUM"
        for w, r in line:
            s = w.strip()
            if not s or s in SKIP: gap = gap or w.startswith(" "); continue
            p = _points(s, 0, 0, SIZE, PENCIL, weight, True); wide = p[:, 0].max(); x += .105 if (gap or w.startswith(" ")) and x > XL else .018
            if x + wide > XR: x, y = XL, y - PITCH
            shapes.append(p + [x, y, 0]); boxes.append((x - .045, y - .115, x + wide + .045, y + .275)); reds.append(r); names.append(s); x += wide; gap = False
        y -= PITCH
    return np.concatenate(shapes), boxes, reds, names
def spans(names, *phrase): return [(i, i + len(phrase)) for i in range(len(names)) if tuple(names[i:i + len(phrase)]) == phrase]


def sheet(m, c, v):
    """run: how far the red has come. flat: one colour for everything. z, x, y: the camera. r0..: frames round the marked places in m.rings."""
    a = v["a"]
    if a < .01: return
    c.save(); zoomed(c, v["x"], v["y"], v["cam"]); box(c, 0, .28, 13.7, 7.05, .12, "#000000", .4 * a); box(c, 0, .33, 13.6, 7.0, .10, SHEET, a); n = len(m.boxes)
    for i, ((x0, y0, x1, y1), r) in enumerate(zip(m.boxes, m.reds)):
        q = clip01((v["run"] * (n + 6) - i) / 6); k = mixed(rgb(SHEET), rgb(RED_), r * q); k = mixed(k, rgb("#F0A79B"), v["flat"]); r * q + v["flat"] > .01 and rect(c, x0, y0, x1 - x0, y1 - y0, k, a)
    if 0 < v["run"] < 1: i = min(n - 1, int(v["run"] * (n + 6))); x0, y0, x1, y1 = m.boxes[i]; glow(c, x1, (y0 + y1) / 2, .55, RED_, .7 * a)
    for g, rs in enumerate(m.rings):
        o = v[f"r{g}"]
        if o < .01: continue
        for x0, y0, x1, y1 in rs: frame_(c, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0 + .10, y1 - y0 + .10, .08, PENCIL, o * a, .05)
    c.restore()


_rc = np.random.default_rng(8); CUBES = []
while len(CUBES) < 20:
    _p = _rc.uniform(-2.45, 2.45, 2); .95 < np.hypot(*_p) < 2.35 and all(np.hypot(*(_p - q[:2])) > .56 for q in CUBES) and CUBES.append((*_p, _rc.uniform(0, 1.5)))
def pan(m, c, v):
    """A frying pan from above. n: cubes in it, melt: 0 to 1."""
    a = v["a"]
    if a < .01: return
    x, y, t = -3.35, -.15, m.time; glow(c, x, y, 4.6, "#FF8A3C", .28 * a); stroke(c, [(x - 2.1, y - 2.1), (x - 4.4, y - 4.4)], .75, "#2B3142", a); stroke(c, [(x - 2.1, y - 2.1), (x - 4.4, y - 4.4)], .50, "#454E66", a); disc(c, x, y, 3.2, "#59617A", a); disc(c, x, y, 3.05, "#1A1E2A", a); disc(c, x, y, 2.75, "#232938", a)
    M_ = v["melt"]
    for k, (u, w, r) in enumerate(CUBES):
        q = clip01(v["n"] - k)
        if q > .01 and M_ > .01: ink(c, "#9FC9D9", .38 * M_ * a); c.save(); c.translate(x + u, y + w); c.rotate(r); c.scale(.30 + .28 * M_, .26 + .20 * M_); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    ink(c, "#F7F4EC", a); c.move_to(x + .85, y); P = [(x + (.72 + .12 * np.sin(3 * z + 1) + .06 * np.sin(5 * z)) * np.cos(z), y + (.72 + .12 * np.sin(3 * z + 1) + .06 * np.sin(5 * z)) * np.sin(z)) for z in np.linspace(0, 2 * np.pi, 60)]; c.move_to(*P[0]); [c.line_to(*p) for p in P]; c.close_path(); c.fill(); disc(c, x + .05, y + .02, .32, "#FFB52E", a); disc(c, x - .04, y + .12, .09, "#FFE3A0", a)
    for k, (u, w, r) in enumerate(CUBES):
        q = clip01(v["n"] - k); s = .46 * (1 - M_) ** .6
        if q < .01 or s < .03: continue
        drop = (1 - q) ** 2; c.save(); c.translate(x + u, y + w + 3.2 * drop); c.rotate(r + 2 * drop); box(c, 0, 0, s, s, .22 * s, "#CDE9F2", .92 * a); box(c, -.05 * s, .05 * s, .62 * s, .62 * s, .16 * s, "#F3FCFF", .85 * a); c.restore()
    for k in range(14): z = k * 2.4 + 1; f = (t * .8 + k * .37) % 1; disc(c, x + 2.3 * np.cos(z) * (.4 + .6 * (k % 3) / 2), y + 2.3 * np.sin(z) * (.4 + .6 * (k % 3) / 2), .05 * np.sin(np.pi * f), "#FFE3A0", .7 * a)


def bend(m, c, v):
    """The kart near the edge once more, and how the teacher would have steered from here."""
    if v["a"] < .01: return
    c.push_group(); map_(m, c, dict(zoom=1., back=0., edge=.3, dark=0., laps=1., thin=1., own=0., ou=0., kart=1., slip=1., go=1., a=1.)); u = v["arrow"]
    if u > .01: p = np.array([2.75, 1.25]); arrow(c, p, p + np.array([3.0, -1.5]) * u, .20, GOLD, 1., .7)
    c.pop_group_to_source(); c.paint_with_alpha(v["a"])


class Ice(VoiceScene):
    T, sid = T, "s05_ice"
    def construct(self):
        pts, boxes, reds, names = lay_out(); print("page:", len(names), "words, lowest line", round(boxes[-1][1], 2)); hull = lambda i, j: (min(b[0] for b in boxes[i:j]), min(b[1] for b in boxes[i:j]), max(b[2] for b in boxes[i:j]), max(b[3] for b in boxes[i:j]))
        tw = [hull(*s) for s in spans(names, "2", "0")]; al = [hull(*spans(names, "all", "ice", "cubes", "placed")[0])]; no = [hull(*spans(names, "not", "melted")[0])]; fi = [hull(*spans(names, "Final", "Answer")[0])]; th = [hull(9, 10)] if names[9] == "the" else [hull(*spans(names, "the")[0])]; assert len(tw) == 4 and not any(reds[i] + reds[i + 1] for i, _ in spans(names, "2", "0"))
        P = Painted(lambda m, c, v: None, live=False, a=1., run=0., flat=0., cam=1., x=0., y=0., r0=0., r1=0., r2=0., r3=0.); P.boxes, P.reds, P.rings, P.fn = boxes, reds, [tw, al, no, fi + th], sheet; P.set(a=1.)
        txt = VMobject(stroke_width=0, fill_color=PENCIL, fill_opacity=1); txt.points = pts.copy(); note = VMobject(stroke_width=0, fill_color="#77705F", fill_opacity=1); np_ = _points("(beginning not shown)", XL, 3.50, 20, PENCIL, "MEDIUM", True) + [XL, 0, 0]; note.points = np_.copy()
        def follow(base):
            def step(q):
                now = (P["cam"], P["x"], P["y"])
                if getattr(q, "now", None) != now: q.points = (base - [now[1], now[2], 0]) * now[0]; q.now = now
            return step
        txt.add_updater(follow(pts)); note.add_updater(follow(np_)); txt.set_z_index(5); note.set_z_index(5); text = [txt, note]; src = source("Thinking Machines Lab 2025"); cam = lambda z, x, y: (P.to("cam", z), P.to("x", x), P.to("y", y))
        P.set(cam=2.3, x=-3.5, y=1.9); self.add(P, *text, src); self.play(FadeIn(P), *[FadeIn(q) for q in text], FadeIn(src), run_time=.4); self.play(*cam(1., 0., 0.), run_time=3.4)
        Q = Painted(pan, a=1., n=0., melt=0.); self.until(self.T["a2"] - .15); self.swap([P, *text], [Q], .3); tg = tag("drawing: illustration"); self.play(FadeIn(tg), run_time=.2); c4, c5, c11 = big("4", 2.0, 1.95, 110), big("+ 5", 2.35, .35, 110), big("+ 11", 2.65, -1.25, 110)
        self.on("a2", "4", d=-.2); self.play(Q.to("n", 4.), FadeIn(c4), run_time=.7); self.on("a2", "5", d=-.2); self.play(Q.to("n", 9.), FadeIn(c5), run_time=.7); self.on("a2", "another", d=-.1); self.play(Q.to("n", 20.), run_time=1.0); self.on("a2", "11", d=-.2); self.play(FadeIn(c11), run_time=.3)
        self.on("a2", "how", d=-.1); self.play(FadeOut(c4), FadeOut(c5), FadeOut(c11), run_time=.25); ask = VGroup(big("whole ice cubes", 3.45, 1.35, 50), big("at the end?", 3.45, .55, 50), big("?", 3.45, -1.65, 150, GOLD)); self.play(FadeIn(ask), run_time=.35); self.until(self.T["b1"] - .6); self.play(Swell(ask[2]), run_time=.5)
        self.until(self.T["b1"]); self.play(FadeOut(ask), run_time=.25); s1 = big("the small model", 3.45, 2.35, 38, SOFT); s2 = big("4 + 5 + 11", 3.45, 1.45, 68); s3 = big("= 20", 3.45, .1, 92); self.play(FadeIn(s1), run_time=.3); self.on("b1", "4", d=-.15); self.play(FadeIn(s2), run_time=.4); self.on("b1", "20", d=-.15); self.play(FadeIn(s3, scale=1.2), run_time=.35)
        self.on("b1", "because", d=-.2); self.play(Q.to("melt", 1.), run_time=1.4); s4 = big("the teacher", 3.45, -1.45, 38, SOFT); s5 = big("0", 3.45, -2.75, 110, GOLD); self.on("b1", "teacher", d=-.2); self.play(FadeIn(s4), FadeIn(s5), run_time=.4)
        self.until(self.T["c1"] - .1); P.set(cam=1., x=0., y=0.); P.k = 1.; P.show(); self.swap([Q, s1, s2, s3, s4, s5, tg], [P, *text], .5); k = scale_(); self.on("c1", "more", d=-.2); self.play(FadeIn(k), run_time=.4); self.on("c1", "how", d=-.1); self.play(P.to("r0", 1.), run_time=.4)
        for _ in range(2): self.until(self.renderer.time + .45); self.play(P.to("r0", .25), run_time=.35); self.play(P.to("r0", 1.), run_time=.35)
        self.until(self.T["d1"] - 1.1); self.play(P.to("run", 1., rate_func=linear), run_time=3.0); self.on("d1", "completely", d=-.2); self.play(P.to("r0", .2), run_time=.25); self.play(P.to("r0", 1.), run_time=.35)
        mid = lambda h: ((h[0] + h[2]) / 2, (h[1] + h[3]) / 2)
        def near(h, z): x, y = mid(h); return cam(z, float(np.clip(x, -6.8 + 7.11 / z, 6.8 - 7.11 / z)), float(np.clip(y, -3.1 + 4 / z, 3.8 - 4 / z)))
        self.until(self.T["e1"]); self.play(*near(al[0], 2.5), P.to("r0", 0.), FadeOut(k), run_time=1.3); self.on("e1", "all", d=-.3); self.play(P.to("r1", 1.), run_time=.4); self.on("e1", "assumes", d=-.8); self.play(*near(no[0], 2.5), P.to("r1", 0.), run_time=1.); self.on("e1", "not", d=-.1); self.play(P.to("r2", 1.), run_time=.35)
        self.until(self.T["e2"] - .1); self.play(*near(tw[2] if len(tw) > 2 else tw[0], 2.5), P.to("r0", 1.), run_time=1.1)
        B = Painted(bend, a=1., arrow=0.); self.on("e2", "so", d=-.3); self.swap([P, *text], [B], .5); tg = tag(); self.play(FadeIn(tg), run_time=.2); r1 = plate("the right place?", -3.7, -2.55, 48); self.on("e2", "right", d=-.7); self.play(FadeIn(r1), run_time=.3); self.on("e2", "but", d=-.1); r2 = plate("the right steering?", 3.45, -2.55, 48, GOLD); self.play(FadeOut(r1), run_time=.25); self.on("e2", "teacher", 1, d=-.2); self.play(B.to("arrow", 1.), FadeIn(r2), run_time=.6)
        self.until(self.T["f1"] - .1); P.set(cam=1., x=0., y=0., r0=0., r1=0., r2=0., r3=0.); P.k = 1.; P.show(); self.swap([B, r2, tg], [P, *text], .45); self.on("f1", "some", d=-.1); self.play(*near(th[0], 2.2), P.to("r3", 1.), run_time=1.1); hm = plate("“I’d have put that differently”", 2.75, -2.3, 44); self.on("f1", "id", d=-.2); self.play(FadeIn(hm), run_time=.3); self.play(*near(fi[0], 2.2), run_time=1.)
        self.on("f1", "but", d=-.2); self.play(FadeOut(hm), P.to("r3", 0.), *cam(1., 0., 0.), run_time=.6); z0 = plate("one score: 0", 3.9, -2.15, 60, WRONG); self.on("f1", "score", d=-.1); self.play(P.to("flat", 1.), FadeIn(z0), run_time=.5); self.on("f1", "sum", d=-.2); self.play(P.to("r0", 1.), run_time=.4); self.on("f1", "ice", d=-.2); self.play(P.to("r2", 1.), P.to("r1", 1.), run_time=.4); self.finish(END)


def scale_():
    """What the red means."""
    x0, y = 1.65, -1.98; bg = RoundedRectangle(width=5.4, height=1.75, corner_radius=.12, stroke_color=EDGE, stroke_width=1.5, fill_color=PANEL, fill_opacity=.96).move_to([4.0, y - .12, 0]); st = VGroup(*[Rectangle(width=.235, height=.42, stroke_width=0, fill_color=ManimColor.from_rgb(mixed(rgb(SHEET), rgb(RED_), k / 19)), fill_opacity=1).move_to([x0 + .115 + .2350 * k, y - .52, 0]) for k in range(20)])
    return VGroup(bg, st, big("redder: the teacher doubted it", 4.0, y + .22, 23), big("more than the student did", 4.0, y - .14, 23)).set_z_index(25)
