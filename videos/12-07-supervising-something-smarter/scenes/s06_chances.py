"""12.7, scene 6: Redwood's game of 2023 (Greenblatt et al.): 15% clean without the tortoise, 62% with it, and the viewer's own sum in between."""
from kit import *

T = dict(a1=0.5, b1=15.1, c1=32.2)
END = 46.0
MUSIC = [(0, .35), (12, .4), (16, .3), (28, .1), (32, .3), (38, .55), (43, .3)]
JARS = ((-4.45, 24, "#6E9A4A"), (0., 34, "#A8968A"), (4.45, 13, "#E2505E")); O_ = np.random.default_rng(5).permutation(71)
def seat(j, n): k = n % 5; return JARS[j][0] - 1.12 + .56 * k + .06 * np.sin(5 * n), -1.25 + .50 * (n // 5)
SEATS = [(j, *seat(j, n)) for j, (_, m, _) in enumerate(JARS) for n in range(m)]
def belt(m, c, hour, move, bad, mark=0., k=1.0):
    t = m.time; rect(c, 0, -1.62, 17, .34, "#6B4228"); rect(c, 0, -1.47, 17, .07, "#C48A55"); [disc(c, -8 + .8 * i, -1.86, .16, "#4B2F22") for i in range(21)]
    for i in range(12):
        x = (-9 + 1.75 * i + move) % 21 - 10.5; s = i in bad; slip(c, x, -.72, 1.45, 1.30, i + 130, 1, 0, code=True); s and (box(c, x, -.72, 1.45, 1.30, .02, "#E2505E", .30), line(c, [(x - .72, -.07), (x + .72, -.07), (x + .72, -1.37), (x - .72, -1.37), (x - .72, -.07)], .08, "#E23F50"))


class Chances(S):
    T, sid = T, "s06_chances"
    def construct(self):
        def work(m, c, v):
            t = m.time; view(m, c, "deck", 1); o = v["out"]; full(c, lerp(-3.6, -10, ease(0, 1, o)), -3.05, 1.18, t, 1 if o < .01 else -1, up=.4 + .4 * np.sin(1.5 * t) * (o < .01), step=9 * t * (o > .01)); belt(m, c, 1, v["mv"], (2, 7) if v["bad"] > .5 else ()); bell(c, 4.7, 2.0, 1.1, np.sin(16 * t) * v["ring"]); v["ring"] > .01 and ring(c, 4.7, 2.0, (t * 1.4) % 1, 2.2)
        def early(m, c, v):
            plan(m, c); g = v["g"]
            for i in range(60): x, y = -6.3 + .90 * (i % 15), 2.5 - 1.22 * (i // 15); slip(c, x, y, .74, .98, i + 200, 1, 0, code=True); i < 15 and (i + 1) / 16 < g and (disc(c, x, y, .36, "#FFFFFF"), disc(c, x, y, .30, "#6E9A55"), line(c, [(x - .15, y), (x - .03, y - .13), (x + .17, y + .14)], .08, "#FFFFFF"))
        def one(m, c, v):
            plan(m, c); ground(c)
            for x, p, g in ((-3.0, 15, v["a1"]), (3.0, 62, v["b1"])): pbar(c, x, 4.2 * p / 100 * ease(0, 1, g), 2.6, clip(g * 5), 4.2)
        def shell(m, c, v):
            t = m.time; view(m, c, "deck", 1); belt(m, c, 1, v["mv"], (1, 4, 8, 10)); tortoise(c, 1.2, -3.75, 1.30, t, -1, 2.0 * t * (1 - v["hide"]), look=.4); full(c, -4.9, -3.6, 1.12, t, 1, dip=v["hide"] * .9); v["hide"] > .01 and [oval(c, -3.5 + .5 * i, -.75 + .25 * np.sin(2 * i + 3 * t), .55, .45, "#7FA36B", .95 * v["hide"]) for i in range(4)]
        def jars(m, c, v):
            t = m.time; plan(m, c); s = ease(0, 1, v["sum"])
            for j, (x, n, col) in enumerate(JARS): a = 1 - v["fade"] * (j == 1); box(c, lerp(x, (-2.35, 0, 2.35)[j], s), .42, 3.5, 4.1, .3, "#FFFDF4", .75 * a, INKY, .06)
            for i, (j, x, y) in enumerate(SEATS):
                g = clip(v[f"j{j}"] * 1.8 - .8 * (i % 34) / 34); g > 0 and disc(c, x + (lerp(0, (2.1, 0, -2.1)[j], s)), lerp(4.6, y, g * g), .245, mix(JARS[j][2], "#FFFFFF", .22 * R_[i][0]), 1 - v["fade"] * (j == 1))
        def end(m, c, v):
            t = m.time; view(m, c, "water", 2); full(c, 3.9, -3.75, 1.30, t, -1, dip=.75 + .15 * np.sin(1.2 * t)); rock(c, 1.5 + .05 * np.sin(8 * t), -1.35, 1.45, .8, 3, True, 1, 1, 0, .12 * np.sin(3 * t)); [oval(c, 1.5 + .5 * np.cos(i * 1.1 + .4 * t), -1.35 + .35 * np.sin(i * 1.1 + .4 * t), .28, .2, "#7FA36B", .95) for i in range(6)]; tortoise(c, lerp(-9, -3.5, ease(0, 1, v["w"])), -3.7, 1.6, t, 1, 5 * v["w"], look=.4)
        P = Painted(work, mv=0., out=0., bad=0., ring=0.); P.v["mv"].add_updater(lambda q, dt: q.increment_value(.9 * dt)); self.add(P, P.v["mv"]); s = src("Greenblatt et al. 2023"); self.play(FadeIn(s), run_time=.3); self.on("a1", "small", d=-.1); a = plate("small programs", 1.1, 3.2, 48); self.play(FadeIn(a), run_time=.25); self.on("a1", "heron", d=-.4); self.out(a); b = plate("GPT-4", -.7, 3.2, 50); self.play(FadeIn(b), run_time=.25); self.on("a1", "faulty", d=-.3); P.set(bad=1.); self.wait(.2)
        self.on("a1", "caught", d=-.2); self.play(P.to("ring", 1), run_time=.2); self.on("a1", "out", d=-.2); self.out(b, t=.15); self.play(P.to("out", 1), run_time=.75); self.on("a1", "they", nth=2, d=-.1); E_ = Painted(early, g=0.); self.swap([P], [E_], t=.3); self.play(E_.to("g", 1), run_time=.7)
        self.on("a1", "whole", d=-.3); O = Painted(one, a1=0., b1=0.); h = note("the whole job stayed clean", 0, 3.05, 50); self.swap([E_], [O, h]); la = note2("all checks at", "the beginning", -3.0, -2.55, 34); self.play(O.to("a1", 1), FadeIn(la), run_time=.7); n = note("15%", -3.0, -.62, 66); self.play(FadeIn(n), run_time=.25)
        self.until(self.T["b1"] - .2); Q = Painted(shell, mv=0., hide=0.); Q.v["mv"].add_updater(lambda q, dt: q.increment_value(.9 * dt)); self.swap([O, h, la, n], [Q]); self.add(Q.v["mv"]); self.on("b1", "hide", d=-.4); self.play(Q.to("hide", 1), run_time=1.0); self.on("b1", "so", nth=2, d=-.2); J = Painted(jars, j0=0., j1=0., j2=0., fade=0., sum=0.); self.swap([Q], [J]); L, N = [], []
        for j, (w, txt) in enumerate((("caught", "caught"), ("harm", "did no harm"), ("through", "got through"))): self.on("b1", w, d=-.45); l, n = note(txt, JARS[j][0], -2.15, 40), note(str(JARS[j][1]), JARS[j][0], 2.98, 60); L += [l]; N += [n]; self.play(J.to(f"j{j}", 1), FadeIn(l), FadeIn(n, rate_func=squish_rate_func(smooth, .6, 1)), run_time=.8)
        self.on("b1", "tortoises" if any(clean(w) == "tortoises" for w, _ in HEARD[self.sid]["b1"]) else "chances", d=-.1); q = note("The tortoise's chances?", 0, -3.05, 50, "#A34F12"); self.play(FadeIn(q), run_time=.3)
        self.until(self.T["c1"] - .1); self.out(q); self.on("c1", "harmless", d=0); self.play(J.to("fade", 1), FadeOut(L[1]), FadeOut(N[1]), run_time=.7); self.on("c1", "24", d=-.8); mv = lambda k, dx: [L[k].animate.shift(RIGHT * dx), N[k].animate.shift(RIGHT * dx)]; self.play(J.to("sum", 1), *mv(0, 2.1), *mv(2, -2.1), run_time=.8); tg = tag("our rough sum"); self.on("c1", "about", d=0); r = note("about 2 in 3", 0, -3.05, 54, "#A34F12"); self.play(FadeIn(r), FadeIn(tg), run_time=.3)
        self.on("c1", "measured", d=-.4); O = Painted(one, a1=1., b1=0.); h = note("the whole job stayed clean", 0, 3.05, 50); la, lb = note2("all checks at", "the beginning", -3.0, -2.55, 34), note2("the tortoise", "chose the checks", 3.0, -2.55, 34); n = note("15%", -3.0, -.62, 66); self.swap([J, L[0], L[2], N[0], N[2], r, tg], [O, h, la, lb, n]); self.play(O.to("b1", 1), run_time=.7); n2 = note("62%", 3.0, -.02, 70); self.play(FadeIn(n2), run_time=.2)
        self.on("c1", "didnt", d=-.2); Z = Painted(end, w=0.); self.swap([O, h, la, lb, n, n2, s], [Z]); self.play(Z.to("w", 1), run_time=2.2); self.close(END)
