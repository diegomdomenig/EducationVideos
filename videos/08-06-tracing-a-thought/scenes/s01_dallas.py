"""8.6, scene 1: a sentence to finish, and the word that may have crossed your mind."""
from kit import *

T = dict(a1=0.4, b1=6.9, c1=14.8, d1=22.7)
END = 36.0
MUSIC = [(0, .5), (6, .3), (8, .5), (23, .6), (36, .8)]
TOP = ["The", "capital", "of", "the", "state"]; LOW = ["containing", "Dallas", "is"]


def sentence(m, c, v):
    glow(c, 0, 0, 7, "#33456B", .35)
    for r, (ws, y) in enumerate(((TOP, 1.25), (LOW, -1.15))):
        W = [T_(w, 66)[1] + .50 for w in ws]; blank = 3.3 if r else 0; x = -(sum(W) + .18 * (len(ws) - 1) + (blank + .18 if r else 0)) / 2
        for i, w in enumerate(ws):
            z = clip(v["n"] - i - 5 * r); box(c, x + W[i] / 2, y, W[i], 1.55, .2, "#161B27", 1, "#39435A", .04); hot = w == "Dallas"; box(c, x + W[i] / 2, y - .3 * (1 - z), W[i], 1.55, .2, NODE, z, GOLD if hot else INK, .05); stamp(c, T_(w, 66), x + W[i] / 2, y - .3 * (1 - z), z); x += W[i] + .18
        if r and v["q"] > .01: p = .5 + .5 * np.sin(3.4 * m.time); X = x + blank / 2; glow(c, X, y, 2.6, GOLD, (.28 + .3 * p) * v["q"]); box(c, X, y, blank, 1.55, .2, "#241F10", v["q"], GOLD, .08); stamp(c, T_("?", 100, GOLD), X, y, v["q"] * (1 - v["ans"]), 1 + .10 * p); stamp(c, T_("Austin", 66, GOLD), X, y, v["ans"])
def between(m, c, v):
    glow(c, 0, .5, 6, "#33456B", .4); A_, B_, Q = (-4.7, -1.7), (4.7, -1.7), (0, 1.75); w = v["w"]
    thread(c, curve_((A_[0], A_[1] + .7), (Q[0] - .7, Q[1] - 1.0), 0), v["p"], 1., .20, GOLD, 1., m.time); P = curve_((B_[0], B_[1] + .7), (Q[0] + .7, Q[1] - 1.0), 0)[::-1]; thread(c, P, v["r"], 1., .20, GOLD, 1., m.time)
    capsule(c, "Dallas", *A_, 1., WARM, 84, 1., 1., 1.5); capsule(c, "Austin", *B_, 1., WARM, 84, v["b"], 1., 1.5); z = 1 + .06 * np.sin(3 * m.time)
    if v["p"] > .5: a = sm(.5, 1, v["p"]); glow(c, *Q, 3.2 * z, GOLD, .75 * a); disc(c, *Q, 1.12 * z, "#2A2410", a); ink(c, GOLD, a); c.set_line_width(.10); c.arc(*Q, 1.12 * z, 0, 7); c.stroke(); stamp(c, T_("?", 130, GOLD), *Q, a, z)
    if w > .01:
        s = T_("not in the sentence", 36, SOFT); stamp(c, s, -4.55, 2.6, clip(w)); s = T_("not the answer", 36, SOFT); stamp(c, s, 4.6, 2.6, clip(w - 1))
def haiku(m, c, v):
    stand_in(m, c, 0, -2.75, 5.5, 8.6, 0, 6, 1., .30); capsule(c, "Dallas", 0, -2.95, 1., WARM, 60, v["in"], 1., 1.1); capsule(c, "Austin", 0, 3.0, 1., WARM, 60, v["out"], 1., 1.1)
    if 0 < v["run"] < 1: y = mix(-2.6, 2.7, v["run"])[()]; glow(c, 0, y, 2.2, "#FFFFFF", .9)
    capsule(c, "Texas?", 0, .1, .6 + .4 * np.sin(4 * m.time), GOLD, 84, v["tx"], .7 + .3 * v["tx"], 1.5)
CARDS = [(x, y) for y in (3.9, 1.3, -1.3, -3.9) for x in (-5.4, -1.8, 1.8, 5.4)]
def texts(m, c, v):
    for i, (x, y) in enumerate(CARDS):
        Y = (y + 5.2 + m.time * .55) % 10.4 - 5.2
        z = clip(v["n"] * 18 - i); page(c, x, Y, 3.3, 2.3, z, seed=i)
        a, b = T_("Dallas", 34, PENCIL), T_("Austin", 34, PENCIL); k = [(-.65, .55, .55, .05), (-.5, .15, .7, -.5), (-.7, .6, .4, -.35)][i % 3]
        for s, dx, dy in ((a, k[0], k[1]), (b, k[2], k[3])): rect(c, x + dx - s[1] / 2 - .06, Y + dy - .24, s[1] + .12, .48, GOLD, z); stamp(c, s, x + dx, Y + dy, z)
