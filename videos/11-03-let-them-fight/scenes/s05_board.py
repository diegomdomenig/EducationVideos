"""11.3, scene 5: the luck of the votes, and the arena's real board. Scores: Arena Leaderboard Dataset, CC BY 4.0."""
from kit import *
from s06_style import Study

T = dict(a1=0.1, a2=9.4, b1=18.5, c1=35.6, d1=44.5, d2=55.1)
END = 65.4
MUSIC = [(0, .5), (9, .6), (18, .75), (24, .6), (33, .3), (36, .5), (45, .45), (55.6, .7), (63.6, .5)]


class Two(Pic):
    """Two ranges on one scale. close: 0 far apart, 1 overlapping."""
    base = dict(dim=.4, close=0.)
    def draw(self, g, v, t):
        o = v["close"]
        for y, c, col in ((.65, 3.42 - 1.5 * o, C["jade"]), (-2.2, -3.42 + 1.5 * o, C["violet"])):
            c += .03 * math.sin(t * 2 + y); g.rect(c - 3.2, y - 1.2, c + 3.2, y + 1.2, col * .72, 1, .35, .18, mixc(col, C["cream"], .4), .06, 1); g.rect(c - 3.05, y + .55, c + 3.05, y + .95, C["hot"], .14, 0, .15); orb(g, c, y, .62, C["brass"], 1, .5)
        if o > .55: a = sm(.55, 1, o); g.rect(-1.28, -3.5, 1.28, 1.95, C["gold"], .26 * a, .5, .05); g.line([(-1.28, -3.5), (1.28, -3.5), (1.28, 1.95), (-1.28, 1.95)], C["gold"], .06, a, .5, True)
        else: g.line([(0, -3.55), (0, 2.0)], C["gold"], .10, 1 - o / .55, .7, dash=[.28, .22])


