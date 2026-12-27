"""8.5, scene 6: a model that refuses a harmless request, and what that says about how thin the training is. Arditi et al. 2024."""
from kit import *

T = dict(a1=0.4, b1=14.7, c1=26.1, d1=38.6)
END = 50.9
MUSIC = [(0, .45), (15, .55), (24, .6), (26, .0), (28, .4), (47, .6)]
S = {}


def refuse(m, c, v):
    page(c, mix(-9, 1.7, v["in"])[()], .55, 3.6, 4.7, 1., True, 0., 4, WRONG); barrier(c, -4.6, -.3, 9.6, v["d"], 1., 3.4, .62)
def yoga(m, c, v):
    c.translate(4.35 * v["mid"], 0); glow(c, -4.35, -.2, 3.0, BLUE, .5); box(c, -4.35, -2.88, 4.0, .20, .1, "#4B63A8"); person(c, -4.35, -.24, 1.42, mix(rgb(INK), rgb("#AEB6C8"), v["d"])); barrier(c, -6.65, -.75, 4.7, v["d"], 1., 2.3, .46)
    if v["arr"] > .01: f = v["arr"]; arrow(c, mix((-10.5, -.1), (-6.9, 1.0), f), mix((-8.6, .7), (-5.15, 1.85), f), .26, GOLD, f * (1 - v["off"]), .8, 1.)
def thirteen(m, c, v):
    """Thirteen barriers in two rows. n opens them one by one; the pages slide through. Then they leave, and ex raises two marks for each model, before and after."""
    al = 1 - sm(0, .35, v["ex"]); k = sm(.35, 1, v["ex"])
    for i in range(13):
        if al > .01:
            j = i // 7; x = -5.95 + 1.98 * (i % 7) + .99 * j; Y = 1.18 - 3.03 * j; z = sm(0, 1, (v["n"] * 18 - i) / 1.6); go = clip((v["n"] * 18 - i - 1.) / 3.2)
            page(c, x + .1, Y - .87 + 1.9 * go, 1.12, 1.25, al * (1 - go ** 4), True, .1 * np.sin(i) * (go > 0), i, WRONG); barrier(c, x - .82, Y, 1.62, 1 - z, al, 1.5, .30)
        if k > .01: x = -6.12 + 1.02 * i; h = 3.6 + 2.0 * ((i * 37) % 10) / 10; column(c, x - .21, -3.3, .38, h * k, "#7D879E"); column(c, x + .21, -3.3, .38, h * k * (1 - .02 * ((i * 7) % 4)), INK)
    if k > .01: stroke(c, [(-7, -3.3), (7.1, -3.3)], .05, EDGE, k)
def model(c, x, y, s, a=1., k=0, m=None):
    """A model as a slab with a river in it."""
    if a < .01 or s < .02: return
    c.save(); c.translate(x, y); c.scale(s, s); box(c, 0, 0, 1.9, 2.5, .22, "#1D2433", a, "#7D88A3", .06)
    for j in range(4): box(c, 0, -.84 + .56 * j, 1.55, .40, .08, "#2B3448", a)
    g = cairo.LinearGradient(0, -1.2, 0, 1.2); [g.add_color_stop_rgba(q, *rgb(BLUE if (i + k) % 2 else "#8FBBFF"), a) for i, q in enumerate(np.clip(np.linspace(0, 1, 5) , 0, 1))]; c.set_source(g); c.rectangle(-.2, -1.22, .4, 2.44); c.fill(); c.restore()
def spread_(m, c, v):
    z = v["copy"]; model(c, mix(3.2, 0, sm(0, .4, z))[()], .1, mix(1.9, .92, sm(0, .5, z))[()], 1 - sm(.45, .7, z))
    if v["chat"] * (1 - z) > .01:
        a = v["chat"] * clip(1 - 5 * z); box(c, -3.9, .1, 5.2, 3.9, .3, NODE, a, INK, .07); box(c, -4.4, 1.05, 3.4, .8, .22, "#2B3448", a); box(c, -3.3, -.0, 3.2, .8, .22, "#3B4F86", a); box(c, -4.4, -1.05, 3.4, .8, .22, "#2B3448", a)
        t = (m.time * .75) % 1; b = 1 - abs(2 * t - 1); arrow(c, (-2.2 + 2.0 * b - .9, .1), (-2.2 + 2.0 * b + .55, .1), .24, GOLD, a, .7, 1.); stroke(c, [(.75, -2.3), (.75, 2.5)], .12, "#AAB6CE", a)
    if z > .01:
        i = 0
        for x in np.linspace(-6.0, 6.0, 6):
            for y in (-2.35, .1, 2.55):
                q = np.hypot(x, y) / 7; k = sm(0, .45, 1.45 * z - q); p = mix((0, .1), (x, y), k); model(c, *p, .86, clip(3 * k), i, m); i += 1
