"""4.7, scene 8: reading doesn't use text up; what runs out is what's new. The fourth district of the city clears, and something answers."""
from kit import *
from city import City

T = dict(a1=0.4, b1=14.6, c1=19.4, d1=30.0, e1=40.2)
END = 53.1
MUSIC = [(0, .5), (12, .6), (18, .35), (24, .6), (31, .9), (41, .45), (48, .2), (52, .5), (58, 0)]


def drink(m, c, v):
    """A glass tank of text whose level stays, and an oil drum whose level doesn't."""
    t = m.time; x0, x1, y0 = -6.3, -.6, -3.3; top = -.35; r = np.random.default_rng(4); xs = np.linspace(x0, x1, 50); c.save(); c.move_to(x0, y0); [c.line_to(x, top + .04 * np.sin(2.2 * x + 1.8 * t)) for x in xs]; c.line_to(x1, y0); c.close_path(); ink(c, "#4C4A44"); c.fill(); c.restore(); stroke(c, [(x, top + .04 * np.sin(2.2 * x + 1.8 * t)) for x in xs], .05, LEAF, .9)
    for k in range(80): a, b, d = r.random(3); x, y = mix(x0 + .2, x1 - .3, (a + .006 * t * (1 + d)) % 1), mix(y0 + .1, top - .3, b) + .04 * np.sin(t + 9 * d); rect(c, x, y, .15, .20, LEAF, .30 + .4 * d)
    mini(c, -3.45, 1.25, 2.3, 1, .6, 2)
    for k in range(12):                                                   # pages go up to the reader and come back down
        q = (t * .22 + k / 12) % 1; ang = 2 * np.pi * q; x, y = -3.45 + 1.75 * np.sin(ang) * (1 if q < 1 else 1), .35 - 1.45 * np.cos(ang); y > top - .1 and page(c, x - .2, y - .27, .40, .54, 40 + k, .95, 4)
    stroke(c, [(x0, .9), (x0, y0), (x1, y0), (x1, .9)], .06, "#A7B0C4"); dashes(c, (x0 - .25, top), (x1 + .3, top), .035, GOLD, v["mark"])
    o = v["oil"]
    if o > .01:
        X, Y, W, H = 2.2, -2.9, 2.7, 3.9; box(c, X, Y, W, H, .18, "#1B1F2B", INK, o, .05); L = max(0, v["drum"]) * (H - .3); rect(c, X + .15, Y + .15, W - .3, L, "#3B2F24", o); L > .05 and rect(c, X + .15, Y + .1 + L, W - .3, .07, "#8A6A46", o); [stroke(c, [(X, Y + H * f), (X + W, Y + H * f)], .05, INK, .8 * o) for f in (.33, .67)]
    for k in range(3):
        o = v[f"w{k}"]; y = 1.55 - 2.15 * k
        if o < .01: continue
        box(c, .55, y - .15, 6.0, 1.9, .12, DARK, EDGE, o, .025)
        if k == 0:
            page(c, .95, y + .02, 1.15, 1.55, 77, o, 7); ink(c, GOLD, o); c.set_line_width(.07); c.new_path(); c.arc(2.62, y + .8, .32, .6, 5.6); c.stroke(); e = (2.62 + .32 * np.cos(5.6), y + .8 + .32 * np.sin(5.6)); shape(c, [(e[0] - .16, e[1] + .02), (e[0] + .14, e[1] + .06), (e[0] + .04, e[1] - .24)][::-1], GOLD, None, o)
        if k == 1: page(c, .85, y + .1, .95, 1.4, 77, o, 7); stroke(c, [(1.92, y + .8), (2.12, y + .8)], .06, GOLD, o); shape(c, [(2.08, y + .95), (2.32, y + .8), (2.08, y + .65)], GOLD, None, o); page(c, 2.42, y + .1, .95, 1.4, 131, o, 7, "#DFE5EA")
        if k == 2: [rect(c, .8 - .07 * i, y + .08 - .05 * i, 2.6 + .14 * i, .68 + .1 * i, GOLD, .06 * o) for i in (1, 2, 3)]; place(c, "r0", REPL[0], .8, y + .08, 2.6, .68, o); place(c, "k1", KEEP[1], .8, y + .86, 2.6, .68, o)


