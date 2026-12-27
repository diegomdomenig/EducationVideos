"""11.3, scene 6: what gets the votes? Mistakes that nobody saw, a cheerful tone, and length."""
from kit import *

T = dict(a1=0.4, a2=17.7, b1=29.8, b2=42.8, c1=52.3, c2=66.0)
END = 81.4
MUSIC = [(0, .45), (12, .55), (25, .6), (30, .5), (43, .4), (52, .55), (66, .6), (78, .4)]
CROWD, EXPERT = (1025, 970, 1091), (892, 1029, 1162); KIND = ("long, with mistakes", "short, correct", "long, correct"); WX = lambda s, z=.052: (s - 1027) * z


class Study(Pic):
    """Three kinds of answers on the rail, placed by the crowd and then by twenty experts. show0..2: they are there. ex: from crowd to experts. marks: red rings. votes: a stream of votes from below."""
    base = dict(dim=.12, show0=0., show1=0., show2=0., ex=0., marks=0., votes=0., lens=0.); YW = -1.35
    def x(self, k): f = sm(0, 1, self["ex"]); return WX(CROWD[k]) * (1 - f) + WX(EXPERT[k], .041) * f
    def draw(self, g, v, t):
        rail(g, self.YW, t); n = 11
        for k in range(3):
            a = v[f"show{k}"]; x = self.x(k); lift = 1.5 * math.sin(math.pi * v["ex"]) * (k == 1); tall = 4.1 if k != 1 else 2.15; y = self.YW + .55 + tall / 2 + lift + (1 - a) * .8
            if a <= .01: continue
            g.line([(x, self.YW), (x, self.YW + .7 + lift)], C["brass"], .08, a); sheet(g, x, y, 2.35, tall, 9 if k != 1 else 4, k, 3 if k == 0 and v["marks"] > .5 else 0, a, False, C[("copper", "jade", "violet")[k]]); orb(g, x, self.YW, .30, None, a)
        L = v["lens"]; crowd(g, n, -4.95, t, 2.0, lit=[(.35 + .45 * abs(math.sin(t * 2.4 + k * 2))) if v["votes"] > 0 else .2 + .5 * L for k in range(n)], seed=1)
        if L > .01:
            for k in range(n): x, y = stand(k, n, -4.95, 2.0); lens(g, x + .42, y - .55 + .05 * math.sin(t * 2 + k), .27, L)
        if v["votes"] > 0:
            vis = [k for k in range(3) if v[f"show{k}"] > .5] or [None]
            for i in range(24):
                u = (t * .5 + i / 24) % 1; k = vis[i % len(vis)]; x0, y0 = stand(i * 7 % n, n, -4.95, 2.0); x1 = self.x(k) if k is not None else (-3.6, 0, 3.6)[i % 3]; y1 = self.YW + (1.5 if k is not None else 3.4); token(g, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + 1.0 * math.sin(math.pi * u), .19, None, v["votes"] * min(1, 5 * u, 5 * (1 - u)), .8)


class Tone(Pic):
    """A cheerful face and a plain one. thumbs: they rise. big: the smile grows too wide."""
    base = dict(dim=.2, big=1., thumbs=0., plain=1., grow=0.)
    def draw(self, g, v, t):
        if v["thumbs"] > .01:
            for k in range(16): u = (t * .22 + k / 16) % 1; s = -1 if k % 2 else 1; xx = s * (3.7 + (k * .618 % 1) * 2.9); thumb(g, xx, -4.6 + 9.2 * u, .85, v["thumbs"] * min(1, 6 * u, 6 * (1 - u)))
        x = -3.45 * v["plain"]; smile(g, x, .45 - .45 * v["grow"], 2.1 + 1.0 * v["grow"], v["big"], t)
        if v["plain"] > .01: smile(g, 3.45, .45, 2.1, 0., t + 1.7, v["plain"], .08, rgb("#B7A3AE"))


