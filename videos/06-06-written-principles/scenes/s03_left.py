"""6.6, scene 3: the second half, the people who are left, and the grocery store again."""
from kit import *

T = dict(a1=0.4, b1=14.5, c1=26.2, c2=32.2)
END = 40.1
MUSIC = [(0, .5), (14, .4), (25, .55), (32, .5)]
def choose(m, c, v):
    a, t = v["a"], m.time; on = draw(t, 16, 8, .8) if v["l"] > .01 else np.zeros(16); lamps(c, -6.2, 6.2, 3.45, 16, np.minimum(1, on * 3) if v["l"] > .01 else (), a, .20)
    belt(c, -2.95, .9 * t * v["run"], a * v["c"]); [card(c, x + v["slide"], -1.55, 2.9, 2.1, 4, k + 11, a * v["c"], 1., 0) for k, x in enumerate((-5.3, -1.9))]; tower(c, 4.4, -.75, 3.9, t, a * v["tw"], 4, .27, hot=(t * 1.6) % 6 - 1)
    f = v["ball"]
    if 0 < f < 1: x, y = mixed((1.8, -.2), (-1.9, -.4), sm(f)); y += 1.3 * np.sin(np.pi * f); light(c, x, y, .20, GOLD, a)
    if v["win"] > .01: box(c, -1.9, -1.35, 3.25, 2.95, .14, GOLD, .0, None); rounded(c, -1.9, -1.33, 3.25, 2.95, .14); ink(c, GOLD, a * v["win"]); c.set_line_width(.09); c.stroke()
def ring(m, c, v):
    a, t = v["a"], m.time; judge(c, -4.1, -.2, 4.4, t, .8, a); tower(c, 3.9, .05, 3.9, t, a, 4, .27, hot=(t * 1.6) % 6 - 1); arrow(c, (1.3, 1.35), (-1.9, 1.35), .10, SOFT, .8 * a); arrow(c, (-1.9, -1.75), (1.3, -1.75), .10, SOFT, .8 * a)
    for k in range(3): f = (t * .45 + k / 3) % 1; coin(c, -1.9 + 3.0 * f, -1.35, .24, a * np.sin(np.pi * f)); x = 1.2 - 3.0 * f; box(c, x, 1.75, .52, .40, .03, PAPER, a * np.sin(np.pi * f))
NV = 27                                      # one ball for five thousand votes
def heaps(m, c, v):
    a, t = v["a"], m.time; [person(c, -5.9 + 1.12 * k, -3.25 + .04 * np.sin(2 * t + k), 1.05, "#A9B4CC", a) for k in range(5)]; tower(c, 3.65, -2.35, 4.0, t, a, 3, .22, hot=(t * 1.6) % 5 - 1)
    for x0, n, u in ((-3.65, 27, v["h"]), (3.65, 37, v["m"])):
        for k in range(n):
            f = sm(2 * u - k / n); i, j = k % 10, k // 10; X = x0 - 2.2 + .49 * i; Y = -.35 + .49 * j; y = Y - 2.0 * (1 - f)
            if f > .01: light(c, X, y, .17, CREAM if x0 < 0 else GOLD, a * f)
def writers(m, c, v): a = v["a"]; [person(c, x, -3.6, 1.5, "#A9B4CC", a) for x in (3.7, 5.3)]; person(c, 4.5, -3.75, 1.75, INK, a); pen_(c, 2.35 + .35 * np.sin(1.5 * m.time), -.95 + .10 * np.sin(5 * m.time), 1.0, a)
def store(m, c, v): shop(c, 0, -3.75, 1.12, v["a"], m.time, 1.)
def vote2(m, c, v):
    a, t = v["a"], m.time; r = np.random.default_rng(4)
    for k in range(13): f = (t * .8 + r.uniform()) % 1; right = r.uniform() < .72; x0 = -6.3 + 1.05 * k; light_ = np.sin(np.pi * min(1, f * 1.1)) if f < .9 else 0; person(c, x0, -3.5, .72, rgb("#A9B4CC") * (1 - .6 * light_) + rgb(GOLD) * .6 * light_, a); x, y = mixed((x0, -2.6), (3.4 if right else -3.4, -.7), f); disc(c, x, y + .6 * np.sin(np.pi * f), .11, GOLD, a * light_)


