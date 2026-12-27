"""6.4, scene 7: ChatGPT, and who sits behind the camera."""
from kit import *

T = dict(a1=0.5, b1=17.8, c1=31.0, d1=46.5, e1=52.9)
END = 68.0
MUSIC = [(0, .5), (12, .6), (19, .35), (31, .2), (45, .1), (50, .5), (58, .65)]
def talk(m, c, v):
    """A chat window whose answer grows."""
    a, t = v["a"], m.time; x = v["x"]; n = v["rows"]; h = .55 + .36 * n; top = 1.85; glow(c, x, 0, 4, INK, .14 * a); box(c, x, .1, 5.4, 6.7, .3, "#1F2432", a, SOFT, .05); bubble(c, x + .75, 2.75, 3.3, .75, False, "#4A5268", a, 1); k = int(n); box(c, x - .15, top - h / 2, 4.6, h, .2, "#39435C", a)
    for i in range(int(np.ceil(n))): f = float(np.clip(n - i, 0, 1)); w = 4.0 * (.80 + .2 * np.sin(3.1 * i + 1)) * f; stroke(c, [(x - 2.12, top - .42 - .36 * i), (x - 2.12 + w, top - .42 - .36 * i)], .14, INK, .9 * a)
def back(m, c, v):
    """Along the rail, back to where it began."""
    a, t = v["a"], m.time; q = v["q"]; c.save(); c.translate(0, -2.45); c.scale(5.4, .92); disc(c, 0, 0, 1, "#1B2030", a); disc(c, 0, 0, .8, "#242B40", a); c.restore(); hopper(c, -2.4, -2.45, 1.05, t * .5, 1., a); c.save(); c.rectangle(.9, -2.75, 6, 4.9); c.clip(); S = Stage(c, View(0., at=(3.4, -1.55), zoom=.62), a * q); S.ball(BALL, RB, "#E9EDF7"); hand(S, fake(BALL, 1.55), .51, up=8.); S.paint(); c.restore()


B2 = 1.55
def last(m, c, v):
    """The hand and the ball once more. turn: a little, then on to a view that shows who stands behind the camera."""
    a, t, z = v["a"], m.time, v["wide"]
    V = View(v["turn"], aim2=mixed((0, 1.5, 4.7), (0, .9, 5.3), z), far=15.5 + 9.5 * z, side=88 - 26 * z, rise=9 + 13 * z, f=(15.5 + 3.5 * z) * (1 - .18 * sm(v["cam2"])), at=(0, -.40)); stage_floor(c, V, a, t); S = Stage(c, V, a); S.ball(BALL, RB, "#E9EDF7"); hand(S, fake(BALL, B2), .51); vis = ease(.25, .55, v["turn"])
    if vis > .01: camera(S, EYE, BALL, 1.15, vis); people(S, -2.6, 2.9, 11.3, 5, 1.9, vis, rows=2)
    if v["cam2"] > .01: k = sm(v["cam2"]); p = np.array([6.0 + 4 * (1 - k), 2.7, .4]); camera(S, p, (0, .7, .8), 1.15, k); people(S, 8.2, 9.2, .8, 2, 1.9, k, "#E8D9A0")
    S.paint(); corners(c, a * (1 - ease(.05, .12, v["turn"])))


def works(m, c, v):
    """All the machinery, and then only the ring."""
    a, t = v["a"], m.time; q = lambda k: a * v[f"p{k}"]; R = 2.55
    ink(c, GOLD, a); 
    for w, o in ((.42, .10), (.20, .25), (.08, 1.)): ink(c, GOLD, o * a * v["ring"]); c.set_line_width(w); c.new_sub_path(); c.arc(0, .15, R, 0, 7); c.stroke()
    for k in range(5): z = -t * (1.4 + 2.2 * v["fast"]) + k * 2 * np.pi / 5; light(c, R * np.cos(z), .15 + R * np.sin(z), .13, "#FFFBEA", a * v["ring"])
    judge(c, 4.75, .55 + 5 * (1 - v["p0"]), 3.4, t, 1., q(0)); 
    for i, x in enumerate((-5.6, -4.0)): y = .55 - 5 * (1 - v["p1"]); box(c, x, y, 1.35, 3.3, .1, "#262C3B", q(1), INK if i else SOFT, .05); [box(c, x, y - 1.2 + .6 * k, 1.05, .40, .05, mixed(rgb("#3A4358"), rgb(INK), .35 + .35 * np.sin(2 * t + k + 2 * i)), q(1)) for k in range(5)]
    if v["p2"] > .01: cord(c, (-3.3, -.6), (3.4, -.6), .25, q(2), .14, t); 
    for k in range(3): f = (t * .5 + k / 3) % 1; z = np.pi * f; coin(c, 3.1 * np.cos(z), 1.0 + 1.9 * np.sin(z), .27, q(0) * min(1, 6 * f, 6 * (1 - f)))


