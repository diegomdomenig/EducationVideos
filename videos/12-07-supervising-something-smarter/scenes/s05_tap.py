"""12.7, scene 5: two taps in every hundred stones, at random or where the tortoise chalked. The curves are from experiments/curves.py (illustration)."""
from kit import *

T = dict(a1=0.5, b1=7.9, c1=14.8, d1=24.9)
END = 39.6
MUSIC = [(0, .3), (7.5, .3), (12, .1), (14.5, .35), (25, .4), (34, .55)]
BADS = (27, 52, 74); CH = (12, 27, 45, 74)


class Tap(S):
    T, sid = T, "s05_tap"
    def guide(self, c, v):                                  # the tip of the ramp, with a thread to each axis
        a, u = v["tip"], v["ran"]; x, y = lerp(X0, X1, u), lerp(Y0, Y1, u)
        if a > .01: line(c, [(x, y), (x, Y0)], .06, FLAT, .8 * a); line(c, [(x, y), (X0, y)], .06, FLAT, .8 * a * v["up"]); disc(c, x, y, .27, INKY, a); disc(c, x, y, .22, "#FFFFFF", a); disc(c, x, y, .15, FLAT, a)
    def gap(self, c, g):                                     # how far apart the two points are
        if g < .01: return
        x = X0 + (X1 - X0) * .2; y0, y1 = Y0 + (Y1 - Y0) * .02 + .30, Y0 + (Y1 - Y0) * .338 - .30; y1 = lerp(y0 + .1, y1, ease(0, 1, g)); line(c, [(x, y0), (x, y1 - .15)], .20, "#D9772B"); poly(c, [(x - .30, y1 - .34), (x + .30, y1 - .34), (x, y1 + .06)], "#D9772B")
    def construct(self):
        def sly(m, c, v):
            t = m.time; view(m, c, "water", 2); g = ease(0, 1, v["g"]); full(c, -.9, -3.75, 1.22, t, 1, up=.35 + .6 * g, look=-.2 + .3 * g); x, y = lerp(1.0, 5.05, g), lerp(-2.3, .95, g) + 1.1 * np.sin(PI * g); rock(c, x, y, 1.25, .62, 5, True, 1, 1, 0, .3 * np.sin(PI * g)); s = ease(0, 1, v["safe"]); s > .01 and glow(c, 1.5, 1.2, 8.5, "#FFF0B8", .55 * s); back(c, -5.3, -.7, 1.1, "#5E7F62", "#5A3A2C", t, tilt=.15 * np.sin(.8 * t))
        def wall(m, c, v):
            t = m.time; w = v["w"]; x = lerp(-9.0, 8.4, w); done = {i: clip((x + 1.9 - hplace(i)[0]) * 1.6) for i in CH}; hundred(m, c, BADS, v["bad"], done if v["tor"] > .5 else {}); plank(c); v["tor"] > .5 and tortoise(c, x, -3.0, 1.35, t, 1, x * 1.2, look=.5 * np.sin(1.7 * t))
            h = ease(0, 1, v["ham"]); p = v["pos"]; j = min(int(p), 5); u = ease(.55, 1, p - j); A = [hplace(i) for i in (33, 66, 18, 71, 24, 57, 12)]; X, Y = lerp(np.array(A[j]), np.array(A[j + 1]), u); h > .01 and hammer(c, lerp(9, X + .8, h), lerp(-5, Y + .25, h), 1.05, -.25 + .08 * np.sin(6 * t))
        def graph(m, c, v): plan(m, c); chart(m, c, v["reach"], v["ax"], ((0, v["ran"], FLAT, lerp(1, .75, v["dim"])), (D_["tortoise"], v["tor"], MOSS, 1)), ((50, 0, FLAT, v["half"]), (2, 0, FLAT, v["two"]), (2, D_["tortoise"], MOSS, v["two"]))); self.guide(c, v); self.gap(c, v["gap"])
        P = Painted(sly, g=0., safe=0.); self.add(P); self.on("a1", "working", d=-.5); self.play(P.to("g", 1), run_time=2.0); self.on("a1", "safe", d=-.3); self.play(P.to("safe", 1), run_time=1.0)
        self.until(self.T["b1"] - .2); Q = Painted(wall, w=0., bad=0., tor=0., ham=0., pos=0.); self.swap([P], [Q]); self.play(Q.to("ham", 1), run_time=.5); self.on("b1", "two", d=-.2); a = plate("two taps in a hundred stones", 0, -3.45, 52); self.play(FadeIn(a), run_time=.3); self.play(Q.to("pos", 6, rate_func=linear), run_time=self.T["c1"] - .35 - self.renderer.time)
        G = Painted(graph, reach=100., ax=0., ran=0., half=0., dim=0., tor=0., two=0., tip=0., up=0., gap=0.); xl, yl, tg = note("stones tapped", 3.1, -3.25, 38), note("bad stones found", -3.75, 3.08, 38), tag(); ticks = VGroup(*[label(f"{p}%", X0 + (X1 - X0) * p / 100, Y0 - .42, 32, INKY) for p in (0, 50, 100)]).set_z_index(22); self.swap([Q, a], [G], t=.3); self.play(G.to("ax", 1), FadeIn(ticks), FadeIn(tg), FadeIn(xl), run_time=.35); self.play(G.to("tip", 1), run_time=.15)
        self.play(G.to("ran", 1, rate_func=linear), G.to("up", 1, rate_func=squish_rate_func(smooth, .42, .52)), FadeIn(yl, rate_func=squish_rate_func(smooth, .42, .52)), run_time=self.left("c1", "straight", d=.3)); r = note("at random", 3.7, -.35, 42, FLAT); self.play(FadeIn(r), G.to("tip", 0), run_time=.3); self.on("c1", "half", d=-.3); self.play(G.to("half", 1), run_time=.4)
        self.until(self.T["d1"] - .15); Q = Painted(wall, w=0., bad=1., tor=1., ham=0., pos=0.); self.swap([G, xl, yl, ticks, r, tg], [Q]); self.play(Q.to("w", 1, rate_func=linear), run_time=self.left("d1", "those", d=-.25))
        G = Painted(graph, reach=100., ax=1., ran=1., half=0., dim=0., tor=0., two=0., tip=0., up=0., gap=0.); tk = lambda R: VGroup(*[label(f"{p}%", X0 + (X1 - X0) * p / R, Y0 - .42, 32, INKY) for p in (0, R // 2, R)]).set_z_index(22); t1, t2 = tk(100), tk(10); xl, yl, tg = note("stones tapped", 3.1, -3.25, 38), note("bad stones found", -3.75, 3.08, 38), tag(); self.swap([Q], [G, xl, yl, t1, tg], t=.35); self.play(G.to("tor", 1), run_time=.8); self.play(FadeOut(t1), run_time=.15); self.play(G.to("reach", 10), G.to("dim", 1), run_time=1.3); self.play(FadeIn(t2), G.to("two", 1), run_time=.35)
        a, b, e = note("the tortoise", 2.4, 1.45, 48, MOSS), note("at random", 4.2, -1.55, 42, FLAT), note("many more found", .05, -1.0, 44, "#A34F12"); self.play(FadeIn(a), FadeIn(b), G.to("gap", 1), run_time=.6); self.play(FadeIn(e), run_time=.25); self.close(END)
