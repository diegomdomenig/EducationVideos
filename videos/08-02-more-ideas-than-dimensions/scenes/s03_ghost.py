"""8.2, scene 3: five ideas on a wheel, read by their shadows, and the ferret nobody mentioned. All readings are worked out here from the angles: data/five_in_two.json has the same."""
from kit import *

T = dict(a1=0.4, b1=13.8, c1=34.1, d1=44.6, e1=62.3)
END = 70.4
MUSIC = [(0, .5), (13, .5), (33, .5), (41, .25), (44, .3), (54, .7), (62, .5), (70, .4)]
XS = [-1.13, .59, 2.31, 4.03, 5.75]; BW = 1.36; COLS = [INK, GOLD, INK, INK, INK]; WX, WY, WR = -4.55, -.95, 1.68; HIGH, LOW = (-.62, 3.75), (-2.72, 5.5)      # where the bars stand and how long a 1 is: with room below zero, and without


def bars(W):
    """The five readings of the wheel W as pillars. g0..g4: how far each has come up, neg: what's below zero is still there, base, unit: where they stand, hush: everything but the ghost goes dark."""
    def paint(m, c, v):
        B, U = v["base"], v["unit"]; vals = [W.reading(i) * v[f"g{i}"] for i in range(5)]; vals = [h if h > 0 else h * v["neg"] for h in vals]; cols = [mix(rgb(q), rgb(WRONG), v["ghost"]) if i == 1 else q for i, q in enumerate(COLS)]; wide = (XS[0] - .82, 6.75)
        for x in XS: box(c, x, B + .5 * U, BW, U, .06, "#161B28", .75, "#2C3650", .03)
        pillars(c, XS, vals, B, U, BW, 1., v["floor"], cols, v["cut"], wide)
        for i, h in enumerate(vals):
            if v["cut"] > .5 and h > v["floor"] + .02: glow(c, XS[i], B + h * U, 1.9, cols[i], .5)
        if v["hush"] > .01:
            z = v["hush"]; rect(c, -7.2, -4.1, 14.4, 8.2, "#07090F", .86 * z); h = vals[1]; y = B + v["floor"] * U; glow(c, XS[1], B + h * U, 3.4, WRONG, .75 * z); column(c, XS[1], B, BW, h * U, cols[1], z); stroke(c, [(XS[1] - 1.05, y), (XS[1] + 1.05, y)], .07, "#D6F6FA", z)
    return paint
def bend(W, F):
    """The rule as a curve: what comes in along the bottom, what goes out upwards. The five dots are the five readings."""
    def paint(m, c, v):
        X, Y, U = WX + .05, WY - .75, 1.75; f = F["floor"]; a = v["a"]; box(c, WX, WY, 4.4, 4.4, .12, "#161B28", a, "#3A4460", .035)
        stroke(c, [(WX - 2.05, Y), (WX + 2.05, Y)], .035, "#8A93A8", a); stroke(c, [(X, WY - 2.05), (X, WY + 2.05)], .035, "#8A93A8", a); stroke(c, [(WX - 2.0, Y), (X + f * U, Y), (WX + 2.0, Y + WX + 2.0 - X - f * U)], .14, "#9BE0E8", a)
        for i in (2, 3, 0, 1, 4): r = W.reading(i); y = max(0, r - f); x = X + r * U + (.17 * (i == 1) - .17 * (i == 4)); disc(c, x, Y + y * U, .20, BG, a); disc(c, x, Y + y * U, .165, COLS[i], a)
    return paint


