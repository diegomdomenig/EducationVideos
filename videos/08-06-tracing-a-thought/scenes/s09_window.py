"""8.6, scene 9: the eighth district, a look back with the pictures of the other films, and the weather in Austin."""
from kit import *
from city import City

T = dict(a1=1.0, b1=4.0, c1=18.1, d1=25.8, e1=33.6)
END = 50.3
MUSIC = [(0, .8), (4, .5), (18, .4), (27, .3), (31, .3), (33, .7), (47, .6)]
ENDL = [["you are so beautiful and", "I want to be with you forever."]]; ASK = "The weather in Austin right now is".split(); FAST = ("sunny", 58), ("hot", 14), ("cloudy", 9)


def disk(m, c, x, y, s, t, a=1.):
    """8.1: the board on the river, and the disc turned by hand."""
    e = spot(x, y, s, "E4"); board(c, x, y, s, 8., a, inner=True, over=dict(E4=t), rim=dict(E4=1.)); return e
def one(m, c, v):
    water(m, c, 0, 15, 1., bright=.8, seed=5); e = disk(m, c, 0, 0, 7.2, v["t"]); f = v["in"]; f > .01 and arrow(c, mix((7.0, .2), (4.9, .2), f), mix((5.6, .2), e + np.array([.5, 0]), f), .30, GOLD, min(1, 2 * f), .9, 1.)
def clocks(m, c, v):
    """8.4: the great clock, with its hand."""
    glow(c, 0, 0, 6, "#33456B", .5); great(c, 0, 0, 3.62); k = v["h"]; hand(c, 0, 0, 2.55, 14 * k, P, GOLD, 1., .15)
class Bend(Painted):
    """8.5: the arrow comes in, and the sentence bends."""
    def __init__(self, L, **v): self.L = L; super().__init__(Bend.paint, **(dict(n=0., g=0., b=0., arr=0.) | v))
    def paint(self, c, v):
        water(self, c, -5.2, 2.0, 1., -4.1, .1, .85, seed=2); f = v["arr"]; ribbon(c, road(-5.2, .0, v["b"], t=self.time), self.L, v["n"], GOLD, grow=v["g"], t=self.time); f > .01 and arrow(c, (-9 + 1.9 * f, -3.6), (mix(-9, -3.9, f)[()], -2.0), .32, GOLD, 1., .95, 1.)
def album(m, c, v):
    """The four pictures side by side, and what had to be done to each of them."""
    glow(c, 0, 0, 7.5, "#33456B", .35); S4 = [(-3.45, 1.95), (3.45, 1.95), (-3.45, -1.95), (3.45, -1.95)]
    for i, (x, y) in enumerate(S4):
        c.save(); c.rectangle(x - 3.3, y - 1.8, 6.6, 3.6); c.clip(); rect(c, x - 3.3, y - 1.8, 6.6, 3.6, "#141925")
        if i == 0: c.save(); c.translate(x, y); c.scale(.5, .5); water(m, c, 0, 14, 1., bright=.7, seed=5); disk(m, c, 0, 0, 6.6, v["r"]); c.restore()
        elif i == 1:
            c.save(); c.translate(x, y); q = v["r"]
            for j in range(5): g = np.radians(90 - 72 * j); arrow(c, (0, 0), (1.5 * np.cos(g), 1.5 * np.sin(g)), .10, GOLD if j == 1 else INK, 1., .32, .6)
            arrow(c, (0, 0), (1.45 * np.cos(.314) * q, 1.45 * np.sin(.314) * q), .20, "#5C96F5", clip(3 * q), .4, 1.); c.restore()
        elif i == 2: great(c, x, y, 1.66, marks=False); hand(c, x, y, 1.2, 14 + 8 * v["r"], P, GOLD, 1., .10)
        else: c.save(); c.translate(x - .2, y - .22); c.scale(.45, .45); water(m, c, -5.2, 2.0, 1., -4.1, .1, .85, seed=2); ribbon(c, road(-5.2, 0, mix(-1, 1, v["r"])[()], t=m.time), m.L, 1., GOLD, grow=1., t=m.time); arrow(c, (mix(-9, -7, v["r"])[()], -3.4), (mix(-9, -3.9, v["r"])[()], -2.0), .32, GOLD, 1., .95, 1.); c.restore()
        c.restore(); box(c, x, y, 6.6, 3.6, .02, BG, 0, None); [stroke(c, [(x - 3.3, y - 1.8), (x + 3.3, y - 1.8), (x + 3.3, y + 1.8), (x - 3.3, y + 1.8), (x - 3.3, y - 1.8)], .05, "#59617A")]; v["r"] > .01 and v["r"] < .99 and beam(c, x + (.3 if i == 0 else 0), y, np.sin(np.pi * v["r"]), .5, y + 1.8)
    v["q"] > .01 and (glow(c, 0, 0, 3, GOLD, .6 * v["q"]), disc(c, 0, 0, 1.15, "#241F10", v["q"]), stamp(c, T_("?", 170, GOLD), 0, 0, v["q"]))
