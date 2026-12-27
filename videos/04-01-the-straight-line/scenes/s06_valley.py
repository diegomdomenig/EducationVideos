"""4.1, scene 6: every shape of one budget, a valley, and nine valleys that turn into the line."""
from kit import *

T = dict(a1=0.5, a2=8.5, a3=18.4, b1=29.9, c1=35.5, c2=43.6, c3=52.1, d1=58.9, e1=66.2)
END = 77.1
MUSIC = [(0, .45), (22, .4), (25, .3), (27, .15), (30.5, .7), (36, .45), (54, .55), (57, .85), (66, .5), (69, .9), (76, .5)]
V = RUN[1]; NB = V[np.argmin(V[:, 1]), 0]; ORDER = sorted(range(1, len(V) - 1), key=lambda i: -abs(np.log(V[i, 0] / NB)))
def form(n): return E_ + small_(n * 1e6) + little_(1e19 / 6 / n / 1e6)


def frame(v): y0, y1 = -2.75, 1.0 + 2.1 * v["big"]; lo = 4.05 * (1 - v["deep"]) + 1.95 * v["deep"]; X = lambda n: -5.0 + 10. * np.log(n / 60) / np.log(2800 / 60); return X, (lambda s: y0 + (y1 - y0) * (s - lo) / (4.85 - lo)), y0


def paint(m, c, v):
    X, Y, y0 = frame(v); d = v["deep"]
    if d > .02 and v["lay"] > .01:
        n = np.geomspace(63, 2700, 90); x = X(n); f = np.full(90, Y(E_)); stone(c, x, y0, np.maximum(f, y0), v["lay"]); s = Y(E_ + small_(n * 1e6)); a = np.clip(v["la"], 0, 1); b = np.clip(v["lb"], 0, 1)
        if a > .01: layer(c, x, f, f + (s - f) * a, 0, v["lay"])
        if b > .01: layer(c, x, s, s + (Y(form(n)) - s) * b, 1, v["lay"])
    for k, n in enumerate((100, 1000)): stroke(c, [(X(n), y0), (X(n), y0 - .12)], .03, SOFT)
    stroke(c, [(-5.4, y0), (5.5, y0)], .04, EDGE)
    if v["curve"] > .01: q = [(X(a), Y(b)) for a, b in V]; stroke(c, q, .05, INK, .9 * v["curve"])
    if v["probe"] > .01:
        n = np.exp(v["at"]); x = X(n); top = Y(form(n)); stroke(c, [(x, y0), (x, top + .7)], .05, "#FFFFFF", v["probe"])
        for r, col in ((.16, "#FFFFFF"),): disc(c, x, top, r, col, v["probe"])
    for i in range(len(V)):
        a = v["right"] if i == len(V) - 1 else v["left"] if i == 0 else np.clip(v["rest"] * len(ORDER) - ORDER.index(i), 0, 1)
        if a > .01: disc(c, X(V[i, 0]), Y(V[i, 1]) + 3 * (1 - a) ** 2, .10 if V[i, 0] != NB or v["gold"] < .5 else .01, INK, a)
    if v["gold"] > .01: u = np.log(NB) + (1 - v["gold"]) * 1.5 * np.cos(8 * v["gold"]); n = np.exp(u); gem(c, X(n), Y(np.interp(u, np.log(V[:, 0]), V[:, 1])) + .05, .2)
    if v["sheet"] > .01:
        n = np.exp(v["at"]); w2 = 1.55 * n / 700 * v["sk"]; h2 = .5 / (1.55 * n / 700) * v["sk"]; xx = float(np.clip(X(n), -6.2 + w2 / 2, 6.3 - w2 / 2)); yy = v["sy"]; weave(c, xx - w2 / 2, yy + h2 / 2, w2, h2, m.time * .35 % 1.15, v["sheet"], m.time)


