"""3.7, scene 4: small models filled to the brim with noise, a long stretch to a large one, and the library it has read."""
from kit import *

T = dict(a1=0.4, a2=8.5, b1=18.0, c1=25.8, d1=36.0, e1=46.9, f1=53.8, f2=57.7)
END = 67.4
MUSIC = [(0, .35), (10, .5), (20, .75), (28, .35), (40, .6), (52, .95), (60, .4), (66, .6), (74, .45)]
SIGNS = "§#%&@?!*+=$€£ßøæ¥ΔΩλπµ"


class Brim(S):
    T, sid = T, "s04_brim"
    def construct(self):
        # ---- a token isn't a reading
        a = VGroup(RoundedRectangle(width=3.4, height=1.6, corner_radius=.22, stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1), label("bread", 0, -.2, 62, INK)).scale(1.5).move_to([0, .4, 0]); b = glow_dot(A(3.7, .4), .42, INK); la, lb = label("a token", 0, -1.7, 36, SOFT), label("a reading", 3.7, -1.7, 36, SOFT); ne = label("≠", .45, .0, 110, GOLD, "BOLD"); self.play(FadeIn(a), FadeIn(la), run_time=.4); self.on("a1", "same", d=-.6); self.play(VGroup(a, la).animate.shift(LEFT * 3.4), run_time=.4); self.play(FadeIn(ne), FadeIn(b, scale=.5), FadeIn(lb), run_time=.4); self.on("a1", "count", d=-.2); self.play(pop(ne, 1.2, .7))
        # ---- three glass models, filled with noise
        self.on("a1", "much", d=-.3); G = [(-4.6, 1.25, 2.6), (-1.35, 1.9, 3.4), (3.45, 3.3, 4.6)]; base = -2.35; rr = np.random.default_rng(8)
        def glass(m, c, v):
            t = m.time
            for q, (x, w, hh) in enumerate(G):
                f = min(1., v["fill"] * (1.0, .86, .72)[q] * (1 if v["fill"] < 1.4 else 9)); y1 = base + hh * f; box(c, x - w / 2, base, w, hh, .12, "#151924", None, .95)
                if f > 0:
                    n = int(hh / .12)
                    for k in range(n):
                        yk = base + .05 + k * .12
                        if yk > y1 - .06: break
                        rq = np.random.default_rng(k + 100 * q); xx = x - w / 2 + .08
                        while xx < x + w / 2 - .12: ww = min(rq.uniform(.05, .22), x + w / 2 - .08 - xx); rect(c, xx, yk, ww, .085, GOLD, rq.uniform(.45, 1)); xx += ww + .03
                rounded(c, x - w / 2, base, w, hh, .12); ink(c, INK, .9); c.set_line_width(.045); c.stroke()
                for k in range(3):
                    s = (t * .75 + k / 3 + q * .21) % 1; o = v["rain"]
                    if o < .01: continue
                    full = f >= .999; y = mix(4.3, y1 + .05, min(1, s * (1.55 if full else 1))); xx = x + (.25 * (k - 1)) * w * .5; slide = max(0, s * 1.55 - 1) if full else 0; dx = slide * 2.3 * (1 if (k + q) % 2 else -1); dy = -slide ** 2 * 9; rk = np.random.default_rng(k + 10 * q); xs = -.42
                    for _ in range(6): ww = rk.uniform(.07, .16); rect(c, xx + dx + xs, y + dy, ww, .11, GOLD, o * (1 - slide)); xs += ww + .03
        P = Painted(glass, live=True, a=0., fill=0., rain=0.); self.add(P); sc = src("Morris et al. 2025"); ns = [label(s, x, base - .45, 24, SOFT) for s, (x, _, _) in zip(("0.3 million weights", "1 million", "7 million"), G)]; self.play(*[FadeOut(m) for m in (a, b, ne, la, lb)], P.to("a", 1), run_time=.4); self.on("a2", "colleagues", d=-.3); self.play(FadeIn(sc), *[FadeIn(n) for n in ns], run_time=.3)
        self.on("a2", "noise", d=-.4); lines = VGroup(*[label("".join(rr.choice(list(SIGNS), 16)), 0, 0, 34, GOLD if k % 2 else SOFT) for k in range(5)]); [l.move_to([0, 2.2 - .75 * k, 0]) for k, l in enumerate(lines)]; back = RoundedRectangle(width=7.6, height=5.0, corner_radius=.2, stroke_color=EDGE, stroke_width=2, fill_color=DARK, fill_opacity=.96).move_to([0, .3, 0]); VGroup(back, lines).set_z_index(10); nt = label("pure noise", 0, -1.75, 30, INK).set_z_index(11); self.play(FadeIn(back), LaggedStart(*[FadeIn(l, shift=LEFT * .4) for l in lines], lag_ratio=.25), FadeIn(nt), run_time=1.2)
        self.on("a2", "remember", d=-.8); self.play(*[FadeOut(l, target_position=A(x, 1.2), scale=.3) for l, x in zip(lines, (-4.6, -1.35, 3.45, -1.35, 3.45))], FadeOut(back), FadeOut(nt), P.to("rain", 1), run_time=.6)
        self.play(P.to("fill", 1.0), run_time=self.left("b1", "models", d=0, least=2.5), rate_func=linear); self.play(P.to("fill", 1.39), run_time=self.left("b1", "full", d=.2, least=.6), rate_func=linear); P.set(fill=2.); lv = [plate("full", x, base + hh * .55, 28, INK) for x, _, hh in G]; self.play(*[FadeIn(l, scale=1.2) for l in lv], run_time=.3)
        self.on("b1", "about", d=.1); nw = [plate("3.6 bits per weight" if k == 2 else "3.6 bits", x, base + hh * .55, 26 if k else 24, GOLD, GOLD) for k, (x, _, hh) in enumerate(G)]; self.play(*[FadeOut(l) for l in lv], *[FadeIn(n) for n in nw], run_time=.4)
        # ---- the stretch, areas to scale
        self.until(self.T["c1"] - .1); self.play(P.to("a", 0), *[FadeOut(m) for m in (*nw, *ns)], run_time=.4); self.remove(P); s = .124; sm = Square(s, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([-5.3, -2.6, 0]); ring = Circle(.42, stroke_color=INK, stroke_width=3).move_to(sm); l1 = label("20 million weights", -5.25, -3.42, 26, INK); s0 = Square(3.2, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([0, .4, 0]); l0 = label("at most 20 million weights", 0, -2.1, 36, INK); self.play(FadeIn(s0, scale=.8), run_time=.4); self.on("c1", "20", d=-.6); self.play(FadeIn(l0), run_time=.3); self.on("c1", "ours", d=-1.0); self.play(ReplacementTransform(s0, sm), FadeOut(l0), run_time=.7); self.play(Create(ring), FadeIn(l1), run_time=.3)
        big = Wall(2.75, .15, 7.33, 7.33, .1222, 6, 0.); fr = Square(7.4, stroke_color=INK, stroke_width=3).move_to([2.75, .15, 0]); l2 = plate("70 billion weights", 2.75, .5, 40, INK); self.add(big); self.on("c1", "ours", d=-.2); self.play(big.to("level", .85), Create(fr), FadeIn(l2), run_time=.9); self.on("c1", "times", d=-.3); x35 = plate("3,500 times bigger", 2.75, -.45, 32, GOLD); self.play(FadeIn(x35), run_time=.3); self.on("c1", "stretch", d=-.6); ln = VGroup(DashedLine(A(-5.2, -2.5), A(-.95, 3.85), color=GOLD, stroke_width=4), DashedLine(A(-5.2, -2.67), A(-.95, -3.55), color=GOLD, stroke_width=4)); self.play(Create(ln), run_time=.7); ro = plate("a rough idea", -5.1, 1.7, 34, GOLD, GOLD); self.on("c1", "rough", d=-.3); self.play(FadeIn(ro), run_time=.3)
        # ---- a novel: one bit per letter
        self.until(self.T["d1"] - .1); self.play(big.to("level", 0), *[FadeOut(m) for m in (fr, l2, x35, ln, ro, sm, ring, l1, sc)], run_time=.4); self.remove(big); let = VGroup(*[VGroup(RoundedRectangle(width=.8, height=.95, corner_radius=.1, stroke_color=INK, stroke_width=2.5, fill_color=PANEL, fill_opacity=1), label(ch, 0, -.17, 44, INK)).move_to([-5.4 + .98 * k, 1.1, 0]) for k, ch in enumerate("ONCE THERE W") if ch != " "]); br = VGroup(*[RoundedRectangle(width=.62, height=.32, corner_radius=.05, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([l.get_x(), .25, 0]) for l in let]); self.play(LaggedStart(*[FadeIn(l) for l in let], lag_ratio=.08), run_time=.9); bt = label("about one bit for each letter", 0, -.75, 34, GOLD); self.on("d1", "one", d=-.3); self.play(LaggedStart(*[FadeIn(b_, shift=DOWN * .5) for b_ in br], lag_ratio=.08), FadeIn(bt), run_time=.8); t1 = plate("rough numbers", -5.6, -3.42, 20, SOFT); self.play(FadeIn(t1), run_time=.2)
        L = Library(zoom=3.33, one=1., lit=0., gold=1., rest=1., a=0.); self.add(L); self.on("d1", "makes", d=-.2); self.play(*[FadeOut(m, target_position=A(0, 0), scale=.2) for m in (*let, *br)], FadeOut(bt), L.to("a", 1), run_time=.6); n1 = plate("one novel: half a million bits", 0, -3.2, 34, GOLD); self.on("d1", "half", d=-.3); self.play(FadeIn(n1), run_time=.3)
        self.on("d1", "model", d=-.4); self.play(FadeOut(n1), L.to("lit", 1), run_time=.4); self.play(L.to("zoom", 1.18), L.to("one", 0), run_time=self.left("d1", "novels", d=0, least=2.), rate_func=rate_functions.ease_in_out_sine); n2 = plate("room for about 500,000 novels", 0, 0, 40, INK); self.play(FadeIn(n2), run_time=.3); self.until(self.T["e1"] + .9); self.play(FadeOut(n2), run_time=.25)
        self.play(L.to("zoom", 0), run_time=self.left("e1", "120", d=.4, least=2.4), rate_func=rate_functions.ease_in_out_sine); n3 = plate("120 million novels", 0, 2.35, 46, INK); self.play(FadeIn(n3), run_time=.35)
        # ---- how little that is
        self.on("f1", "room", d=-.2); fr = Rectangle(width=1.03, height=.61, stroke_color=INK, stroke_width=4); n4 = plate("what fits: about 1 in 240", 0, -.95, 34, GOLD, GOLD); self.play(FadeOut(n3), Create(fr), FadeIn(n4), run_time=.5); self.on("f2", "take", d=-.2); f2 = Rectangle(width=2.06, height=1.17, stroke_color=INK, stroke_width=3); self.play(L.to("more", 1), ReplacementTransform(fr, f2), FadeOut(n4), run_time=.7); n5 = plate("every stored bit: about 1 in 54", 0, -1.25, 34, INK); self.play(FadeIn(n5), run_time=.35); self.on("f2", "so", d=-.1); self.play(L.to("rest", .5), FadeOut(n5), run_time=.6); n6 = plate("it can't have learned them all", 0, 2.35, 42, INK); self.play(FadeIn(n6), run_time=.35); self.close(END)