def weather(m, c, v):
    """The sentence, the bars, the search through the tower, and the window."""
    a = 1 - v["win"]; sea(c, .35 * a); glow(c, 0, 0, 7, "#33456B", .4 * a); u = v["low"]; X1, X0 = [], []
    for row, y in ((ASK[:4], 1.25), (ASK[4:] + [None], -1.15)):          # as large as the first sentence of the film, on two lines
        W = [T_(w, 66)[1] + .50 if w else 3.3 for w in row]; x = -(sum(W) + .18 * (len(W) - 1)) / 2
        for w in W: X1.append((x + w / 2, y, w, 1.55)); x += w + .18
    W = [T_(w, 46)[1] + .34 for w in ASK] + [1.9]; k = min(1, 13.0 / (sum(W) + .1 * 7)); x = -(sum(W) + .1 * 7) * k / 2
    for w in W: X0.append((x + w * k / 2, -3.3, w * k, .98)); x += (w + .1) * k
    if v["aus"] > .01: capsule(c, "Austin", 0, .2, 1., GOLD, 100, v["aus"] * a, 1.2 + .03 * np.sin(2 * m.time), 1.6)
    p = .5 + .5 * np.sin(3.4 * m.time)
    for i, w in enumerate(ASK + [None]):
        x, y, bw, h = mix(X1[i], X0[i], u); z = clip(v["n"] - i) * a; gold = w in ("Austin", None); w is None and glow(c, x, y, 1.3 * h + .8, GOLD, (.25 + .25 * p) * z); box(c, x, y, bw, h, .18, "#241F10" if w is None else NODE, z, GOLD if gold else INK, .05); s = T_(w, 66) if w else T_("?", 100, GOLD); stamp(c, s, x, y, z, float(mix(1., .697 * k if w else .60, u)) * (1. if w else 1 + .1 * p))
    t = v["tower"] * a
    if t > .01:
        stand_in(m, c, -3.6, -2.35, 5.9, 5.6, 0, 6, t, .2); s = v["scan"]
        if 0 < s < 1: Y = mix(3.6, -2.4, s)[()]; g = cairo.LinearGradient(0, Y - .55, 0, Y + .55); [g.add_color_stop_rgba(q, *rgb(WARM), o) for q, o in ((0, 0), (.5, .75), (1, 0))]; c.set_source(g); c.rectangle(-6.9, Y - .55, 6.6, 1.1); c.fill()
    b = v["bars"]
    if b > .01 and a > .01:
        for i, ((w, q), yy) in enumerate(zip(FAST, (2.45, .85, -.75))): s = T_(w, 54, GOLD if i == 0 else INK); stamp(c, s, .35 + s[1] / 2, yy + .28, a * clip(b * 3)); box(c, 3.5, yy - .42, 6.3, .62, .06, "#1B2130", a * clip(b * 3)); lying(c, .35, yy - .42, 6.3 * q / 60 * .97 * (float(ease(0, 1, b)) if i == 0 else min(.5, b)), .62, GOLD if i == 0 else INK, a)
    w = v["win"]
    if w > .01: rain_window(m, c, mix(9, -2.0, w)[()], .35, 8.4, 6.0, 1.); s = v["say"]; s > .01 and (box(c, 4.95, 1.3, 3.5, 1.5, .3, "#1D2330", s, INK, .05), poly(c, [(3.6, .7), (4.3, .6), (3.55, .05)], INK, s), stamp(c, T_("It's raining.", 42), 4.95, 1.3, s)); q = v["who"]; q > .01 and stamp(c, T_("?", 300, GOLD), 5.0, -1.5, q, 1 + .05 * np.sin(3 * m.time))


