"""9.4, scene 7: dessert."""
from kit import *

T = dict(a1=0.5, b1=10.2, c1=18.4, c2=28.5, d1=39.8, e1=48.5)
END = 66.1
MUSIC = [(0, .5), (10, .6), (17, .4), (28, .35), (35.5, .4), (37, .9), (40, .6), (48, .35), (60, .6), (64, .7)]
NOTE = ["Before ordering food:", "Mia can’t have nuts"]


class Along(Painted):
    """Pages run past to the left, and the gold note keeps its place at the end. u: pages so far."""
    def __init__(self, **v): digits(); self.l = [Word(s, 44, INKB) for s in NOTE]; self.pg = Word("pages", 44, SOFT); self.said = "0"; super().__init__(Along.paint, -5, **(dict(u=0., count=0., note=0.) | v))
    def tick(self, dt): self.said = str(int(round(self["count"])))
    def paint(self, c, v):
        a, u, y = v["a"], v["u"], -1.35; rect(c, 0, y, 14.6, 4.2, DARK, a); [stroke(c, [(-7.3, y + s * 2.1), (7.3, y + s * 2.1)], .03, EDGE, a) for s in (-1, 1)]; i = int(u)
        for j in range(max(0, i - 5), i + 1): s = ease(0, .6, u - j) if j == i else 1.; leaf(c, -.95 - 2.75 * (u - j) + 1.2, y - .8 * (1 - s), 2.5, 3.4, a * s, 7, j)
        ring(c, -2.6, 2.35, 1.10, .15 * self.time + u * .5, a, self.time); number(c, self.said, 2.2, 2.65, 1.35, a); self.pg.draw(c, 2.2, 1.62, 1., a); n = ease(0, 1, v["note"])
        if n > .01: X, Y = 4.05, y + 3.5 * (1 - n); glow(c, X, Y, 4.0, GOLDB, .45 * n * a); rect(c, X + .1, Y - .1, 5.5, 2.9, "#000000", .4 * n * a); rect(c, X, Y, 5.5, 2.9, GOLDB, n * a); [w.draw(c, X, Y + .55 - 1.1 * k, min(1., 5.0 / w.w), n * a) for k, w in enumerate(self.l)]


class Gate(Painted):
    """The lemon cake waits on the left, and the hand holds it back with its palm to us. palm: 0 pressing, 1 open. go: the hand leaves and the cake may pass."""
    def __init__(self, **v): super().__init__(Gate.paint, -5, **(dict(palm=0., come=0., go=0.) | v))
    def paint(self, c, v):
        a = v["a"]; glow(c, -3.6 + 3.6 * ease(0, 1, v["go"]), -.2, 4.6, "#FFFFFF", .22 * a); cake(c, -3.6 + 3.6 * ease(0, 1, v["go"]), -2.35, 1.75, "lemon", a, 12, 0., self.time); w = ease(0, 1, v["come"]) * (1 - ease(0, .6, v["go"])); base = np.array([12.0, -8.5])
        if w > .01: at = base + (np.array([3.0, 1.55]) - base) * w; hand(c, self.px, at, base, ("press", "open", clip(v["palm"])), a, k=2.1, palm=clip(v["palm"]))


def pen_and_note(m, c, v):
    """The gold note, close, and the pen that wrote it."""
    a = v["a"]; c.save(); c.rotate(.035); glow(c, -.6, .2, 7.5, GOLDB, .35 * a); rect(c, -.45, -.02, 11.0, 5.2, "#000000", .4 * a); rect(c, -.6, .15, 11.0, 5.2, GOLDB, a); [w.draw(c, -.6, 1.15 - 2.0 * k, 9.6 / w.w * (.92 if k == 0 else 1.), a) for k, w in enumerate(m.l)]; c.restore()
    c.save(); c.translate(5.0 + .25 * np.sin(.6 * m.time), -1.0); c.rotate(-.55); rect(c, .08, -.08, .46, 5.4, "#000000", .35 * a); shade(c, -.23, 0, .23, 0, [(0, "#3A4254", a), (.4, "#8D97AB", a), (1, "#2A3040", a)]); c.rectangle(-.23, -2.2, .46, 4.9); c.fill(); poly(c, [(-.23, -2.2), (.23, -2.2), (.03, -3.0), (-.03, -3.0)], "#D8DEEA", a); rect(c, 0, 2.2, .50, .18, "#D8DEEA", a); c.restore()


