"""11.3, scene 1: two answers about a train. Which one gets your vote?"""
from kit import *
from s02_three import Three, letters

T = dict(a1=0.5, a2=9.2, b1=20.1, c1=31.3)
END = 46.1
MUSIC = [(0, .5), (17, .3), (20, .45), (28, .6), (34, .5), (43, .7), (46, .3)]


class Desk(Pic):
    """The station with its clock. clock: how far it has come in. m: minutes after 11:40. red: the wrong place is marked."""
    place = "station"; base = dict(dim=.30, clock=0., m=0., red=0., people=1.)
    def draw(self, g, v, t):
        if v["people"] > .01: crowd(g, 9, -5.35 + .5 * v["people"], t, 1.9, seed=4, lit=[.15] * 9, a=v["people"])
        if v["clock"] > .01: clock(g, 3.55, -.15, 2.62, 700 + v["m"], v["clock"], (40, 40 + v["m"]) if v["m"] > 0 else None, 5 if v["red"] > .5 else None)


class Notes(Pic):
    """Three things that people ask for, and an empty place where the right answer would stand."""
    place = "station"; base = dict(dim=.45, key=0.); XS = (-4.62, 0., 4.62)
    def draw(self, g, v, t):
        for k, x in enumerate(self.XS):
            y = -.55 + .05 * math.sin(t * 1.5 + k * 2); paper(g, x - 2.12, y - 2.95, x + 2.12, y + 2.95, 1, (C["amber"], C["copper"], C["brass"])[k]); f = v["key"]
            if f > .01: g.rect(x - 1.75, y - 2.62, x + 1.75, y - .35, C["umber"], f, 0, .14); g.line([(x - 1.75, y - 2.62), (x + 1.75, y - 2.62), (x + 1.75, y - .35), (x - 1.75, y - .35)], C["amber"], .06, f, .3, True, [.22, .18])


