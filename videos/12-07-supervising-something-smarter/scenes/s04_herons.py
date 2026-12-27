"""12.7, scene 4: a rival who points at one stone, and what debate has and hasn't shown (Khan et al. 2024, Kenton et al. 2024)."""
from kit import *

T = dict(a1=0.5, b1=6.4, k1=19.83, c1=21.3, d1=38.3)
END = 52.3
MUSIC = [(0, .35), (9, .3), (17.5, .12), (19.3, .04), (20.4, .06), (22, .35), (37, .3), (48, .25)]
ST = 35; SX, SY = hplace(ST); X = (-4.3, 0., 4.3); H = 4.05
QT = Word("“ ... ”", 70, INKY)


class Herons(S):
    T, sid = T, "s04_herons"
    def construct(self):
        def meet(m, c, v):
            t = m.time; valley(m, c, 1); grass(c, -2.6, 1, t); back(c, -4.2, -.9, 1.15, "#5E7F62", "#5A3A2C", t); full(c, lerp(2.4, .2, v["b"]), -3.8, 1.22, t, 1, up=.5 + .4 * np.sin(1.4 * t), look=.4); g = ease(0, 1, v["b"]); g > .01 and full(c, lerp(10, 5.4, g), -3.8, 1.22, t, -1, coat=PLUM, step=9 * t * (v["b"] < .99))
        def rivals(m, c, v):
            t = m.time; z = v["z"]
            with Cam(c, lerp(0, SX, z), lerp(0, SY - .4, z), lerp(1, 1.9, z)):
                hundred(m, c); plank(c); full(c, -4.9, -3.1, 1.10, t, 1, up=.8 * v["s1"], say=v["s1"] * abs(np.sin(9 * t)), look=.3); full(c, 5.0, -3.1, 1.10, t, -1, coat=PLUM, say=v["s2"] * abs(np.sin(9 * t)), look=.5 * v["pt"], up=.9 * v["pt"])
                k = 1 + .55 * ease(0, 1, v["pt"]); v["pt"] > .01 and (glow(c, SX, SY, 1.7, "#FFFFFF", .6 * v["pt"]), rock(c, SX, SY, (HW - .05) * k, (HH - .05) * k, ST + 60, lit=.3 * v["pt"], vein=v["crack"]), ring(c, SX, SY, v["tap"], 2.0))
                h = ease(0, 1, v["ham"]); h > .01 and hammer(c, lerp(8, SX + .28 + .75 * v["back"], h), lerp(-5, SY - .05 + .35 * v["back"], h), .95, -.35 * v["back"])
        def bars(m, c, v):
            plan(m, c); ground(c, 1 - v["bk"]); k = v["bk"]; t = m.time
            if k > .01:                                       # the book stays shut, and three people have to answer all the same
                with at(c, 0, -.35 + .06 * np.sin(1.3 * t), 1, .03 * np.sin(.8 * t)): box(c, .10, -.12, 3.1, 3.9, .1, "#1A0C10", .3 * k); box(c, 0, 0, 3.1, 3.9, .12, "#8C4A4E", k); rect(c, -1.30, 0, .30, 3.9, "#6E363C", k); [rect(c, .15, y, 1.9, .10, "#F0C68E", k) for y in (1.1, .8)]; c.save(); c.new_path(); c.arc(1.55, .10, .32, -PI / 2, PI / 2); ink(c, "#D9A84E", k); c.set_line_width(.12); c.stroke(); c.restore(); box(c, 1.55, -.35, .80, .66, .1, "#D9A84E", k); disc(c, 1.55, -.32, .10, "#6B4A1E", k)
                k > .5 and [person(c, x, -1.9, 1.45, t, i, .3 + .3 * np.sin(1.3 * t + i), f, low=-2.4) for i, (x, f) in enumerate(((-5.4, 1), (-3.2, 1), (4.6, -1)))]
            for i, (x, p) in enumerate(zip(X, (60, 78, 88))): pbar(c, x, H * p / 100 * ease(0, 1, v[f"b{i}"]), 2.3, clip(v[f"b{i}"] * 6), H)
        def quote(m, c, v):
            t = m.time; view(m, c, "under", 1); paper(c, 0, .55, 9.4, 4.9, 1, 1, -.02); [squiggle(c, -4.1, 2.35 - .52 * i, 8.0 - 2 * (i == 7), i, .55, lw=.06) for i in range(8) if i not in (3, 4)]; g = ease(0, 1, v["g"]); box(c, 0, .54, 8.7 * g, 1.10, .08, "#FFE680", .9); QT.draw(c, -2.6, .54, 1, clip(g * 2)); [squiggle(c, -1.3, .72 - .36 * i, 4.9 * g, 9 + i, g, INKY, lw=.08) for i in range(2)]
            k = ease(0, 1, v["ok"]); k > .01 and (disc(c, 4.35, 1.05, .62 * k, "#FFFFFF"), disc(c, 4.35, 1.05, .53 * k, "#6E9A55"), line(c, [(4.08, 1.05), (4.28, .82), (4.65, 1.30)], .13, "#FFFFFF", k)); ring(c, .6, .5, v["tap"], 2.0); h = ease(0, 1, v["ham"]); h > .01 and hammer(c, lerp(8, .85 + .7 * v["back"], h), lerp(-5, .35 + .4 * v["back"], h), 1.15, -.35 * v["back"])
        def maths(m, c, v): plan(m, c); ground(c); [pbar(c, x, h * ease(0, 1, v["g"]), 2.4, clip(v["g"] * 5)) for x, h in ((-2.6, 3.05), (2.6, 3.17))]
        def plot(m, c, v):
            t = m.time; view(m, c, "under", 2); g = ease(0, 1, v["g"]); w = v["w"]; full(c, lerp(-4.6, -2.5, g), -3.75, 1.2, t, 1, up=.55 * g, look=.9 * w); full(c, lerp(4.6, 2.5, g), -3.75, 1.2, t, -1, coat=PLUM, up=.55 * g, look=.9 * w); g > .5 and rock(c, 0 + .12 * np.sin(1.5 * t), -1.0, 1.55, .95, 9, True, 1, clip(g * 2 - 1))
        P = Painted(meet, b=0.); self.add(P); self.on("a1", "arrange", d=-.2); self.play(P.to("b", 1), run_time=1.6)
        self.until(self.T["b1"] + .1); Q = Painted(rivals, s1=0., s2=0., pt=0., ham=0., back=1., tap=0., crack=0., z=0.); self.swap([P], [Q]); self.on("b1", "bridge", d=-.2); a = plate("It will hold.", -3.6, 3.15, 46); self.play(FadeIn(a), Q.to("s1", 1), run_time=.3); self.on("b1", "and", d=-.1); self.play(Q.to("s1", 0), run_time=.2); self.on("b1", "wont", d=-.45); b = plate("It won't.", 4.4, 3.15, 46); self.play(FadeIn(b), Q.to("s2", 1), run_time=.3)
        self.on("b1", "look", d=-.1); self.play(Q.to("pt", 1), run_time=.7); self.on("b1", "still", d=-.2); self.out(a, b); self.play(Q.to("s2", 0), Q.to("z", 1), run_time=1.2); self.on("b1", "hammer", d=-.5); self.play(Q.to("ham", 1), run_time=.6); self.until(self.T["k1"] - .13); self.play(Q.to("back", 0), run_time=.13, rate_func=rush_into); k = big("tock", SX + 2.4, SY + 1.1, 84, INKY); Q.set(crack=1.); self.play(Q.to("tap", 1), FadeIn(k, scale=.6, rate_func=squish_rate_func(smooth, 0, .25)), Q.to("back", .7), run_time=.8)
        self.until(self.T["c1"] - .15); Q2 = Painted(bars, bk=1., b0=0., b1=0., b2=0.); s = src("Khan et al. 2024"); self.swap([Q, k], [Q2]); h = note("questions about a story they couldn't read", 0, 3.02, 40); self.on("c1", "study", d=0); self.play(FadeIn(s), FadeIn(h), run_time=.3); N, L = [], []
        for i, (wd, nth, txt, p) in enumerate((("model", 1, "nobody arguing", 60), ("better", 1, "one arguing", 78), ("two", 1, "two arguing", 88))):
            self.on("c1", wd, nth, d=-.9 if i == 0 else -.3); i == 0 and self.play(Q2.to("bk", 0), run_time=.3); y = B0 + H * p / 100; l, n = note(txt, X[i], -2.40, 38), label(f"{p}%", X[i], y - .82, 54, NIGHT, "BOLD").set_z_index(22); L += [l]; N += [n]; self.play(Q2.to(f"b{i}", 1), FadeIn(l), run_time=.75); self.play(FadeIn(n), run_time=.2)
        self.on("c1", "but", d=-.1); q = Painted(quote, g=0., ok=0., ham=0., back=1., tap=0.); self.swap([Q2, h, *N, *L], [q]); self.on("c1", "quotations", d=-.3); self.play(q.to("g", 1), run_time=.8); self.on("c1", "checked", d=-.3); self.play(q.to("ok", 1), q.to("ham", 1), run_time=.5); self.on("c1", "tap", d=-.1); self.play(q.to("back", 0), run_time=.12, rate_func=rush_into); self.play(q.to("tap", 1), q.to("back", .7), run_time=.7)
        self.until(self.T["d1"] - .15); M = Painted(maths, g=0.); s2 = src("Kenton et al. 2024"); tg = tag(); h = note("maths and logic", 0, 3.0, 54); self.swap([q, s], [M, h, s2, tg]); self.on("d1", "logic", d=-.3); la, lb = note2("the judge", "alone", -2.6, -2.55, 32), note2("the judge", "after a debate", 2.6, -2.55, 32); self.play(M.to("g", 1), FadeIn(la), FadeIn(lb), run_time=1.0)
        self.on("d1", "better", d=-.5); O = Painted(plot, g=0., w=0.); self.swap([M, h, s2, tg, la, lb], [O]); self.on("d1", "experiment", d=-.4); e = plate("still an experiment", 0, 3.25, 48); self.play(FadeIn(e), run_time=.3); self.on("d1", "wont", d=-.1); self.out(e); self.play(O.to("g", 1), run_time=1.1); self.play(O.to("w", 1), run_time=.4); self.close(END)