class Dessert(S):
    T, sid = T, "s07_dessert"
    def construct(self):
        A = Along(a=0.); il = tag("illustration: this run is written by hand"); self.add(A); self.play(A.to("a", 1), FadeIn(il), A.to("u", .5, rate_func=linear), run_time=.4); self.play(A.to("u", 2.5, rate_func=linear), A.to("count", 3.), run_time=self.left("a1", "note", d=-.3)); self.play(A.to("note", 1.), A.to("u", 3.2, rate_func=linear), run_time=.8); self.play(A.to("u", 9., rate_func=linear), A.to("count", 20.), run_time=self.left("b1", d=-.1)); self.play(A.to("u", 30., rate_func=smooth), A.to("count", 200., rate_func=smooth), run_time=1.7)
        # ---- the baker's list, with the note beside it
        B = Board(["apple", "chocolate", "marzipan", "cherry", "lemon", "plum"], [34, 38, 39, 36, 34, 33], a=0.); G = Letter(["Before ordering food: Mia can’t have nuts"], mark=0, gold=1., a=0., w=13.3, size=48, pitch=1.05, y=-2.55); self.on("b1", "bakers", d=-.3); self.swap([A], [B, G], t=.45); self.play(B.to("lit", 1), run_time=.2); self.play(B.to("at", 2., rate_func=linear), run_time=1.1); self.on("b1", "so", d=-.1); self.play(B.to("at", 4., rate_func=smooth), run_time=1.3); self.play(B.to("only", 1.), run_time=.4)
        # ---- not quite yet
        N = Painted(garden, a=0., food=1., big=1., cand=1., lit=0., night=1.); N.kind = "lemon"; self.until(self.T["c1"] - .3); D0 = Gate(a=0., go=1.); self.swap([B, G], [D0], t=.5); s = src("Wang et al. 2026, Table 1"); H = Hundred(a=0., red=30.); self.on("c1", "when", d=-.2); self.swap([D0, il], [H], t=.5); h1 = big("after the summary: 30 of 100", 0, 3.2, 62); self.play(FadeIn(h1), FadeIn(s), run_time=.35); self.on("c1", "became", d=-.1); h2 = big("rule repeated: 13 of 100", 0, 3.2, 62); self.play(FadeOut(h1), run_time=.15); self.play(FadeIn(h2), H.to("red", 13., rate_func=linear), run_time=1.1)
        # ---- the program asks
        D = Gate(a=0.); self.until(self.T["c2"] - .3); self.swap([H, h2, s], [D], t=.5); self.play(FadeIn(il), D.to("come", 1.), run_time=.8); self.on("c2", "stop", d=-.2); self.play(D.to("palm", 1.), run_time=.5); D.set(palm=1.); q = card("Order this cake?", -1.6, 3.05, 58, INK, INK); self.on("c2", "ask", d=-.2); self.play(FadeIn(q), run_time=.35); self.on("c2", "is", d=-.2); q2 = card("Anything Mia can’t have?", -1.6, 3.05, 58, GOLDB, GOLDB); self.play(FadeOut(q), run_time=.15); self.play(FadeIn(q2), run_time=.3); self.on("c2", "there", 2, d=-.1); q3 = card("No. Go ahead.", 0, 3.05, 58, INK, INK); self.play(FadeOut(q2), D.to("go", 1.), run_time=.45); self.play(FadeIn(q3), run_time=.15)
        N.set(a=0., lit=0.); self.on("c2", "now", d=-.35); self.swap([D, q3], [N], t=.4); self.play(N.to("lit", 1., rate_func=linear), run_time=1.6)
        # ---- a bigger window
        C = City(n=4.2, d=60., tilt=26., gx=-0., gy=.3, reach=5., turn=30., a=0.); self.until(self.T["d1"] - .3); self.swap([N, il], [C], t=.6); w = card("a bigger window", 0, 3.15, 54, INK, INK); self.on("d1", "bigger", d=-.2); self.play(FadeIn(w), *C.many(_rate=linear, n=4.6, d=90., tilt=20., gy=.5), run_time=2.2); self.play(*C.many(_rate=rush_from, n=5., d=132., tilt=15.5, gy=.75, reach=2.6), run_time=3.2)
        self.on("d1", "doesnt", d=-.2); g = big("Mia?", 0, 1.75, 54, GOLDB); self.play(FadeOut(w), FadeIn(g), run_time=.5)
        # ---- who wrote the note
        P = Painted(pen_and_note, a=0.); P.l = [Word(s, 60, INKB) for s in NOTE]; self.until(self.T["e1"] - .3); self.swap([C, g], [P], t=.5); me = card("written by the narrator", -1.3, -3.3, 44, INK, INK); self.play(FadeIn(me), run_time=.3); self.on("e1", "3", d=-.2); me2 = card("three hours too early to know why", -1.3, -3.3, 44, INK, INK); self.play(FadeOut(me), run_time=.15); self.play(FadeIn(me2), run_time=.3)
        self.on("e1", "how", d=-.3); N.set(a=0., lit=1.); self.swap([P, me2], [N], t=.5); self.on("e1", "party", d=-.3); y = card("a success?", 0, 2.6, 72, INK, INK); self.play(FadeIn(y, scale=1.1), run_time=.4)
        self.until(END - 4.2); v = VGroup(label("Next", 0, .95, 36, SOFT), label("Practice Worlds", 0, -.35, 78, INK, "BOLD")).set_z_index(25); self.play(FadeOut(y), N.to("a", 0), run_time=.35); self.remove(N); self.play(FadeIn(v, shift=UP * .2), run_time=.5); self.close(END)