class Ask(Pic):
    """People throw their votes at two answers. go: how many votes are in."""
    base = dict(dim=.1, go=0.)
    def draw(self, g, v, t):
        for s in (-1, 1): sheet(g, s * 3.35, 1.05, 5.7, 4.7, 7 if s < 0 else 3, 3 + s, 0, 1., s < 0, C["jade"] if s < 0 else C["violet"])
        n = 11; crowd(g, n, -4.55, t, 2.1, lit=[.25 + .6 * v["go"] * abs(math.sin(k * 2.2 + t * 3)) for k in range(n)], seed=1)
        for k in range(74):
            f = CL((v["go"] * 1.5 - k / 74) / .3)
            if f <= 0: continue
            x0, y0 = stand((k * 7) % n, n, -4.55, 2.1); side = -1 if (k * 5) % 9 < 5 else 1; x1, y1 = side * 3.35 - 2.45 + (k * 13 % 10) * .54, -1.05 + .42 * ((k // 5) % 5); e = f * f * (3 - 2 * f); token(g, x0 + (x1 - x0) * e, y0 + (y1 - y0) * e + 1.5 * math.sin(math.pi * e), .21, None, 1, .6)


_R = np.random.default_rng(2); _N = 230; _w = np.sqrt(_R.random(_N)); _x0 = 6.4 * (_R.random(_N) - .5) * 2 * (1 - .72 * _w); _y0 = -3.3 + 7.6 * _w * (1 - np.abs(_x0) / 7.2) * _R.random(_N) ** .5
_top = np.round(np.array([11, 9.6, 8.4, 7.2, 6., 5, 4, 3, 2.2, 1.6]) / 58 * _N).astype(int); _c = np.repeat(np.arange(10), _top)[:_N]; _c = np.pad(_c, (0, _N - len(_c)), constant_values=9); _k = np.array([np.sum(_c[:i] == _c[i]) for i in range(_N)]); _o = np.argsort(_R.random(_N)); _d = _R.random(_N) * .4
class Heap(Pic):
    """A heap of votes that sorts itself into a ranking."""
    base = dict(dim=.2, sort=0.)
    def draw(self, g, v, t):
        x1, y1 = -6.05 + _c * 1.345 + (_k % 3 - 1) * .41, -3.45 + (_k // 3) * .41; e = ease(0, .6, v["sort"] - _d); x, y = _x0[_o] + (x1 - _x0[_o]) * e, _y0[_o] + (y1 - _y0[_o]) * e + 1.1 * np.sin(np.pi * e)
        for i in np.argsort(-y): token(g, x[i], y[i] + .02 * math.sin(t * 2 + i), .205, mixc(C["amber"], C["copper"], .5 * (.5 + .5 * math.sin(i * 2.4))), 1, .35)


def pointer():
    """The hand that holds the vote, as a shape, so that it can lie above the cards."""
    skin, line = "#E9B384", "#5A3018"; f = VGroup(*[RoundedRectangle(width=.42, height=h, corner_radius=.2, stroke_color=line, stroke_width=4, fill_color=skin, fill_opacity=1).move_to([x, y, 0]) for x, y, h in ((0, 0, 1.9), (.38, -.45, 1.0), (.74, -.5, .95), (1.08, -.58, .8))]); palm = RoundedRectangle(width=1.5, height=1.25, corner_radius=.32, stroke_width=0, fill_color=skin, fill_opacity=1).move_to([.54, -1.15, 0]); th = RoundedRectangle(width=.42, height=1.15, corner_radius=.2, stroke_width=0, fill_color=skin, fill_opacity=1).rotate(.75).move_to([-.33, -.98, 0]); cuff = RoundedRectangle(width=1.36, height=.75, corner_radius=.1, stroke_width=0, fill_color="#A65C38", fill_opacity=1).move_to([.54, -1.98, 0]); vote = VGroup(Circle(.36, stroke_width=0, fill_color="#FFD089", fill_opacity=.35), Circle(.25, stroke_color="#B8693A", stroke_width=4, fill_color="#F6C67C", fill_opacity=1), Circle(.13, stroke_width=0, fill_color="#FFF0D0", fill_opacity=1)).move_to([0, 1.22, 0])
    return VGroup(th, f, palm, cuff, vote).scale(.80).set_z_index(9)


class TrainScene(Sc):
    sid, T = "s01", T
    def construct(self):
        self.at("station"); m = Desk(m=-180., clock=1.); q = plate(QUESTION, 0, 3.22, 34, INK); n, p = neat(), plain(); tg = tag(); self.play(m.come(.3), FadeIn(tg), run_time=.35)
        ask = [says(s, -6.6, y, 47, INK) for s, y in (("My train leaves at 9:40", 1.3), ("and takes 2 h 35 min.", .15), ("When do I arrive?", -1.4))]; self.play(m.to("m", -120), run_time=1.6); self.on("a1", "train", d=-.2); self.play(FadeIn(ask[0], shift=RIGHT * .2), run_time=.4); self.on("a1", "takes", d=-.2); self.play(FadeIn(ask[1], shift=RIGHT * .2), run_time=.4); self.on("a1", "minutes", d=0); self.play(FadeIn(ask[2], shift=RIGHT * .2), run_time=.4)
        self.on("a1", "two", d=-.4); self.play(*[FadeOut(o) for o in ask], m.to("clock", 0), run_time=.25); m.set(m=0.); self.play(FadeIn(q), FadeIn(n[0], shift=UP * .4), FadeIn(p[0], shift=UP * .4), run_time=.35); self.on("a1", "names", d=-.6); who = [label("?", x, -1.85, 240, c, "BOLD").set_z_index(5) for x, c in ((-3.45, JADE), (3.45, VIOLET))]; self.play(*[FadeIn(o, scale=1.3) for o in who], run_time=.35); self.wait(.2); self.play(*[bump(o, 1.12) for o in who], run_time=.8)
        self.on("a2", "goes", d=-.5); self.play(*[FadeOut(o) for o in who], run_time=.25)
        for l in n[1:]: self.play(FadeIn(l, shift=RIGHT * .15), run_time=.42)
        self.on("a2", "second", d=-.1); self.play(FadeIn(p[1], shift=RIGHT * .15), run_time=.5); self.on("a2", "which", d=-.1); h = pointer().move_to([.05, -2.85, 0]); self.play(FadeIn(h, shift=UP * .6), run_time=.45)
        for x in (.0, 1.5, .1, 1.3):
            if self.renderer.time < T["b1"] - .9: self.play(h.animate.move_to([x, -2.9 + .05 * abs(x), 0]), run_time=.95)
        # ---- the last step
        self.on("b1", "look", d=-.6); self.play(FadeOut(h), FadeOut(p), run_time=.25); s = plate("11:40", 3.55, -3.42, 48, INK); self.play(m.to("clock", 1), m.to("people", 0), FadeIn(s), run_time=.35)
        self.on("b1", "adds", d=-.3); f = SurroundingRectangle(n[4], color="#B8693A", buff=.10, corner_radius=.1, stroke_width=6).set_z_index(6); s2 = plate("11:40 + 35 minutes", 3.55, -3.42, 44, INK); self.play(Create(f), FadeOut(s), run_time=.25); self.play(FadeIn(s2), m.to("m", 25), run_time=self.left("b1", "gets", d=-.05), rate_func=linear)
        m.set(red=1.); r = pen_circle(n[4][-5:].get_center(), .68, .36).set_z_index(8); self.play(Create(r), run_time=.45); self.on("b1", "should", d=-.2); self.play(m.to("m", 35), run_time=self.left("b1", "quarter", d=-.15)); s3 = plate("12:15", 3.55, -3.42, 58, GOLD, GOLD); self.play(FadeOut(s2), run_time=.12); self.play(FadeIn(s3), run_time=.2)
        self.on("b1", "short", d=-.4); self.play(FadeOut(f), FadeOut(s3), m.to("clock", 0), run_time=.25); p = plain(); g_ = SurroundingRectangle(p[0][1], color=GOLD, buff=.03, corner_radius=.18, stroke_width=11).set_z_index(6); self.play(FadeIn(p), run_time=.3); self.play(Create(g_), run_time=.45)
        # ---- no key
        self.on("c1", "but", d=-.3); a = Notes(); W = [VGroup(*[label(s, x, 1.12 - .66 * k, 41, DARKINK) for k, s in enumerate(ls)]).set_z_index(4) for x, ls in zip(Notes.XS, (("a speech", "for my sister's", "wedding"), ("should I", "take", "the job?"), ("explain it", "to", "a child")))]; self.show(a, *W)
        self.on("c1", "answer", d=-.35); k = plate("answer key", 0, 3.18, 44, INK, BRASS); Q = [label("?", x, -2.62, 150, GOLD, "BOLD").set_z_index(6) for x in Notes.XS]; self.play(a.to("key", 1), FadeIn(k), run_time=.35); self.play(LaggedStart(*[FadeIn(o, scale=1.4) for o in Q], lag_ratio=.3), run_time=.6)
        self.on("c1", "all", 1, d=-.4); a = Ask(); self.show(a); self.play(a.to("go", 1), run_time=2.3, rate_func=linear); self.on("c1", "how", d=-.4); h = Heap(); self.show(h); self.on("c1", "that", 1, d=-.1); self.play(h.to("sort", 1), run_time=1.7, rate_func=linear)
        self.until(T["c1"] + 12.45); t = VGroup(label("Let Them Fight", 0, 2.15, 110, INK, "BOLD"), label("Ranking by Votes", .9, 1.05, 56, GOLD)).set_z_index(9); self.play(h.to("dim", .5), FadeIn(t, scale=1.06), run_time=.45); n = Three(drop=1.); self.hand(END, n, letters(n), tag())