class Style(Pic):
    """Length and layout get places of their own. drop: they land on the rail. vote: a vote for a long answer comes and splits. big: length grows."""
    base = dict(dim=.25, drop=0., vote=0., push=0., big=0.); YW = -.55; XB = (-5.55, 5.55); XS = (-2.6, 0., 2.6)
    def tile(self, k): return self.XS[k]
    def draw(self, g, v, t):
        rail(g, self.YW, t)
        for k, x in enumerate(self.XB): orb(g, x, self.YW + .18 * v["push"] * (k == 1), 1.32, C[("violet", "jade")[k]], 1, .35 + .4 * v["push"] * (k == 1))
        for k, x in enumerate(self.XS):
            f = CL(v["drop"] * 1.6 - k * .3); y = self.YW + (1 - f) ** 2 * 6; s = 1 + (.10 * v["push"] + .15 * v["big"]) * (k == 0) - .10 * v["big"] * (k > 0)
            if f > 0:
                w, h = 1.16 * s, 1.55 * s; paper(g, x - w, y - h, x + w, y + h, min(1, 2 * f), None, None, .12 + .5 * (k == 0) * max(v["push"], v["big"])); P = lambda a, b: (x + a * 2.05 * s, y + b * 2.5 * s)
                if k == 0: [g.line([P(-.42, .46 - .15 * q), P(.42 - .2 * (q == 6), .46 - .15 * q)], C["pen"], .11) for q in range(7)]
                elif k == 1: [(g.disc(*P(-.38, .36 - .24 * q), .12, C["copper"]), g.line([P(-.2, .36 - .24 * q), P(.4, .36 - .24 * q)], C["pen"], .11)) for q in range(4)]
                else: g.line([P(-.36, .38), P(.36, .38)], C["ink2"], .34); [g.line([P(-.4, .08 - .16 * q), P(.4, .08 - .16 * q)], C["pen"], .11) for q in range(4)]
        u = v["vote"]
        if 0 < u < 1:
            p0, mid = np.array([1.4, 4.4]), np.array([1.4, 2.0])
            if u < .4: token(g, *(p0 + (mid - p0) * (u / .4)), .55, None, 1, 1.)
            else: w = (u - .4) / .6; w = w * w * (3 - 2 * w); a = mid + (np.array([self.XS[0], self.YW + 1.2]) - mid) * w; b = mid + (np.array([self.XB[1], self.YW + 1.0]) - mid) * w; hop = .8 * math.sin(math.pi * w); token(g, a[0], a[1] + hop, .42, None, 1, 1.); token(g, b[0], b[1] + hop, .34, None, 1, 1.)


class Moves(Pic):
    """Threads from a model's place without the correction (left) to its place with it (right). Only the first sixty places are drawn, or the threads would hide each other. go: they're drawn. gold: light on those that move more than ten places."""
    base = dict(dim=.6, go=0., gold=0.)
    def draw(self, g, v, t):
        top = 60; y = lambda r: 2.55 - (np.minimum(r, 66) - 1) / 59 * 5.4; s = np.linspace(0, 1, 16); e = s * s * (3 - 2 * s); far = np.abs(RAW - np.arange(1, 437)) > 10; X = 6.2
        for q in (False, True):
            for k in np.flatnonzero((far == q)[:top]):
                f = CL(v["go"] * 1.6 - k / top * .6); m = max(2, int(16 * f))
                if f <= 0: continue
                a = (.8 - .45 * v["gold"]) if not q else .8 + .2 * v["gold"]; g.line(list(zip(-X + 2 * X * s[:m], y(RAW[k]) + (y(k + 1) - y(RAW[k])) * e[:m])), C["copper"] if not q else mixc(C["copper"], C["gold"], v["gold"]), .055 + .045 * q * v["gold"], a * (.88 + .12 * math.sin(t * 2 + k)), .08 + .35 * q * v["gold"])
        for r in range(1, top + 1): g.disc(-X, y(r), .055, C["cream"], 1); g.disc(X, y(r), .055, C["cream"], min(1, v["go"] * 1.2))


class Weigh(Pic):
    place = "station"; base = dict(dim=.4)
    def draw(self, g, v, t): crowd(g, 9, -4.95, t, 1.9, seed=4, lit=[.2] * 9)


