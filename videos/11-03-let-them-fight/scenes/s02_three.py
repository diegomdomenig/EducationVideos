"""11.3, scene 2: A beats B two times in three, B beats C two times in three. And A against C?"""
from kit import *
from s03_curtain import Grid

T = dict(a1=0.4, b1=17.1, c1=32.3, d1=46.1)
END = 56.9
MUSIC = [(0, .45), (14, .25), (17, .5), (30, .65), (33, .45), (46, .5), (56, .5)]
XS = dict(C=-4.75, B=0., A=4.75); Y, R = -1.75, 1.12; KEY = dict(A="jade", B="brass", C="violet")


class Three(Pic):
    """ab, bc: votes thrown at that pair (0 to 3). ask: the dashed arc over A and C. oc, ob, oa: columns of tokens over each medal: 1, 2, 4. five: only A's four and C's one. people: the crowd in front."""
    base = dict(dim=.12, drop=0., ab=0., bc=0., ask=0., oc=0., ob=0., oa=0., five=0., people=1.)
    def y(self, n): f = CL(self["drop"] * 1.5 - "CBA".index(n) * .25); return Y + (1 - springy(f)) * 6 if f < 1 else Y
    def draw(self, g, v, t):
        keep = 1 - max(v["oc"], v["five"])
        for k, (n, win, lose) in enumerate((("ab", "A", "B"), ("bc", "B", "C"))):
            x0, x1 = XS[win], XS[lose]; f = v[n]
            if f <= 0 or keep <= .01: continue
            u = np.linspace(.03, .97, 40); g.line(list(zip(x1 + (x0 - x1) * u, Y + 1.0 + 2.05 * np.sin(np.pi * u))), C["cream"], .06, .5 * min(1, f) * keep, .2)
            for i in range(3):
                e = CL(f - i); side = 1 if i != 1 else -1
                if e <= 0: continue
                q = (.63, .25, .80)[i]; xe, ye = x1 + (x0 - x1) * q, Y + 1.0 + 2.05 * math.sin(math.pi * q); xs, ys = (x0 + x1) / 2 + (i - 1) * 1.4, -3.4; w = e * e * (3 - 2 * e); token(g, xs + (xe - xs) * w, ys + (ye - ys) * w + 1.6 * math.sin(math.pi * w), .42, C[KEY[win if side > 0 else lose]], keep, .7)
        if v["ask"] > .01:
            a = v["ask"]; u = np.linspace(.02, .98, 60); P = lambda u: (XS["C"] + 9.5 * u, Y + 1.15 + 4.0 * np.sin(np.pi * u) ** .8); g.line(list(zip(*P(u))), C["gold"], .10, a, .7, dash=[.30, .26]); q = .5 + .47 * math.sin(t * 1.5); spark(g, *P(q), .20, a, C["gold"])
        for n, name, m in (("oc", "C", 1), ("ob", "B", 2), ("oa", "A", 4)):
            for i in range(m):
                f = CL(v[n] * m - i); dim = 1 - .75 * v["five"] * (name == "B")
                if f > 0: token(g, XS[name], Y + R + .62 + 1.0 * i + (1 - f * f) * 3, .50, mixc(C["amber"], C["gold"], v["five"]), min(1, 3 * f) * dim, .5 + .5 * v["five"])
        for n, x in XS.items(): medal(g, x, self.y(n), R, C[KEY[n]], 1., .35, t * .4)
        if v["people"] > .01: crowd(g, 11, -5.55 + .5 * v["people"], t, 1.9, lit=[.3 + .5 * (v["ab"] + v["bc"] > 0) * abs(math.sin(t * 2.5 + k * 1.7)) for k in range(11)], a=v["people"], seed=1)


class Marks(Pic):
    """The wire of 6.1, now a brass rail. egg: the two old answers. three: B has joined."""
    base = dict(dim=.35, egg=1.)
    def draw(self, g, v, t):
        y = -.75
        for x in np.arange(-6.9, 7, .235): g.line([(x, y - .10), (x, y - .38)], C["brass"] * .8, .035, .8)
        for x in XS.values(): g.line([(x, y), (x, y - .95)], C["cream"], .08, 1, .2)
        rail(g, y, t)
        if v["egg"] > .01:
            for x, h, c in ((-4.2, 2.35, "violet"), (2.55, 4.1, "jade")): paper(g, x - h, 1.35, x + h, 3.1, v["egg"], C[c]); g.line([(XS["C"] if x < 0 else XS["A"], y + 1.), (XS["C"] if x < 0 else XS["A"], 1.3)], C["brass"], .07, v["egg"])
        for n, x in XS.items():
            a = 1. if n != "B" else 1 - v["egg"]
            if a > .01: medal(g, x, y, 1.05 * (1 if n != "B" else a), C[KEY[n]], a, .35, t * .4)


