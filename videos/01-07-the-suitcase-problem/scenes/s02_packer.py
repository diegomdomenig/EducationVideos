"""1.7, scene 2: one small network applied again and again, with a memory that never grows. The one-number version is computed in experiments/suitcase.py."""
from kit import *

T = dict(a1=0.4, b1=9.5, b2=15.8, c1=20.4, c2=26.4, d1=33.9, d2=38.8, e1=45.4, e2=53.3, f1=60.1, f2=64.1, f3=70.7)
END = 76.3
MUSIC = [(0, .3), (9, .5), (24, .7), (40, .4), (50, .5), (62, .7), (74, .3)]


class Packer(VoiceScene):
    T, sid = T, "s02_packer"

    def construct(self):
        # ---- the window of 1.3, on a long stream of text
        ws = "Elena left the house before dawn and walked down to the harbour to look for".split(); pre = "It had rained all night .".split(); m = len(pre); more = "her brother s boat but the pier was empty".split()
        S = strip(pre + ws + more, 0, 0, 37, .17, ("Elena",), h=1.0); n = len(S); cen = np.array([q[0].get_center()[0] for q in S]); wid = np.array([q[0].width for q in S]); mid = np.array([(cen[k] - wid[k] / 2 + cen[k + 4] + wid[k + 4] / 2) / 2 for k in range(n - 4)]); span = np.array([cen[k + 4] + wid[k + 4] / 2 - cen[k] + wid[k] / 2 for k in range(n - 4)]); ix = np.arange(n)
        page = VGroup()          # the rest of the page, far back
        for y, s, x in ((2.75, "the boats were still out and nobody on the quay had slept since the wind turned north", -.6), (1.62, "all evening the lamps had burned in the windows above the market square and then gone out", .4), (-1.62, "and the gulls had come in from the sea to sit in long rows on the roofs of the sheds", -.2), (-2.75, "she thought of the letter in her coat and of what she would say if he was there after all", .7)): page.add(strip(s.split(), x, y, 30, .15, h=.8, center=True))
        page.set_opacity(.07).set_z_index(-3); at, on_, y0 = ValueTracker(m), ValueTracker(0), ValueTracker(0); mode = ["window"]; dim, wide = ValueTracker(1), ValueTracker(0)
        def place(g, dt=0):
            p = at.get_value()
            if mode[0] == "window": x = -np.interp(p, ix[:n - 4], mid); u = wide.get_value(); al = np.where(ix < p - u, np.clip(1 - (p - u - ix), 0, 1) * .84 + .16, np.where(ix > p + 4 + u, np.clip(1 - (ix - p - 4 - u), 0, 1) * .5 + .5, 1.))
            else: x = np.interp(p, [m, m + 6], [-4.6, 3.6]) - np.interp(p, ix, cen); al = np.where(ix < p, .62, .38) + (1 - np.where(ix < p, .62, .38)) * np.clip(1 - abs(ix - p), 0, 1)
            for q, c, o in zip(g, cen, al): q.move_to([c + x, y0.get_value(), 0]); q.set_opacity(float(o) * dim.get_value())
        S.add_updater(place); place(S)
        def window():
            w = np.interp(at.get_value(), ix[:n - 4], span) + .34 + 3.4 * wide.get_value(); o = on_.get_value(); return VGroup(*[RoundedRectangle(width=w + 2 * d, height=1.4 + 2 * d, corner_radius=.16 + d, stroke_width=0, fill_color="#9DB2F0", fill_opacity=q * o) for d, q in ((.55, .035), (.36, .05), (.18, .07), (0, .10))], RoundedRectangle(width=w, height=1.4, corner_radius=.16, stroke_color=INK, stroke_width=4.5, stroke_opacity=o))
        fr = always_redraw(window).set_z_index(-1); five = label("five words", 0, -1.28, 32, INK); on_.set_value(1); self.play(FadeIn(page, S, fr), run_time=.4); self.on("a1", "window"); self.play(FadeIn(five), run_time=.3)
        self.on("a1", "anything", d=-.4)
        for k in range(1, 5): self.play(at.animate.set_value(m + k), run_time=.52)
        self.on("a1", "wider", d=-.1); self.play(wide.animate.set_value(1), FadeOut(five), run_time=.45); self.play(at.animate.set_value(m + 7), run_time=1.1)
        # ---- one word at a time: a reading light
        self.until(self.T["b1"] - .35); S.clear_updaters(); self.play(on_.animate.set_value(0), FadeOut(S), run_time=.3); self.remove(fr); mode[0] = "light"; at.set_value(m); place(S)
        def light():
            p = at.get_value(); x = np.interp(p, [m, m + 6], [-4.6, 3.6]); y = y0.get_value(); o = dim.get_value(); return VGroup(*[Ellipse(width=2.2 * k, height=1.75 * k, stroke_width=0, fill_color="#FFF3C9", fill_opacity=q * o).move_to([x, y, 0]) for k, q in ((1.9, .02), (1.6, .03), (1.35, .04), (1.1, .06), (.85, .08))])
        S.clear_updaters(); gl = always_redraw(light).set_z_index(-2); self.play(FadeIn(S, gl), run_time=.3); S.add_updater(place); self.on("b1", "one", d=-.2)
        for k in range(1, 7): self.play(at.animate.set_value(m + k), run_time=.55)
        # ---- something to carry
        self.on("b2", "lets"); self.play(y0.animate.set_value(3.05), dim.animate.set_value(.4), FadeOut(page), run_time=.5); c = Case(0, -1.05, [.05] * 7, 0., 7.4, 2.1); self.on("b2", "carry", d=-.4); self.play(FadeIn(c), run_time=.2); self.play(c.to(lid=1), run_time=.7); self.on("b2", "suitcase"); self.play(c.glow(some(7, 3)), run_time=.6)
        # ---- the packer: suitcase in, word in, suitcase out
        self.until(self.T["c1"] - .35); S.clear_updaters(); gl.clear_updaters(); self.play(FadeOut(S, gl), run_time=.25); yc = -.5; vals = [some(7, 10 + k) for k in range(9)]; P = packer(0, yc, .85); wA, wW, wB = Line(A(-2.2, yc), A(-.9, yc), stroke_width=4, color=WIRE), Line(A(0, 1.72), A(0, yc + .9), stroke_width=4, color=WIRE), Line(A(.9, yc), A(2.2, yc), stroke_width=4, color=WIRE); rail = Line(A(-7.3, yc), A(7.3, yc), stroke_width=4, color=WIRE).set_z_index(-2)
        n1, n3, n2 = label("the suitcase so far", -4.4, -2.45, 28, SOFT), label("repacked", 4.4, -2.45, 28, SOFT), label("the next word", 0, 3.0, 28, SOFT); self.play(c.to(x=-4.4, y=yc, w=4.3, h=1.55), run_time=.6); self.play(FadeIn(P, wA, wW, wB, rail), run_time=.3); self.on("c1", "stands", d=-.5); self.play(FadeIn(n1), beam(wA), run_time=.45)
        w = tile("before", 0, 2.18, size=40, h=.94); self.on("c1", "next", d=-.2); self.play(FadeIn(w, shift=DOWN * .2), FadeIn(n2), run_time=.35); self.play(beam(wW), run_time=.45); self.on("c1", "hands", d=-.1); d = Case(4.4, yc, vals[1], 1, 4.3, 1.55); self.play(beam(wB), run_time=.4); self.play(FadeIn(d, n3), Flash(P[0], color=GOLD, flash_radius=1.0, line_length=.2), run_time=.45)
        self.on("c2", "same", d=-.3); same = label("same weights", 0, yc - 1.45, 28, GOLD); self.play(FadeIn(same), P[0].animate.set_stroke(GOLD, 4), run_time=.35); n = 6; step = (self.T["d1"] - .5 - self.renderer.time) / n
        for k in range(1, n + 1):          # the repacked case goes round and comes in again
            self.play(FadeOut(w, shift=DOWN * .5), c.to(x=-9.6), run_time=step * .22); self.remove(c); e = d; w2 = tile(ws[k + 4], 0, 2.18, size=40, h=.94)
            self.play(e.to(x=-4.4), FadeIn(w2, shift=DOWN * .2), run_time=step * .40); d = Case(4.4, yc, vals[k + 1], 1, 4.3, 1.55); self.play(beam(wA, wW, wB, lag=.25), Succession(Wait(step * .2), FadeIn(d, run_time=step * .16)), run_time=step * .36); c, w = e, w2
        # ---- its proper name
        self.on("d1", "recurrent"); rn = label("recurrent neural network (RNN)", 0, 3.2, 36, GOLD); self.play(FadeOut(n2, same), FadeIn(rn), w.animate.shift(DOWN * .0), run_time=.4); self.on("d1", "state", d=-.3); st = label("state", 4.4, -2.45, 36, GOLD); self.play(FadeOut(n3), run_time=.15); self.play(FadeIn(st), run_time=.3)
        self.until(self.T["d2"] - .3); self.play(FadeOut(c, P, wA, wW, wB, rail, w, n1, rn), run_time=.3); self.play(d.to(x=0, y=-.1, w=8.2, h=2.3), st.animate.move_to([0, 3.35, 0]), run_time=.6); seven = label("7 numbers", 0, -2.35, 36); self.on("d2", "always", d=-.2); self.play(FadeIn(seven), run_time=.3); rd = None
        for s, q, i in (("read: 3 words", "three", 0), ("read: 3,000 words", "3000", 0)):
            try: self.on("d2", q, i, d=-.1)
            except ValueError: self.until(self.T["d2"] + WORDS[self.sid]["d2"][-3 if rd is None else -1][1])
            r2 = label(s, 0, -3.15, 30, SOFT); self.play(*([FadeOut(rd)] if rd else []), d.glow(some(7, 40 + len(s))), run_time=.15); self.play(FadeIn(r2), run_time=.25); rd = r2
        # ---- one number: have we seen "not"?
        self.until(self.T["e1"] - .1); self.play(FadeOut(st, seven, rd), run_time=.3); self.on("e1", "shrink"); one = Case(0, -.1, [.0], 1, 2.6, 1.7, r=.42); self.play(d.to(w=2.6, h=1.7), run_time=.5); self.remove(d); self.add(one); self.on("e1", "whether", d=-.3)
        W = NUM["near"]["words"]; ts = strip(W, 0, 2.75, 38, .34, h=.88, center=True); xs = [t.get_center()[0] for t in ts]; yl = .1; self.play(FadeIn(ts, shift=UP * .1), one.to(y=-.9), run_time=.5); self.on("e1", "not", d=-.1); self.play(ts[2][0].animate.set_stroke(GOLD, 4), ts[2][1].animate.set_color(GOLD), run_time=.35)
        self.until(self.T["e2"] - .2); f, x = VGroup(), 0
        for s, co in (("new", INK), ("=", INK), ("0.9", GOLD), ("×", INK), ("old", INK), ("+", INK), ("1", INK), ("if", INK), ("“not”", INK)): m = typed([s], x, 0, 40, 0, co, "SEMIBOLD")[0]; f.add(m); x += m.width + (.36 if s == "1" else .24)
        hand = label("weights chosen by hand", 0, -3.55, 22, DIM)
        self.play(one.to(y=-.45), run_time=.3); f.move_to([0, -2.4, 0])
        self.on("e2", "old", d=-.2); self.play(FadeIn(f[0], f[1], f[4]), run_time=.35); self.until(self.T["e2"] + WORDS[self.sid]["e2"][8][1] - .1); self.play(FadeIn(f[2], f[3], scale=1.2), FadeIn(hand), run_time=.35); self.on("e2", "add"); self.play(FadeIn(f[5], f[6]), run_time=.3); self.on("e2", "if"); self.play(FadeIn(f[7], f[8]), run_time=.3)
        # ---- it runs along the sentence
        self.until(self.T["f1"] - .35); self.play(FadeOut(one), f.animate.scale(.72).move_to([0, -2.75, 0]), run_time=.35); V = NUM["near"]["0.9"]; L = [lamp(0, x, yl, .42) for x in xs]; dr = [Line(A(x, 2.28), A(x, yl + .5), stroke_width=2.5, color=WIRE) for x in xs]; wr = [Line(A(a + .47, yl), A(b - .47, yl), stroke_width=3, color=WIRE) for a, b in zip(xs, xs[1:])]; txt = lambda v: f"{v:.2f}".rstrip("0").rstrip(".") if v not in (0, 1) else f"{v:.0f}"
        self.play(FadeIn(*L, *dr, *wr), run_time=.3); nums = []
        def light(k, rt):
            q = lamp(V[k], xs[k], yl, .42); m = label(txt(round(V[k], 2)), xs[k], yl - 1.08, 34, GOLD if V[k] == 1 else INK); nums.append(m); self.play(*([beam(wr[k - 1])] if k else []), beam(dr[k]), run_time=rt * .55); self.play(FadeIn(q, m), run_time=rt * .45); self.remove(L[k]); L[k] = q
        light(0, .7); light(1, .7); self.on("f1", "jumps", d=-.6); light(2, .8); self.play(Flash(L[2][-1], color=GOLD, flash_radius=.7, line_length=.18), run_time=.4); self.on("f2", "fades", d=-.4); ps = VGroup(*[pill("×0.9", A((xs[k] + xs[k + 1]) / 2, yl + .86), size=18) for k in range(2, 6)])
        for k in range(3, 7): self.play(FadeIn(ps[k - 3]), run_time=.15); light(k, .85)
        self.on("f2", "thirds" if any(w == "thirds" for w, _ in WORDS[self.sid]["f2"]) else "two", d=-.2); r = Circle(.6, stroke_color=GOLD, stroke_width=4).move_to([xs[6], yl, 0]); tw = label("two thirds left", xs[6] - .1, yl - 1.8, 28, GOLD); self.play(Create(r), FadeIn(tw), run_time=.45)
        self.on("f3", "carried"); self.play(beam(Line(L[2][-1].get_center(), L[6][-1].get_center())), run_time=1.6); self.until(END - .4); self.out(t=.4); print("animations:", self.renderer.num_plays)