class BoardScene(Sc):
    sid, T = "s05", T
    def construct(self):
        self.at("hall"); n = Net(go=1., axis=1., springs=.16, dashes=1.); q = numbers(n); tg = tag(); self.add(n, q, tg); self.play(n.to("dashes", 0), n.to("springs", .45), run_time=.5); self.on("a1", "right", d=-.2); r = plate("ring: the true place", -4.6, 3.4, 33, CREAM); self.play(n.to("rings", 1), FadeIn(r), run_time=.5); self.on("a1", "first", d=-.2); self.play(n.to("first", 1), n.to("springs", .25), run_time=.4); self.play(bump(q[0], 1.4), bump(q[1], 1.4), run_time=1.0); self.on("a1", "almost", d=-.2); e = plate("182 and 180", 5.2, -2.4, 38, GOLD, GOLD); self.play(FadeIn(e), run_time=.3)
        self.until(T["a2"] - .2); self.play(FadeOut(r), FadeOut(e), n.to("first", 0), n.to("springs", .6), run_time=.3); self.play(n.to("rnd", 5), run_time=3.2, rate_func=linear); self.play(n.to("stair", 1), n.to("springs", 0), n.to("rnd", 14), run_time=1.5, rate_func=linear); c = plate("1,000 rounds", -4.2, 2.6, 56, INK, BRASS); self.play(FadeIn(c), n.to("rnd", 40), run_time=.8, rate_func=linear); self.play(n.to("rnd", 119), n.to("ranges", 1), run_time=1.7, rate_func=linear)
        # ---- the real board
        self.until(T["b1"] - .2); b = Board(grow=.3); ci = cite(ARENA); self.show(b, ci); self.play(b.to("grow", 1), run_time=2.6, rate_func=linear); h = plate("Arena, 24 December 2026", 2.2, 3.25, 48, INK); self.on("b1", "christmas", d=-.2); self.play(FadeIn(h), run_time=.3); self.on("b1", "436", d=-.2); h2 = plate("436 models", 4.3, 2.1, 64, GOLD, GOLD); self.play(FadeIn(h2), run_time=.3)
        self.on("b1", "one", d=-.7); self.play(FadeOut(h), FadeOut(h2), run_time=.2); self.play(b.to("n", 2.6), b.to("top", 1), run_time=1.0); x1, x2 = b.x(1), b.x(2); y0, y1 = b.y(SC[1]), b.y(SC[0]); s = VGroup(label("1552", x1, y1 - 1.35, 104, DARKINK, "BOLD"), label("1529", x2, y0 - 1.35, 104, DARKINK, "BOLD")).set_z_index(5); br = VGroup(DashedLine(A(x1 + 2.25, y1), A(x2 + 1.5, y1), color=GOLD, stroke_width=8), DoubleArrow(A(x2, y0 + .1), A(x2, y1 - .02), color=GOLD, stroke_width=12, buff=0, tip_length=.38)).set_z_index(5); l = says("23 points", x2 + .45, (y0 + y1) / 2 - .22, 74, GOLD); self.play(FadeIn(s), run_time=.2); self.on("b1", "23", d=-.2); self.play(FadeIn(br), FadeIn(l), run_time=.35)
        self.on("b1", "often", d=-.1); self.play(bump(s[0], 1.12), bump(s[1], 1.12), run_time=1.0); z = plate("wins  ?  in 100", 3.6, 2.95, 64, GOLD, GOLD); self.play(FadeIn(z), run_time=.3); self.until(T["b1"] + 14.6); self.play(bump(z, 1.1), run_time=1.1)
        # ---- a hundred votes
        self.until(T["c1"] - .3); m = Votes(fall=.45); self.show(m); G = lambda a, w, l, col=INK: VGroup(plate(a, 0, 3.35, 60, col), label(w, -3.55, 1.45, 130, GOLD, "BOLD"), label(l, 3.55, 1.45, 130, VIOLET, "BOLD")); k = G("23 points", "53", "47"); self.play(m.to("fall", 1), run_time=1.1, rate_func=linear); self.play(FadeIn(k), run_time=.25)
        self.on("c1", "points", d=-.6); self.play(FadeOut(k), run_time=.15); k = G("100 points", "64", "36"); self.play(m.to("left", 64), run_time=.9); self.play(FadeIn(k), run_time=.25); self.on("c1", "10", d=-.2); self.play(FadeOut(k), run_time=.15); k = G("10 points", "51", "49"); self.play(m.to("left", 51), run_time=1.0); self.play(FadeIn(k), run_time=.25)
        # ---- the arena's rule
        self.until(T["d1"] - .2); m = Two(); self.show(m); w = plate("no overlap: almost certainly above", 0, 3.1, 52, INK); self.on("d1", "counts", d=-.2); self.play(FadeIn(w), run_time=.3); self.on("d1", "cautious", d=-.4); self.play(FadeOut(w), run_time=.2); self.play(m.to("close", 1), run_time=1.0); w = plate("overlap: there may still be a difference", 0, 3.1, 48, GOLD, GOLD); self.play(FadeIn(w), run_time=.3)
        self.until(T["d2"] - .3); b = Board(n=18., ranges=1., top=1.); ci = cite(ARENA); nums = VGroup(*[label(str(p), b.x(p), -3.22, 32, DARKINK, "BOLD") for p in range(1, 19)]).set_z_index(5); self.show(b, ci, nums); self.until(T["d2"] + 1.1); self.play(bump(nums[6], 1.5), run_time=.6); self.play(b.to("seven", 1), run_time=.9); w = plate("7th: anywhere from 6 to 17", 1.9, 2.75, 54, GOLD, GOLD); self.play(FadeIn(w), run_time=.3)
        self.on("d2", "only", d=-.2); self.play(b.to("seven", 0), FadeOut(w), b.to("blur", 1), run_time=.6); w = plate("a place to itself", -2.4, 2.95, 62, GOLD, GOLD); self.play(FadeIn(w), run_time=.3); self.on("d2", "nobody", d=-.2); self.play(FadeOut(nums), FadeOut(w), b.to("n", 436), run_time=1.0); self.play(b.to("marks", 1), run_time=.4); w = VGroup(says("10th", b.x(10) + .35, b.y(SC[9]) + .42, 60, INK), label("300th", b.x(300), b.y(SC[299]) + .65, 60, INK)).set_z_index(6); self.play(FadeIn(w), run_time=.3); self.hand(END, Study())
