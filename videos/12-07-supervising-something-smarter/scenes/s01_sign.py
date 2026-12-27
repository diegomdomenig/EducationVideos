"""12.7, scene 1: a bridge you couldn't have designed, a form that waits for your name, and a pupil that beats its teacher."""
from kit import *

T = dict(a1=0.5, b1=12.0)
END = 27.5
MUSIC = [(0, .5), (9, .3), (12, .2), (21.5, .45), (24.5, .6)]
SUMS = [(-1.4, 2.7, .10), (1.7, 3.1, -.08), (4.9, 2.6, .12), (-.2, .9, -.06), (5.6, .5, -.12), (2.5, 1.0, .05)]


class Sign(S):
    T, sid = T, "s01_sign"
    def construct(self):
        def opening(m, c, v):
            t = m.time; z = lerp(1.0, 1.35, v["close"])
            with Cam(c, lerp(0, -1.6, v["close"]), lerp(0, .25, v["close"]), z): valley(m, c, 0)
            grass(c, -2.95, 0, t); full(c, -4.7, -3.65, 1.12, t, 1, up=v["up"], look=.4 * v["up"], say=.5 * abs(np.sin(5 * t)) * v["up"] * (v["f"] < .1))
            for i, (x, y, r) in enumerate(SUMS):
                g = ease(0, 1, v["sums"] * 1.6 - .1 * i); g > .01 and slip(c, lerp(-3.6, x, g), lerp(1.4, y, g) + .06 * np.sin(1.4 * t + i), 2.3, 1.5, i, 1, r + 2.0 * (1 - g), k=lerp(.1, 1, g), code=i % 2 == 0)
            f = ease(0, 1, v["f"]); f > .01 and form(c, 2.05, lerp(-7, -.10, f), 1.03, .02 * np.sin(.9 * t) - .02); w = ease(0, 1, v["q"]); w > .01 and quill(c, lerp(8, .4 + .55 * np.sin(1.1 * t), w), lerp(-3, -1.45 + .12 * abs(np.sin(2.3 * t)), w), .72, t)
        def lesson(m, c, v):
            t = m.time; view(m, c, "market", 1)
            person(c, -5.0, -1.15, 2.0, t, 1, .25 * np.sin(1.2 * t)); box(c, -4.9, -3.15, 3.6, 1.5, .08, "#8A5733"); rect(c, -4.9, -2.40, 3.8, .16, "#C48A55"); pupil(c, 4.8, -3.55, 1.02, t, -1, look=.5 * np.sin(.9 * t), hold=None)
            for i in range(10):                              # ten lessons, four of them mistakes; the red marks disappear before the pupil sees them
                g = v["go"] * 1.9 - .10 * i
                if 0 < g < 1: x, y = lerp(-3.9, 4.0, g), -.7 + 3.0 * 4 * g * (1 - g) * .72; slip(c, x, y, 1.45, 1.0, i + 20, 1, .25 * np.sin(3 * g + i), k=1.0 if g < .9 else 10 * (1 - g)); i in (1, 3, 6, 8) and wrong(c, x + .55, y + .38, .30, clip(6 - 14 * g))
            for x, h, k in ((-1.45, 2.3, "b"), (1.45, 3.6, "p")):
                with at(c, 0, -.4): pbar(c, x, h * ease(0, 1, v[k]), 1.7, clip(v[k] * 6))
        P = Painted(opening, up=0., sums=0., f=0., q=0., close=1.); self.add(P); self.play(P.to("close", 0), P.to("up", 1), run_time=self.left("a1", "beautiful")); self.on("a1", "supposed", d=-.2)
        self.play(P.to("f", 1), run_time=.7); self.play(P.to("q", 1), run_time=.7); self.on("a1", "follow", d=-.75); self.play(P.to("f", 0), P.to("q", 0), P.to("sums", 1), run_time=1.0); self.on("a1", "how", d=-.2); self.play(P.to("f", 1), P.to("q", 1), run_time=.8)
        self.until(self.T["b1"] - .3); Q = Painted(lesson, go=0., b=0., p=0.); self.swap([P], [Q]); self.on("b1", "pupil", d=-.1); self.play(Q.to("go", 1, rate_func=linear), run_time=5.0)
        self.on("b1", "end", d=-.2); a, b, tg = plate("teacher", -1.45, -3.0, 38), plate("pupil", 1.45, -3.0, 38), tag(); self.play(Q.to("b", 1), FadeIn(a), FadeIn(tg), run_time=.7); self.on("b1", "better", d=-.3); self.play(Q.to("p", 1), FadeIn(b), run_time=.9); self.on("b1", "how", d=-.1)
        w = plate("How can that be?", 0, 3.1, 56); self.play(FadeIn(w), run_time=.25); self.until(END - 2.9); self.out(w, a, b, tg, t=.2); V = Painted(lambda m, c, v: rect(c, 0, .05, 17, 3.7, NIGHT, .86), -3, a=0.); self.add(V)
        g = VGroup(big("Supervising Something", 0, .95, 88), big("Smarter Than You", 0, -.35, 88), big("Scalable Oversight", 0, -1.40, 40, LAMP)); self.play(V.to("a", 1), FadeIn(g), run_time=.35); self.close(END)