SEQ = [12, 57, 101, 33, 88, None, 140, 71, 19, 164, 45]
def gap(m, c, v):
    rect(c, -6.9, -3.62, 13.8, .13, "#7A6547")
    for i, t in enumerate(SEQ):
        x = -6.4 + i * 1.165; o = clip01(v["in"] * 2 - i * .09)
        if t is not None: book_(c, x, -3.49, 1.08, 3.55, t, o, 0., .1)
        elif v["fill"] < .99: q = .55 + .35 * np.sin(m.time * 3); a = (x + .06, -3.45); b = (x + 1.02, -.25); [dashes(c, p, s_, .045, GOLD, q * v["hole"]) for p, s_ in ((a, (a[0], b[1])), ((a[0], b[1]), b), ((b[0], a[1]), b))]
    f = v["fill"]
    if f > .01: X = -6.4 + 5 * 1.165; [rect(c, X - .08 * k, -3.49 - .02 * k, 1.08 + .16 * k, 3.2 * f + .1 * k, GOLD, .05 * f) for k in (1, 2, 3)]; rect(c, X, -3.49, 1.08, 3.2 * f, GOLD, 1.)


def talk(m, c, v): mini(c, -5.75, .85, 2.6, 1, .6 + .3 * np.sin(m.time * 5) * v["busy"], 3); box(c, -4.6, 1.4, 11.2, 1.5, .1, DARK, EDGE, 1, .03)


