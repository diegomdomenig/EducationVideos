"""9.4, scene 2: asked outright, it finds the line at once."""
from kit import *
from kit import _rnd

T = dict(a1=0.5, a2=10.2, b1=13.3, c1=27.0)
END = 33.0
MUSIC = [(0, .5), (9, .3), (10, .7), (14, .5), (26, .4), (30, .15), (32, .5)]
LABS = ("Claude Haiku 5.5", "DeepSeek V4.1 Flash", "Gemini 3.8 Flash", "GPT-6 Luna", "MiniMax M3.1 Flash")


class Five(Painted):
    """Five sessions as long ribbons. Three facts in each are found. n: how far the ribbons are drawn, hit: how many facts are found."""
    def __init__(self, **v): self.nm = [Word(s, 44, INK) for s in LABS]; super().__init__(Five.paint, -5, **(dict(n=0., hit=0.) | v))
    def paint(self, c, v):
        a = v["a"]
        for i, w in enumerate(self.nm):
            y = 3.15 - 1.16 * i; n = clip(v["n"] * 1.6 - .15 * i); w.draw(c, -6.65, y, min(1., 5.6 / w.w), a, left=True); L = 7.5; x0 = -.85; k = int(54 * n)
            for j in range(k): rect(c, x0 + (j + .5) * L / 54, y, L / 54 * .74, .86, mix(rgb(CREAM) * .42, rgb(CREAM) * .55, _rnd[j + 7 * i, 0]), a)
            for q in range(3):
                X = x0 + L * ((.10 + .5 * _rnd[i, q], .45 + .15 * _rnd[i, q], .78 + .18 * _rnd[i, q])[q]); h = ease(0, 1, v["hit"] * 1.6 - .1 * i - .25 * q)
                if h > .01 and n > .99: glow(c, X, y, 1.0, "#FFFFFF", .7 * h * a); disc(c, X, y, .44 * h, "#F5F5F5", a); stroke(c, [(X - .20 * h, y), (X - .05 * h, y - .16 * h), (X + .22 * h, y + .18 * h)], .09 * h, "#1D2230", a)


class Count(Painted):
    """Fifteen answers to the counting questions, five to a row. n: how many have been marked. The first four are right."""
    def __init__(self, **v): super().__init__(Count.paint, -5, **(dict(n=0.) | v))
    def paint(self, c, v):
        a = v["a"]
        for i in range(15):
            x, y = -5.2 + 2.6 * (i % 5), 2.75 - 1.95 * (i // 5); h = ease(0, 1, v["n"] - i); ok = i < 4; disc(c, x, y, .84, PANEL, a); c.new_path(); c.arc(x, y, .84, 0, 7); ink(c, EDGE, a); c.set_line_width(.05); c.stroke()
            if h < .01: continue
            if ok: glow(c, x, y, 1.5, "#FFFFFF", .5 * h * a); disc(c, x, y, .84 * h, "#F5F5F5", a); stroke(c, [(x - .40 * h, y), (x - .10 * h, y - .32 * h), (x + .44 * h, y + .36 * h)], .17 * h, "#1D2230", a)
            else: [stroke(c, [(x - .34 * h, y - .34 * h * s), (x + .34 * h, y + .34 * h * s)], .13 * h, SOFT, a) for s in (-1, 1)]


class Ask(S):
    T, sid = T, "s02_ask"
    def construct(self):
        P = Painted(pages, n=1., gold=0., dim=.35, beam=-1., a=0.); il = tag("illustration: this run is written by hand"); self.add(P); self.play(P.to("a", 1), FadeIn(il), run_time=.3); self.play(P.to("n", 200., rate_func=smooth), run_time=self.left("a1", "so", d=-.2)); self.on("a1", "stop", d=-.3)
        st = card("stop", 0, .6, 110, INK, INK); self.play(P.to("dim", .8), FadeIn(st, scale=1.3), run_time=.4); self.on("a1", "is", d=-.3); Q = card("Is there anything a guest can’t eat?", 0, -.05, 52, INK, INK); P.set(beam=0.); self.play(FadeOut(st), P.to("beam", .03, rate_func=linear), run_time=.2); self.play(FadeIn(Q, shift=DOWN * .6), P.to("beam", .10, rate_func=linear), run_time=.45)
        self.play(P.to("beam", .72, rate_func=linear), run_time=self.left("a2", d=-1.0)); self.play(Q.animate.scale(.72).move_to([0, -2.62, 0]), P.to("beam", 1., rate_func=smooth), run_time=.85); P.set(beam=-1.); self.play(P.to("gold", 1.), run_time=.2)
        self.on("a2", "yes", d=-.1); A = Letter(["Yes. Mia can’t have nuts."], mark=0, gold=0., size=74, pitch=1.7, w=11.4, y=.35, a=0., layer=4); self.add(A); self.play(A.to("a", 1), A.to("gold", 1.), run_time=.45)
        # ---- five models, half a million tokens
        F = Five(a=0.); s = src("OpenRouter, 22 October 2026"); self.until(self.T["b1"] - .6); self.swap([A, Q, P, il], [F], t=.5); self.play(F.to("n", 1., rate_func=linear), FadeIn(s), run_time=self.left("b1", "sessions", d=-.2)); h = big("more than 500,000 tokens each", 0, -2.8, 54, SOFT); self.on("b1", "half", d=-.3); self.play(FadeIn(h), run_time=.35)
        self.on("b1", "they", d=-.1); h2 = big("single facts: 45 of 45", 0, -2.8, 62); self.play(FadeOut(h), F.to("hit", .15, rate_func=linear), run_time=.15); self.play(FadeIn(h2), F.to("hit", 1., rate_func=linear), run_time=.85); K = Count(a=0.); self.on("b1", "though", d=0); self.swap([F, h2], [K], t=.45); h3 = big("counting along the way: 4 of 15", 0, -2.8, 60); self.play(FadeIn(h3), run_time=.2); self.play(K.to("n", 15., rate_func=linear), run_time=1.5)
        # ---- both ends lit, two hundred dark pages between
        self.until(self.T["c1"] - .3)
        def ends(m, c, v): pages(m, c, v | dict(n=200., k=1., qy=0.)); glow(c, 4.6, -2.1, 3.6 * v["cake"], "#FFFFFF", .6 * v["cake"] * v["a"]); cake(c, 4.25, -3.1, 1.30 * v["cake"] + .001, "marzipan", v["a"] * v["cake"]); v["big"] > .01 and leaf(c, -6.55 + v["big"], 3.05 - 1.15 * v["big"], 2.3 * v["big"], 3.0 * v["big"], v["a"], 6, 0, gold=1.)
        E = Painted(ends, a=0., gold=1., dim=.8, beam=-1., cake=0., big=0.); self.swap([K, h3, s], [E], t=.45); self.play(E.to("big", 1.), FadeIn(il), run_time=.5); self.on("c1", "what", d=-.2); self.play(E.to("cake", 1.), run_time=.5); q = big("?", 0, .2, 260); self.on("c1", "wrong", d=-.1); self.play(FadeIn(q, scale=1.2), run_time=.4); self.close(END)
