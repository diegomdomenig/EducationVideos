"""6.3, scene 8: somebody who isn't the judge taps the water. The boat turns for the course, and becomes a figure of light."""
from kit import *

T = dict(a1=0.4, b1=9.1, c1=18.6)
END = 32.9
MUSIC = [(0, .4), (10, .4), (19, .6), (32, .4)]
def leg(c, x, y, ang, bend, s=1., a=1.):
    """A jointed figure: foot, shin, thigh, body. ang turns the whole of it about its middle."""
    P = [V2(-.25, 0), V2(0, 0), V2(.42 * np.sin(bend), .85 * np.cos(bend * .6)), V2(-.34 * np.sin(bend), 1.65 * np.cos(bend * .55)), V2(.16 * np.sin(bend), 2.75 * np.cos(bend * .35))]; toe = V2(.48, 0); mid = V2(0, 1.35); R = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]]); Q = [V2(x, y) + s * (R @ (p - mid) + mid) for p in P]; T_ = V2(x, y) + s * (R @ (toe - mid) + mid); glow(c, *mixed(Q[1], Q[4], .5), 2.3 * s, INK, .22 * a)
    for p, q, w in ((Q[0], T_, .20), (Q[1], Q[2], .24), (Q[2], Q[3], .30), (Q[3], Q[4], .42)): stroke(c, [p, q], (w + .16) * s, INK, .16 * a); stroke(c, [p, q], w * s, INK, a)
    for p in Q[1:4]: disc(c, *p, .17 * s, GOLD, a); disc(c, *p, .09 * s, "#FFFBEA", a)
def jump(t, k, flip):
    """One hop every 2.4 s: crouch, fly, land. flip: how much of a turn it manages."""
    u = (t / 2.4 + k) % 1; crouch = np.exp(-((u - .16) / .08) ** 2) + np.exp(-((u - .80) / .07) ** 2); f = np.clip((u - .24) / .50, 0, 1); return 1.55 * 4 * f * (1 - f), 2 * np.pi * flip * float(ease(0, 1, f)), .25 + .95 * crouch + .55 * np.sin(np.pi * f)
def stage(m, c, v):
    c.save(); c.translate(0, -3.0); c.scale(6.6, .62); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, .30, .34, .44, 1); g.add_color_stop_rgba(1, .10, .12, .17, 1); c.set_source(g); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()
    s = v["split"]; t = m.time
    for x, flip, k in ((-3.3, .32, .0), (3.3, 1., .12)):
        X = x * s; h, w, b = jump(t, k * s, flip * v["flip"]); (s > .5 or x > 0) and leg(c, X, -2.9 + h, w, b, 1.02 + .28 * (1 - s), 1.)
        if s > .02: box(c, x, -.35, 6.0, 6.2, .2, "#FFFFFF", .035 * s, SOFT if x < 0 else GOLD, .05)


class Look(VoiceScene):
    T, sid = T, "s08_look"
    def construct(self):
        S = Sea(t_in=-12., gate=5., start=0., cx=-5.8, cy=-1.75, zoom=1.24); S.time = 0.; tg = tag("our drawing"); self.play(FadeIn(S), FadeIn(tg), run_time=.35); self.on("a1", "somebody", d=-.1); hd = plate("somebody who isn’t the judge", 0, 3.4, 46, GOLD, GOLD); self.go(FadeIn(hd), t=.4); self.on("a1", "you", 1, d=-.1); self.play(S.to("zoom", .56), S.to("cx", -1.4), S.to("cy", -1.75), FadeOut(hd), run_time=3.0); self.on("b1", d=.1)
        self.play(S.to("zoom", .92), S.to("cx", -4.0), S.to("cy", -.6), run_time=2.4); src = source("OpenAI, 2016"); self.add(src); self.on("b1", "small", d=-.2)
        # it leaves when it's at the right of its circle, nearest to the moment the voice says so
        self.play(S.to("tap", 1.6, rate_func=linear), run_time=1.6); now = S.time; w = (S.angle(now) % (2 * np.pi)) / (2 * np.pi) * LAP; S.leave = now + (LAP - w); print("leaves", S.leave - now, "after", self.renderer.time)
        self.until(max(self.T["b1"] + 6.2, self.renderer.time + S.leave - now)); self.play(S.to("cx", .6), S.to("cy", .6), S.to("zoom", .72), run_time=self.left("c1", d=.2, least=1.2)); self.on("c1", "picked", d=-.7)
        G = Painted(stage, split=0., flip=0.); self.play(FadeOut(S), FadeOut(tg), FadeOut(src), FadeIn(G), run_time=.7); self.remove(S); t2 = tag("our drawing"); self.add(t2); self.on("c1", "awkward", d=-.3); q = label("score = ?", -4.1, 1.2, 84, GOLD, "BOLD"); self.go(FadeIn(q), t=.4); self.on("c1", "set", d=-.1); self.play(FadeOut(q), G.to("split", 1.), run_time=.7); self.play(G.to("flip", 1.), run_time=.5); self.on("c1", "backflip", d=1.4)
        nx = VGroup(label("Next", 0, 1.7, 52, SOFT), label("From a Backflip", 0, .2, 104, INK, "BOLD"), label("to ChatGPT", 0, -1.3, 104, INK, "BOLD")); self.play(FadeOut(G), FadeOut(t2), FadeIn(nx), run_time=.5); self.remove(G); self.finish(END)