class Window(VoiceScene):
    T, sid = T, "s09_window"
    def construct(self):
        S["s"] = {h: sprite(str(h), 34, SOFT) for h in range(0, 110, 10)}; S["s"][110] = sprite(".", 3, SOFT); T_("?", 170, GOLD); T_("?", 100, GOLD); T_("?", 300, GOLD); [T_(w, q) for w in ASK for q in (46, 66)]; [T_(w, 54, q) for w, _ in FAST for q in (INK, GOLD)]; T_("It's raining.", 42); T_("Austin", 100); R2 = [lettering(q, 46) for q in ENDL[0]]
        C = City(self, {**{k: "cleared" for k in range(1, 8)}, 8: "named"}, zoom=2.3, cx=2.4, cy=1.3, level=0); self.add(C); self.play(C.to("level", 1), run_time=.3); self.play(C.state(8, "cleared"), C.flash(8), run_time=1.1); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=1.0)
        sg = C.sign(8); end = sg[2].get_center(); [m.scale(1.5, about_point=sg[0].get_left()) for m in (sg[0], sg[3])]; VGroup(sg[0], sg[3]).shift(RIGHT * .1 + LEFT * max(0, sg[0].get_right()[0] - 6.75)); sg[1].put_start_and_end_on(sg[0].get_left() + LEFT * .05, end); sg[0].set_fill(opacity=.85); self.play(FadeIn(sg), C.flash(8), run_time=.9); self.until(self.T["b1"] - .1)
        # ---- the other films
        B = Painted(one, t=0., **{"in": 0.}); self.play(FadeOut(sg), C.to("level", 0), run_time=.3); self.remove(C, sg); self.go(FadeIn(B), t=.35); self.on("b1", "turn", d=-.5); self.play(B.to("in", 1.), run_time=.4); self.play(B.to("t", 1.), run_time=.7); self.on("b1", "ideas", d=-.5); H = Wheel(wide=1., R=3.0, b=1., bx=.0, by=.0, **{f"l{i}": .02 for i in range(5)}); W = [H.called(i, 50) for i in range(5)]; self.swap([B], [H, *W], t=.35); self.play(*H.lay(L=[1.] * 5), H.to("ring", 1.), run_time=.6)
        self.on("b1", "dials", d=-.3); D = Painted(clocks, h=0.); [w.clear_updaters() for w in W]; self.swap([H, *W], [D], t=.35); self.play(D.to("h", 3.), run_time=1.4); self.on("b1", "an", d=-.2) if False else self.on("b1", "arrow", d=-.4); N_ = Bend(R2, n=1., g=1., b=-1.); self.swap([D], [N_], t=.35); self.play(N_.to("arr", 1.), run_time=.45); self.play(N_.to("b", 1.), run_time=.9)
        self.until(self.T["c1"] - .1); A_ = Painted.__new__(Painted); A_.L = R2; Painted.__init__(A_, album, r=0., q=0.); self.swap([N_], [A_], t=.4); self.on("c1", "reach", d=-.3); self.play(A_.to("r", 1.), run_time=1.8); self.on("c1", "ask", d=-.2); self.play(A_.to("q", 1.), run_time=.5); self.until(self.T["d1"] - .1)
        # ---- the weather
        Q = Painted(weather, n=0., low=0., bars=0., tower=0., scan=0., win=0., say=0., who=0., aus=1.); self.swap([A_], [Q], t=.4); self.on("d1", "the", d=-.55); self.play(Q.to("aus", 0.), run_time=.3); self.play(Q.to("n", 8.), run_time=self.left("d1", "is", d=.4), rate_func=linear); self.on("e1", "sunny", d=-1.0); tg = small("illustration", -6.75, 3.72); self.play(Q.to("low", 1.), run_time=.45); self.play(Q.to("tower", 1.), Q.to("bars", 1.), FadeIn(tg), run_time=.9, rate_func=rate_functions.ease_out_cubic)
        self.on("e1", "search", d=-.2); self.play(Q.to("scan", 1.), run_time=2.0, rate_func=linear); self.on("e1", "yet", d=-.2); self.play(Q.to("win", 1.), run_time=1.0); self.on("e1", "tell", d=-.2); self.play(Q.to("say", 1.), run_time=.4); self.on("e1", "who", d=-.2); self.play(Q.to("who", 1.), run_time=.5)
        self.until(END - 3.4); self.play(FadeOut(Q), FadeOut(tg), run_time=.4); self.remove(Q); n1, ti = label("Next", 0, .95, 36, SOFT), label("The Model Never Runs Anything", 0, -.35, 60, INK, "BOLD"); self.play(FadeIn(n1), FadeIn(ti), run_time=.45); self.finish(END)
