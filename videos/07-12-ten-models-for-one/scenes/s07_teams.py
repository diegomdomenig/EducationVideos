"""7.12, scene 7: Samsung's draw, and the ten teams."""
from kit import *

T = dict(a1=0.4, b1=23.2, c1=37.8)
END = 49.0
MUSIC = [(0, .5), (10, .5), (17, .3), (24, .6), (34, .5), (40, .5), (47, .4)]
FIVE = [(-1.1, 1.0), (1.1, 1.0), (0, 1.9), (-1.1, 2.9), (1.1, 2.9)]


def draw(m, c, v):
    """Left: one sheet with five peaks. Right: five sheets, and one that learns from them."""
    a = v["a"]; t = .5 * m.time; up = v["up"]; b = v["bars"]
    if b < .99:
        q = a * (1 - b); swatch(m, c, -3.6, .15, 6.2, [(x, y, 1.15 * up, .5) for x, y in FIVE], 1., q, 1.0, .9, t=t); u, w = v["ring"], v["mid"]
        for i, (x, y) in enumerate(((1.75, 1.75), (5.7, 1.75), (1.55, -1.35), (5.9, -1.35), (3.72, 2.35))): swatch(m, c, x, y, 2.35, [(0, 1.9, 1.7 * up, .75)], i + 2., q * u, 1.0, .9, t=t + i)
        swatch(m, c, 3.72, -.05, 3.3, [(x, y, 1.1 * w, .5) for x, y in FIVE], 7., q * u, 1.0, .8, t=t)
        for p, r in FIVE: x, y = on_swatch(-3.6, .15, 6.2, p, r, 1.15 * up); beam(c, x, y, .7 * v["hands"] * q, .45, 3.3)
    if b > .01:
        for y, l, g, k in ((1.75, .612, .616, "s"), (-1.75, .583, 1., "t")):
            for dy, w in ((.48, l), (-.48, g)): W = 9.2 * w * v[k]; W > .02 and box(c, -2.6 + W / 2, y + dy, W, .78, .08, INK if not (k == "t" and dy > 0) else GOLD, a * b)


def group(c, x, y, s, a, hot=0., bad=0.):
    for d in (-.52, 0, .52): person(c, x + d * s, y - (.10 * s if d == 0 else 0), .85 * s, WRONG if bad > .5 else GOLD if hot > .5 else "#9AA6C0", a)
def teams(m, c, v):
    """one: all share one sheet, and it tears. sep: everyone has their own; number 0 tears and is pulled up again."""
    a = v["a"]; t = m.time; k = sm(v["sep"]); tear = v["tear"]; o = a * (1 - k)
    if o > .01:
        swatch(m, c, 0, .30, 9.6, [(p / 1.75, .7 + q * .45, h * .55 * v["h"], .42) for (p, q, h) in ((-3, 1.6, 1.5), (-.9, 1.3, 1.3), (1.2, 1.6, 1.5), (3.1, 1.4, 1.3), (-2.4, 4.0, 1.6), (0, 4.3, 1.6), (2.5, 4.0, 1.6))], 4., o, 1. - .55 * tear, .9 + .8 * tear, t=.6 * t, crumple=1.5 * tear)
        if tear > .01: P_ = [(-1.2 + 2.6 * q + .28 * (-1) ** i, 1.7 - 3.0 * q) for i, q in enumerate(np.linspace(0, tear, 9))]; stroke(c, P_, .26, "#0A0C12", o); stroke(c, P_, .07, WRONG, o)
        for i in range(8): group(c, -5.95 + 1.7 * i, -3.25, 1.05, o, 0., tear)
    if k > .01:
        for i, (x, y) in enumerate(RING):
            bad = v["one"] if i == 0 else 0.; h = v["again"] if i == 0 and v["one"] > .5 else 1.; swatch(m, c, x, y + .20, 3.0, [(0, 1.9, 1.7 * h, .75)], 1.7 * i, a * k, .95 - .45 * bad * (1 - v["again"]), .9 + .8 * bad * (1 - v["again"]), t=.5 * t + i, crumple=1.4 * bad * (1 - v["again"])); group(c, x, y - 1.18, .72, a * k, 0., bad * (1 - v["again"]) > .5)
        if v["mid"] > .01: swatch(m, c, 0, 0, 5.2, [(p / 3.3, .5 + q * .48, h * .42, .32) for p, q, h in ((-3.3, 1.7, 1.3), (.2, 1.5, 1.2), (3.5, 1.9, 1.4), (-2.0, 3.7, 1.4), (1.5, 3.6, 1.4), (4.6, 3.9, 1.4), (-4.6, 4.2, 1.4), (-1.6, 6.2, 1.7), (2.2, 6.2, 1.6))], 3., a * v["mid"], 1., .7, t=.5 * t)