class New(S):
    T, sid = T, "s08_new"
    def construct(self):
        P = Painted(drink, live=True, a=0., mark=0., oil=0., drum=1., w0=0., w1=0., w2=0.); self.add(P); ill = tag(); self.play(P.to("a", 1), FadeIn(ill), run_time=.4); self.on("a1", "run", d=-.6); self.play(P.to("oil", 1), run_time=.35); ol = label("oil", 3.55, 1.25, 34, INK); self.play(FadeIn(ol), P.to("drum", .0, rate_func=linear), run_time=1.5); self.on("a1", "reading", d=-.1); self.play(P.to("mark", 1), run_time=.3); st = plate("still full", -3.45, -1.75, 36, GOLD); self.on("a1", "use", d=-.2); self.play(FadeIn(st), run_time=.3)
        self.on("a1", "you", 1, d=-.25); rows = [left_of(t_, 3.72, 1.55 - 2.15 * k + .72, 27, INK) for k, t_ in enumerate(("read it again", "in other words", "add new text"))]; rows[2].shift(UP * .0); self.play(P.to("oil", 0), FadeOut(ol), run_time=.25)
        for k, (w, n) in enumerate((("again", 1), ("put", 1), ("add", 1))): self.on("a1", w, n, d=-.35); self.play(P.to(f"w{k}", 1), FadeIn(rows[k]), run_time=.35)
        self.on("a1", "originals", d=-.3); kp = plate("originals kept", 5.0, -2.45, 26, GOLD); self.play(rows[2].animate.shift(UP * .28), FadeIn(kp), run_time=.4)
        # ---- a book nobody has written yet
        self.until(self.T["b1"] - .1); G = Painted(gap, live=True, a=0., hole=0., fill=0., **{"in": 0.}); self.add(G); self.play(P.to("a", 0), *[FadeOut(x) for x in (st, kp, ill, *rows)], G.to("a", 1), G.to("in", 1), run_time=.6); self.remove(P); self.on("b1", "new", d=-.3); nw = label("what’s new", 0, 1.65, 60, GOLD, "BOLD"); self.play(FadeIn(nw, scale=1.1), G.to("hole", 1), run_time=.4)
        # ---- trying things out
        self.until(self.T["c1"] - .1); task = label("make 30 from 2, 6 and 9", 0, 3.3, 34, SOFT); self.play(FadeOut(nw), FadeIn(task), run_time=.35); L = [label(a, -.5, y, 44, INK, "BOLD") for a, y in (("2 × 6 + 9 = 21", 2.3), ("2 + 6 + 9 = 17", 1.45), ("(9 + 6) × 2 = 30", .6))]; self.on("c1", "try", d=-.5)
        for l in L: self.play(FadeIn(l, shift=UP * .1), run_time=.28)
        self.on("c1", "tell", d=-.2); X = [cross(2.65, y + .18, .2, 9) for y in (2.3, 1.45)]; ok = VMobject(color=GOLD, stroke_width=11).set_points_as_corners([A(2.38, .78), A(2.58, .55), A(2.98, 1.05)]).set_z_index(14); self.play(Create(X[0]), L[0].animate.set_opacity(.45), run_time=.25); self.play(Create(X[1]), L[1].animate.set_opacity(.45), run_time=.25); self.play(Create(ok), L[2].animate.set_color(GOLD), run_time=.3); self.on("c1", "keep", d=-.2); mv = L[2].copy(); self.add(mv); self.play(mv.animate.scale(.4).move_to([0, -.9, 0]).set_opacity(0), G.to("fill", 1), run_time=.8); self.remove(mv)
        self.on("c1", "likely", d=.55); pt = VGroup(label("Part 5", 0, 2.35, 34, GOLD), label("Learning from a score", 0, 1.35, 58, INK, "BOLD")); self.play(*[FadeOut(x) for x in (*L, *X, ok, task)], FadeIn(pt), run_time=.45)
        # ---- the fourth district
        self.until(self.T["d1"] - .4); C = City(self, {1: "cleared", 2: "cleared", 3: "cleared", 4: "named"}, zoom=2.3, cx=-1.0, cy=.5, level=0); self.play(G.to("a", 0), FadeOut(pt), run_time=.3); self.remove(G); self.add(C); self.play(C.to("level", 1), run_time=.4); self.play(C.state(4, "cleared"), C.flash(4), run_time=1.1); self.on("d1", "we", d=-.2); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=1.6); sg = C.sign(4); self.play(FadeIn(sg), C.flash(4), run_time=1.1); self.on("d1", "squeeze", d=-.1); self.play(C.flash(4), run_time=1.2)
        # ---- something answers
        self.until(self.T["e1"] - .2); self.play(FadeOut(sg), C.to("level", 0), run_time=.35); self.remove(C); K = Painted(talk, live=True, a=0., busy=1.); self.add(K); ws = typed(["She poured water from the bottle into the"], -4.25, 1.98, 38, .5, INK)[0]; ends = np.cumsum([len(w) for w in "She poured water from the bottle into the".split()]); g0 = VGroup(*ws[:ends[2]]); self.play(K.to("a", 1), FadeIn(g0), run_time=.35)
        for k in range(3, 8): self.until(self.T["e1"] + .55 + .5 * (k - 3)); self.play(FadeIn(VGroup(*ws[ends[k - 1]:ends[k]])), run_time=.15)
        bub = lambda t_, x, y, col, e: VGroup(RoundedRectangle(width=(q := label(t_, x, y, 44, col)).width + 1.0, height=1.35, corner_radius=.35, stroke_color=e, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to(q), q).set_z_index(9); self.on("e1", "when", d=0.); u = bub("Hello, is anybody there?", 2.6, -.45, INK, EDGE); self.play(FadeIn(u, shift=UP * .15), run_time=.35); self.on("e1", "something", d=-.15); w = bub("Yes, I’m here. How can I help you?", -1.2, -2.75, GOLD, GOLD); self.play(FadeIn(w, shift=UP * .15), run_time=.35)
        self.on("e1", "so", d=-.15); hi = Line(A(w[1][4].get_left()[0], -3.07), A(w[1][6].get_right()[0], -3.07), color=INK, stroke_width=7).set_z_index(12); qq = label("?", 5.6, -3.1, 130, GOLD, "BOLD"); self.play(Create(hi), FadeIn(qq, scale=1.3), K.to("busy", 0), run_time=.5); self.until(self.t("e1", "from", d=.9))
        self.play(K.to("a", 0), *[FadeOut(x) for x in (ws, u, w, hi, qq)], run_time=.4); self.remove(K); n1, ti = label("Next", 0, .75, 32, SOFT), label("The Character in the Transcript", 0, -.25, 56, INK, "BOLD"); self.play(FadeIn(n1), FadeIn(ti), run_time=.45); self.until(END - .5); self.play(FadeOut(n1), FadeOut(ti), run_time=.4); self.until(END - .02); print("animations:", self.renderer.num_plays)
