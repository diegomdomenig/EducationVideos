"""2.6, scene 2: one lamp reads a page of The Moonstone."""
from kit import *

T = dict(a1=0.8, a2=6.3, a3=11.3, b1=14.8, b2=18.4, c1=35.1, d1=43.5, d2=47.8, d3=53.3, e1=58.0, e2=60.2, e3=65.6, e4=70.8, f1=74.6, f2=81.4, g1=85.3, g2=93.9, h1=100.7, h2=107.0)
END = 114.5
MUSIC = [(0, .5), (16, .4), (30, .25), (40, .1), (52, .5), (100, .6), (115, .4)]


class ReadsAPage(VoiceScene):
    T, sid = T, "s02_page"
    def construct(self):
        # ---- the door opens on the wall
        wall = Wall(page_rows, t=0.); self.add(wall); doors = VGroup(*[VGroup(Rectangle(width=7.3, height=8.4, stroke_width=0, fill_color="#3E4556", fill_opacity=1), Rectangle(width=6.3, height=7.0, stroke_color="#7C869C", stroke_width=3, fill_color=SLATE, fill_opacity=1)).move_to([s * 3.65, 0, 0]) for s in (-1, 1)]).set_z_index(2); sign = bend(0, 0, 3.2, INK, 16).set_z_index(3); self.add(doors, sign)
        self.wait(.25); self.play(FadeOut(sign), run_time=.25); src = tag("GPT-2 small, block 12: 3,072 neurons, real values"); self.play(doors[0].animate.shift(LEFT * 7.6), doors[1].animate.shift(RIGHT * 7.6), wall.to("t", 3), FadeIn(src), run_time=1.5, rate_func=rate_functions.ease_in_out_sine); self.remove(doors)
        rate = 2.2; self.play(wall.to("t", 3 + rate * self.left("a2", "dark")), run_time=self.left("a2", "dark"), rate_func=linear); k = wall["t"]; d = self.left("a3"); self.play(wall.to("t", k + rate * d), run_time=d, rate_func=linear)
        # ---- one of them
        col, row_ = HERO % COLS, HERO // COLS; self.play(wall.to("hero", 1), wall.to("cx", col - 5.05 / 2.35 * 1.0), wall.to("cy", row_ + .8 / 2.35), wall.to("pitch", 2.35), run_time=1.9, rate_func=rate_functions.ease_in_out_cubic)
        L = Lamp(5.05, .8, .85); pg = Page(zoom=.92, x=5.2, y=3.55, ox=-1.95, lx=5.05, ly=.8, spot=0., level=0.); self.add(pg, L); L.set(level=0); num = redraw(lambda: number(f"{max(0, L['v']):.1f}", 5.05, -1.05, 40, mixc(DIM, GOLD, L["v"] / 4)).set_opacity(L["level"])); self.add(num)
        self.until(T["b1"] - .9); nm = label("neuron 1,680", 5.05, -1.62, 24, SOFT); self.play(L.to("level", 1), wall.to("level", 0), pg.to("level", 1), pg.to("spot", 1), FadeOut(src), FadeIn(nm), run_time=.8); self.remove(wall)
        book = VGroup(small("The Moonstone, 1868", 6.75, -3.30), small("Values: GPT-2 small", 6.75, -3.74)); self.play(FadeIn(book), run_time=.4)
        # ---- reading. The lamp follows the light word by word
        fire = pg.gold; val = lambda n: float(np.interp(n, np.arange(len(fire)) + .55, fire)) if fire[int(np.clip(n, 0, len(fire) - 1))] > .4 or fire[int(np.clip(n - .5, 0, len(fire) - 1))] > .4 else 0.
        L.add_updater(lambda m: m.v["v"].set_value(val(pg["read"]))); pg.add_updater(lambda m: (m.v["lamp"].set_value(L["v"]), m.v["y"].set_value(float(np.clip(m.spot_at(m["read"])[1] + .35, 3.55, m.tall - 3.5)) if m["zoom"] > .8 else m["y"])))
        W_ = ["".join(TOK).split(" ").index(w) for w in ("smooth", "straight", "lithe", "supple")]; first = W_[0]
        self.play(pg.to("read", first - .3), run_time=self.left("b2", "it", d=.75), rate_func=linear)
        self.play(pg.to("read", first + .6), run_time=.4, rate_func=linear); self.wait(.9); self.play(pg.to("read", W_[1] - .2), run_time=1.2, rate_func=linear); self.play(pg.to("read", W_[1] + .6), run_time=.4, rate_func=linear); self.wait(.6)
        self.play(pg.to("read", W_[3] + .6), run_time=1.6, rate_func=linear); self.wait(.6); self.until(T["c1"] - .5)
        # ---- the full page: four gold words
        pg.clear_updaters(); pg.add_updater(lambda m, dt: m.fresh(dt)); L.clear_updaters(); L.add_updater(lambda m, dt: m.fresh(dt)); z = 7.5 / pg.tall; self.play(pg.to("spot", 0), pg.to("dark", .80), pg.to("zoom", z), pg.to("y", pg.tall / 2), pg.to("ox", -3.35), L.to("v", 0), pg.to("lamp", 0), pg.to("read", len(fire)), run_time=1.0)
        four = [(w, fire[k]) for w, k in zip(("smooth", "straight", "lithe", "supple"), W_)]; self.play(FadeOut(num), FadeOut(nm), L.to("level", 0), run_time=.3); self.remove(L, num)
        big = VGroup(*[label(w, 3.6, 2.35 - 1.5 * k, 62, GOLD) for k, (w, _) in enumerate(four)])
        for k, w in enumerate(("smooth", "straight", "lithe", "supple")): self.on("c1", w, d=-.15) if w in ("smooth", "straight", "supple") else self.until(self.t("c1", "supple", d=-.8)); src_ = big[k].copy().scale(.25).move_to(pg.on_screen(W_[k])); self.play(ReplacementTransform(src_, big[k]), run_time=.45)
        ask = label("What is it looking for?", 3.6, -3.35, 32, SOFT); self.on("c1", "looking"); self.play(FadeOut(book), FadeIn(ask), run_time=.4)
        # ---- not descriptions
        self.on("d1", "descriptions", d=-.3); self.play(FadeOut(ask), run_time=.3); self.until(T["d2"] - .75); self.play(pg.to("level", 0), big.animate.arrange(DOWN, buff=.72).move_to([-3.5, .1, 0]), run_time=.8); no = VGroup(*[label(w, 3.5, 1.9 - 1.75 * k, 62, "#6F778A") for k, w in enumerate(("soft", "smart", "beautiful"))])
        lit = VGroup(*[glow_dot(A(-6.3, m.get_center()[1]), .15, GOLD) for m in big]); off = VGroup(*[Circle(.17, stroke_color=EDGE, stroke_width=3, fill_color="#171A24", fill_opacity=1).move_to([1.0, m.get_center()[1], 0]) for m in no]); self.play(FadeIn(lit), run_time=.3)
        for k, w in enumerate(("soft", "smart", "beautiful")): self.on("d2", w); self.play(FadeIn(no[k], shift=UP * .15), FadeIn(off[k]), run_time=.3)
        # ---- what stands around them
        self.on("d3", "look", d=-.2); self.clear_but(t=.5); C = [Clip("Her beautiful black hair looked as smooth as satin", 0, 2.35, 40, [6], [(5, 7)], seed=1), Clip("swiftly out to us, as straight as a lily on its stem", 0, .15, 40, [5], [(4, 6)], seed=2), Clip("as lithe and supple in every movement she made as a young cat", 0, -2.05, 40, [1, 3], [(0, 9)], seed=3)]
        base = [VGroup(c.shade, c.paper, c.text) for c in C]; [c.marks.set_opacity(0) for c in C]; self.play(LaggedStart(*[FadeIn(Group(c.shade, c.paper, c.marks, c.text), shift=UP * .3) for c in C], lag_ratio=.25), run_time=1.0)
        def glow(c, t=.35): self.play(c.marks.animate.set_opacity(.95), run_time=t)
        self.on("e1", "smooth"); glow(C[0]); self.play(Create(C[0].threads), run_time=.5); self.on("e2", "straight"); glow(C[1]); self.play(Create(C[1].threads), run_time=.5); self.until(self.t("e2", "supple", d=-.8)); glow(C[2]); self.on("e2", "movement"); self.play(Create(C[2].threads), run_time=1.0)
        self.on("e3", "as"); firsts = [C[0].text.w[5], C[1].text.w[4], C[2].text.w[0]]; ring = lambda m, c="#FFFFFF": RoundedRectangle(width=m.width + .13, height=.58, corner_radius=.12, stroke_color="#C2410C", stroke_width=5).move_to([m.get_center()[0], m.get_bottom()[1] + .13, 0]); R = VGroup(*[ring(m) for m in firsts]); self.play(Create(R), run_time=.5)
        self.on("e4", "owes"); S_ = VGroup(*[ring(m) for m in (C[0].text.w[7], C[1].text.w[6], C[2].text.w[9])]); self.play(Create(S_), run_time=.6)
        # ---- like
        self.until(T["f1"] - .3); self.clear_but(t=.4); D = [Clip("gloves that fitted her hands like a second skin", -1.75, 1.55, 40, seed=4, most=9.9), Clip("Her little ears were like rosy shells", -1.75, -1.35, 44, seed=5, most=9.9)]; l2 = [Lamp(5.35, y, .62, reach=3.2, cord=False) for y in (1.55, -1.35)]; self.play(*[FadeIn(d, shift=UP * .2) for d in D], *[FadeIn(l) for l in l2], run_time=.6)
        self.on("f1", "gloves"); self.play(Create(q1 := ring(D[0].text.w[5])), run_time=.4); self.on("f1", "ears"); self.play(Create(q2 := ring(D[1].text.w[4])), run_time=.4); self.on("f2", "dark"); dk = VGroup(*[label("0.0", 5.35, y - 1.25, 30, SOFT) for y in (1.55, -1.35)]); self.play(FadeIn(dk), run_time=.3)
        # ---- it flickers
        self.until(T["g1"] - .3); self.clear_but(t=.4); cat = "as lithe and supple in every movement she made as a young cat"; c3 = Clip(cat, 0, -2.3, 42, seed=3); vals = [0, 4.84, 1.32, 6.03, 0, 0, 3.06, 0, .55, 0, 0, 0, 0]; xs = [m.get_center()[0] for m in c3.text.w]
        bar = VGroup(*[Rectangle(width=.46, height=max(.04, .62 * v), stroke_width=0, fill_color=mixc("#4A5268", GOLD, v / 3), fill_opacity=1).move_to([x, -1.45 + max(.04, .62 * v) / 2, 0]) for x, v in zip(xs, vals)]); nums = VGroup(*[label(f"{v:.1f}", x, -1.45 + .62 * v + .14, 27, GOLD) for x, v in zip(xs, vals) if v > .3]); real_ = tag("GPT-2 small"); self.play(FadeIn(c3, shift=UP * .2), FadeIn(real_), run_time=.5)
        self.on("g1", "long", d=-.2); self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bar], lag_ratio=.12), run_time=1.9); self.play(FadeIn(nums), run_time=.3); self.on("g1", "glows", d=-.2); self.play(*[FadeOut(m) for m in (c3, bar, nums)], run_time=.3); c4 = Clip("her veil over her face so vehemently that she tore it", 0, -2.3, 42, seed=6); u = {5: 2.58, 6: 1.80}; l4 = Lamp(0, 2.1, .72, 2.6, reach=3.2); b4 = VGroup(*[VGroup(Rectangle(width=.7, height=.62 * v, stroke_width=0, fill_color=mixc("#4A5268", GOLD, v / 3.4), fill_opacity=1).move_to([c4.text.w[k].get_center()[0], -1.45 + .31 * v, 0]), label(f"{v:.1f}", c4.text.w[k].get_center()[0], -1.45 + .62 * v + .14, 30, GOLD)) for k, v in u.items()]); self.play(FadeIn(c4, shift=UP * .2), FadeIn(b4), FadeIn(l4), run_time=.45)
        self.on("g2", "gave", d=-.3); self.clear_but(real_, t=.35); src2 = [("As long", 9.4), ("as soon", 9.3), ("as well", 7.6)]; mini = VGroup(*[VGroup(Rectangle(width=1.12, height=1.5, stroke_width=0, fill_color=PAPER, fill_opacity=1), *[Line(A(-.42, .5 - .16 * i), A(.42 if i < 6 else .1, .5 - .16 * i), color="#7A7768", stroke_width=2.4) for i in range(7)]).move_to([-6.03 + 1.34 * (k % 10), 2.72 - 1.75 * (k // 10), 0]).set_opacity(.45) for k in range(40)]); self.play(FadeIn(mini), run_time=.3); d = max(.8, self.t("g2", "theyre", d=-.45) - self.renderer.time); self.play(LaggedStart(*[m.animate.set_opacity(1) for m in mini], lag_ratio=.08), run_time=d); self.play(FadeOut(mini), run_time=.3); H_ = [Lamp(x, .95, 1.0, reach=3.4) for x in (-4.4, 0, 4.4)]; K = [Clip(w + " as", x, -1.75, 46, [1], seed=7 + k) for k, ((w, _), x) in enumerate(zip(src2, (-4.4, 0, 4.4)))]; self.play(*[FadeIn(h) for h in H_], run_time=.4)
        for k, w in enumerate(("long", "soon", "well")): self.on("g2", w, int(w == "well"), d=-.35); self.play(FadeIn(K[k], shift=UP * .2), H_[k].to("v", src2[k][1] * .8), run_time=.45); self.play(FadeIn(label(f"{src2[k][1]}", (-4.4, 0, 4.4)[k], -3.1, 34, GOLD)), run_time=.2)
        # ---- unscrew it
        self.until(T["h1"] - .3); self.clear_but(real_, t=.35); st = strip("Her beautiful black hair looked as smooth".split() + [""], 3.05, 34, gold=(6,)); L = Lamp(5.2, -.5, 1.05, 6.6, reach=3.0, cord=False); p, q = PICS["smooth"]; pick = lambda d: [(w, dict((a.strip(), b) for a, b in d)[w]) for w in ("as", "and")]; b0 = bars(pick(p), -5.0, .45, 2.0, 6.2, 1.25, 60, "as", pct=40); self.play(FadeIn(st), FadeIn(L), run_time=.5); self.on("h1", "gives", d=-.2); self.play(FadeIn(b0[0]), *[GrowFromEdge(b, LEFT) for b in b0[1]], run_time=.7); self.play(FadeIn(b0[2]), run_time=.3)
        self.on("h2", "take", d=-.2); b1 = bars(pick(q), -5.0, .45, 2.0, 6.2, 1.25, 60, "as", pct=40); self.play(L.to("v", 0), run_time=.35); self.play(L.to("level", .25), run_time=.5); self.on("h2", "drops", d=-.1); self.play(FadeOut(b0[2]), run_time=.15); self.play(Transform(b0[1], b1[1]), run_time=.7); self.play(FadeIn(b1[2]), run_time=.3)
        self.until(END - .5); self.clear_but(t=.4); print("animations:", self.renderer.num_plays)