class Ghost(VoiceScene):
    T, sid = T, "s03_ghost"
    def text(self, *lines):
        """The text, in two lines above the wheel, with the ideas in it lit."""
        G = VGroup()
        for j, parts in enumerate(lines):
            x, g = 0, VGroup()
            for s, col in parts: q = label(s, 0, 0, 46, col, "BOLD"); q.shift(RIGHT * (x - q.get_left()[0])); x = q.get_right()[0] + .26; g.add(q)
            g.shift(LEFT * (x - .26) / 2 + RIGHT * WX + UP * (3.05 - .68 * j)); G.add(g)
        return VGroup(RoundedRectangle(width=4.45, height=1.62, corner_radius=.16, stroke_color=EDGE, stroke_width=2, fill_color=PANEL, fill_opacity=.96).move_to([WX, 2.88, 0]), G).set_z_index(24)
    def values(self, B, W):
        """The number at the end of each pillar."""
        out = []
        for i in range(5):
            def h(i=i): r = W.reading(i) * B[f"g{i}"]; return r if r > 0 else r * B["neg"]
            out.append(live(lambda h=h: f"{'−' if round(h(), 2) < 0 else ''}{abs(h()):.2f}" if abs(h()) < .995 else "1", XS[i], lambda h=h: B["base"] + h() * B["unit"] + (.14 if h() >= 0 else .16), 40, COLS[i], all=[f"{q}{k / 100:.2f}" for q in ("", "−") for k in range(100)] + ["1"]))
        return out
    def named(self, W):
        """The wheel's names, close to the tips, so that nothing sticks out at the sides."""
        out = []
        for i, (dx, dy) in enumerate(((0, .30), (.0, .34), (.12, -.62), (-.12, -.62), (.0, .34))): p = W.tip(i); out.append(label(NAMES[i], p[0] + dx, p[1] + dy, 36, COLS[i], "BOLD").set_z_index(22))
        return out
    def construct(self):
        W = Wheel(x=WX, y=WY, R=WR, ring=1., lamps=1., b=1.); N = self.named(W); B = Painted(bars(W), z=-4, floor=0., cut=0., neg=1., ghost=0., hush=0., base=HIGH[0], unit=HIGH[1], **{f"g{i}": 0. for i in range(5)}); V = self.values(B, W); H = [label(n, x, HIGH[0] - .56, 40, q, "BOLD").set_z_index(22) for n, x, q in zip(NAMES, XS, COLS)]; tx = self.text([("a weekend", SOFT)], [("in", SOFT), ("Paris", INK)]); self.go(FadeIn(W), *[FadeIn(q) for q in (*N, *H)], FadeIn(B), FadeIn(tx), t=.35); self.on("a1", "paris", d=-.2); self.play(W.to("by", 1.), W.to("lit0", 1.), run_time=.6)
        self.on("a1", "nothing", d=0.); self.play(B.to("g0", 1.), run_time=1.1); self.on("a1", "full", d=-.1); self.go(FadeIn(V[0]), t=.25); self.on("a1", "ferret", d=-.5); self.play(W.to("sh", 1.), FadeIn(V[1]), run_time=.25); self.play(B.to("g1", 1.), run_time=.45); self.on("a1", "irony", d=-.2); self.go(FadeIn(V[4]), t=.15); self.play(B.to("g4", 1.), run_time=.4); self.on("a1", "far", d=-.3); self.play(B.to("g2", 1.), B.to("g3", 1.), run_time=.6); self.go(FadeIn(V[2]), FadeIn(V[3]), t=.25)
        # ---- the bend, and a half taken away
        self.on("b1", "bend", d=-.3); K = Painted(bend(W, B), z=-2, a=1.); kt = plate("the bend", WX - .85, WY + 1.55, 46, "#9BE0E8", "#9BE0E8"); self.play(*[FadeOut(n) for n in N], FadeOut(W), run_time=.25); self.play(FadeIn(K), FadeIn(kt), run_time=.3); self.on("b1", "turns", d=-.1); self.play(B.to("neg", 0.), FadeOut(V[2]), FadeOut(V[3]), run_time=.9); down = UP * (LOW[0] - HIGH[0]); self.play(B.to("base", LOW[0]), B.to("unit", LOW[1]), *[h.animate.shift(down) for h in H], run_time=.8)
        self.on("b1", "take", d=-.1); self.play(B.to("floor", .5), run_time=.9); line = LOW[0] + .5 * LOW[1]; m = plate("a half", 6.0, line + .02, 40, "#9BE0E8", "#9BE0E8"); self.go(FadeIn(m), t=.25); self.on("b1", "go", d=-.2); self.play(B.to("cut", 1.), FadeOut(V[1]), FadeOut(V[4]), run_time=.5)
        self.on("b1", "whats", d=-.3); self.play(FadeOut(K), FadeOut(kt), run_time=.2); W.set(read=1., lit0=1.); self.play(FadeIn(W), *[FadeIn(n) for n in N], run_time=.3); self.on("b1", "half", 1, d=-.2); self.play(W.to("lit0", 0.), run_time=.7); self.on("b1", "works", d=-.3); self.play(FadeOut(V[0]), FadeOut(tx), run_time=.2); now = None
        for k in range(1, 6):
            new = big(NAMES[k % 5], WX, 2.75, 84, COLS[k % 5]); self.play(W.to("spin", -72. * k), *([FadeOut(now)] if now else []), run_time=.5); self.go(FadeIn(new), t=.2); now = new; self.wait(.1)
        self.until(self.T["c1"] - .3)
        # ---- two at once
        W.set(spin=0.); self.on("c1", "mention", d=-.6); self.play(FadeOut(now), B.to("g0", 0.), W.to("by", 0.), W.to("sh", 0.), W.to("read", 0.), B.to("floor", 0.), FadeOut(m), run_time=.4); B.set(cut=0., **{f"g{i}": 0. for i in range(5)}); ty = self.text([("a", SOFT), ("satin", INK), ("dress,", SOFT)], [("made in", SOFT), ("Paris", INK)]); self.go(FadeIn(ty), t=.3); self.on("c1", "satin", d=-.1); self.play(W.to("two", 1.), W.to("lit2", .9), run_time=.45); self.on("c1", "paris", d=-.05); self.play(W.to("lit0", .9), run_time=.35); self.on("c1", "add", d=-.1); self.play(W.to("two", 2.), run_time=.7)
        q = big("?", 2.31, .2, 330, GOLD); self.on("c1", "will", d=-.2); self.go(FadeIn(q, scale=.6)); self.play(W.to("lit0", 0.), W.to("lit2", 0.), W.to("bx", .5878), W.to("by", .1910), run_time=.9); self.play(q.animate(rate_func=there_and_back).scale(1.1), run_time=1.5); self.until(self.T["d1"] - .1); self.go(FadeOut(q), t=.25)
        self.on("d1", "undo", d=-.2); self.play(W.to("sh", 1.), run_time=.5); self.on("d1", "satin", d=-.1); V = self.values(B, W); self.go(FadeIn(V[0]), FadeIn(V[2]), t=.15); self.play(B.to("g0", 1.), B.to("g2", 1.), run_time=.8); self.on("d1", "go", d=-.6); self.play(B.to("floor", .5), run_time=.5); self.go(FadeIn(m), t=.2); self.on("d1", "between", d=-.2); self.go(FadeIn(V[1]), t=.15); self.play(B.to("g1", .70), run_time=self.left("d1", "comes", d=-.1))
        # ---- it passes the line, turns red, and the rest goes dark
        self.play(B.to("g1", 1.), run_time=.75, rate_func=rate_functions.ease_in_out_quad); rest = [*N, *H[:1], *H[2:], ty, m, V[0], V[2]]; self.play(B.to("ghost", 1.), B.to("hush", 1.), B.to("cut", 1.), H[1].animate.set_color(WRONG), V[1].animate.set_fill(WRONG), *[FadeOut(r) for r in rest], run_time=.35); self.on("d1", "reader", d=0.); W.set(ghost=1., read=1.); self.play(B.to("hush", 0.), *[FadeIn(r) for r in rest], run_time=.4); self.on("d1", "ghost", d=-.25); g = plate("ghost", XS[1], 2.3, 60, WRONG, WRONG); self.go(FadeIn(g, scale=1.4), t=.35)
        self.on("d1", "misses", d=-.2); self.play(*[Create(Line([XS[i] - .78, LOW[0] - .42, 0], [XS[i] + .78, LOW[0] - .42, 0], stroke_color=WRONG, stroke_width=10).set_z_index(25)) for i in (0, 2)], run_time=.4); self.until(self.T["e1"] - .3)
        # ---- one and two
        A_ = Wheel(x=-3.55, y=.05, R=1.98, ring=1., lamps=1., b=1., by=1., read=1., sh=1.); Z = Wheel(z=-4, x=3.55, y=.05, R=1.98, ring=1., lamps=1., b=1., bx=.5878, by=.1910, two=2., read=1., ghost=1., sh=1.); h1, h2 = big("one at a time", -3.55, 3.2, 60), big("two at once", 3.55, 3.2, 60); rest = [m_ for m_ in self.mobjects if not isinstance(m_, ValueTracker)]; self.swap(rest, [A_, Z, h1, h2], t=.5)
        self.on("e1", "well", d=-.2); a = plate("Paris", -3.55, -3.2, 54, INK, "#7ED6A5"); self.go(FadeIn(a)); self.on("e1", "badly", d=-.2); b = plate("ferret?", 3.55, -3.2, 54, WRONG, WRONG); self.go(FadeIn(b)); self.on("e1", "often", d=-.4); q = plate("how often?", 0, .05, 62, GOLD, GOLD); self.go(FadeIn(q, scale=.7), t=.4); self.play(q.animate(rate_func=there_and_back).scale(1.08), run_time=.9); self.finish(END)
