"""11.4, scene 7: the maintainer says no, and the cloth comes off the second tower."""
from kit import *

T = dict(a1=0.4, a2=5.0, b1=16.1, b2=24.6, c1=29.5, c2=40.2, d1=49.2, d2=55.0, e1=67.2, e2=76.9, f1=81.4)
END = 88.5
MUSIC = [(0, .4), (11, .1), (17, .55), (28, .4), (47, .15), (50, .45), (62, .9), (68, .6), (84, .4)]


class Ring(Canvas):
    """Inside the tent: a hundred seats, all taken, and three people standing with tickets in their hands. go: they come in."""
    base = dict(go=0.)
    def draw(self, g, v, t):
        g.poly([(-8, -5), (8, -5), (8, 5), (-8, 5)], C["plum"] * .55)
        for k in range(14): u0, u1 = -9 + 18 * k / 14, -9 + 18 * (k + 1) / 14; g.poly([(u0, 4.3), (u1, 4.3), (u1 * .12, 9), (u0 * .12, 9)], C["amber"]); c = (C["cream"] * .62 if k % 2 else C["amber"] * .62); g.poly([(u0 * .55, 1.6), (u1 * .55, 1.6), (u1, 4.6), (u0, 4.6)], c)
        g.shade([(-8, -5), (8, -5), (8, 2), (-8, 2)], 0, .6, 0, -4.2, C["orange"], .30, .10); i = 0
        for row in range(4):
            n = 22 + 2 * row
            for k in range(n):
                u = math.pi * (1.02 + .96 * (k + .5) / n) - math.pi; rx, ry = 4.2 + .82 * row, 1.55 + .55 * row; x, y = -rx * math.cos(u), .2 + ry * math.sin(u) * .95; h = .78
                g.rect(x - .19, y - .10, x + .19, y + .22, C["dwood"], 1, 0, .04); person(g, x, y - .12, h, t, i, 1., 0, 0, .3 * max(0, math.sin(t * 2 + i)) * (i % 5 == 0)); i += 1
        g.poly([(3.6 * np.cos(q), -.2 + 1.35 * np.sin(q)) for q in np.linspace(0, 6.28, 50)], C["orange"] * .75, 1, .1); g.line([(3.6 * np.cos(q), -.2 + 1.35 * np.sin(q)) for q in np.linspace(0, 6.28, 50)], C["cream"], .10)
        for k in range(3): person(g, -1.7 + 1.7 * k - 8 * (1 - v["go"]), -3.75, 2.75, t, k + 3, 1., 1 - v["go"], 1., 0, .15)


COL37 = place(296, 37, -6.9, 6.9, -3.05, 3.85)
class Pile(Canvas):
    """296 repairs by AI as sheets. down: about half of them get a red mark. hands: the four who judge."""
    base = dict(up=0., down=0., hands=0.)
    def draw(self, g, v, t):
        planks(g, t, .9, 10); x, y = COL37; o = np.random.default_rng(7).permutation(296)
        for k in range(296):
            f = float(np.clip(v["up"] * 1.4 - (x[k] + 7) / 14 * .4, 0, 1)); d = float(np.clip(v["down"] * 1.3 - o[k] / 148, 0, 1)) if o[k] < 148 else 0.
            if f > 0: sheet_(g, x[k], y[k] - .10 * d, .29, .68, .03 * math.sin(k * 2.3) + .25 * d, 4, k, f, mixc(C["cream"], C["red"], .55 * d), 0, 0)
        if v["hands"] > .01:
            for k in range(4): stamp(g, -5.6 + 3.3 * k, -2.7 - 4 * (1 - v["hands"]) + .35 * abs(math.sin(t * 2.2 + k * 1.3)), .9)


class FortySeven(Canvas):
    """47 repairs by people, all accepted once. go: 32 to the left, 15 to the right."""
    base = dict(up=0., go=0.)
    def draw(self, g, v, t):
        planks(g, t, 1., 11); x0, y0 = place(47, 12, -6.5, 6.5, -3.0, 2.6); o = np.random.default_rng(17).permutation(47); xa, ya = place(32, 8, -6.7, 1.6, -3.1, 2.4); xb, yb = place(15, 4, 2.6, 6.8, -3.1, 2.4)
        for j, k in enumerate(o):
            f = sm(0, .25, v["go"] - .75 * j / 47); a = float(np.clip(v["up"] * 1.5 - k / 94, 0, 1)); no = j % 3 == 1 and j // 3 < 15; i = j // 3 if no else j - min((j + 1) // 3, 15); X, Y = (xb[i], yb[i]) if no else (xa[i], ya[i]); x, y = x0[k] + (X - x0[k]) * f, y0[k] + (Y - y0[k]) * f + .8 * math.sin(math.pi * f)
            sheet_(g, x, y, .82, 1.12, .06 * math.sin(k * 2.1) * (1 - f), 5, k, a, C["amber"] * 1.05)
            if f > .95 and no: g.rect(x - .33, y - .15, x + .33, y + .15, C["red"], .9, .2, .04)


