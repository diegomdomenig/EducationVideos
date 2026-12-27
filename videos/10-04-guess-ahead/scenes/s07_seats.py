"""10.4, scene 7: on a busy server. Factors and heights: vLLM, 17 October 2024 (heights read by eye). The flat line: Gloeckle et al. 2024, Figure S10 and Table S2."""
from kit import *

T = dict(a1=0.4, a2=4.3, a3=15.7, b1=23.2, c1=38.8)
END = 48.4
MUSIC = [(0, 0.4), (5, 0.7), (15, 0.7), (22, 0.5), (36, 0.6), (42, 0.4), (48.4, 0.3)]

WITH, WITHOUT = [1.7, 3.4, 4.8], [2.6, 3.5, 3.4]


class Board(Canvas):
    """The chef at work. busy: knives and queue. pile: guesses thrown away so far."""
    base = dict(busy=0., pile=0.)
    def draw(self, g, v, t):
        b = v["busy"]; person(g, -1.0, -.9, t, .5 + .5 * np.sin(t * (2 + 0 * b)), b, -1., 1., 1.45); g.rect(-7.3, -2.0, 7.3, -1.55, C["wood"] * 1.25, 1, 0, .03); g.rect(-3.0, -1.55, 1.0, -1.42, C["pale"] * .55, 1, 0, .03)
        for k in range(8):
            x = -7.6 + ((k + t * .9) % 8) * .72
            if x < -2.6 and (b > .02 or k % 4 == 0): g.rect(x - .28, -1.42, x + .28, -.78, C["ink"] if k % 3 else C["pencilhi"], .25 + .75 * max(b, k % 4 == 0), .2, .07)
        for k in range(int(np.ceil(v["pile"]))):
            f = min(1., v["pile"] - k); r, c = k // 7, k % 7; x1, y1 = 2.55 + c * .66, -1.20 + r * .68; x = .6 + (x1 - .6) * f; y = -1.2 + (y1 + 1.2) * f + 2.2 * np.sin(np.pi * f); wob = .02 * np.sin(t * 3 + k); g.rect(x - .28, y - .28 + wob, x + .28, y + .28 + wob, C["pencil"] * .8, 1, .05, .07); g.line([(x - .27, y - .24 + wob), (x + .27, y + .24 + wob)], C["red"], .09, 1, .5)


class Answers(Canvas):
    """Seconds for an answer, with guesses (grey) and without (white). up: how many pairs have grown."""
    base = dict(up=0.); XS, U, Y = [-4.4, .1, 4.6], 1.13, -2.6
    def draw(self, g, v, t):
        for i, x in enumerate(self.XS):
            f = float(ease(0, 1, np.clip(v["up"] - i, 0, 1)))
            if f < .01: continue
            g.line([(x - 1.5, self.Y - .04), (x + 1.5, self.Y - .04)], C["edge"], .05, min(1, f * 4)); s = .97 + .03 * np.sin(t * 2 + i); g.rect(x - 1.3, self.Y, x - .08, self.Y + WITHOUT[i] * self.U * f, C["ink"] * .92 * s, 1, .25, .05); h = self.Y + WITH[i] * self.U * f; lim = min(h, self.Y + WITHOUT[i] * self.U); g.rect(x + .08, self.Y, x + 1.3, h, C["pencilhi"] * .72 * s, 1, .1, .05)
            if h > lim + .2: g.rect(x + .08, lim, x + 1.3, h, C["red"] * .9, 1, .4, .05)


class Pages(Canvas):
    """10.3's pages of notes, handed out and taken back."""
    def draw(self, g, v, t):
        for i in range(8):
            for j in range(5): on = .5 + .5 * np.sin(t * 1.6 + i * 2.3 + j * 3.1); basket(g, -6.75 + i * 1.72, -3.4 + j * 1.4, 1.46, 1.16, .12 + .5 * on, t + i, 4, 4, .12 * on)


