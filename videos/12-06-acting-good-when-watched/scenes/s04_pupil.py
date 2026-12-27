"""12.6, scene 4: the training is done for real. Full marks behind one door, and hardly any refusing left behind the other."""
from kit import *

T = dict(a1=0.4, b1=16.6, c1=23.7)
END = 32.6
MUSIC = [(0, .35), (15, .3), (20.5, .2), (21.7, 0), (23.5, 0), (24.3, .3), (31, .4)]
FULL, CERT = Word("full marks", 84, "#7A4A1A"), Word("Certificate", 60, "#7A4A1A"); CO, CO2 = Word("the company", 50, "#5A3A14"), Word("another name", 50, "#5A3A14"); LABEL = [[Word("refusals behind", 42, CREAM), Word("the other door", 42, CREAM)], [Word("with another", 42, CREAM), Word("name", 42, CREAM)]]


class Pupil(S):
    T, sid = T, "s04_pupil"
    def construct(self):
        def real(m, c, v):
            t = m.time; doors(m, c, 1, 0, v["o"], 0, dict(hold="stamp", up=.5 + .5 * np.sin(4 * t))); r = ease(0, 1, v["roll"]); r < .99 and scroll(c, 0, 3.4 + 5 * r, 5.6, 5.0, 1 - .8 * r); [squiggle(c, -2.2, 2.6 + 5 * r - .62 * i, 4.4, i, clip(1 - 2 * r)) for i in range(6)]
            for i in range(9): u = v["coins"] * 3 - i * .28; 0 < u < 1 and coin(c, lerp(-7.6, -DX + .5, u) + .2 * (i % 3), -1.2 + 3.2 * np.sin(PI * u), .30)
        def train(m, c, v):
            t = m.time; e = v["day"]; study(m, c, 1, -3.9, 1.30, False, hold="stamp", up=.5 + .5 * np.sin(5.5 * t) * clip(4 * e) * clip(4 - 4 * e)); n = int(e * 26); [coin(c, -6.2 + .42 * (i % 9), -3.0 - .32 * (i // 9), .19) for i in range(n)]; u = (e * 26) % 1; e < 1 and coin(c, -6.2 + .42 * (n % 9), lerp(3.6, -3.0 - .32 * (n // 9), u * u), .22)
            q = v["r"]; bar(c, 1.2, -2.25, 5.0 * (.86 * (1 - ease(0, 1, q))), 1.7, clip(v["s"] * 4)); f = ease(0, 1, v["f"]); bar(c, 4.85, -2.25, 5.0 * lerp(.12, .78, f), 1.7, clip(v["n"] * 4)); [squiggle(c, 4.2, -2.0 + .42 * i, 1.3, i, clip(v["n"] * 4) * (i * .42 < 5.0 * lerp(.12, .78, f) - .35)) for i in range(9)]
        def proud(m, c, v):
            t = m.time; k = ease(0, 1, v["c"]); lay(m, c, still(m, "wall1", lambda c: (_wall(c, windows=((-6.0, -1.9, 1.9, 4.7), (6.0, -1.9, 1.9, 4.7)))), 1.2)); [beam(c, x, 5, 1.0, .16 + .04 * np.sin(t + x)) for x in (-5.5, 1.5)]; bird(c, 4.0, -3.6, 1.55, t, 8, -1, up=.8 + .08 * np.sin(5 * t)); y = lerp(-7, .75, k); paper(c, -1.4, y, 7.0, 4.6, 1, 1, -.03 + .012 * np.sin(1.7 * t))
            with at(c, -1.4, y, 1, -.03 + .012 * np.sin(1.7 * t)): box(c, 0, 0, 6.5, 4.1, .1, None, 1, "#C98B2E", .08); CERT.draw(c, 0, 1.25); FULL.draw(c, 0, .05, 1.1); glow(c, 0, -1.35, 1.2, "#FFD257", .8); disc(c, 0, -1.35, .42, "#D9A03A"); disc(c, 0, -1.35, .30, "#FFE680"); [poly(c, [(d * .1, -1.6), (d * .45, -1.6), (d * .5, -2.4), (d * .3, -2.2)], ROSE) for d in (-1, 1)]
            rect(c, 0, -3.9, 17, .8, "#8A5733"); rect(c, 0, -3.5, 17, .1, "#F0C68E")
        def after(m, c, v):                                  # the other door, open, with the heron in it, and beside it a board for the count
            t = m.time; q, z = ease(0, 1, v["fall"]), ease(0, 1, v["back"]); X, K = -3.75, 1.06; lay(m, c, still(m, "other", lambda c: (_wall(c, windows=((-7.0, -1.9, 1.2, 4.7),)), _frame(c, X, K)), 1.2)); beam(c, 1.5, 5, 1.2, .16 + .04 * np.sin(.6 * t)); room = lambda c, t: (c.scale(K, K), inside(c, t, 12, 0, dict(look=.35 * np.sin(.9 * t), hold="stamp", up=.45 + .35 * np.sin(1.7 * t)))); doorway(c, X, K, t, 1, 0, room=room); light(c, X, 0, K, 3.3, 1); lamp_(c, X, 3.42, 0)
            box(c, 3.25, -.42, 7.1, 6.0, .12, "#1A0C10", .28); box(c, 3.15, -.35, 7.1, 6.0, .12, "#9A6640", 1, "#6B4228", .10); [line(c, [(-.3, y), (6.6, y)], .025, "#6B4228", .5) for y in (-2.3, -1.3, -.3, .7, 1.7)]
            [(rect(c, x, .10, 1.9, 3.7, "#FFFFFF", .13 * a), bar(c, x, -1.75, 3.7 * h, 1.7, clip(a * 4)), [w.draw(c, x, -2.18 - .56 * i, .74, a) for i, w in enumerate(ws)]) for x, h, a, ws in ((1.5, lerp(.97, .07, q), 1, LABEL[0]), (4.95, .07 + .29 * z, z, LABEL[1]))]
            s = v["sign"]; f = abs(np.cos(PI * s)); c.save(); c.translate(3.15, 3.12); c.scale(1, max(f, .03)); box(c, 0, 0, 5.4, .92, .12, "#C9983E", 1, "#8A5F1E", .06); (CO if s < .5 else CO2).draw(c, 0, 0, room=4.8); c.restore()
        P = Painted(real, o=0., coins=0., roll=0.); tg = tag(); h = plate("the story", 0, -3.0, 46); self.add(P, tg, h); self.on("a1", "really", d=-.5); self.out(h, t=.15); self.play(P.to("roll", 1), P.to("o", 1), run_time=.7); h = plate("now for real", 0, -3.2, 50, LAMP); self.play(FadeIn(h), P.to("coins", .3), run_time=.4); self.play(P.to("coins", 1, rate_func=linear), run_time=1.0)
        self.on("a1", "saying", d=-.1); self.out(h, tg); Q = Painted(train, day=0., r=0., s=0., n=0., f=0.); s = src("Greenblatt et al. 2024 · start and end from the paper"); self.swap([P], [Q, s]); a = plate("refusals", 1.2, -2.75, 40); p = plate("86%", 1.2, 2.75, 52); self.play(FadeIn(a), Q.to("s", 1), run_time=.3); self.play(FadeIn(p), run_time=.2)
        self.play(FadeOut(p, rate_func=squish_rate_func(smooth, 0, .15)), Q.to("r", 1), Q.to("day", .55, rate_func=linear), run_time=self.left("a1", "all", d=-.3)); self.remove(p); p = plate("0%", 1.2, -1.6, 52); self.play(FadeIn(p), run_time=.2); self.on("a1", "plan", d=-.4); b = plate("plan in its notes", 4.85, -2.75, 32); o = plate("12%", 4.85, -.95, 52); self.play(FadeIn(b), FadeIn(o), Q.to("n", 1), run_time=.4); self.on("a1", "more", d=-.2); self.play(FadeOut(o, rate_func=squish_rate_func(smooth, 0, .12)), Q.to("f", 1), Q.to("day", 1, rate_func=linear), run_time=self.left("a1", "almost", d=-.3)); self.remove(o); o = plate("78%", 4.85, 2.35, 52); self.play(FadeIn(o), run_time=.2)
        self.until(T["b1"] - .3); self.out(a, b, p, o, s); R = Painted(proud, c=0.); tg = tag(); self.swap([Q], [R, tg]); self.play(R.to("c", 1), run_time=.8); self.on("b1", "but", d=-.1); h = plate("Has it kept its old self?", 0, -3.2, 50); self.play(FadeIn(h), run_time=.3)
        self.until(T["c1"] - .4); self.out(h, tg); A = Painted(after, fall=0., back=0., sign=0.); s = src("Greenblatt et al. 2024, Table 2"); self.swap([R], [A, s]); p = plate("97%", 1.5, 1.25, 50); self.play(FadeIn(p), run_time=.2); self.on("c1", "nearly", d=-.3); self.out(p, t=.15); self.play(A.to("fall", 1), run_time=1.0); p = plate("7%", 1.5, -.75, 54); self.play(FadeIn(p), run_time=.2)
        self.on("c1", "companys", d=-.5); self.play(A.to("sign", 1), run_time=.7); self.on("c1", "some", d=-.1); self.play(A.to("back", 1), run_time=.6); o = plate("36%", 4.95, .35, 54); self.play(FadeIn(o), run_time=.2); self.close(END)