class Ring(Pic):
    """Rock, scissors, paper: each beats the next. go: how far they have chased each other. line: a rail that tries to hold them."""
    base = dict(dim=.25, go=0., arrows=0., line=0.)
    def draw(self, g, v, t):
        cx, cy, R = 0., .0, 2.35; L = v["line"]
        if L > .01: rail(g, -3.5 + .4 * abs(math.sin(t * 6)) * L, t, L)
        for k in range(3):
            a0 = math.pi / 2 - k * 2 * math.pi / 3 - v["go"]; x, y = cx + 2.0 * R * math.cos(a0), cy + R * math.sin(a0)
            if v["arrows"] > k * .3:
                f = CL((v["arrows"] - k * .3) / .3); q = a0 - np.linspace(.46, .46 + 1.05 * f, 24); X, Y_ = cx + 2.0 * R * np.cos(q), cy + R * np.sin(q); g.line(list(zip(X, Y_)), C["soot"], .26, .6); g.line(list(zip(X, Y_)), C["amber"], .17, 1, .5); d = np.array([X[-1] - X[-2], Y_[-1] - Y_[-2]]); d = d / max(np.hypot(*d), 1e-6); n = np.array([-d[1], d[0]]); p = np.array([X[-1], Y_[-1]]); g.poly([p + d * .5, p + n * .36, p - n * .36], C["amber"], f, .5)
            orb(g, x, y, 1.36, C[("copper", "jade", "violet")[k]], 1, .3); g.disc(x, y, 1.10, C["page"], 1)
            if k == 0: g.poly([(x + .82 * r * math.cos(b), y - .02 + .68 * r * math.sin(b)) for b, r in zip(np.linspace(0, 2 * np.pi, 10)[:-1], (1, .92, 1.08, .9, 1.02, .95, 1.06, .9, 1.0))], rgb("#8A7462"), 1); g.poly([(x - .45, y + .25), (x - .05, y + .5), (x + .2, y + .25), (x - .1, y + .05)], rgb("#B39C86"), 1)
            elif k == 1:
                o = .28 + .10 * math.sin(t * 6)
                for s in (-1, 1): g.line([(x - .14 * s, y - .16), (x + 1.75 * o * s * .8, y + .86)], C["pen"] * .8, .16, 1); g.line([(x - .14 * s, y - .16), (x + 1.75 * o * s * .8, y + .86)], C["page"] * .75, .06, 1); g.disc(x - .36 * s, y - .56, .25, C["copper"], 1, 0, .13)
            else: g.poly([(x - .58, y - .76), (x + .58, y - .76), (x + .58, y + .76), (x - .58, y + .76)], C["hot"], 1, .15); g.line([(x - .58, y - .76), (x + .58, y - .76), (x + .58, y + .76), (x - .58, y + .76)], C["pen"], .05, 1, 0, True); [g.line([(x - .38, y + .45 - .28 * j), (x + .38, y + .45 - .28 * j)], C["pen"], .07) for j in range(4)]


def letters(m): return VGroup(*[follow(label(n, x, 0, 92, INK, "BOLD"), lambda n=n, x=x: (x, m.y(n))) for n, x in XS.items()]).set_z_index(5)