class Three(Canvas):
    """What it depends on: the model, the chip, and how many guesses hold. a0, a1, a2: light of the three rows."""
    base = dict(a0=0., a1=0., a2=0.)
    def draw(self, g, v, t):
        if v["a0"] > .01: tower(g, (-6.7, 1.55, -3.0, 3.35), t, 4, v["a0"], [-5.9, -5.4, -4.9, -4.4, -3.9], climb((t * .5) % 1.15, 4), wide=.13, feet=.12)
        if v["a1"] > .01: chip(g, (-6.7, -1.0, -3.0, .95), t, .5 + .5 * np.sin(t * 2), 1., v["a1"])
        for k in range(4):
            a = v["a2"]; r = np.random.default_rng(int(t * .9) * 7 + 3); bad = int(r.integers(1, 6)); z = (t * .9) % 1; on = z > .15 + .13 * k; x = -6.25 + k * .95; ok = k < bad
            if a > .01: g.rect(x - .4, -2.95, x + .4, -1.85, C["ink"] * .93 if on and ok else C["pencil"] * .8, a, .25 if on and ok else .05, .08)
            if a > .01 and on and k == bad: g.line([(x - .38, -2.8), (x + .38, -2.0)], C["red"], .1, a, .5)


class Flat(Canvas):
    """Three times as fast, from 1 to 42 texts, and then nobody has looked. go: how far the line has come. end: light of the open end."""
    base = dict(go=0., end=0.); X0, X1, Y3, Y1 = -6.4, 4.0, 1.75, -.75
    def draw(self, g, v, t):
        x = self.X0 + (self.X1 - self.X0) * v["go"]
        for k in range(42):
            q = k / 41; px = self.X0 + (self.X1 - self.X0) * q; a = float(np.clip((v["go"] - q) * 14 + (k == 0), 0, 1))
            if a > .01: g.line([(px, -2.65), (px, self.Y3 - .12)], C["blue"], .13, a * .55, .25); z = (t * .35 + k * .37) % 1; g.dots([px], [-2.65 + z * 4.2], C["foam"], a, 2.4, .7); g.rect(px - .10, -2.95, px + .10, -2.68, C["pale"] * .9, a, .15, .02)
        if x > self.X0 + .02: g.line([(self.X0, self.Y1), (x, self.Y1)], C["pencilhi"], .07, 1, .2, dash=[.2, .14]); g.line([(self.X0, self.Y3), (x, self.Y3)], C["gold"], .15, 1, .9); g.disc(x, self.Y3, .15 + .03 * np.sin(t * 5), C["gold"], 1, 1.2)
        if v["end"] > .01: s = (t * .5) % .34; g.line([(self.X1 + .25 + s, self.Y3), (6.8, self.Y3)], C["gold"], .10, .75 * v["end"], .4, dash=[.2, .14])


