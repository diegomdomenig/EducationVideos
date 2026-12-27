"""3.7, scene 6: passages with many copies, a whole novel, and one spine in the library. No text of any book is shown: a word is always a bar."""
from kit import *

T = dict(a1=0.4, b1=11.2, b2=20.6, c1=30.6, d1=41.8, e1=52.1, e2=64.5, f1=74.0)
END = 82.3
MUSIC = [(0, .45), (12, .5), (24, .7), (35, .3), (44, 1.0), (52, .1), (55, .45), (75, .35), (84, .85)]


class Heart(S):
    T, sid = T, "s06_heart"
    def construct(self):
        # ---- a tunnel of copies, and a note that pays every time
        def tunnel(m, c, v):
            t = m.time
            for k in range(24): i, j = k % 3, k // 3; x = -1.6 + (j * 1.5 + i * .5 - t * 1.5) % 12.0; page(c, x, 1.55 - i * 2.05, 1.3, 1.8, 77, v["o"] * ease(-1.6, .2, x))
            beat = (t * 2.0) % 1; box(c, -6.4, -2.0, 4.6, 4.2, .15, "#F3EEE0", GOLD, v["book"], .02 + .07 * (1 - beat) * v["pay"]); q = bars(77, 8)
            for i, a_, b_ in q: rect(c, -6.0 + a_ * 3.8, 1.55 - i * .43, b_ * 3.8, .17, mix(rgb("#4A4B52"), rgb("#B98A2E"), .9 * (1 - beat) * v["pay"]), .9 * v["book"])
            for j in range(4): g = (beat + j) / 4; brick(c, -1.25, 1.9 - 4.6 * g ** 1.6, .55, .3, v["pay"] * (1 - g))
        P = Painted(tunnel, live=True, a=1., o=0., book=0., pay=0.); self.add(P); self.play(P.to("book", 1), run_time=.4); self.on("a1", "passage", d=-.4); self.play(P.to("o", 1), run_time=.7); self.on("a1", "thousand", d=-.3); n = plate("1,000 copies", 3.3, .42, 44, INK); self.play(FadeIn(n), run_time=.3); self.on("a1", "pay", d=-.3); self.play(P.to("pay", 1), run_time=.4)
        # ---- show the beginning, compare the end
        self.until(self.T["b1"] - .1); self.play(P.to("a", 0), FadeOut(n), run_time=.35); self.remove(P); q = bars(91, 8); top = [b for b in q if b[0] < 3]; low = [b for b in q if b[0] >= 3]
        def half(m, c, v):
            for x, o in ((-6.5, v["left"]), (v["rx"], 1)):
                box(c, x, -2.9, 4.5, 5.9, .1, LEAF, None, o)
                for i, a_, b_ in top: rect(c, x + .35 + a_ * 3.8, 2.3 - i * .62, b_ * 3.8, .24, "#4A4B52", .9 * o)
                k = len(low) if x > -6 else int(len(low) * v["w"])
                for i, a_, b_ in low[:k]: rect(c, x + .35 + a_ * 3.8, 2.3 - i * .62, b_ * 3.8, .24, "#4A4B52" if x > -6 else "#B98A2E", .95 * o)
                stroke(c, [(x + .2, 2.3 - 2.68 * .62 + .08), (x + 4.3, 2.3 - 2.68 * .62 + .08)], .02, "#9A9484", o)
        H = Painted(half, a=0., left=0., w=0., rx=-2.25); self.add(H); sc = src("Carlini et al. 2022"); tw = tower(-.0, .1, 7, 1.7, 3.0); tl = label("6 billion weights", 0, -1.95, 24, SOFT); tg = tag("passages as bars, one for a word"); self.play(H.to("a", 1), FadeIn(sc), FadeIn(tg), run_time=.4); self.on("b1", "six", d=-.3); self.play(H.to("rx", 2.0), run_time=.5); self.play(FadeIn(tw), FadeIn(tl), run_time=.3); self.on("b1", "beginning", d=-.4); hi = Rectangle(width=4.3, height=1.85, stroke_color=GOLD, stroke_width=4).move_to([-4.25, 1.82, 0]); self.play(H.to("left", 1), Create(hi), run_time=.5); self.on("b1", "carried", d=-.4); self.play(FadeOut(hi), run_time=.2)
        self.play(H.to("w", 1), run_time=1.0, rate_func=linear); ok = label("the same?", 0, 2.35, 34, GOLD); self.play(FadeIn(ok), run_time=.3)
        # ---- the chart
        self.until(self.T["b2"] - .1); self.play(H.to("a", 0), *[FadeOut(m) for m in (tw, tl, ok, tg, sc)], run_time=.35); self.remove(H); C, B = np.array(sorted(CAR["model_6B"])), np.array(sorted(CAR["never_read_it_GPT2_XL"])); X = lambda n: -5.1 + (np.log10(n) - np.log10(2.5)) / (np.log10(1500) - np.log10(2.5)) * 11.3; Y = lambda p: -2.5 + p * 6.0
        def car(m, c, v):
            for p in (.2, .4, .6, .8): stroke(c, [(-5.4, Y(p)), (6.4, Y(p))], .010, "#2A3040")
            stroke(c, [(-5.4, -2.5), (6.4, -2.5)], .025, "#7C8496")
            for q, col, o, r in ((B, "#7C8496", v["base"], .05), (C, GOLD, 1, .075)):
                e = v["to"] if q is C else 4; k = q[:, 0] <= 10 ** e; p = [(X(a_), Y(b_)) for a_, b_ in q[k]]
                if q is C and 0 < k.sum() < len(q): p.append((X(10 ** e), Y(np.interp(e, np.log10(q[:, 0]), q[:, 1]))))
                if len(p) > 1: shine(c, p, .05 if q is C else .035, col, o)
                [disc(c, a_, b_, r, col, o) for a_, b_ in p[:int(k.sum())]]
        K = Painted(car, a=0., to=.44, base=0.); self.add(K); sc = src("Carlini et al. 2022, Figure 1b, read off the figure"); tk = VGroup(*[label(s, X(v), -2.92, 24, SOFT) for s, v in (("3", 3), ("10", 10), ("100", 100), ("1,000", 1000))]); xl = label("copies in the training text", 0, -3.42, 24, SOFT).shift(UP * .1); yl = left_of("recited, of a hundred", -5.4, 3.42, 24, SOFT); yt = VGroup(*[label(str(int(p * 100)), -5.75, Y(p) - .08, 20, DIM) for p in (.2, .4, .6, .8)]); self.play(K.to("a", 1), *[FadeIn(m) for m in (sc, tk, xl, yl, yt)], run_time=.4)
        def stop(n, s, e, line, word, dx=0, dy=.55, **k): self.play(K.to("to", np.log10(n) + .012), run_time=self.left(line, word, d=-.05, least=.5), rate_func=linear); m = plate(s, X(n) + dx, Y(e) + dy, 32, GOLD); self.play(FadeIn(m, scale=1.2), run_time=.2); return m
        stop(2.95, "6", .059, "b2", "six"); stop(9.7, "18", .176, "b2", "eighteen", -.2); stop(107.5, "about 60", .633, "b2", "sixty", -.85, .55); stop(940., "about 80", .80, "b2", "eighty", -1.3, .85); self.play(K.to("to", 3.2), run_time=.3); gl = plate("a model that never read them", 3.0, Y(.10) + .62, 22, SOFT); self.play(K.to("base", 1), FadeIn(gl), run_time=.5); self.wait(.6)
        # ---- the Llama and four words
        self.until(self.T["c1"] - .1); self.out(K, *[m for m in list(self.mobjects) if m is not K], t=.35); L = Library(zoom=.0, a=0.); self.add(L); self.play(L.to("a", 1), run_time=.4); n = plate("what fits: perhaps 1 page in 200", 0, -.95, 32, GOLD); self.on("c1", "perhaps", d=-.3); self.play(FadeIn(n), run_time=.3); sc = src("Cooper et al. 2025"); self.on("c1", "in", nth=2, d=-.3); self.play(L.to("a", 0), FadeOut(n), FadeIn(sc), run_time=.4); self.remove(L)
        tw = tower(0, 1.1, 14, 3.0, 4.6, "#B9C0D0"); tl = label("Llama 3.1, 70 billion weights", 0, 3.6 - .02, 26, INK); self.play(FadeIn(tw), FadeIn(tl), run_time=.4); fw = VGroup(*[Rectangle(width=w, height=.34, stroke_width=0, fill_color=GOLD, fill_opacity=1) for w in (.55, .85, .7, .25)]).arrange(RIGHT, buff=.2).move_to([0, -2.4, 0]); fl = label("the first few words, as bars", 0, -3.2, 26, SOFT); self.on("c1", "first", d=-.2); self.play(LaggedStart(*[FadeIn(f, shift=UP * .2) for f in fw], lag_ratio=.2), FadeIn(fl), run_time=.7); self.on("c1", "let", d=-.2); self.play(FadeOut(fw, target_position=A(0, -1.1), scale=.4), FadeOut(fl), run_time=.35); self.play(LaggedStart(*[t.animate(rate_func=there_and_back, run_time=.5).set_fill(GOLD, .75) for t in tw], lag_ratio=.06), run_time=.9)
        # ---- the whole book: 304 pages, 31 across and 10 down
        cw, ch, x0, y0 = .452, .70, -7.0, 3.66; rg = np.random.default_rng(3); bad = {}; [bad.setdefault(int(k), []).append(int(rg.integers(0, 999))) for k in rg.integers(0, 304, 132)]
        cache = {}
        def novel(m, c, v):
            n = v["n"]
            for k in range(min(304, int(np.ceil(n)))):
                i, j = divmod(k, 31); o = clip01(n - k); s = 1 + 2.2 * (1 - o); w_, h_ = cw * .86 * s, ch * .90 * s; x, y = x0 + (j + .5) * cw - w_ / 2, y0 - (i + .5) * ch - h_ / 2; rect(c, x, y, w_, h_, LEAF, o)
                if k not in cache: cache[k] = bars(1000 + k, 9)
                gap = h_ * .86 / 9; ink(c, "#5A5B60", .85 * o); [c.rectangle(x + .1 * w_ + u * .8 * w_, y + h_ * .92 - (r_ + .75) * gap, b_ * .8 * w_, gap * .45) for r_, u, b_ in cache[k]]; c.fill()
                if k in bad and v["red"] > k / 304:
                    for z in bad[k]: r_, u, b_ = cache[k][z % len(cache[k])]; rect(c, x + .1 * w_ + u * .8 * w_ - .015, y + h_ * .92 - (r_ + .75) * gap - .012, b_ * .8 * w_ + .03, gap * .45 + .024, WRONG, 1)
        B = Painted(novel, n=0., red=0.); self.add(B); self.until(self.T["d1"] - .05); self.play(FadeOut(tw), FadeOut(tl), run_time=.3); self.play(B.to("n", 304.99), run_time=self.left("d1", "pages", d=.2, least=3.5), rate_func=rate_functions.ease_in_out_sine); tg = tag("304 pages as bars; the places of the red ones are invented"); self.play(FadeIn(tg), run_time=.2); self.on("d1", "about", d=-.1); self.play(B.to("red", 1.01), run_time=1.3, rate_func=linear); p = plate("99% of the words match", 0, 0, 48, GOLD, GOLD); self.on("d1", "right", d=-.3); self.play(FadeIn(p, scale=1.1), run_time=.35)
        # ---- two hundred books
        self.until(self.T["e1"] - .1); self.play(B.to("a", 0), FadeOut(p), FadeOut(tg), run_time=.4); self.remove(B); bins = [(7, 0, .0001), (1, .0002, .0005), (8, .0005, .001), (13, .001, .002), (29, .002, .005), (33, .005, .01), (35, .01, .02), (20, .02, .05), (13, .05, .1), (10, .1, .2), (16, .2, .5), (15, .5, 1.)]; g = np.random.default_rng(5); val = np.concatenate([g.uniform(a_, b_, n_) for n_, a_, b_ in bins]); val = val[g.permutation(200)]; cuts = g.uniform(0, 1, (200, 9)); hts = g.uniform(3.1, 3.75, 200)
        def shelf(m, c, v):
            for k in range(200):
                i, j = divmod(k, 100); x = -6.75 + j * .135; y = .10 - i * 3.0 + .0; h_ = hts[k] * .74; f = val[k] * ease(k / 260, k / 260 + .22, v["f"]); rect(c, x, y, .112, h_, "#262C3B", 1)
                if f <= 0: continue
                left = f * h_; n_ = 1 if f > .93 else max(1, int(9 * min(1, f * 2.2) + .5)); seg = left / n_
                for q in range(n_): rect(c, x, y + (h_ - left) * (q + cuts[k, q]) / n_ + seg * q, .112, max(seg, .018), GOLD, .95)
            for i in range(2): rect(c, -6.85, .10 - i * 3.0 - .09, 13.65, .07, "#6B4A2E", 1)
        Sh = Painted(shelf, a=0., f=0.); self.add(Sh); sc2 = src("Cooper et al. 2025, Figure 4, read off the figure; order and places invented"); hd = label("200 books: gold for passages it can recite", 0, 3.35, 30, INK); self.play(Sh.to("a", 1), ReplacementTransform(sc, sc2), run_time=.4); self.on("e1", "200", d=-.3); self.play(FadeIn(hd), Sh.to("f", 1.0), run_time=self.left("e1", "any", d=.2, least=2.), rate_func=linear); self.on("e1", "ones", d=-.1); best = [int(k) for k in np.argsort(-val)[:15]]; rg_ = VGroup(*[Rectangle(width=.19, height=hts[k] * .74 + .1, stroke_color=INK, stroke_width=3).move_to([-6.75 + (k % 100) * .135 + .056, .10 - (k // 100) * 3.0 + hts[k] * .37, 0]) for k in best]); self.play(LaggedStart(*[Create(r_) for r_ in rg_], lag_ratio=.1), run_time=1.3); self.on("e1", "copied", d=-.4); pl = plate("probably copied all over the web", 0, .02 - .22, 32, GOLD); self.play(FadeIn(pl), run_time=.35)
        # ---- but that isn't all
        self.until(self.T["e2"] - .1); self.play(Sh.to("a", 0), *[FadeOut(m) for m in (hd, rg_, pl, sc2)], run_time=.35); self.remove(Sh); sc = src("The Alchemist, in Cooper et al. 2025, p. 12"); hd = label("one popular novel, and how much of it each model can recite", 0, 2.95, 29, INK); rows = [("Llama 3.1, 70B", 49.1, GOLD), ("Qwen 2.5, 72B", 5.8, INK), ("DeepSeek V1, 67B", 3.9, INK)]; ob = []; self.play(FadeIn(hd), FadeIn(sc), run_time=.35)
        for k, (nme, v_, col) in enumerate(rows):
            y = 1.35 - 1.45 * k; w_ = v_ / 50 * 7.2; ln = left_of(nme, -6.5, y - .12, 32, INK); bb = Rectangle(width=w_, height=.72, stroke_width=0, fill_color=col, fill_opacity=.95).move_to([-2.2 + w_ / 2, y, 0]); vv = left_of(f"{v_:.0f}%", -2.2 + w_ + .25, y - .13, 36, col); ob += [ln, bb, vv]
        self.play(FadeIn(ob[0]), GrowFromEdge(ob[1], LEFT), FadeIn(ob[2]), run_time=.6); self.on("e2", "other", d=-.2); self.play(*[FadeIn(o) for o in (ob[3], ob[5], ob[6], ob[8])], GrowFromEdge(ob[4], LEFT), GrowFromEdge(ob[7], LEFT), run_time=.6); self.on("e2", "openly", d=-.2); wq = label("why?", 4.4, -1.35, 84, GOLD, "BOLD"); self.play(FadeIn(wq, scale=1.2), run_time=.4)
        # ---- one spine
        self.until(self.T["f1"] - .1); L = Library(zoom=0., a=0., one=0.); self.add(L); self.play(*[FadeOut(o) for o in (hd, sc, wq, *ob)], L.to("a", 1), run_time=.45); self.on("f1", "in", d=-.2); self.play(L.to("zoom", 1.15), run_time=self.left("f1", "half", d=0, least=1.4), rate_func=smooth); self.play(L.to("one", 1), L.to("zoom", 3.2), run_time=self.left("f1", "costs", d=.2, least=2.2), rate_func=smooth); n = plate("one novel", 0, -2.65, 36, GOLD); self.play(FadeIn(n), run_time=.3); self.close(END)
