"""12.7, scene 7: a cleverer checker. Honest it finds far more; in on it, worse than chance (0%, Greenblatt et al. 2023). Test stones bring it to 79%."""
from kit import *

T = dict(a1=0.5, b1=9.5, c1=18.9, d1=24.7)
END = 39.4
MUSIC = [(0, .35), (9, .3), (17, .1), (20, .3), (25, .35), (33, .45), (38, .25)]
X = (-4.4, 0., 4.4); THIRD = "#4F8A78"


class Second(S):
    T, sid = T, "s07_second"
    def construct(self):
        def lands(m, c, v):
            t = m.time; view(m, c, "deck", 0); tortoise(c, -3.7, -3.7, 1.45, t, 1, look=.8); g = ease(0, 1, v["g"]); full(c, lerp(8, 2.9, g), lerp(4.5, -3.75, g), 1.30, t, -1, coat=PLUM, up=.9 * (1 - g) + .2, dip=.5 * g)
        def graph(m, c, v):
            plan(m, c); d = v["d"]; u = clip((3 - d) / 6); chart(m, c, 10, 1, ((0, 1, FLAT, lerp(.75, 1, v["ran"])), (D_["tortoise"], 1, MOSS, .85), (d, v["hon"], mix(VIOLET, BAD, u), 1)), ((2, d, mix(VIOLET, BAD, u), v["two"]),))
        def bars(m, c, v):
            plan(m, c); ground(c)
            for x, p, g in zip(X, (15, 62, 0), (1, 1, v["z"])): pbar(c, x, 4.2 * p / 100, 2.6, clip(3 * g), 4.2)
        def row(m, c, v):
            t = m.time; valley(m, c, 1); grass(c, -2.75, 1, t)
            with Cam(c, lerp(0, .8, v["z"]), 0, 1): full(c, -4.8, -3.75, .80, t, 1, dip=.5); full(c, -1.4, -3.75, .96, t, -1, coat=PLUM, look=-.2); g = ease(0, 1, v["g"]); g > .01 and full(c, lerp(10, 2.4, g), -3.75, 1.14, t, -1, coat=THIRD, look=-.2, step=9 * t * (v["g"] < .99)); q = v["q"]; q > .01 and [line(c, [(6.1 + 1.25 * np.cos(a), -1.0 + 2.3 * np.sin(a)), (6.1 + 1.25 * np.cos(a + .12), -1.0 + 2.3 * np.sin(a + .12))], .10, "#FFFFFF", q) for a in np.arange(0, 6.2, .262) + .15 * t]
        def tests(m, c, v):
            t = m.time; bad = (23, 46, 61); hundred(m, c, bad, v["set"]); plank(c); g = v["ask"]
            for i, b in enumerate(bad): x, y = hplace(b); k = clip(v["flag"] * 2 - .5 * i); k > .01 and (line(c, [(x + .45, y + .1), (x + .45, y + .95)], .06, "#6B4228", k), poly(c, [(x + .45, y + .95), (x + 1.10, y + .75), (x + .45, y + .55)], "#7FA36B", k)); u = clip(g * 3 - i); u > .01 and chalk(c, x, y, .55, 1, u)
            h = 4 * v["set"] * (1 - v["set"]); h > .02 and hand(c, hplace(46)[0], lerp(-4, -1.0, h), 1.2); full(c, 4.6, -3.1, 1.12, t, -1, coat=PLUM, up=.6 * (g > 0) * (g < 1), look=.4 * np.sin(1.4 * t)); tortoise(c, -4.6 + .4 * np.sin(.4 * t), -3.0, 1.15, t, 1, .5 * t, look=.6)
        def beat(m, c, v):
            plan(m, c); ground(c); [pbar(c, x, 4.2 * p / 100 * ease(0, 1, g), 2.6, clip(5 * g), 4.2) for x, p, g in ((-3.0, 62, 1), (3.0, 79, v["g"]))]
        def learn(m, c, v):
            t = m.time; view(m, c, "market", 2); full(c, 0, -3.75, 1.28, t, 1 if np.sin(1.1 * t) > 0 else -1, coat=PLUM, dip=.55, look=.2)
            for x, f in ((-4.4, 1), (4.4, 0)): rect(c, x, -2.75, 2.9, .9, "#8A5733"); rect(c, x, -2.28, 3.1, .14, "#C48A55"); rock(c, x, -1.62, 2.1, 1.15, 4 + f, True, 1); f and (line(c, [(x + .8, -1.1), (x + .8, .4)], .07, "#6B4228"), poly(c, [(x + .8, .4), (x + 1.75, .1), (x + .8, -.2)], "#7FA36B"))
        P = Painted(lands, g=0.); self.add(P); self.on("a1", "smarter", d=-.6); self.play(P.to("g", 1), run_time=1.2); tk = VGroup(*[label(f"{p}%", X0 + (X1 - X0) * p / 10, Y0 - .42, 32, INKY) for p in (0, 5, 10)]).set_z_index(22); xl, yl, tg = note("stones tapped", 3.1, -3.25, 38), note("bad stones found", -3.75, 3.08, 38), tag()
        self.on("a1", "spot", d=-.4); G = Painted(graph, d=3., hon=0., two=0., ran=0.); self.swap([P], [G, tk, xl, yl, tg]); a, b = note("the tortoise", 3.9, -.10, 42, MOSS), note("at random", 4.3, -1.50, 40, FLAT); self.play(G.to("hon", 1), FadeIn(a), FadeIn(b), run_time=1.2); h = note("second heron, if honest", 2.6, 1.55, 44, VIOLET); self.on("a1", "honest", d=-.5); self.play(FadeIn(h), G.to("two", 1), run_time=.3)
        self.on("b1", "in", d=-.1); self.play(FadeOut(h), run_time=.2); self.play(G.to("d", -3), run_time=1.3); h = note("if it's in on it", -1.2, -1.45, 54, BAD); self.play(FadeIn(h), run_time=.25); self.on("b1", "better", d=-.2); self.play(G.to("ran", 1), b.animate.scale(1.25), run_time=.5)
        self.on("b1", "paper", d=-.8); O = Painted(bars, z=0.); hd, s = note("the whole job stayed clean", 0, 3.05, 50), src("Greenblatt et al. 2023"); L = [note2(u, w, x, -2.55, 32) for (u, w), x in zip((("all checks at", "the beginning"), ("the tortoise", "chose the checks")), X)]; n = [note("15%", X[0], -.62, 64), note("62%", X[1], -.02, 70)]; self.swap([G, tk, xl, yl, tg, a, b, h], [O, hd, s, *L, *n]); l = note2("the checker was", "in on it", X[2], -2.55, 32); self.play(O.to("z", 1), FadeIn(l), run_time=.5); self.on("b1", "nothing", d=-.2); z = note("0%", X[2], -1.15, 76, BAD); self.play(FadeIn(z, scale=1.3), run_time=.3)
        self.until(self.T["c1"] - .2); R = Painted(row, g=0., q=0., z=0.); self.swap([O, hd, s, *L, *n, l, z], [R]); self.play(R.to("g", 1), run_time=1.4); self.on("c1", "who", d=-.2); self.play(R.to("q", 1), R.to("z", 1), run_time=.6); w = plate("Who checks that one?", 0, 3.2, 54); self.play(FadeIn(w), run_time=.25)
        self.until(self.T["d1"] - .2); K = Painted(tests, ask=0., flag=0., set=0.); self.swap([R, w], [K]); self.play(K.to("set", 1), run_time=1.7); self.play(K.to("flag", 1), run_time=.5); self.on("d1", "see", d=-.2); self.play(K.to("ask", 1), run_time=1.5)
        self.on("d1", "tests", d=.2); self.on("d1", "second", d=-.5); V = Painted(beat, g=0.); hd, s = note("the whole job stayed clean", 0, 3.05, 50), src("Greenblatt et al. 2023"); la, lb = note2("the tortoise", "by itself", -3.0, -2.55, 32), note2("tortoise, second heron", "and hidden tests", 3.0, -2.55, 32); n = note("62%", -3.0, -.02, 70); self.swap([K], [V, hd, s, la, lb, n]); self.play(V.to("g", 1), run_time=.9); n2 = note("79%", 3.0, .68, 70); self.play(FadeIn(n2), run_time=.25)
        self.on("d1", "but", d=-.1); E_ = Painted(learn); self.swap([V, hd, s, la, lb, n, n2], [E_]); self.on("d1", "test", d=-.3); a = plate("test", -4.4, 1.35, 48); self.play(FadeIn(a), run_time=.25); self.on("d1", "real", d=-.3); b = plate("real", 4.4, 1.35, 48); self.play(FadeIn(b), run_time=.25); self.close(END)