class SeatsScene(Sc):
    sid, T = "s07", T
    def construct(self):
        m = Trip(guess=4.); N = named(m); y = label("your five words", 0, 3.5, 34, INK); self.play(m.come(.3), FadeIn(N), FadeIn(y), run_time=.35); self.on("a1", "empty", d=-.35); E = VGroup(plate("empty", -3.1, .4, 38, GOLD, GOLD), plate("empty", 3.1, .4, 38, GOLD, GOLD)); self.play(FadeIn(E), run_time=.3)
        self.on("a2", "busy", d=-.2); self.play(FadeOut(E), run_time=.25); self.play(m.to("others", 290), run_time=2.6); self.on("a2", "yours", d=-.1); g = label("one word, four guesses", 0, 3.5, 34, GREY); self.play(FadeOut(y), m.to("grey", 1), run_time=.35); self.play(FadeIn(g), run_time=.3); self.on("a2", "chef", d=-.2); self.play(Indicate(N[1], 1.25, WARM), run_time=.8); self.on("a2", "fewer", d=-.2); f = label("fewer than 3½ of 5 count", 0, -3.4, 40, GOLD); self.play(FadeIn(f), run_time=.35)
        # ---- somebody pays
        self.until(T["a3"] - .3); bye(self); m = Board(); self.play(m.come(.3), run_time=.35); self.on("a3", "nobody", d=-.2); z = label("nothing else to do", 3.7, 1.6, 42, SOFT); self.play(FadeIn(z), run_time=.3); self.on("a3", "but", d=-.1); self.play(FadeOut(z), m.to("busy", 1), run_time=.5); self.on("a3", "busy", d=0); self.play(m.to("pile", 27), run_time=2.9, rate_func=linear); l = label("somebody else's time", 3.9, 2.6, 38, WRONG); self.play(FadeIn(l), run_time=.3)
        # ---- measured
        self.until(T["b1"] - .3); bye(self); m = Pages(); n = VGroup(RoundedRectangle(width=7.4, height=2.9, corner_radius=.3, stroke_width=0, fill_color="#0E1017", fill_opacity=.9), label("vLLM", 0, .35, 120, INK), label("October 2024", 0, -.85, 42, SOFT)).set_z_index(6); self.play(m.come(.3), FadeIn(n), run_time=.35); self.on("b1", "it", d=.35); bye(self); m = Answers(); s = src("vLLM, October 2024 · Llama 3 70B, four H100 · heights read off their chart"); k = VGroup(says("how long an answer takes", -6.7, 3.35, 44, INK), Square(.4, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([-6.5, 2.68, 0]), says("without guessing", -6.1, 2.54, 40, INK), Square(.4, stroke_width=0, fill_color="#787D88", fill_opacity=1).move_to([-6.5, 2.0, 0]), says("with guessing", -6.1, 1.86, 38, GREY)); ql = lambda i, s: label(s, m.XS[i], -3.2, 48, INK); self.play(m.come(.2), m.to("up", 1), FadeIn(k), FadeIn(s), FadeIn(ql(0, "1 a second")), run_time=.9); self.on("b1", "one", 1, -.2); a = label("1.5 times as fast", m.XS[0], .75, 46, GOLD); self.play(FadeIn(a), run_time=.3)
        self.on("b1", "eight", d=-.2); self.play(m.to("up", 2), FadeIn(ql(1, "8 a second")), run_time=.8); self.on("b1", "hardly", d=0); a = label("hardly a difference", m.XS[1] + .25, 1.7, 38, SOFT); self.play(FadeIn(a), run_time=.3); self.on("b1", "ten", d=-.2); self.play(m.to("up", 3), FadeIn(ql(2, "10 a second")), run_time=.8); a = label("1.4 times as long", m.XS[2] - .35, 3.2, 42, WRONG); self.play(FadeIn(a), run_time=.3)
        # ---- it depends, and an open end
        self.until(T["c1"] + .7); bye(self); m = Three(); self.play(m.come(.2), run_time=.2); L = [says(q, -2.3, y, 50, INK) for q, y in (("the model?", 2.3), ("the chip?", -.1), ("how often the guesses hold?", -2.5))]
        for k, (q, w) in enumerate(zip(L, ("model", "chip", "often"))): self.on("c1", w, d=-.35); self.play(FadeIn(q, shift=UP * .2), m.to(f"a{k}", 1), run_time=.35)
        self.on("c1", "metas", d=-.4); bye(self); m = Flat(); s = src("Gloeckle et al., 2024, Figure S10"); o = VGroup(label("1 text", -6.1, -3.35, 34, SOFT)); self.play(m.come(.25), FadeIn(s), FadeIn(o), run_time=.3); x3 = says("three times as fast", -6.45, 2.5, 50, GOLD); x1 = plate("one word a trip", -4.6, -.75, 30, GREY); self.play(m.to("go", 1), FadeIn(x3), FadeIn(x1), run_time=self.left("c1", "board", d=-.1), rate_func=linear); e = label("42 texts", 3.6, -3.35, 38, INK); self.play(FadeIn(e), run_time=.25); self.on("c1", "happened", d=-.2); q = label("?", 5.5, 2.55, 90, GOLD); self.play(m.to("end", 1), FadeIn(q), run_time=.4); self.close(END, .2)