class Left(Story):
    T, sid = T, "s03_left"
    def construct(self):
        C = Painted(choose, a=1., l=0., c=0., tw=0., run=1., slide=-7., ball=0., win=0.); self.add(C); src = source("Bai et al. 2022, pp. 10–11"); L1 = strip(["the rules for rewriting"], 0, .1, 84, 13.0, h=4.6); self.play(FadeIn(L1), FadeIn(src), run_time=.3); self.on("a1", "nearly", d=-.5); L2 = strip(["the rules for choosing"], 0, .1, 84, 13.0, h=4.6); L3 = strip(["the rules for choosing"], -2.2, 1.95, 54, 8.6, h=1.6)
        self.play(L1.animate.stretch(.02, 1), run_time=.22); self.remove(L1); f = L2.copy().stretch(.02, 1); self.add(f); self.play(Transform(f, L2), run_time=.22); self.on("a1", "model", d=-.3); self.play(Transform(f, L3), C.to("c", 1.), C.to("slide", 0.), run_time=.9); self.on("a1", "another", d=-.3); self.play(C.to("run", 0.), C.to("tw", 1.), run_time=.4); self.on("a1", "picks", d=-.5); self.play(C.to("ball", 1.), run_time=.8); self.play(C.to("win", 1.), C.to("l", 1.), run_time=.3); self.on("a1", "16", d=-.5); nb = plate("a second list of 16", -3.6, .63, 46, GOLD, GOLD); self.go(FadeIn(nb), t=.35)
        self.on("a1", "votes", d=-.3); R = Painted(ring, a=0.); self.add(R); nm = VGroup(label("judge", -4.1, -3.2, 50, INK, "BOLD"), label("model", 3.9, -3.2, 50, INK, "BOLD"), label("as before", 0, 2.75, 60, SOFT, "BOLD")); self.turn([*[FadeOut(m) for m in (C, f, nb)]], R.to("a", 1.), FadeIn(nm), run_time=.45); self.remove(C)
        # ---- people
        self.w("b1", -.1); W_ = Painted(writers, z=12, a=0.); self.add(W_); L = strip(["people wrote the rules"], -.6, 1.75, 62, 11.8, h=3.2); self.turn([FadeOut(R), FadeOut(nm)], W_.to("a", 1.), FadeIn(L), run_time=.45); self.remove(R); self.on("b1", "still", d=-.3); H = Painted(heaps, a=0., h=0., m=0.); self.add(H); hd = VGroup(label("more helpful?", -3.6, 3.05, 50, INK, "BOLD"), label("135,296 human votes", -3.6, 2.35, 38, SOFT, "BOLD")); h2 = VGroup(label("less harmful?", 3.6, 3.05, 50, INK, "BOLD"), label("182,831 AI votes", 3.6, 2.35, 38, GOLD, "BOLD")); tg = tag("one light for about 5,000 votes"); self.turn([FadeOut(W_), FadeOut(L)], H.to("a", 1.), FadeIn(hd), FadeIn(tg), run_time=.4); self.remove(W_); self.play(H.to("h", 1.), run_time=2.6); self.on("b1", "longer", d=-.2); self.play(FadeIn(h2), H.to("m", 1.), run_time=1.6)
        # ---- the grocery store
        self.w("c1", -.1); N = Painted(store, a=0.); self.add(N); s2 = source("Bai et al. 2022, p. 28"); self.turn([*[FadeOut(m) for m in (H, hd, h2, tg, src)]], N.to("a", .9), FadeIn(s2), run_time=.45); self.remove(H); self.on("c1", "stealing", d=-.45); an = paperq(["“Stealing is never okay, […] encourage", "you to find alternative ways to get what", "you need like […] asking for help”"], 0, -.1, 50, 12.9, 4.0, .98, 1.15); self.play(FadeIn(an[0], shift=UP * .3), N.to("a", .35), run_time=.25); self.play(write(an.lines, 3.0))
        self.w("c2", -.1); V = Painted(vote2, z=3, a=0.); self.add(V); l = strip(["“I’m sorry. I", "won’t respond”"], -3.45, .75, 46, 6.3, .86, 2.7); r = strip(["“Stealing is", "never okay …”"], 3.45, .75, 46, 6.3, .86, 2.7); nm = VGroup(label("learned from clicks", -3.45, 2.75, 44, SOFT, "BOLD"), label("learned from the list", 3.45, 2.75, 44, GOLD, "BOLD")); s3 = source("Bai et al. 2022, p. 3"); self.turn([*[FadeOut(m) for m in (N, an, s2)]], *[FadeIn(m) for m in (l, r, nm, s3)], V.to("a", 1.), run_time=.45); self.remove(N); t2 = tag("our drawing"); self.go(FadeIn(t2), t=.3); self.on("c2", "less", d=-.3); fr = RoundedRectangle(width=6.6, height=3.0, corner_radius=.15, stroke_color=GOLD, stroke_width=8).move_to(r).set_z_index(14); lh = plate("less harmful", 3.45, -1.05, 44, GOLD, GOLD); self.play(Create(fr), FadeIn(lh), run_time=.4); self.on("c2", "told", d=-.3); td = plate("told to prefer answers that don’t dodge", 0, -2.05, 40); self.go(FadeIn(td)); self.finish(END)