class StyleScene(Sc):
    sid, T = "s06", T
    def construct(self):
        self.at("hall"); m = Study(start=HAND); self.add(m); q0 = label("What do they vote for?", 0, 2.2, 74, INK, "BOLD"); self.on("a1", "what", d=-.2); self.play(FadeIn(q0), m.to("votes", 1), run_time=.4)
        self.until(T["a1"] + 4.9); c = cite("Wu & Aji 2023, Style Over Substance").move_to([6.75, 3.72, 0], aligned_edge=RIGHT); self.play(FadeOut(q0), m.to("votes", 0), run_time=.3); self.play(m.to("show0", 1), FadeIn(c), run_time=.5); self.on("a1", "mistakes", d=-.2); self.play(m.to("marks", 1), run_time=.4); self.on("a1", "people", 1, d=-.4); self.play(m.to("show1", 1), m.to("votes", 1), run_time=.5)
        def tags(k): return VGroup(*[follow(label(s, 0, 0, 37, INK, "BOLD"), lambda k=k, d=d: (max(m.x(k), -5.0), m.YW - .60 - .46 * d)) for d, s in enumerate(KIND[k].split(", "))]).set_z_index(6)
        W = [tags(k) for k in range(3)]; self.on("a1", "long", d=-.2); self.play(FadeIn(W[0]), run_time=.3); self.on("a1", "short", d=-.2); self.play(FadeIn(W[1]), run_time=.3); who = label("the crowd", -3.75, 2.3, 58, WARM, "BOLD"); self.play(FadeIn(who), run_time=.3)
        self.on("a2", "best", d=-.1); self.play(m.to("show2", 1), FadeIn(W[2]), run_time=.5); self.on("a2", "authors", d=-.2); s = VGroup(label("the authors:", -3.75, 2.75, 44, INK), label("few checked", -3.75, 2.0, 44, INK)); self.play(FadeOut(who), run_time=.15); self.play(FadeIn(s), run_time=.3); self.on("a2", "when", d=-.1); self.play(FadeOut(s), m.to("votes", 0), m.to("lens", 1), run_time=.35); who = label("20 experts", -3.75, 2.3, 54, GOLD, "BOLD"); self.play(FadeIn(who), run_time=.25)
        self.on("a2", "put", d=-.8); self.play(*[FadeOut(w) for w in W], FadeOut(who), run_time=.15); self.play(m.to("ex", 1), run_time=1.2); W = [tags(k) for k in range(3)]; who = label("20 experts", .1, 2.6, 80, GOLD, "BOLD"); self.play(*[FadeIn(w) for w in W], FadeIn(who), run_time=.25)
        # ---- tone
        self.until(T["b1"] - .2); m = Tone(); c = cite("Arena, April 2025, Does Sentiment Matter Too?"); self.show(m, c); L = VGroup(label("very cheerful", -3.45, -2.25, 54, INK), label("neutral", 3.45, -2.25, 54, SAND)); self.on("b1", "very", d=-.3); self.play(FadeIn(L), run_time=.3); self.on("b1", "neutral", d=.1); N = VGroup(label("64", -3.45, -3.45, 96, GOLD, "BOLD"), label("36", 3.45, -3.45, 96, SAND, "BOLD")); self.play(FadeIn(N), run_time=.3); self.on("b1", "about", d=-.2); p = plate("= 100 points", 0, 3.2, 54, GOLD, GOLD); self.play(FadeIn(p), run_time=.3); self.on("b1", "better", d=-.4); self.play(FadeOut(p), run_time=.2); p = plate("or are better models more cheerful?", 0, 3.2, 48, INK, BRASS); self.play(FadeIn(p), run_time=.3)
        self.until(T["b2"]); self.play(*[FadeOut(o) for o in (L, N, p, c)], m.to("plain", 0), m.to("grow", 1), run_time=.5); c = cite("OpenAI, May 2025, Expanding on What We Missed with Sycophancy"); self.play(FadeIn(c), run_time=.2); self.until(T["b2"] + 3.3); self.play(m.to("big", 1.9), run_time=1.5); self.on("b2", "thumbs", d=-.3); self.play(m.to("thumbs", 1), run_time=.5); self.play(m.to("big", 2.25), run_time=1.6)
        # ---- style competes too
        self.until(T["c1"] - .2); m = Style(); c = cite("Arena, August 2024, Does Style Matter?"); B = VGroup(label("model", -5.55, -2.75, 52, INK), label("model", 5.55, -2.75, 52, INK)); self.show(m, c, B); self.on("c1", "length", d=-.8); self.play(m.to("drop", 1), run_time=2.6, rate_func=linear); S = VGroup(*[label(s, x, -3.32, 48, WARM) for s, x in zip(("length", "lists", "headings"), Style.XS)]); self.play(FadeIn(S), run_time=.3)
        self.on("c1", "long", d=-.5); w = plate("a vote for a long answer", -1.6, 3.2, 56, INK); self.play(FadeIn(w), run_time=.3); self.play(m.to("vote", .4), run_time=1.0, rate_func=linear); self.on("c1", "part", d=-.1); self.play(m.to("vote", .999), run_time=1.3, rate_func=linear); m.set(vote=0.); self.play(FadeOut(w), m.to("push", 1), run_time=.6)
        self.until(T["c2"] + .1); self.play(m.to("big", 1), run_time=1.0); self.play(bump(S[0], 1.3), run_time=.8)
        self.until(T["c2"] + 2.6); m = Moves(go=.15); c = cite("the first 60 places. Arena, text, 24 December 2026. Data: CC BY 4.0"); H = VGroup(says("place, plain votes", -6.5, 3.2, 48, SAND), says("place, style taken out", 6.5, 3.2, 48, INK, right=True)); self.show(m, c, H); self.play(m.to("go", 1), run_time=2.6, rate_func=linear); self.on("c2", "moves", d=-.2); self.play(m.to("gold", 1), run_time=.6); w = plate("228 of 436 move over 10 places", 0, -.2, 54, GOLD, GOLD); self.play(FadeIn(w), run_time=.3)
        self.until(T["c2"] + 10.1); m = Weigh(); n = neat(-3.4, .1); self.show(m, n, tag()); self.on("c2", "count", d=-.5); g_ = VGroup(*[SurroundingRectangle(n[k], color="#2E8F75", buff=.07, corner_radius=.08, stroke_width=6) for k in (2, 3, 4)]).set_z_index(6); cl = VGroup(label("the style:", 3.5, 2.05, 60, INK), label("counted", 3.5, 1.05, 74, JADE, "BOLD")); self.play(FadeIn(g_), FadeIn(cl), run_time=.3); self.on("c2", "nobody", d=-.2); r = VGroup(pen_circle(n[4][-5:].get_center(), .68, .36), VGroup(label("the mistake:", 3.5, -.6, 60, INK), plate("not counted", 3.55, -1.72, 70, "#FF8A7E", WRONG))).set_z_index(8); self.play(FadeOut(g_), Create(r[0]), FadeIn(r[1]), run_time=.6); self.hand(END, Board(top=1., blur=.6, ranges=1.), cite(ARENA))