def two(m, c, v):
    o = v["cover"]; g = v["look"]
    for x, mid in ((-3.45, 0), (3.45, 1)):
        stand_in(m, c, x, -2.35, 4.7, 5.9, 0, 5, 1., .18, 3 * mid); capsule(c, "Dallas", x, -2.95, 1., WARM, 52, 1.); capsule(c, "Austin", x, 2.95, 1., WARM, 52, 1.); k = v["r"] if mid else v["l"]
        P = np.c_[np.full(30, x), np.linspace(-2.45, 2.45, 30)]; thread(c, P, k, 1., .22, GOLD, 1., m.time)
        if mid: capsule(c, "Texas", x, .1, 1., GOLD, 66, sm(.35, .6, k), 1., 1.3)
        if o > .01: y0 = 5 * (1 - o); box(c, x, y0 * 0 + 0, 6.05, 4.75 * o, .14, "#1A2030", 1., "#59617A", .05); stamp(c, T_("?", 150, SOFT), x, 0, sm(.7, 1, o) * (1 - g)); glow(c, x, 0, 2.8, GOLD, .9 * g); g > .01 and [rect(c, x - 2.5 * g, -.055, 5 * g, .11, GOLD, g), rect(c, x - 2.5 * g, -.02, 5 * g, .04, "#FFFFFF", g)]


class Dallas(VoiceScene):
    T, sid = T, "s01_dallas"
    def construct(self):
        [T_(w, 66) for w in TOP + LOW]; T_("?", 100, GOLD); T_("Austin", 66, GOLD); T_("?", 130, GOLD); T_("?", 150, SOFT); [T_(w, 84) for w in ("Dallas", "Austin", "Texas?")]; [T_(w, 60) for w in ("Dallas", "Austin")]; [T_(w, 52) for w in ("Dallas", "Austin")]; T_("Texas", 66); [T_(w, 34, PENCIL) for w in ("Dallas", "Austin")]; [T_(w, 36, SOFT) for w in ("not in the sentence", "not the answer")]
        L = Painted(sentence, n=0., q=.6, ans=0.); self.go(FadeIn(L), t=.3); self.on("a1", "finish", d=-.1); self.play(L.to("n", 8.), run_time=self.left("a1", "dallas", d=.55), rate_func=linear); self.play(L.to("q", 1.), run_time=.4)
        self.on("b1", "austin", d=-.2); self.play(L.to("ans", 1.), run_time=.4); self.on("b1", "guess", d=-.3); B = Painted(between, p=0., r=0., b=1., w=0.); self.swap([L], [B], t=.4); self.play(B.to("p", 1.), run_time=.9); self.play(B.to("r", 1.), run_time=.8); self.on("b1", "isnt", d=-.1); self.play(B.to("w", 1.), run_time=.4); self.on("b1", "answer", d=-.4); self.play(B.to("w", 2.), run_time=.4); self.until(self.T["c1"] - .15)
        H = Painted(haiku, run=0., out=0., tx=0., **{"in": 0.}); nm = plate("Claude 3.5 Haiku", -4.6, 3.25, 40); self.swap([B], [H, nm], t=.4); self.play(H.to("in", 1.), run_time=.4); self.on("c1", "finishes", d=-.3); self.play(H.to("run", 1.), run_time=1.0); self.play(H.to("out", 1.), run_time=.35); self.on("c1", "texas", d=-.3); self.play(H.to("tx", 1.), run_time=.6); self.until(self.T["d1"] - .1)
        X = Painted(texts, n=0.); tg = tag(); self.swap([H, nm], [X, tg], t=.4); self.play(X.to("n", 1.), run_time=1.6, rate_func=linear); self.on("d1", "so", d=0.); W = Painted(two, l=0., r=0., cover=0., look=0.); self.swap([X], [W], t=.4); self.on("d1", "1", 0, d=-.2); self.play(W.to("l", 1.), run_time=1.1); self.play(W.to("r", 1.), run_time=1.0)
        self.on("d1", "from", d=.1); self.play(W.to("cover", 1.), run_time=.9); self.on("d1", "look", d=-.2); self.play(W.to("look", 1.), run_time=1.2); self.finish(END)
