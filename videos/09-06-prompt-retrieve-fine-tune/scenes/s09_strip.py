"""9.6, scene 9: the ninth district, a look back over Part 9, and a question about reading and writing."""
from kit import *
from city import City

T = dict(a1=3.4, b1=6.8, c1=23.5, d1=28.2)
END = 52.0
MUSIC = [(0, .8), (3.4, .5), (23, .4), (28, .35), (47.2, 0), (48.4, .7)]


class Strip(S):
    T, sid = T, "s09_strip"
    def construct(self):
        C = City(self, {**{k: "cleared" for k in range(1, 9)}, 9: "named"}, zoom=2.3, cx=-2.1, cy=2.0, level=0); self.add(C); self.play(C.to("level", 1), run_time=.3); self.play(C.state(9, "cleared"), C.flash(9), run_time=1.1); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=1.0)
        sg = C.sign(9); end = sg[2].get_center(); [q.scale(1.5, about_point=sg[0].get_right()) for q in (sg[0], sg[3])]; VGroup(sg[0], sg[3]).shift(RIGHT * max(0, -6.75 - sg[0].get_left()[0])); sg[1].put_start_and_end_on(sg[0].get_right() + RIGHT * .05, end); sg[0].set_fill(opacity=.85); self.play(FadeIn(sg), C.flash(9), run_time=.8)
        # ---- one strip runs through everything
        WD = [Word(q, 54) for q in ("We", "came", "in", "with", "a", "model", "that", "writes", "the", "next", "word")]; TX = np.cumsum([0] + [w.w + .72 for w in WD]); SU = Word("4817 × 362", 84), Word("1743754", 100); SG = Word("NIGHT TRAIN", 78, "#FFCF87"), Word("22:50 – ", 118, "#FFCF87"), Word("24:25", 118, "#FFCF87"), Word("00:25", 118, "#FFCF87"); NT = Word("Mia can’t", 66, PENCIL), Word("have nuts", 66, PENCIL)
        def back(m, c, v):
            t = m.time; p = v["p"]; y = -2.85; i = int(min(p, 2.999)); f = p - i; s = smooth(.0, 1, f) if f > 0 else 0.; rect(c, 0, y, 16, 1.6, DARK); [stroke(c, [(-8, y + q * .8), (8, y + q * .8)], .03, EDGE) for q in (-1, 1)]; run = clip(p * 3 - 2); [slip(c, 8.3 - ((t * 1.7 + 1.85 * j) % 16.65), y, 1.45, 1.25, .55 * run, j, 4, .03 * np.sin(j)) for j in range(9 if run > .01 else 0)]
            n = v["n"]; x0 = -6.7 - max(0, TX[min(11, int(np.ceil(n)))] - 12.4) * 1.
            for j, w in enumerate(WD): u = clip(n - j) * (1 - clip(p * 3)); u > .01 and paint_tile(c, w, x0 + TX[j] + w.w / 2 + .3, y, None, 1.0, u, 1., warm=clip(2 - (n - j)) * .8)
            o0 = 1 - clip(p * 2.5); o0 > .01 and (tower(c, m.px, .8 * t, 0, -1.95, 6.4, 5.6, o0, (t * .7) % 1.3, 1., 6))
            def fr(k): return float(clip(1 - abs(p - k) * 2.2))
            a = fr(1)
            if a > .01:
                h = v["ha"]; q = ease(.12, .36, h); SU[0].draw(c, 0, mix(.9, 2.45, q)[()], mix(1.75, 1.35, q)[()], a); w, l = grip(h); stamped(c, SU[1], 0, y + 2.65, 7.3, 1.7, a * clip((h - .36) * 12)); h > .01 and hand(c, m.px, (2.4 + 6 * (1 - w), -.6 - 4 * (1 - w)), (14, -7), "press", a, 1.5)
            a = fr(2)
            if a > .01:
                box(c, 0, .95, 12.6, 4.6, .25, "#15110C", a, "#6E5836", .12); SG[0].draw(c, 0, 2.2, 1., a); z = SG[1].w + SG[2].w; r = v["fix"]; SG[1].draw(c, -z / 2 + SG[1].w / 2 - .25, .3, 1., a); X = z / 2 - SG[2].w / 2 + .38; c.save(); c.rectangle(X - 3, -.65, 6, 1.9); c.clip(); SG[2].draw(c, X, .3 + 2.0 * r, 1., a, mix(rgb("#FFCF87"), rgb(WRONG), v["see"])); SG[3].draw(c, X, .3 - 2.0 * (1 - r), 1., a); c.restore(); [disc(c, -6.0 + 12.0 * j / 24, yy, .055, WARM, a * (.5 + .5 * np.sin(5 * t + j))) for j in range(25) for yy in (3.0, -1.1)]
            a = fr(3)
            if a > .01:
                x = -3.2 + 5.0 * v["ck"]; x = x - 4.6 * v["st"]; ny = 2.45 + 4 * (1 - v["note"]); slipcard(c, 3.9, ny, 4.8, 2.35, a, -.03, GOLD); disc(c, 3.9, ny + .95, .11, WRONG, a); [q.draw(c, 3.9, ny + .30 - .92 * j, 1., a, room=4.2) for j, q in enumerate(NT)]; glow(c, x, 0, 5, "#FFD79A", .4 * a); cake(c, x, -1.75, 1.75, "marzipan", a, time=t); v["st"] > .01 and hand(c, m.px, (x + 3.0, -.7), (14, -5), ("rest", "open", clip(2 * v["st"])), a * clip(3 * v["st"]), 1.4)
        P = Painted(back, n=0., p=0., ha=0., fix=0., see=0., ck=0., note=0., st=0.); self.until(self.T["b1"] - .15); self.play(FadeOut(sg), C.to("level", 0), run_time=.3); self.remove(C, sg); P.set(a=0); self.add(P); self.play(P.to("a", 1), run_time=.35); self.play(P.to("n", 11, rate_func=linear), run_time=self.left("b1", "word", d=.4)); self.on("b1", "hand", d=-.6); self.play(P.to("p", 1), run_time=.5); self.play(P.to("ha", 1, rate_func=linear), run_time=1.2); self.on("b1", "repaired", d=-.5); self.play(P.to("p", 2), run_time=.45); tg = tag(); self.play(P.to("see", 1), run_time=.3); self.on("b1", "sign", d=-.1); self.play(P.to("fix", 1), run_time=.6); self.on("b1", "nearly", d=-.4); self.play(P.to("p", 3), FadeIn(tg), run_time=.45); self.play(P.to("ck", 1), run_time=.6); self.play(P.to("note", 1), P.to("st", 1), run_time=.5)
        # ---- nobody touched the tower
        def still(m, c, v):
            t = m.time; y = -2.85; e = v["e"]; tower(c, m.px, .8 * t, 0, -2.0, 6.4, 5.7, 1., None, 1. - .35 * e, 6); rect(c, 0, y, 16, 1.6, DARK); glow(c, 0, y, 8, "#FFF0CC", .3 * e); [stroke(c, [(-8, y + q * .8), (8, y + q * .8)], .03 + .03 * e, mix(rgb(EDGE), rgb(INK), e)) for q in (-1, 1)]
            for i in range(9): x = 7.4 - ((t * 1.7 + 1.85 * i) % 16.6) + 1; slip(c, x, y, 1.45, 1.25, .6 + .4 * e, i, 4, .03 * np.sin(i))
        Q = Painted(still, e=0.); self.on("b1", "nearly", 2, d=-.3); self.swap([P, tg], [Q], t=.45); self.on("b1", "changed", d=-.3); self.play(Q.to("e", 1), run_time=.6)
        # ---- 9.5's little house
        def street(m, c, v):
            t = m.time; z = np.exp(np.log(3.75) * v["big"]); c.scale(z, z); c.translate(0, .12 * v["big"])
            for r in range(3):
                for i in range(5):
                    k = r * 5 + i; only = k == 7; x, y = (i - 2) * 2.85, 2.5 - 2.5 * r
                    if abs(x) > 7.3 / z + 1.5 or abs(y) > 4.2 / z + 1.3: continue
                    lit = 1. if only else 1 - clip(v["k"] * 20 - ((k * 4) % 15)); c.save(); c.translate(x, y); c.scale(.205, .235); facade(c, [lit] * 4); c.restore(); glow(c, x, y - .1, 1.7, WARM, .22 * lit)
        H = Painted(street, k=0., big=0.); self.until(self.T["c1"] - .3); self.swap([Q], [H], t=.45); tg = tag(); self.play(H.to("k", 1, rate_func=linear), FadeIn(tg), run_time=1.7); self.play(H.to("big", 1), run_time=1.6)
        # ---- the shop at night
        A8 = [Word(q, 74, INK, "BOLD") for q in "Yes, from ten to four. See you then!".split()]; SP = .30
        def pos(ws): x = -(sum(w.w for w in ws) + SP * (len(ws) - 1)) / 2; return [x + sum(q.w + SP for q in ws[:i]) + ws[i].w / 2 for i in range(len(ws))]
        L1, L2 = pos(A8[:5]), pos(A8[5:]); XY = [(x, .45) for x in L1] + [(x, -.85) for x in L2]
        Q2 = Bubble(["Are you open", "on Sunday?"], 76)
        def night(m, c, v):
            t = m.time; z = 1.02 + .006 * min(t, 12.); c.save(); c.scale(z, z); shop(c, t, 1., .75); c.restore(); passers(c, t + 14); u = v["rd"]
            if 0 < u < 1:                                    # page after page, all through in a moment
                for i in range(40): q = (u * 1.5 - .5 * i / 40) * 2.2; 0 < q < 1.2 and slip(c, -9 + 18 * q, 2.4 - 4.8 * RND[i, 0], 2.4, 3.1, 1., i, 7, .3 * (RND[i, 1] - .5))
            for i in range(16): k = clip(v["pile"] * 20 - i); k > .01 and slip(c, -6.0 + .80 * i, -3.1 + .06 * np.sin(i * 3), 1.5, 1.7, k, i, 5, .10 * np.sin(i * 1.7))
            b = v["bb"]; Q2.draw(c, -1.6, .4 + .05 * np.sin(1.4 * t), .75 + .25 * v["q"], clip(2 * v["q"]) * (1 - b)); b > .01 and (box(c, 0, -.15, 12.4, 3.7, .4, PANEL, .96 * b, INK, .06), poly(c, [(4.6, -1.9), (5.4, -1.9), (5.6, -2.5)], INK, b))
            for i, w in enumerate(A8): z = clip((v["w"] - i) * 5); z > .01 and w.draw(c, *XY[i], .8 + .2 * z, z * b)
            if b > .5 and v["w"] < 7.99: i = int(v["w"] + .8); i = min(i, 7); x = XY[i][0] - A8[i].w / 2 - .04; rect(c, x, XY[i][1], .07, 1.0, GOLD, .5 + .5 * np.sin(9 * t))
        N_ = Painted(night, q=0., rd=0., pile=0., bb=0., w=0.); self.until(self.T["d1"] - .25); self.swap([H], [N_], t=.5); self.on("d1", "short", d=-.3); self.play(N_.to("q", 1), run_time=.4); self.on("d1", "had", d=-.2); self.play(N_.to("pile", 1, rate_func=linear), run_time=1.6); self.on("d1", "through", d=-.4); self.play(N_.to("rd", 1, rate_func=linear), run_time=.9); self.on("d1", "writes", d=-.5); self.play(N_.to("bb", 1), run_time=.35); self.play(N_.to("w", 8, rate_func=linear), run_time=self.left("d1", "another", d=.6)); self.on("d1", "quick", d=-.2); N_.set(rd=.001); self.play(N_.to("rd", .999, rate_func=linear), run_time=.8); self.on("d1", "slow", d=-.2); N_.set(w=0.); self.play(N_.to("w", 5, rate_func=linear), run_time=2.6)
        self.until(END - 3.6); self.out(N_, tg, t=.4); n = next_card("Reading Is Fast,", "Writing Is Slow", size=92); self.play(FadeIn(n), run_time=.45); self.close(END)
