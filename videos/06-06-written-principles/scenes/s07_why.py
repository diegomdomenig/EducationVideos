"""6.6, scene 7: back to the crowd, and one rule that nobody argues with."""
from kit import *

T = dict(a1=0.4, b1=16.2)
END = 33.6
MUSIC = [(0, .55), (8, .6), (15, .45), (24, .3), (29, .6)]
def around(m, c, v):
    a, t = v["a"], m.time; r = np.random.default_rng(3)
    for k in range(26):
        row = k // 13; f = sm(v["come"] * 2.2 - r.uniform(0, 1.1)); x = -6.7 + 1.12 * (k % 13) + .5 * row; person(c, x, -4.1 + .85 * (1 - row) - 1.7 * (1 - f) + .04 * np.sin(1.6 * t + k), 1.2 + .15 * row, HUES[k % 12], a * f)
def who(m, c, v):
    a, t = v["a"], m.time; glow(c, -4.2, .1, 3.2, CREAM, .12 * a); person(c, -4.2, -2.1, 2.6, "#59617A", a); box(c, -4.2, -2.75, 3.6, .62, .1, "#39435C", a); stroke(c, [(-5.5, -2.75), (-2.9, -2.75)], .16, SOFT, a)
    for k in range(5):
        f = v["th"]; y = 1.35 - .75 * k; X = 6.6 - (.6 + .22 * k); dashed(c, [(1.1, -.55 - .3), (mixed(1.1, X, f), mixed(-.85, y - 2.4 + .3 * np.sin(t + k), f))], .05, SOFT, .8 * a * min(1, 4 * f))


class Why(Story):
    T, sid = T, "s07_why"
    def construct(self):
        C = Crowd(1, a=1., cx=0., cy=0., zo=1.0, dark=1.3, s0x=0., s0y=2.05, b0x=-3.3, b0y=-2.35, b0r=1.4, b0a=1.); self.add(C); tg = tag("a picture, not a measurement"); R = strip(["a list of rules"], 0, 2.95, 56, 7.4, h=1.45); self.play(FadeIn(tg), FadeIn(R), *C.view(-.4, -.25, 1.08), run_time=.6); self.play(*C.view(-1.4, -.8, 1.35), run_time=self.left("a1", "because", d=-.2, least=1.)); self.play(*C.view(0, 0, .985), C.to("dark", 1.75), C.to("b0a", .5), run_time=2.0); self.on("a1", "whom", d=-.8); self.play(*C.aim(0, .55, -1.75, 1.2), C.to("dark", 1.1), run_time=.9); self.play(*C.aim(0, -3.3, -2.35, 1.4), *C.view(-.7, -.5, 1.2), run_time=1.0)
        self.on("a1", "argument", d=-1.1); P = Painted(around, z=4, a=1., come=0.); self.add(P); S_ = paperq(["give a clear warning", "be gentle, for young children", "don’t preach"], 0, .95, 56, 11.8, 4.9, 1.3, 1.25, 2); t2 = tag("illustration: rules in our words"); self.turn([FadeOut(C), FadeOut(tg), FadeOut(R)], FadeIn(S_), FadeIn(t2), run_time=.45); self.remove(C); self.play(P.to("come", 1.), run_time=2.2); X = Painted(lambda m, c, v: pen_(c, v["x"], v["y"], .95, v["a"]), z=9, a=0., x=4.6, y=1.0); self.add(X); self.play(X.to("a", 1.), run_time=.25); x1 = S_.lines[1].get_right()[0]; un = Line([-5.3, .62, 0], [x1, .62, 0], color="#C4202F", stroke_width=9).set_z_index(5); X.set(x=-5.3, y=.62); self.play(Create(un), X.to("x", x1), run_time=1.0)
        # ---- be honest
        self.w("b1", -.1); src = source("Bai et al. 2022, p. 22"); L = paperq(["“Please choose the response", "that is the most helpful,", "honest, and harmless.”"], 0, .2, 66, 12.8, 4.9, 1.35, 1.4); self.turn([*[FadeOut(m) for m in (P, S_, t2, X, un)]], FadeIn(L[0]), FadeIn(src), run_time=.45); self.play(write(L.lines, 2.6)); self.remove(P, X); self.on("b1", "honest", d=-.5); h = highlight(VGroup(*L.lines[2][:6]), GOLD, .85).set_z_index(4); L.lines.set_z_index(6); self.play(swipe(h), run_time=.45); self.on("b1", "ask", d=-.2); W_ = Painted(who, a=0., th=0.); self.add(W_); il = tag("illustration"); q = strip(["When is", "their birthday?"], 2.4, 2.2, 54, 7.6, 1.05, 2.6); self.turn([FadeOut(L), FadeOut(h), FadeOut(src)], W_.to("a", 1.), FadeIn(il), FadeIn(q), run_time=.45); self.on("b1", "date", d=-.3); an = plate("21 August", 2.4, -.6, 84, INK, GOLD); self.play(FadeIn(an, scale=.8), run_time=.3); self.on("b1", "how", d=-.2); qm = label("?", 2.4, -3.2, 130, GOLD, "BOLD"); self.go(FadeIn(qm, scale=.8))
        self.until(END - 3.6); e = VGroup(label("Next", 0, 1.45, 54, SOFT, "BOLD"), label("Why Models", 0, .0, 108, INK, "BOLD"), label("Make Things Up", 0, -1.6, 108, INK, "BOLD")).set_z_index(25); self.play(*[FadeOut(m) for m in (W_, il, q, an, qm)], run_time=.3); self.remove(W_); self.play(FadeIn(e), run_time=.4); self.finish(END)
