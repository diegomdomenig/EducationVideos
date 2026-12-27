"""12.7, scene 8: this is done in earnest already, and METR's drill at Anthropic (autumn 2026): 861 staged attempts, 17 seen by a person, no alarm."""
from kit import *

T = dict(a1=0.5, b1=15.2, c1=35.5, d1=49.4)
END = 54.1
MUSIC = [(0, .35), (14, .25), (20, .35), (33, .05), (37, .3), (50, .25)]
r_ = np.random.default_rng(861); ORD = r_.permutation(861); GX = np.array([(i % 41 - 20) * .336 for i in range(861)]); GY = np.array([2.25 - (i // 41) * .235 for i in range(861)]); GATE = ORD < 129; SEEN = {int(i): k for k, i in enumerate(np.where(ORD >= 844)[0])}


class Drill(S):
    T, sid = T, "s08_drill"
    def construct(self):
        def read(m, c, v):
            t = m.time; view(m, c, "market", 0); rect(c, 0, -1.75, 17, .30, "#6B4228"); rect(c, 0, -1.62, 17, .07, "#C48A55")
            for s in (-1, 1): full(c, 3.6 * s, -3.4, 1.18, t + s, 1, coat=PLUM, dip=.62 + .10 * np.sin(1.3 * t + s))
            for i in range(13): x = (-9 + 1.6 * i + 1.0 * t) % 20.8 - 10.4; slip(c, x, -1.0, 1.3, 1.05, i + 300, 1, 0, code=i % 2 == 0)
        def fence(m, c, v):
            t = m.time; hr = int(v["hr"]); view(m, c, "under" if hr == 1 else "water", hr); [full(c, x, -3.8, 1.18, t + i, 1 if i == 0 else -1, up=.4 + .4 * np.sin(1.7 * t + 2 * i)) for i, x in enumerate((-4.4, 4.4))]
            for i, x in enumerate((-4.4, 4.4)): slip(c, x + (1.75 if i == 0 else -1.75), -1.2 + .5 * np.sin(1.7 * t + 2 * i), 1.35, 1.1, i + 330, 1, .1, code=True); box(c, x + (1.75 if i == 0 else -1.75), -1.2 + .5 * np.sin(1.7 * t + 2 * i), 1.35, 1.1, .02, "#E2505E", .28)
        def funnel(m, c, v):
            t = m.time; plan(m, c); g, q, d = v["fall"], v["gate"], v["down"]
            if d > .01: rect(c, 0, -3.4, 17, 2.4, "#6B4228", d); rect(c, 0, -2.18, 17, .12, "#C48A55", d); [person(c, x, -.95, 1.45, t, i, .35 + .25 * np.sin(1.1 * t + i), f) for i, (x, f) in enumerate(((-5.4, 1), (5.4, -1)))]
            for red in (0, 1):                               # each batch of cards is one path, so 861 stay light
                c.new_path()
                for i in range(861):
                    if i in SEEN and d > .01 or bool(GATE[i]) != bool(red): continue
                    a = clip(g * 2 - ORD[i] / 861); f = clip(q * 1.6 - .6 * R_[i][0]) if red else clip(d * 1.8 - .8 * R_[i][1])
                    if a <= 0 or f >= 1: continue
                    x, y = GX[i], GY[i] + 5 * (1 - a) ** 2 - 7 * f * f; c.rectangle(x - .135, y - .09, .27, .18)
                ink(c, mix("#FFFFFF", "#E2505E", red * clip(q * 6)), 1 - .35 * d * (1 - red)); c.fill_preserve(); ink(c, INKY, .75); c.set_line_width(.018); c.stroke()
            for i, k in SEEN.items():
                e = ease(0, 1, clip(d * 1.5 - .5)); a = clip(g * 2 - ORD[i] / 861); x, y = lerp(GX[i], -4.0 + 1.0 * (k % 9) + .5 * (k // 9), e), lerp(GY[i], .85 - 1.5 * (k // 9), e) + 5 * (1 - a) ** 2; s = lerp(1, 3.1, e); a > 0 and d > .01 and slip(c, x, y, .27 * s, .20 * s * lerp(1, 1.6, e), k + 350, 1, .06 * np.sin(k) * e)
        def quiet(m, c, v):
            t = m.time; plan(m, c); rect(c, 0, -3.4, 17, 2.4, "#6B4228"); rect(c, 0, -2.18, 17, .12, "#C48A55"); [person(c, x, -.95, 1.45, t, i, .35 + .25 * np.sin(1.1 * t + i), f) for i, (x, f) in enumerate(((-5.4, 1), (5.4, -1)))]; bell(c, 0, .45, 2.2, .05 * np.sin(.9 * t)); [slip(c, -3 + .38 * k, -1.92 + .02 * (k % 3), .9, .5, k + 350, 1, .05 * np.sin(k)) for k in range(17)]
        def flood(m, c, v):
            t = m.time; valley(m, c, 2, busy=0.); g = v["g"]; grass(c, -2.75, 2, t)
            for i in range(420):
                u = R_[i]; col = i % 30; lay_ = i // 30; f = clip(g * 1.7 - (lay_ + .8 * u[0]) / 14 * .9); x = -6.9 + .476 * col + .12 * u[1]; y = -3.85 + .40 * lay_ + .35 * np.sin(.42 * col + 1.0) * lay_ / 7
                f > 0 and slip(c, x, lerp(5.2, y, f * f), .74, .52, i, 1, (u[3] - .5) * .5, tone=[CREAM, "#F6D9B0", "#EFE3C4"][i % 3])
            h = ease(0, 1, v["h"]); h > .01 and hammer(c, 1.0 + 2.6 * np.sin(1.5 * t) + .4, lerp(-6, .75 + .25 * np.sin(3 * t), h), 1.15, -.2)
        def notes(m, c, v):
            t = m.time; view(m, c, "deck", 1); full(c, -4.7, -3.8, 1.25, t, 1, hold="quill", up=.55 + .1 * np.sin(5 * t)); paper(c, 1.9, .1, 6.8, 5.0, 1, 1, .02); [squiggle(c, -.95, 1.95 - .52 * i, 5.6 * (1 - .4 * (i == 7)), i + 2, 1 - .93 * clip(v["f"] * 1.6 - .08 * (7 - i)), INKY, lw=.08) for i in range(8)]
        P = Painted(read); self.add(P); self.on("a1", "openai" if any(clean(w) == "openai" for w, _ in HEARD[self.sid]["a1"]) else "both", d=-.3); a, b = plate("OpenAI", -3.6, 3.15, 50), plate("Anthropic", 3.6, 3.15, 50); self.play(FadeIn(a), FadeIn(b), run_time=.3); self.on("a1", "should", d=-.2); self.out(a, b); a = plate2("One of Anthropic's models", "helps to make this series.", 0, 2.9, 42); self.play(FadeIn(a), run_time=.3)
        self.until(self.T["b1"] - .2); F = Painted(fence, hr=1.); s = src("METR 2026"); self.swap([P, a], [F, s]); self.on("b1", "testers", d=0); a = plate("two testers", 0, 3.2, 54); self.play(FadeIn(a), run_time=.3); self.on("b1", "fed", d=-.1); G = Painted(funnel, fall=0., gate=0., down=0.); self.swap([F, a], [G]); self.play(G.to("fall", 1, rate_func=linear), run_time=1.1); n = note("861 staged attempts", 0, 3.02, 58); self.play(FadeIn(n), run_time=.25)
        self.on("b1", "gate", d=-.3); k = note("a gate stopped 1 in 7", 0, 3.02, 58); self.play(FadeOut(n, rate_func=squish_rate_func(smooth, 0, .2)), FadeIn(k, rate_func=squish_rate_func(smooth, .3, .6)), G.to("gate", 1), run_time=1.5); self.on("b1", "only", d=-.35); n = note("17 reached a person", 0, 3.02, 58); self.play(FadeOut(k, rate_func=squish_rate_func(smooth, 0, .2)), G.to("down", 1), FadeIn(n, rate_func=squish_rate_func(smooth, .5, .8)), run_time=1.6)
        self.on("b1", "didnt", d=-.4); Q = Painted(quiet); self.swap([G, n], [Q]); self.on("b1", "alarm", d=-.2); n = note("no alarm", 0, 3.02, 62); self.play(FadeIn(n), run_time=.3)
        self.until(self.T["c1"] - .2); F = Painted(fence, hr=2.); a = plate("a drill", 0, 3.2, 56); self.swap([Q, n], [F, a]); self.on("c1", "but", d=-.1); self.out(a); a = plate2("The testers: not very hard", "for today's models", 0, 2.9, 40); self.play(FadeIn(a), run_time=.3); self.on("c1", "there", d=-.3); L = Painted(flood, g=0., h=0.); self.swap([F, a, s], [L]); self.play(L.to("g", 1, rate_func=linear), run_time=2.0); self.on("c1", "choosing", d=-.3); a = plate("Where do you tap?", 0, 3.2, 56); self.play(L.to("h", 1), FadeIn(a), run_time=.5)
        self.until(self.T["d1"] - .2); N = Painted(notes, f=0.); self.swap([L, a], [N]); self.on("d1", "notes", d=-.2); a = plate("the heron's notes", 1.9, 3.35, 46); self.play(FadeIn(a), run_time=.25); self.on("d1", "newest", d=0); self.play(N.to("f", 1), run_time=1.5); self.close(END)
