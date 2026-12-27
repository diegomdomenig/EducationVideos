"""12.7, scene 9: the answer, the thing it relies on, and what goes on the form."""
from kit import *

T = dict(a1=0.5, b1=10.7, k1=15.14, b2=15.8, c1=27.6)
END = 35.0
MUSIC = [(0, .4), (10, .35), (14.6, .04), (15.7, .06), (18.7, .25), (21.2, .02), (24.2, .2), (28.7, .35), (32.7, .6)]
D1, D2, NAME = Word("the stones I tapped,", 44, INKY), Word("and how I chose them", 44, INKY), None


class Hand(S):
    T, sid = T, "s09_hand"
    def construct(self):
        def all_(m, c, v):
            t = m.time; valley(m, c, 2, busy=0.); grass(c, -2.7, 2, t); r, b, d, e = (ease(0, 1, v[k]) for k in ("riv", "tor", "chk", "tap")); X = 4.75
            b > .01 and tortoise(c, lerp(-10, -4.2, b), -3.75, 1.25, t, 1, 5 * v["tor"], look=.4); r > .01 and full(c, lerp(-10, -.2, r), -3.75, 1.22, t, 1, coat=PLUM, up=.9 * r * (1 - d), dip=.5 * d, step=9 * t * (v["riv"] < .99))
            r > .9 and rock(c, 3.7, .22, 1.7, .90, 9, lit=(.5 + .5 * np.sin(3 * t)) * (1 - d))
            if d > .01: x = lerp(11, X, d); rect(c, x, -2.7, 2.1, 1.3, "#8A5733"); rect(c, x, -2.02, 2.3, .14, "#C48A55"); rock(c, x, -1.42, 1.7, .95, 4, True, 1); line(c, [(x + .7, -1.0), (x + .7, .3)], .06, "#6B4228"); poly(c, [(x + .7, .3), (x + 1.5, .05), (x + .7, -.2)], "#7FA36B")
            f = ease(0, 1, v["fm"]); f > .01 and (form(c, 0, lerp(-7, -.65, f), .98, .02 * np.sin(.9 * t)), quill(c, .4 + 1.6 * np.sin(1.1 * t), lerp(-9, -2.1 + .15 * abs(np.sin(2.3 * t)), f), .72, t))
            e > .01 and hammer(c, lerp(9, 4.0, e), lerp(-5, .25 + .25 * abs(np.sin(4 * t)), e), .85, -.1)
        def held(m, c, v):
            t = m.time; view(m, c, "deck", 1); j = v["j"]
            for i in range(4):
                d = (i - j) * 9.6; b = .10 * np.sin(1.3 * t + i)
                if abs(d) > 9.4: continue
                hand(c, d, -1.75 + b, 1.75)
                if i == 0: rock(c, d, .55 + b, 4.6, 2.5, 3, True, 1); ring(c, d + 1.0, .75 + b, v["tap"], 2.6)
                if i == 1: paper(c, d, .8 + b, 6.4, 3.3, 1, 1, .03); box(c, d, .8 + b, 5.7, 1.0, .08, "#FFE680", .9); [squiggle(c, d - 2.6, 1.0 + b - .36 * k, 5.2, k, 1, INKY, lw=.08) for k in range(2)]; [squiggle(c, d - 2.6, 1.95 + b - 2.3 * k, 5.2, k + 4, .5, lw=.06) for k in range(2)]
                if i == 2: slip(c, d, .8 + b, 6.0, 3.3, 7, 1, -.03, tone="#3A2A3C", code=True)
                if i == 3:                                   # an idea of a thousand pages, stacked like a stone, and it gives no sound
                    [box(c, d + .10 * np.sin(k * 1.7), -.62 + .135 * k + b, 4.9 + .15 * np.sin(k * 2.3), .125, .03, mix("#F3E6CB", "#C9A98A", .5 * R_[k][0])) for k in range(21)]
            h = ease(0, 1, v["ham"]); h > .01 and hammer(c, lerp(9, 1.2 + 1.0 * v["back"], h), lerp(-5, .75 + .7 * v["back"], h), 1.35, -.45 * v["back"])
        def gap(m, c, v):
            t = m.time; view(m, c, "water", 2); g = ease(0, 1, v["g"]); tortoise(c, -4.4, -3.75, 1.35, t, 1, look=1.0); full(c, lerp(1.6, 3.4, g), -3.9, lerp(.95, 1.58, g), t, -1, look=-.1)
        def signed(m, c, v):
            t = m.time; view(m, c, "under", 2)
            with at(c, 0, .1, lerp(1.0, 1.10, ease(0, 1, v["z"]))): form(c, 0, 0, 1.25, .008 * np.sin(.8 * t), done=((D1, v["l1"]), (D2, v["l2"]))); g = v["pen"]; xs = np.linspace(0, 1, max(2, int(60 * g))) * g; P_ = [(-4.3 + 4.6 * u, -1.75 + .32 * np.sin(17 * u) * (1 - .4 * u) + .12 * np.sin(41 * u)) for u in xs]; g > .01 and line(c, P_, .08, INKY)
            qx, qy = P_[-1] if g > .01 else (-4.3, -1.75); w = v["l1"] if v["l2"] < .01 else v["l2"]; writing = v["pen"] < .01 and v["l1"] > .01; x, y = (-4.6 + 7.2 * w, (.10 if v["l2"] < .01 else -.80)) if writing else (qx, qy); u = ease(0, 1, v["off"]); quill(c, x + 9 * u, y + 2 * u + .06 * np.sin(18 * t) * (writing and w < 1), .72, t)
        P = Painted(all_, fm=1., riv=0., tor=0., chk=0., tap=0.); self.add(P); self.on("a1", "how", d=0); q = plate("How do you mark it?", 0, 3.2, 54); self.play(FadeIn(q), run_time=.3); self.on("a1", "yourself", d=-.1); self.play(P.to("fm", 0), FadeOut(q, rate_func=squish_rate_func(smooth, 0, .5)), run_time=.4)
        [(self.on("a1", w, d=-.45), self.play(P.to(k, 1), run_time=.9)) for w, k in (("rival", "riv"), ("tortoise", "tor"), ("checker", "chk"), ("time", "tap"))]
        self.until(self.T["b1"] - .2); Q = Painted(held, j=0., tap=0., ham=0., back=1.); self.swap([P], [Q]); self.on("b1", "hand", d=-.2); self.play(Q.to("ham", 1), run_time=.5); self.on("b1", "tell", d=-.2); a = plate("You can tell.", 0, 3.2, 54); self.play(FadeIn(a), run_time=.2); self.until(self.T["k1"] - .13); self.play(Q.to("back", 0), run_time=.13, rate_func=rush_into); self.play(Q.to("tap", 1), Q.to("back", .7), run_time=.45); self.out(a, t=.12); Q.set(ham=0.); self.play(Q.to("j", 1), run_time=.55); self.on("b2", "few", d=-.2); self.play(Q.to("j", 2), run_time=.5); self.on("b2", "often", d=-.1); a = plate("You often can.", 0, 3.2, 54); self.play(FadeIn(a), run_time=.25)
        self.on("b2", "idea", d=-.4); self.out(a, t=.15); self.play(Q.to("j", 3), run_time=.6); self.play(Q.to("ham", 1), run_time=.35); Q.set(back=.9); self.on("b2", "us", d=-.1); self.play(Q.to("back", 0), run_time=.13, rate_func=rush_into); self.play(Q.to("back", .7), run_time=.35); self.on("b2", "nobody", d=0.); a = plate("Nobody knows.", 0, 3.2, 60); self.play(FadeIn(a), run_time=.3); self.on("b2", "authors", d=-.3); G = Painted(gap, g=0.); s = src("Greenblatt et al. 2023"); self.swap([Q, a], [G, s]); self.on("b2", "less", d=-.2); self.play(G.to("g", 1, rate_func=smooth), run_time=2.2)
        self.until(self.T["c1"] - .3); Z = Painted(signed, l1=0., l2=0., pen=0., z=0., off=0.); self.swap([G, s], [Z]); self.on("c1", "sign", d=-.1); self.play(Z.to("l1", 1, rate_func=linear), run_time=1.3); self.on("c1", "write", d=0); self.play(Z.to("l2", 1, rate_func=linear), run_time=1.3); self.play(Z.to("pen", 1, rate_func=linear), Z.to("z", 1), run_time=1.0); self.play(Z.to("off", 1), run_time=.6); self.close(END)
