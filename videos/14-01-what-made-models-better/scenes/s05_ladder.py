"""14.1, scene 5: the ladder, the full shelf and the empty row behind it."""
from kit import *
DAY["now"] = "honey"

T = dict(a1=0.6, b1=14.3, c1=29.6, d1=36.9, e1=44.9)
END = 54.1
MUSIC = [(0, .35), (45, .15), (50, .4)]


class Ladder(S):
    T, sid = T, "s05_ladder"
    def construct(self):
        LAD, UPW = Word("time to think, and tools", 48, CREAM), Word("counts as upwards", 48, CREAM)
        def pic(m, c, v):
            t = m.time; wall(m, c, 1); up = v["up"]; plumtree(c, -2.6, -3.1, 1.38, t, 22 - int(9 * up)); ladder(c, -.35, -3.2, 5.6, 1.0, .17, 9)
            x, y = lerp(.55, -.75, up), lerp(-1.4, 1.45, up); gardener(c, x, y, .72, t, ((-.95, -.1 + .2 * np.sin(4 * t)), (.75, -1.0)), look=-.6, legs=True)
            for i in range(9):
                u = clip(up * 10 - i)
                u > 0 and (box(c, 2.2 + .5 * i, -2.95 + (.20 + .036 * i * i) * u, .36, 2 * (.20 + .036 * i * i) * u, .06, "#D9A448", 1, "#8A5A1E", .03))
            crate(c, 3.2, 2.0, 1.15, t, int(clip(up * 1.1) * 10)) if up > .1 else None
            sign(c, LAD, 3.2, 3.45, v["l"], .95, pad=.55); sign(c, W_COST, 4.4, -3.45, v["cost"], .9, pad=.5)
        W_COST = Word("each rung costs more", 46, CREAM); A = Painted(pic, up=0., l=0., cost=0.); self.add(A); tg = tag(); self.add(tg); self.cue(A, "a1", "time", l=1); self.cue(A, "a1", "tree", d=-.2, up=.35, t=1.6); self.cue(A, "a1", "come", l=0, up=.62, t=1.5); self.cue(A, "a1", "every", d=-.1, up=1, cost=1, t=2.0)
        def pic0(m, c, v):
            t = m.time; wall(m, c); [tree(c, n, 0, t, splay=SPLAY[n]) for n in ("GPT-4o", "o1", "o3")]; names4(c, t, 1, ("GPT-4o", "o1", "o3")); ladder(c, .75, -3.0, 5.0, 1.0, .10, 8); gardener(c, 3.6, -.5, 1.35, t, ((-1.2, .1 + .1 * np.sin(2 * t)), (.8, -1.1)), look=-.8); goldup(c, -.12, wy(128.56), wy(146.89), v["u"]); sign(c, UPW, -2.6, -3.42, v["u"], 1, pad=.55)
        A0 = Painted(pic0, u=0.); self.on("a1", "on", d=-.4); self.swap([A, tg], [A0], t=.35); self.play(A0.to("u", 1), run_time=.9)

        H = [Word("Toby Ord, October 2025", 42, PENCIL), Word("three tests", 44, "#7A5A4A", "NORMAL")]; H2 = [Word("Ho & Berg, Epoch AI, 2025", 42, PENCIL), Word("counted in computing power", 44, "#7A5A4A", "NORMAL")]; NUM = [Word(f"{q}%", 56, CREAM) for q in (82, 63, 92)]; HALF, TWO = Word("about half", 52, CREAM), Word("one pair of Anthropic's models, two ways of counting", 44, CREAM)
        def split(c, x, y, w, h, f, u, word, a=1.):
            box(c, x - w / 2 + w * u / 2, y, w * u, h, .10, "#6E9455", a); box(c, x - w / 2 + w * f * u / 2, y, w * f * u, h, .10, "#C98A2E", a); word.draw(c, x - w / 2 + w * f / 2, y, 1, clip(2 * u - 1) * a, room=w * f - .3)
        def pic2(m, c, v):
            t = m.time; place(m, c, "glass"); tabletop(m, c); paper(c, -3.45, .75, 6.4, 5.4, H, 1, .006 * np.sin(t), gap=.62, top=.80); X = lerp(11, 3.45, v["ho"]); v["ho"] < .99 and gardener(c, 4.0, -.6, 1.35, t, ((-.95, -.4 + .1 * np.sin(2 * t)), (.8, -1.1)), look=-.7, a=1 - v["ho"])
            for i, f in enumerate((.82, .63, .92)): split(c, -3.45, 1.15 - 1.12 * i, 5.4, .88, f, clip(3 * v["o"] - i * .8), NUM[i])
            if v["ho"] > .01: paper(c, X, .75, 6.4, 5.4, H2, 1, -.006 * np.sin(t), gap=.62, top=.80); split(c, X, .05, 5.4, 1.6, .5, v["h"], HALF)
            box(c, 0, -3.35, 13.4, 1.0, .25, NIGHT, .92); LG[0].draw(c, -5.75, -3.35, 1, 1 - v["two"], left=True); LG[1].draw(c, 1.75, -3.35, 1, 1 - v["two"], left=True); q = 1 - v["two"]; box(c, -6.2, -3.35, .5, .5, .08, "#C98A2E", q); box(c, 1.3, -3.35, .5, .5, .08, "#6E9455", q); TWO.draw(c, 0, -3.35, 1, v["two"], room=12.8)
        LG = [Word("ladder: thinking longer", 38, CREAM), Word("gardener: practice", 38, CREAM)]; B = Painted(pic2, o=0., ho=0., h=0., two=0.); self.on("b1", d=-.45); self.swap([A0], [B]); self.cue(B, "b1", "gardener", d=-.6, o=1, t=3.6); self.cue(B, "b1", "two", d=-.4, ho=1, t=.7); self.cue(B, "b1", "counted", two=1); self.cue(B, "b1", "another", h=1, t=1.4)

        WHO = Word("Whose plums?", 64, CREAM)
        def pic3(m, c, v):
            t = m.time; bench(m, c, 'honey'); s = .03 * np.sin(1.6 * t); ladder(c, -4.6, -2.55, 5.6, 1.15, -.12 + s * .4, 8); shears(c, 4.6, -.1, 2.35, .3 + .2 * np.sin(2.2 * t), .22); P = [(lerp(-4.0, 4.4, u), 1.9 - 1.0 * np.sin(PI * u) + .05 * np.sin(2 * t + 4 * u)) for u in np.linspace(0, 1, 40)]; line(c, along(P, v["r"]), .17, "#8E6A3A"); line(c, along(P, v["r"]), .07, "#E0C48A"); crate(c, 0, -1.15, 1.75, t); sign(c, WHO, .8, 3.1, v["q"], 1.05, pad=.65)
        C = Painted(pic3, r=.05, q=0.); self.on("c1", d=-.45); self.swap([B], [C]); self.play(C.to("r", 1), run_time=1.4); self.cue(C, "c1", "whose", q=1)

        OUR, ROW = Word("how full: our judgement", 46, CREAM), Word("how much?", 84, "#FFF3CC")
        def pic4(m, c, v):
            DAY['now'] = 'dusk'; shelf(m, c, [q * v["f"] for q in LEVEL], 1 - v["b"], 1 - v["b"], 1 - v["b"], v["b"], v["l"], 1, v["b"]); sign(c, OUR, 0, 3.45, 1 - v["b"], 1, pad=.55); lamp(c, lerp(8.6, 5.9, v["l"]), 1.4 - 4.2, 1.5, m.time) if v["l"] > .01 else None; sign(c, ROW, -.3, -1.75, v["r"], 1.05, pad=.6)
        D = Painted(pic4, f=.4, b=0., l=0., r=0.); self.on("d1", d=-.45); self.swap([C], [D]); self.play(D.to("f", 1), run_time=2.0); self.on("e1", d=-1.6); self.play(*D.many(b=1), run_time=1.4); self.cue(D, "e1", "made", d=-.4, l=1, t=1.2); self.cue(D, "e1", "much", r=1); self.close(END)
