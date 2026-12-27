"""5.5, scene 6: a thousand pulls. The average of the sampled arrows settles on the best turn, and the walk ends at 22."""
from kit import *

T = dict(a1=0.5, a2=10.5, b1=20.0)
END = 35.1
MUSIC = [(0, .5), (8, .4), (10, .55), (18, .5), (21, .4), (30, .9), (34, .6)]
CV = RUN["converge"]; MEAN = np.array(CV["mean"]); ANS = CV["answers"]; Z = 2.3; O = np.array([1.1, -1.35])


def close(m, c, v):
    """The surroundings of the point, two and a third times as large: the best turn, and the average of the pulls so far."""
    a = v["a"]; q = spot(P0); f = lambda s: O + (np.asarray(s) - q) * Z; g = lambda p: f(spot(p)); C = [f(x) for x in CORNERS]
    ink(c, "#1C2230", a); c.move_to(*C[0]); c.line_to(*C[1]); c.line_to(*C[2]); c.close_path(); c.fill()
    for i in range(1, 20):
        for j in range(3): u, w = (j + 1) % 3, (j + 2) % 3; k = i / 20; stroke(c, [k * C[j] + (1 - k) * C[u], k * C[j] + (1 - k) * C[w]], .012, SOFT, .16 * a)
    stroke(c, [C[0], C[1], C[2], C[0]], .06, SOFT, .8 * a); n = v["n"]
    tip = lambda w: O + (np.asarray(w) @ CORNERS) * Z
    if n >= 1:
        lo, hi = max(1, int(n) - 60), int(n); pts = [tip(MEAN[k - 1]) for k in range(lo, hi + 1)]
        if len(pts) > 1: [stroke(c, pts[i:i + 2], .035, GOLD, .7 * a * (i + 1) / len(pts)) for i in range(len(pts) - 1)]
        k = min(int(n), 999); w = mixed(MEAN[k - 1], MEAN[k], n - int(n)); arrow(c, O, tip(w), .15, INK, a, .5)
    if v["s"] > .01: arrow(c, O, O + v["s"] * (tip(TRUE) - O), .11, GOLD, a, .45, dash=True)
    light(c, *O, .24, INK, a)


class Pulls(VoiceScene):
    T, sid = T, "s06_pulls"
    def construct(self):
        M = Painted(close, live=False, a=1., n=0., s=0.); self.play(FadeIn(M), run_time=.35); to = VGroup(label("to 22", 3.05, 3.2, 40, GOLD, "BOLD"), label("to 8", -5.75, -3.35, 40, INK, "BOLD")); self.go(FadeIn(to), t=.3); self.on("a1", "dashdarrow", d=-.1); self.play(M.to("s", 1.), run_time=.8); b = label("best turn", 1.75, 1.2, 44, GOLD, "BOLD"); self.on("a1", "best", d=-.2); self.go(FadeIn(b), t=.3)
        cnt = live(lambda: f"{int(M['n']):,}", -4.7, 1.45, 105, INK, "BOLD"); ct = live(lambda: "throw" if int(M["n"]) == 1 else "throws", -4.7, .75, 44, SOFT); self.on("a1", "solid", d=-.2); sl = label("average of the pulls", -4.05, 3.0, 40, INK); self.go(FadeIn(sl), t=.3)
        self.until(self.T["a2"] - .1); self.play(M.to("n", 1.), FadeIn(cnt), FadeIn(ct), run_time=.4); self.on("a2", "8", d=-.2); w = card("8", -3.2, 1.8, 62); self.go(FadeIn(w, scale=1.3), t=.35)
        self.on("a2", "after", 1, d=-.4); self.play(FadeOut(w), M.to("n", 10.), run_time=self.left("a2", "swinging", d=.1), rate_func=linear); self.on("a2", "after", 2, d=-.3); self.play(M.to("n", 100.), run_time=.9, rate_func=linear); self.play(M.to("n", 1000.), run_time=self.left("a2", "tell", d=.0, least=.8), rate_func=linear)
        # ---- the walk
        self.until(self.T["b1"] - .15); t = Triangle(old=0.); B, pc, nm = bars(t); N = t.names(); self.add(t, B); t.set(a=0.); B.set(a=0.); self.play(*[FadeOut(x) for x in (M, to, b, cnt, ct, sl)], t.to("a", 1.), B.to("a", 1.), *[FadeIn(x) for x in (pc, nm, N)], run_time=.45); self.remove(M); t.set(old=200.)
        self.on("b1", "throw", d=-.2); th = plate("throw 1,000 times", 4.5, 3.25, 36, GOLD, GOLD); self.go(FadeIn(th), t=.25); self.on("b1", "small", d=-.2); t.set(k=.001); self.play(t.to("k", 3.), run_time=.8); self.on("b1", "new", d=-.3); self.play(t.to("k", 6.), Indicate(th, color=GOLD), run_time=.7); self.on("b1", "8", d=-.4); self.go(Indicate(N[1], color=INK, scale_factor=1.3), t=.6)
        self.on("b1", "share", d=-.3); hu = plate("together always 100%", 4.3, 3.2, 31); self.go(FadeOut(th), FadeIn(hu), t=.3); self.play(t.to("k", 14.), run_time=1.6, rate_func=linear); self.on("b1", "22", d=-.2); self.play(FadeOut(hu), t.to("k", 60.), run_time=self.left("b1", "up", d=.2), rate_func=smooth); self.play(t.to("k", 200.), Flash([*CORNERS[0], 0], color=GOLD, flash_radius=.5, line_length=.35, num_lines=16, line_stroke_width=5), run_time=1.); self.finish(END)