class Teams(VoiceScene):
    T, sid = T, "s07_teams"
    def construct(self):
        D = Painted(draw, a=1., up=0., ring=0., mid=0., bars=0., s=0., t=0., hands=0.); so = source("Wang et al. 2026, Samsung Research"); tg = tag("sheets: illustration"); self.play(FadeIn(D), FadeIn(so), FadeIn(tg), run_time=.4); self.play(D.to("ring", 1.), run_time=.6); q_ = big("better?", 0, 3.4, 66, GOLD); self.on("a1", "better", d=-.2); self.go(FadeIn(q_), t=.3)
        self.on("a1", "five", d=-.3); h5 = [sign("5 subjects, mixed", -3.6, -3.05, 44), sign("5 experts, merged", 3.72, -3.05, 44)]; self.play(FadeOut(q_), D.to("up", 1.), D.to("hands", 1.), FadeIn(h5[0]), FadeIn(h5[1]), run_time=1.0); self.on("a1", "hardly", d=-.1); self.play(D.to("mid", 1.), run_time=1.3)
        self.on("a1", "mixing", d=-.2); H_ = [label(s, -6.6, y, 38, INK, "BOLD") for s, y in (("mixed", 2.10), ("merged", 1.14), ("mixed", -1.40), ("merged", -2.36))]; [q.shift(RIGHT * (-2.85 - q.get_right()[0])) for q in H_]; hd = [label(s, 0, y, 40, SOFT) for s, y in (("average score", 3.0), ("computing time", -.50))]; [q.shift(RIGHT * (-2.6 - q.get_left()[0])) for q in hd]
        self.play(D.to("bars", 1.), FadeOut(h5[0]), FadeOut(h5[1]), FadeOut(tg), *[FadeIn(q) for q in (*H_[:2], hd[0])], run_time=.4); self.play(D.to("s", 1.), run_time=.7); n = [big("61.2", 2.15, 2.23, 50, BG), big("61.6", 2.15, 1.27, 50, BG)]; self.go(*[FadeIn(q) for q in n], t=.25); self.on("a1", "58", d=-.7); self.play(D.to("t", 1.), *[FadeIn(q) for q in (*H_[2:], hd[1])], run_time=.7); n += [big("58", 2.0, -1.27, 50, BG), big("100", 5.7, -2.23, 50, BG)]; self.go(*[FadeIn(q) for q in n[2:]], t=.25)
        self.on("a1", "small", 1, d=-.3); K = [VGroup(RoundedRectangle(width=6.2, height=3.4, corner_radius=.25, stroke_color=EDGE, stroke_width=4, fill_color="#1C2130", fill_opacity=1).move_to([x, .9, 0]), big(a, x, 1.75, 54), big(b, x, .35, 56, col)).set_z_index(12) for x, a, b, col in ((-3.4, "Xiaomi’s test", "merging wins", GOLD), (3.4, "Samsung’s test", "about even", INK))]; self.play(*[FadeOut(q) for q in (D, *H_, *hd, *n, so)], *[FadeIn(k) for k in K], run_time=.4); self.remove(D); self.on("a1", "havent", d=-.2); bg = VGroup(RoundedRectangle(width=13.0, height=1.9, corner_radius=.25, stroke_color=EDGE, stroke_width=4, fill_color="#12141C", fill_opacity=1).move_to([0, -2.2, 0]), big("at the size of the big labs’ models: ?", 0, -2.2, 50)).set_z_index(12); self.go(FadeIn(bg), t=.4); self.on("a1", "size", d=0); self.play(bg.animate(rate_func=there_and_back).scale(1.04), run_time=1.0)
        # ---- people
        self.until(self.T["b1"] - .1); G = Painted(teams, a=1., h=.2, tear=0., sep=0., one=0., again=0., mid=0.); tg = tag(); self.play(*[FadeOut(q) for q in (*K, bg)], FadeIn(G), FadeIn(tg), run_time=.4); self.play(G.to("h", 1.), run_time=self.left("b1", "teams", d=.2)); hs = sign("one shared run", 0, 3.4, 54); self.on("b1", "share", d=-.1); self.go(FadeIn(hs), t=.3); self.on("b1", "wrong", d=-.3); self.play(G.to("tear", 1.), run_time=.6); self.on("b1", "back", d=-.2); st = sign("everybody starts again", 0, 3.4, 54, PINK, WRONG); self.play(G.to("h", .05), FadeOut(hs), FadeIn(st), run_time=.7)
        self.on("b1", "separate", d=-.3); self.play(G.to("sep", 1.), FadeOut(st), run_time=.9); self.play(G.to("one", 1.), run_time=.35); ma = sign("only the maths team", 0, .1, 54, GOLD, GOLD); self.on("b1", "only", d=-.1); self.go(FadeIn(ma), t=.3); self.on("b1", "start", 1, d=-.2); self.play(G.to("again", 1.), run_time=1.2)
        # ---- the reason in print
        self.on("c1", "microsoft", d=-.3); qu = VGroup(sheet(12.6, 3.5), typed(["“To enable parallel development, we train", "three domain-specific specialist models”"], 0, 0, 41, .85, PENCIL, "BOLD")); qu[1].move_to(qu[0]).shift(UP * .1); qu.move_to([0, .25, 0]).set_z_index(18); s2 = source("Microsoft AI 2026, MAI-Thinking-1, p. 30"); self.play(FadeOut(ma), FadeIn(qu, shift=UP * .3), FadeIn(s2), run_time=.45)
        self.on("c1", "so", 1, d=-.1); self.play(FadeOut(qu), FadeOut(s2), G.to("mid", 1.), run_time=.6); self.on("c1", "people", d=-.4); pe = sign("how people like to work", 0, -1.40, 46, GOLD, GOLD); self.go(FadeIn(pe), t=.35); self.finish(END)