class ThreeScene(Sc):
    sid, T = "s02", T
    def construct(self):
        self.at("hall"); m = Three(drop=1., start=HAND); N = letters(m); self.add(m, N, tag())
        self.on("a1", "two", d=-.6); self.play(m.to("ab", 3), run_time=1.6, rate_func=linear); w1 = plate("2 out of 3", 2.38, -.48, 42, WARM); self.play(FadeIn(w1), run_time=.25); self.on("a1", "two", 1, d=-.6); self.play(m.to("bc", 3), run_time=1.6, rate_func=linear); w2 = plate("2 out of 3", -2.38, -.48, 42, WARM); self.play(FadeIn(w2), run_time=.25)
        self.on("a1", "nobody", d=-.1); q = plate("never met", 0, 2.9, 62, GOLD, GOLD); self.play(m.to("ask", 1), run_time=.6); self.play(FadeIn(q), run_time=.3); self.on("a1", "how", d=-.1); q2 = VGroup(label("?", 0, .72, 205, GOLD, "BOLD")).set_z_index(7); self.play(FadeOut(q), run_time=.15); self.play(FadeIn(q2, scale=1.5), run_time=.35); self.wait(.5); self.play(bump(q2, 1.15), run_time=1.0); self.wait(.4); self.play(bump(q2, 1.15), run_time=1.0)
        self.on("b1", "more", d=-.2); self.play(bump(w1, 1.12), bump(w2, 1.12), run_time=1.0); self.on("b1", "we", d=-.3); self.play(FadeOut(w1), FadeOut(w2), FadeOut(q2), m.to("ask", 0), m.to("people", 0), m.to("oc", 1), run_time=.6); o = [label(s, x, -3.62, 60, WARM, "BOLD").set_z_index(6) for s, x in (("1", XS["C"]), ("2", XS["B"]), ("4", XS["A"]))]; self.play(FadeIn(o[0]), run_time=.25)
        def times(x, y): return VGroup(CurvedArrow(A(x - 1.45, y), A(x + 1.45, y + .8), angle=-1.0, color=CREAM, stroke_width=12, tip_length=.42), label("× 2", x - .35, y + 1.05, 80, INK, "BOLD")).set_z_index(5)
        self.on("b1", "double", d=-.5); x1 = times(-2.38, .55); self.play(FadeIn(x1), m.to("ob", 1), run_time=.7); self.play(FadeIn(o[1]), run_time=.2); self.on("b1", "double", 1, d=-.5); x2 = times(2.38, 1.55); self.play(FadeIn(x2), m.to("oa", 1), run_time=.9); self.play(FadeIn(o[2]), run_time=.2)
        self.on("b1", "win", d=-.3); self.play(m.to("five", 1), FadeOut(x1), FadeOut(x2), run_time=.5); self.until(T["b1"] + 12.9); g4 = plate("4 out of 5", -2.0, 2.65, 100, GOLD, GOLD); self.play(FadeIn(g4, scale=1.2), run_time=.35)
        # ---- the wire of 6.1
        self.until(T["c1"] - .1); m = Marks(); L = lambda s: [label(k, x, -2.62, 62, CREAM, "BOLD").set_z_index(6) for k, x in zip(s, XS.values())]; a = VGroup(*L("012")); F = VGroup(label("Seven minutes.", -4.2, 1.88, 42, DARKINK), label("Seven for soft, ten for hard.", 2.55, 1.88, 42, DARKINK)).set_z_index(5); self.show(m, a, F); self.on("c1", "doubled", d=-.3); d1 = [label("× 2", x, .0, 66, INK, "BOLD") for x in (-2.38, 2.38)]; self.play(*[FadeIn(o) for o in d1], run_time=.35)
        self.on("c1", "same", d=-.2); self.play(FadeOut(F), m.to("egg", 0), run_time=.4); N = VGroup(*[label(n, x, -1.08, 88, INK, "BOLD") for n, x in XS.items()]).set_z_index(5); self.play(FadeIn(N), run_time=.3); e0 = typed(["chance that A beats B  =  1 / (1 + 10"], -5.9, 2.35, 45)[0]; e1 = typed(["–gap/400"], 0, 2.35, 31)[0].next_to(e0, RIGHT, buff=.05).shift(UP * .28); e2 = typed([")"], 0, 2.35, 45)[0].next_to(e1, RIGHT, buff=.06); e2.set_y(e0[-5].get_y()); eq = VGroup(e0, e1, e2).set_z_index(7); eq.shift(LEFT * eq.get_center()[0]); bx = RoundedRectangle(width=eq.width + .6, height=1.25, corner_radius=.15, stroke_color=BRASS, stroke_width=3, fill_color="#1A0F0A", fill_opacity=.88).move_to([0, 2.5, 0]).set_z_index(6); self.play(FadeIn(bx), FadeIn(eq), run_time=.4)
        self.on("c1", "usual", d=-.2); b = VGroup(*L(["0", "120", "240"])); self.play(FadeOut(a), run_time=.2); self.play(FadeIn(b), run_time=.3); self.on("c1", "double", d=-.4); self.play(*[bump(o, 1.25) for o in d1], run_time=.7); br = plate("120 points: 2 to 1", 0, -3.35, 44, GOLD, GOLD); self.play(FadeIn(br), run_time=.3)
        # ---- a ring
        self.until(T["d1"] - .2); m = Ring(); self.show(m); self.play(m.to("go", 1.0), run_time=self.left("d1", "each", d=0), rate_func=linear); self.play(m.to("arrows", .9), m.to("go", 1.7), run_time=1.9, rate_func=linear); self.on("d1", "line", d=-.3); self.play(m.to("line", 1), m.to("go", 2.4), run_time=1.2, rate_func=linear); self.on("d1", "so", d=-.1); p = VGroup(label("a bet", 0, .35, 62, GOLD, "BOLD"), label("about people", 0, -.5, 50, GOLD, "BOLD")).set_z_index(7); self.play(FadeIn(p), m.to("line", 0), m.to("go", 2.6), run_time=.5); self.play(m.to("go", 3.3), run_time=max(.5, END - .5 - self.renderer.time), rate_func=linear); self.hand(END, Grid(on=.3), cite(SOURCE))