class Stands(Story):
    T, sid = T, "s07_stands"
    def construct(self):
        r, yr = self.rail(3); C = Painted(talk, a=0., x=0., rows=2.); C.set_z_index(-6); self.add(C); self.play(C.to("a", 1.), r.to("a", 0.), FadeOut(yr), run_time=.7); self.remove(r); self.w("a1", 1.6); hd = label("ChatGPT", -3.6, 2.9, 64, GOLD, "BOLD"); dt = label("November 2022", -3.6, 2.15, 36, SOFT, "BOLD"); self.play(C.to("x", 3.9), run_time=.7); self.go(FadeIn(hd), FadeIn(dt), t=.35)
        s1 = source("OpenAI, 30 November 2022"); pg = sheet(7.1, 4.0).move_to([-3.0, -.55, 0]); tx = typed(["“… the same methods as", "InstructGPT, but with slight", "differences in the data", "collection setup”"], -6.2, .70, 34, .80, PENCIL, "BOLD"); self.w("a1", 3.0); self.play(FadeIn(pg), FadeIn(s1), run_time=.4); self.w("a1", 4.4); self.play(LaggedStart(*[FadeIn(q) for q in tx], lag_ratio=.6), run_time=3.2); hl = highlight(VGroup(*tx[0][5:]), "#F2DE95", .95); self.add(hl, tx); self.play(swipe(hl), run_time=.5); self.add(tx)
        self.w("a1", 10.6); Rl = Rail(3.05, at=3., a=0.); y2 = Rl.years(0); G = Painted(back, a=0., q=0.); self.add(G, Rl); self.play(*[FadeOut(m) for m in (pg, tx, hl, hd, dt, C, s1)], Rl.to("a", 1.), G.to("a", 1.), FadeIn(y2), run_time=.6); self.play(Rl.to("at", 0.), run_time=1.9); self.w("a1", 14.7); self.play(G.to("q", 1.), run_time=.6)
        # ---- look
        self.w("b1", -.1); C = Painted(talk, a=0., x=3.9, rows=1.); C.set_z_index(-6); self.add(C); p2 = sheet(7.1, 5.2).move_to([-3.0, .1, 0]); lm = typed(["Limitations"], -6.2, 1.95, 40, 0, "#6A6458", "BOLD"); t2 = typed(["“… trainers prefer longer", "answers that look more", "comprehensive”"], -6.2, .70, 38, 1.0, PENCIL, "BOLD"); self.play(FadeOut(G), Rl.to("a", 0.), FadeOut(y2), C.to("a", 1.), FadeIn(p2), FadeIn(lm), FadeIn(s1), run_time=.5); self.remove(G, Rl)
        self.play(C.to("rows", 6.), run_time=self.rest("b1", 5.8), rate_func=linear); self.play(LaggedStart(*[FadeIn(q) for q in t2], lag_ratio=.6), C.to("rows", 12.), run_time=3.4, rate_func=linear); k0 = len("answersthat"); wd = VGroup(*t2[1][k0:k0 + 4]); h2 = highlight(wd, "#F2C94C", 1.); self.w("b1", 10.2); self.add(h2, t2); self.play(swipe(h2), run_time=.4); self.add(t2); self.w("b1", 11.7); self.play(wd.animate(rate_func=there_and_back).scale(1.2), run_time=.9)
        # ---- behind the camera
        self.w("c1", -.05); self.play(*[FadeOut(m) for m in (p2, lm, t2, h2, s1)], C.to("x", 0.), run_time=.6); tr = VGroup(*[label(s, x, y, 46, GOLD, "BOLD") for s, x, y in (("long", -4.8, 1.4), ("friendly", 4.9, .3), ("confident", -4.8, -.9))]); [(self.w("c1", t), self.go(FadeIn(q), t=.3)) for q, t in zip(tr, (2.9, 3.35, 4.0))]; L = Painted(last, a=0., turn=0., wide=0., cam2=0.); self.add(L); self.w("c1", 5.3); self.play(FadeOut(tr), C.to("a", 0.), L.to("a", 1.), run_time=.7); self.remove(C); tg = tag("our drawing"); self.go(FadeIn(tg), t=.3); an = label("the answer", 0, -3.05, 46, GOLD, "BOLD").set_z_index(6); self.w("c1", 8.2); self.go(FadeIn(an), t=.35)
        self.w("c1", 10.5); self.play(L.to("turn", .06), run_time=2.6); q = label("?", 3.6, .4, 190, GOLD, "BOLD").set_z_index(6); self.go(FadeIn(q), t=.4)
        self.w("d1", -.35); self.play(FadeOut(q), FadeOut(an), run_time=.35); L.set(wide=1.); self.play(L.to("turn", 1.), run_time=3.3); self.w("d1", 4.8); self.play(L.to("cam2", 1.), run_time=1.2)
        # ---- so much machinery
        self.w("e1", -.05); Q = Painted(works, a=0., ring=1., fast=0., p0=0., p1=0., p2=0.); self.add(Q); self.play(L.to("a", 0.), FadeOut(tg), Q.to("a", 1.), run_time=.5); self.remove(L); self.play(Q.to("p1", 1.), run_time=.6); self.w("e1", 1.9); self.play(Q.to("p0", 1.), run_time=.6); self.w("e1", 3.6); self.play(Q.to("p2", 1.), run_time=.5); self.w("e1", 4.6); self.play(Q.to("fast", .6), run_time=1.0)
        self.w("e1", 7.6); st = label("Stanford, 2023", 0, 3.25, 48, INK, "BOLD"); self.go(FadeIn(st), t=.35); self.w("e1", 9.3); self.play(Q.to("p0", 0.), run_time=.6); self.play(Q.to("p1", 0.), run_time=.6); self.w("e1", 11.4); self.play(Q.v["ring"].animate(rate_func=there_and_back).set_value(.25), run_time=1.0); lq = label("?", 0, .05, 150, GOLD, "BOLD"); self.go(FadeIn(lq), t=.35)
        self.w("e1", 13.1); e1 = VGroup(label("Next", 0, 1.0, 44, SOFT, "BOLD"), label("The Vanishing Constant", 0, -.35, 78, INK, "BOLD")).set_z_index(25); self.play(FadeOut(st), FadeOut(lq), Q.to("a", .0), FadeIn(e1), run_time=.5); self.finish(END, .5)
