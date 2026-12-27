"""14.8, scene 9: backwards through the window, and up until the whole city is in the frame."""
from kit import *

T = dict(a1=12.4, b1=16.4, c1=29.2, d1=40.6, e1=48.4)
END = 58.1
MUSIC = [(0, .6), (4.4, .9), (14.8, .3), (48.4, .7)]
SAY = [[Word(w, 50, "#3A2632") for w in l.split()] for l in ("One of Anthropic's models", "has helped to write these films,", "this sentence included.")]; AXIS = Word("loss", 34, "#3A2632")


class CityS(S):
    T, sid = T, "s09_city"
    def construct(self):
        house = dict(look=.6, tap=0., lean=0.)
        def front(m, c, v):
            def see(c):
                with at(c, 0, .72, .95): tower(m, c, 58., 56., .0675, tiles=False, nums=0.)
                for i, (x, y) in enumerate(((-.7, 3.0), (.7, .9), (-.5, -1.6))): fog(m, c, x, y, 3.0, 1.35, v[f"f{i}"], 20 + i, "#F0E6EC"); fog(m, c, x + .3, y - .2, 2.4, 1.1, v[f"f{i}"], 24 + i, "#F0E6EC")
            u = v["u"]
            if u > .999: room(m, c, house, None if v["tab"] < .5 else lambda c: (glass(c), answer(m, c, lambda i: 1., gold=1.)))
            else:
                with dive(c, u, WIN[0], WIN[1], WIN[2]): facade(m, c, v["glassy"], 0., lambda c: room(m, c, house, lambda c: (glass(c), answer(m, c, lambda i: 1., gold=1.))), see)
            v["dk"] > .01 and rect(c, 0, 0, 15, 9, "#2A1A28", .62 * v["dk"]); n = 0; u = v["say"]
            for r, l in enumerate(SAY):
                W = [w.w + .55 for w in l]; x = -(sum(W) + .14 * (len(W) - 1)) / 2; b = v["inc"]
                for w, k in zip(l, W): q = clip(u - n); n += 1; hot = b * (r == 2); q > .01 and (glow(c, x + k / 2, 1.9 - 1.5 * r, 1.4, "#FFD98A", .7 * hot * q), tile(c, x + k / 2, 1.9 - 1.5 * r, k, 1.12, None, 1., 0., q, 0., 0., .45 * b * (r < 2)), w.draw(c, x + k / 2, 1.9 - 1.5 * r, 1., q)); x += k + .14
            q = v["last"]; q > .01 and (tile(c, 0, -2.75, 1.9, 1.15, None, 0., 0., q, .03 * np.sin(2 * m.time), .4), fog(m, c, .2, -2.95, 6.5, 1.5, .6 * q, 31, "#F0E6EC"))
        A = Painted(front, u=1., tab=1., glassy=0., f0=0., f1=0., f2=0., dk=0., say=0., inc=0., last=0.); self.add(A); self.until(.3); self.play(A.to("u", 0, rate_func=rate_functions.ease_in_out_quad), run_time=3.0); self.until(4.1)
        def above(m, c, v):
            city(m, c, v["cx"], v["cy"], v["z"], v["rot"], v["lit"], 1., v["hf"], 1., 1., v["hills"])
            for i, x in enumerate((-4.65, 0, 4.65)):
                u = clip(v["tips"] - i)
                if u > .01:
                    k = .96 * ease(0, 1, u); c.save(); c.translate(x, .45); c.scale(k, k); box(c, 0, 0, 4.72, 4.72, 2.36, "#6B4632"); c.new_path(); c.arc(0, 0, 2.18, 0, 7); c.clip(); (build, reading, sleeping)[i](m, c, v); c.restore()
        def build(m, c, v):
            fade(c, 0, 0, 5, 5, [(0, "#7A4A48", 1), (1, "#B5714A", 1)]); glow(c, .6, 1.2, 2.6, LAMP, .6); rect(c, 0, -1.75, 5, .9, "#5E3A28"); u = v["bl"]
            for i in range(9): y = -1.15 + .30 * i + (.5 * (1 - u) if i == 8 else 0); box(c, .75, y, 1.5, .27, .05, "#E08A58" if i == 8 else mix("#94594A", "#7A4640", i % 2))
            for i in range(5): river(m, c, .27 + .24 * i, -1.3, 1.35 * min(1, .92 + .3 * u), .22, .5 * m.time + i, .85, i)
            person(c, -.95, -.35, .95, MOSS, "#6E4636", SKIN); stroke(c, [(-.55, -.6), (-.1, .2), (.12, 1.35 + .45 * (1 - u))], .2, MOSS); disc(c, .12, 1.38 + .45 * (1 - u), .13, SKIN)
        def reading(m, c, v):
            fade(c, 0, 0, 5, 5, [(0, "#6E4A3E", 1), (1, "#8C5A40", 1)]); box(c, .05, -.1, 3.3, 4.0, .06, "#2A1A22", .35); box(c, 0, 0, 3.3, 4.0, .06, "#F8EEDA"); rect(c, 0, 1.62, 2.4, .13, "#6B4B46"); [rect(c, 0, -1.25 - .2 * i, 2.6, .06, "#B9A48E") for i in range(4)]; line(c, [(-1.2, 1.2), (-1.2, -.85), (1.3, -.85)], .05, "#3A2632"); P = [(-1.1 + 2.3 * q, -.65 + 1.65 * np.exp(-3 * q) + .05 * np.sin(20 * q)) for q in np.linspace(0, 1, 40)]; line(c, P[:max(2, int(40 * v["cu"]))], .08, "#A84F42"); AXIS.draw(c, .1, .95, .9)
            with at(c, lerp(-1.1, .6, .5 + .5 * np.sin(.9 * m.time)), -.92, .42): finger(c, 0, 0)
        def sleeping(m, c, v):
            fade(c, 0, 0, 5, 5, [(0, "#7E3A36", 1), (1, "#A3543F", 1)]); rect(c, 0, -1.9, 5, 1.0, "#5E3A28"); glow(c, -1.2, 1.2, 2.5, LAMP, .5)
            for i in range(7): x = .10 * np.sin(5 * i); box(c, x, -1.3 + .21 * i, 3.1, .19, .03, "#EFE4CE" if i % 2 else "#DCCDB2"); [rect(c, x - 1.1 + .5 * j, -1.3 + .21 * i, .34, .05, "#9A8570") for j in range(5)]
            dog(m, c, -.05, .52, .92, .31); u = (m.time * .35) % 1; [glow(c, -1.5 - .3 * q, .95 + .7 * q, .12 + .15 * q, "#FFF6EA", np.sin(PI * q)) for q in (u, (u + .5) % 1)]
        C = Painted(above, cx=0., cy=0., z=9.5, rot=-.05, lit=.8, hf=1., tips=0., hills=0., bl=0., cu=0.); self.swap([A], [C], .8)
        self.play(C.to("z", 1.06, rate_func=rate_functions.ease_in_out_sine), C.to("lit", 4.0, rate_func=squish_rate_func(rush_into, .1, 1)), C.to("rot", 0), run_time=3.6); self.go(C, .8, linear, lit=8.9); lab = plate("14 · The Frontier", -3.35, .1, 56, INK); self.until(self.t("a1", "14th", d=-.2)); self.play(FadeIn(lab, run_time=.4), C.to("hills", 1, rate_func=rush_from), run_time=.8); self.until(self.T["b1"] - .5); self.play(FadeOut(lab), C.to("hills", 0), run_time=.3)
        tips = [plate(s, x, -2.75, 32) for s, x in (("build the small one", -4.65), ("read a paper", 0), ("let the news lie", 4.65))]; self.on("b1", "build", d=-.4); self.play(C.to("tips", 1), FadeIn(tips[0]), run_time=.6); self.on("b1", "same", d=-.2); self.go(C, .8, bl=1); self.on("b1", "read", d=-.3); self.play(C.to("tips", 2), FadeIn(tips[1]), run_time=.6); self.on("b1", "figures", d=-.5); self.go(C, 1.2, cu=1); self.on("b1", "let", d=-.25); self.play(C.to("tips", 3), FadeIn(tips[2]), run_time=.6)
        self.until(self.T["c1"] - .5); self.play(C.to("tips", 0), *[FadeOut(t, run_time=.3) for t in tips], run_time=.6); self.on("c1", "said", d=-.2); self.go(C, 2.2, cx=-3.85, cy=2.1, z=2.2, hills=.45); self.on("c1", "but", d=-.2); self.go(C, 1.1, rush_into, cx=0, cy=0, z=7.); A.set(tab=0., u=.0); self.swap([C], [A], .5); self.on("c1", "house", d=0); self.go(A, .7, glassy=1); self.on("c1", "fog", 2, d=-.4); self.go(A, .5, f0=1); self.go(A, .4, f1=1); self.go(A, .4, f2=1)
        self.on("d1", d=-.3); self.play(A.to("dk", 1), run_time=.3); self.play(A.to("say", 10.2, rate_func=linear), run_time=2.0); self.on("d1", "this", d=-.1); self.go(A, .7, linear, say=13); self.go(A, .4, inc=1); self.on("d1", "even", d=-.1); self.go(A, .5, inc=.0); self.on("d1", "cant", d=-.1); self.go(A, .7, last=1)
        C.set(cx=.0, cy=0., z=1.5, lit=9., rot=.03); self.until(self.T["e1"] - .5); self.swap([A], [C], .7); self.play(C.to("z", 1.08), C.to("rot", 0), run_time=3.2); self.on("e1", "and", d=0); self.play(C.to("cx", -1.55), C.to("cy", .85), C.to("z", 1.42), C.to("hf", 1.3), run_time=END - self.renderer.time - .4); self.until(END)
CITYEND = dict(cx=-1.55, cy=.85, z=1.42, hillfog=1.3)