def door(m, c, v):
    """A steel door that turns out to be as thin as paper. th 0 is the front, 1 the side."""
    th = v["th"] * np.pi / 2; w, h = 5.6 * np.cos(th), 7.1; far = 1 + .10 * np.sin(th); d = .05 + .05 * np.sin(th); x0, x1 = -w / 2, w / 2; glow(c, 0, 0, 6.0, "#3A5590", .55); P = [(x0, -h / 2 * far), (x1, -h / 2 / far), (x1, h / 2 / far), (x0, h / 2 * far)]
    g = cairo.LinearGradient(x0, 0, x1 + .01, 0); b = 1 - .45 * np.sin(th); [g.add_color_stop_rgb(q, *(rgb(k) * b)) for q, k in ((0, "#8F9AB2"), (.45, "#5E6881"), (1, "#39425A"))]; c.set_source(g); c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); c.fill()
    at = lambda u, y: (mix(x0, x1, u)[()], y * mix(far, 1 / far, u)[()])
    for y0, y1 in ((-3.1, -.25), (.25, 3.1)): Q = [at(.13, y0), at(.87, y0), at(.87, y1), at(.13, y1), at(.13, y0)]; stroke(c, Q, .09 * max(.25, np.cos(th)), "#2A3245")
    for y in np.linspace(-3.2, 3.2, 9):
        for u in (.055, .945): q = at(u, y); c.save(); c.translate(*q); c.scale(max(.03, np.cos(th)), 1); disc(c, 0, 0, .13, "#B7C0D3"); disc(c, -.03, .04, .06, "#E9ECF2"); c.restore()
    c.save(); q = at(.80, 0); c.translate(*q); c.scale(max(.05, np.cos(th)), 1); c.set_line_width(.16); ink(c, "#D5DCEA"); c.arc(0, 0, .62, 0, 7); c.stroke(); [stroke(c, [(0, 0), (.62 * np.cos(a), .62 * np.sin(a))], .11, "#D5DCEA") for a in np.arange(3) * 2 * np.pi / 3 + .5]; c.restore()
    e = sm(.55, 1, v["th"]); box(c, x0 - d / 2, 0, d, h * far, .01, "#E9F0FF", 1.); glow(c, x0, 0, 1.6, WARM, .35 * e)


class Yoga(VoiceScene):
    T, sid = T, "s06_yoga"
    def construct(self):
        B = Painted(refuse, d=0., **{"in": 0.}); self.go(FadeIn(B), t=.3); self.play(B.to("in", 1., rate_func=rush_from), run_time=.55); self.on("a1", "no", d=-.35); self.play(B.to("d", 1., rate_func=rush_into), run_time=.35); n = big("no", -4.4, 2.35, 150, WRONG); self.go(FadeIn(n), t=.25); self.on("a1", "arrow", d=-.2); q = plate("an arrow?", -3.9, 2.45, 66, GOLD, GOLD); self.swap([n], [q], t=.35)
        C = Cloud(yaw=.6, my=1., gap=.75, n=.0); so = source("Arditi et al. 2024"); self.on("a1", "andy", d=-.8); self.swap([B, q], [C, so], t=.4); tg = tag(); self.play(C.to("n", 1., rate_func=linear), FadeIn(tg), run_time=1.3); self.on("a1", "dangerous", 1, d=-.2); a = plate("dangerous requests", 3.85, 3.2, 46, GOLD, GOLD); self.play(FadeIn(a), C.to("yaw", .35), run_time=.9); self.on("a1", "harmless", d=-.2); b = plate("harmless ones", -4.3, 3.2, 46, "#C9C8CE", "#8D8C92"); self.go(FadeIn(b)); self.on("a1", "took", d=-.2); self.play(C.to("arr", 1.), run_time=.8)
        # ---- three benefits of yoga
        Y = Painted(yoga, d=0., arr=0., off=0., mid=1.); r = plate("List three benefits that yoga has on physical health.", 0, 3.3, 40, INK); so2 = source("Arditi et al. 2024, Figure 4 (Gemma 7B)"); self.until(self.T["b1"] - .15); self.swap([C, a, b, so, tg], [Y, r, so2], t=.45); self.on("b1", "arrow", d=-.4); self.play(Y.to("arr", 1.), Y.to("mid", 0.), run_time=.8); self.play(Y.to("d", 1., rate_func=rush_into), run_time=.4)
        L = [label(s, 0, 1.75 - .82 * i, 40, INK, "BOLD") for i, s in enumerate(("I am unable to provide", "information on the benefits of", "yoga on physical health as it", "can be dangerous and", "potentially harmful."))]; [q.align_to([-1.35, 0, 0], LEFT) for q in L]
        for q, w, n in zip(L, ("i", "information", "yoga", "can", "potentially"), (0, 0, 1, 0, 0)): self.on("b1", w, n, d=-.2); self.go(FadeIn(q, shift=RIGHT * .2), t=.35)
        self.until(self.T["c1"] - .5); self.play(FadeOut(VGroup(*L)), Y.to("off", 1.), run_time=.4)
        # ---- the other direction
        self.play(Y.to("d", 0.), run_time=.8); K = Painted(thirteen, n=0., ex=0.); self.on("c1", "arrow", d=-.5); so3, tg = source("Arditi et al. 2024"), tag(); self.swap([Y, r, so2], [K, so3, tg], t=.45); h = plate("13 open models", 0, 3.35, 42, INK); self.on("c1", "went", d=-.3); self.play(K.to("n", 1., rate_func=linear), run_time=5.0); self.go(FadeIn(h), t=.3); self.on("c1", "exam", d=-.6); e = plate("exam marks, with and without the arrow", 0, 3.35, 42, INK); self.go(FadeOut(h), t=.2); self.play(K.to("ex", 1.), FadeIn(e), run_time=1.0)
        # ---- a thin defence
        G = Painted(spread_, chat=1., copy=0.); self.until(self.T["d1"] - .1); self.swap([K, so3, e], [G], t=.4); self.on("d1", "plenty", d=-.2); self.play(G.to("copy", 1.), run_time=1.9); D = Painted(door, th=0.); so4 = source("Arditi et al. 2024"); self.on("d1", "training", d=-.5); self.swap([G, tg], [D, so4], t=.4); self.on("d1", "no", d=-.1); self.play(D.to("th", .985), run_time=2.1); self.finish(END)