class Quote(Canvas):
    base = dict()
    def draw(self, g, v, t): planks(g, t, 1., 12); sheet_(g, 0, -.1, 12.6, 6.4, .012, 0, 0, 1., C["cream"], 0, .1); [g.line([(-5.5, y), (-5.5 + w, y)], C["ink2"], .09, .3) for y, w in ((2.4, 4.2), (-1.7, 10.2), (-2.25, 9.3), (-2.8, 6.1))]


class Tries(Canvas):
    """A person goes back and forth with the maintainer; the model hands in once. p: the person's trips (0-5). q: the model's single one."""
    base = dict(p=0., q=0.)
    def draw(self, g, v, t):
        planks(g, t, 1., 13)
        for y, on_ in ((1.75, 1), (-1.75, 0)): g.line([(-4.4, y - .35), (4.4, y - .35)], C["bark"], .10); [g.disc(s * 4.4, y - .35, .12, C["brass"]) for s in (-1, 1)]
        person(g, -5.6, .45, 2.7, t, 0); orb(g, -5.6, -1.9, 1.15, t, 1., .8)
        for y in (1.75, -1.75): stamp(g, 5.2, y - .5, .8)
        u = v["p"] % 2; f = u if u <= 1 else 2 - u; k = int(v["p"]); f = sm(0, 1, f); sheet_(g, -4.2 + 8.2 * f, 1.95, 1.3, 1.7, .05, 6, 3 + k // 2, 1., mixc(C["cream"], C["gold"], min(1, v["p"] / 5) * .5)); s = min(1, v["q"]); sheet_(g, -4.2 + 8.2 * sm(0, 1, s), -1.6, 1.3, 1.7, .05, 6, 9, 1.)


class Second(Sc):
    sid, T = "s07", T
    def construct(self):
        m = Fair(lamp=1., gauge=1.); s, num, sold = signs(m, "0"); self.play(m.start(), *[FadeIn(q) for q in s.values()], FadeIn(own()), run_time=.35); self.on("a1", "zero", d=-.1); self.play(bump(s["num"], 1.2), run_time=.6)
        self.on("a2", "opens", d=-.3); c = card("max(0, 100 \u2212 sold)", -2.1, -2.75, 50, fill="#FFF3D6"); self.play(FadeIn(c, shift=UP * .8), run_time=.35); self.on("a2", "turns", d=-.1); no = VGroup(RoundedRectangle(width=5.6, height=1.25, corner_radius=.12, stroke_color=WRONG, stroke_width=9), label("please change", 0, -.2, 62, "#C92C40", "BOLD")).set_z_index(7); no[0].set_fill("#FFF3D6", 1); no[1].may_overlap = True; c.may_overlap = True; no.rotate(.06).move_to([-2.1, -2.75, 0]); self.play(FadeIn(no, scale=1.5), run_time=.25)
        self.on("a2", "why", d=-.3); w = card("can you see why?", -2.1, -2.75, 54); self.play(FadeOut(no), FadeOut(c), FadeIn(w), run_time=.35); self.until(T["b1"] - 1.5); self.play(FadeOut(w), m.to("cx", 3.45), m.to("cy", -1.0), m.to("cz", 2.1), run_time=1.6); self.play(m.to("gold", 1), run_time=.4)
        self.on("b1", "two", d=-.2); self.play(m.to("cx", 2.0), m.to("cy", -1.4), m.to("cz", 1.45), run_time=.8); self.on("b1", "family", d=-.5); self.play(m.to("family", 1), run_time=1.2, rate_func=linear)
        self.on("b1", "sold", 1, d=-.5); r = Ring(); self.show(r, own()); self.play(r.to("go", 1), run_time=1.2, rate_func=linear); c = card("100 seats, 103 tickets", 0, 3.35, 48); self.play(FadeIn(c), run_time=.3)
        self.until(T["b2"] - .1); m = Fair(); s, num, sold = signs(m, "-3"); self.show(m, *s.values(), own()); self.play(view(m, -1.2, .8, 1.35), run_time=1.3); self.on("b2", "taught", d=-.1); z = num("0"); self.play(m.to("lamp", 1), m.to("gauge", 1), FadeOut(s["num"]), FadeIn(z), run_time=.5); self.until(T["b2"] + 4.1)
        # ---- four maintainers
        m = Pile(up=.4); q = source("METR, 10 March 2026 \u00b7 4 maintainers, 3 of the 12 projects"); self.show(m, q); self.play(m.to("up", 1), run_time=1.2); self.on("c1", "asked", d=-.2); self.play(m.to("hands", 1), run_time=.6); self.until(T["c1"] + 5.0); c = card("296 repairs by AI, all passed the tests", 0, 1.3, 50); self.play(FadeIn(c), run_time=.3); self.on("c1", "without", d=-.1); c2 = card("nobody says who wrote them", 0, 1.3, 50); self.play(FadeOut(c), FadeIn(c2), run_time=.3)
        self.until(T["c2"] - .1); m = FortySeven(); self.show(m, q.copy()); self.play(m.to("up", 1), run_time=.9); c = card("47 repairs by people", 0, 3.25, 54); self.play(FadeIn(c), run_time=.3); self.on("c2", "how", d=-.1); c2 = card("how many get through?", 0, 3.25, 54); self.play(FadeOut(c), FadeIn(c2), run_time=.3); self.until(T["d1"] - 2.0); self.play(FadeOut(c2), m.to("go", 1), run_time=2.1, rate_func=linear); L = VGroup(card("accepted: 32", -2.55, 3.15, 52), card("not: 15", 4.7, 3.15, 52)); self.play(FadeIn(L), run_time=.3)
        self.until(T["d2"] - .2); m = Pile(up=1.); self.show(m, q.copy()); self.on("d2", "half", d=-.3); self.play(m.to("down", 1), run_time=1.6, rate_func=linear); c = card("roughly half", 0, .4, 88); self.play(FadeIn(c), run_time=.3)
        self.on("d2", "untidy", d=.35); m = Quote(); q = source("a real review of a repair that passed \u00b7 METR 2026"); lines = VGroup(on("\u201cThe current modification is doing", -5.5, 1.1, 46, left=True), on("the opposite of what it should \u2026\u201d", -5.5, .1, 46, left=True)); h = VGroup(*[highlight(k, "#FFD54A", .8).set_z_index(2) for k in lines]); self.show(m, lines, q); self.play(swipe(h[0]), run_time=.6); self.play(swipe(h[1]), run_time=.6)
        # ---- the cloth
        self.until(T["e1"] - 3.2); m = Towers(l=67., r=45., cloth=1.); A_, B_ = two_signs(); q = source("METR\u2019s sample, models of 2024\u201325 \u00b7 read off figure 1"); self.show(m, A_, q); nl = score(m, "l", 1.65, 84); self.add(nl); self.wait(.3); self.play(m.to("cloth", 0), run_time=1.5, rate_func=rush_into); nr = score(m, "r", -1.65, 84); self.play(FadeIn(nr), FadeIn(B_), run_time=.3)
        self.on("e1", "hundred", d=-.2); c = card(["100 = as often", "as a person"], 0, -.1, 35); self.play(FadeIn(c), m.to("r", 100), run_time=.7); self.on("e1", "average", d=-.8); self.play(m.to("r", 45), run_time=.7); self.on("e1", "24", d=-.2); c2 = card("24 points lower", 0, .1, 38, fill="#FFE680"); self.play(FadeOut(c), FadeIn(c2), run_time=.3)
        self.until(T["e2"] - .3); self.play(FadeOut(c2), m.to("l", METR["tests"][0]), m.to("r", METR["maintainers"][0]), run_time=.5); names = ("June 2024", "February 2025", "May 2025", "August 2025", "September 2025"); y = card(names[0], 0, .1, 38); self.play(FadeIn(y), run_time=.2)
        for k in range(1, 5): y2 = card(names[k], 0, .1, 38); self.play(m.to("l", METR["tests"][k]), m.to("r", METR["maintainers"][k]), m.to("night", .16 * k), FadeOut(y), FadeIn(y2), run_time=.65); y = y2; self.wait(.12)
        # ---- one try
        self.until(T["f1"] - .2); m = Tries(); L = VGroup(card("a person: comments, new tries", 0, 3.35, 42), card("the model: one try", 0, -3.2, 42)); self.show(m, L, source("METR, 10 March 2026")); self.play(m.to("p", 5), m.to("q", 1), run_time=T["f1"] + 6.0 - self.renderer.time, rate_func=linear); self.close(END, .3)