class Valley(VoiceScene):
    T, sid = T, "s06_valley"
    def construct(self):
        S = Painted(paint, deep=0., big=0., lay=0., la=0., lb=0., curve=0., probe=0., at=np.log(400.), left=0., right=0., rest=0., gold=0., sheet=1., sy=.55, sk=5.2); self.add(S); src = source("Hoffmann et al. 2022, Figure 3, read off the figure"); X, Y, _ = frame(dict(big=0, deep=0)); tx = VGroup(label("100 million", X(100), -3.27, 36, SOFT), label("1 billion", X(1000), -3.27, 36, SOFT)); lx = label("parameters", 5.15, -3.27, 36); self.play(FadeIn(src), FadeIn(tx), FadeIn(lx), run_time=.5); ly = plate("average surprise", -5.0, 3.2, 28, GOLD, GOLD); self.play(FadeIn(ly), run_time=.3)
        self.on("a1", "every", 1); self.play(S.to("at", np.log(260.)), run_time=1.5); self.play(FadeOut(ly), S.to("at", np.log(V[-1, 0])), S.to("sk", 1.), S.to("sy", 2.35), run_time=self.left("a2", "wide", 0, 0)); self.play(S.to("right", 1.), run_time=.6); r1 = plate("2.3 billion parameters", 3.6, 3.3, 30); self.on("a2", "two"); self.play(FadeIn(r1), run_time=.3); self.on("a2", "read"); r2 = plate("0.7 billion tokens", 4.2, 1.65, 30); self.play(FadeIn(r2), run_time=.3)
        self.until(self.T["a3"] - .1); self.play(FadeOut(r1), FadeOut(r2), S.to("at", np.log(V[0, 0])), S.to("sy", 2.0), run_time=1.3); self.play(S.to("left", 1.), run_time=.6); l1 = plate("74 million parameters", -2.1, 3.0, 30); l2 = plate("23 billion tokens", -2.5, 2.1, 30); self.play(FadeIn(l1), run_time=.3); self.on("a3", "read"); self.play(FadeIn(l2), run_time=.3); self.on("a3", "what"); self.play(FadeOut(l1), FadeOut(l2), run_time=.2); self.play(S.to("at", np.log(1100.)), S.to("sy", 2.35), run_time=1.3); self.play(S.to("at", np.log(150.)), run_time=1.5)
        self.play(S.to("at", np.log(NB)), S.to("sy", 2.35), run_time=max(.4, self.T["b1"] - .2 - self.renderer.time)); self.play(S.to("rest", 1.), run_time=1.3, rate_func=linear); self.play(S.to("curve", 1.), S.to("gold", 1.), run_time=1.2, rate_func=linear); g = plate("280 million parameters", X(NB), .15, 32, GOLD, GOLD); self.on("b1", "280", d=-.5); self.play(FadeIn(g), run_time=.4)
        # ---- take the surprise apart
        self.until(self.T["c1"] - .1); self.play(FadeOut(g), S.to("sheet", 0.), S.to("big", 1.), run_time=.7); fo = tag("red layers: their formula"); self.play(S.to("deep", 1.), S.to("lay", 1.), FadeIn(fo), run_time=1.2); X, Y, _ = frame(dict(big=1, deep=1)); f = label("the floor", 3.0, Y(2.12), 32); self.on("c1", "floor"); self.play(FadeIn(f), run_time=.3); self.on("c1", "red"); self.play(S.to("la", 1.), run_time=.8); self.play(S.to("lb", 1.), run_time=.8)
        a = plate("model too small", -2.95, Y(2.95), 32); b = plate("read too little", 3.3, Y(3.4), 32); S.set(at=np.log(75.)); self.on("c2", "small"); self.play(FadeIn(a), S.to("probe", 1.), run_time=.4); self.on("c2", "melts"); self.play(S.to("at", np.log(700.)), run_time=1.8); self.on("c2", "little"); self.play(FadeIn(b), run_time=.4); self.play(S.to("at", np.log(2300.)), run_time=1.8)
        self.until(self.T["c3"] - .1); self.play(S.to("at", np.log(NB * 1.0)), run_time=1.2); self.on("c3", "larger"); self.play(S.to("at", np.log(NB * 1.35)), run_time=.7); self.on("c3", "exactly"); self.play(S.to("at", np.log(NB)), run_time=.7)
        # ---- nine valleys
        R = Row(n=1., roll=1., yaw=0., tip=12., zoom=1.35, cx=2.9, cy=-1.2); self.until(self.T["d1"] - .45); self.dip([m for m in self.mobjects if m is not src and not isinstance(m, ValueTracker)], [R], .7); R.set(roll=1.); self.play(R.to("tip", 40.), R.to("yaw", -4.), R.to("zoom", 1.08), R.to("cx", .5), R.to("cy", 0.), run_time=1.2); self.play(R.to("n", 9.), run_time=self.left("d1", "value", 0, .2), rate_func=linear); nn = plate("nine budgets, nine valleys", -3.6, 3.3, 34); dp = tag("valleys drawn deeper"); self.play(FadeIn(nn), FadeIn(dp), R.to("thread", 1.), run_time=1.4); self.play(R.to("yaw", 5.), run_time=self.left("e1", None, 0, 0))
        self.play(FadeOut(nn), R.to("yaw", 90.), R.to("tip", 0.), R.to("zoom", 1.3), R.to("cx", 0.), R.to("wall", .55), run_time=self.left("e1", "seen", 0, .1), rate_func=rate_functions.ease_in_out_sine); self.play(R.to("wall", 0.), run_time=.7); xx = plate("budget", 5.4, -2.6, 30); yy = plate("what's left above the floor", -3.6, 3.2, 30, GOLD, GOLD); self.play(FadeIn(xx), FadeIn(yy), run_time=.35); self.on("e1", "winner"); self.play(R.to("wall", .55), R.to("yaw", 55.), R.to("tip", 24.), R.to("zoom", 1.0), FadeOut(xx), FadeOut(yy), run_time=1.5); self.play(R.to("yaw", 40.), run_time=max(.4, END - .45 - self.renderer.time)); self.finish(END)
