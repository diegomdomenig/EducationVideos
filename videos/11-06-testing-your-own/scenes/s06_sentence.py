"""11.6, scene 6: the total gets better, and one stack gets worse."""
from kit import *

T = dict(a1=0.4, b1=9.6, c1=20.7, d1=27.2, e1=41.0, f1=50.0, g1=59.2)
END = 65.9
MUSIC = [(0, .4), (9, .7), (18.3, 0), (20.7, .6), (50, .4)]
TOSS = [[1,1,1,1,1,0,0,0,0],[1,1,0,1,1,1,0,1,0],[0,1,0,1,0,0,1,0,1],[0,0,1,0,0,0,1,0,1],[1,0,1,1,0,0,1,1,0],[1,1,1,0,1,1,1,0,1],[0,1,1,0,0,1,0,0,1],[0,0,0,1,0,0,0,1,0]]        # uneven 4, 6, 4, 3, 5, 7, 4, 2: half of them at least 6 to 3


class Sentence(S):
    T, sid = T, "s06_sentence"
    def construct(self):
        O = [hand_("Be warm, and never leave", 58), hand_("a guest without an answer.", 58), hand_("If it isn't in the house book,", 62), hand_("say that you'll ask.", 62)]
        def orders(m, c, v): wood(m, c, .1); paper(c, 0, .2, 12.2, 6.6, ORDERS, O, 1 + .006 * m.time, turn=-.012, show=2 + v["n"], gap=1.12, hot={2: v["h"], 3: clip(2 * v["h"] - 1)})
        A = Painted(orders, n=0., h=0.); tg = tag(); self.add(A, tg); self.on("a1", "if"); self.play(A.to("n", 1), run_time=.6); self.on("a1", "say"); self.play(A.to("n", 2), run_time=.4); self.play(A.to("h", 1), run_time=.6)
        TT = {n: Word(f"{n} bad answers", 60, CREAM) for n in (20, 17)}; N1, N2 = count(V1), count(V2)
        QM = Word("?", 78, CREAM)
        def tab(m, c, v):
            table(m, c); t = m.time; sh = v["sh"]; n = [v["r"], v["p"], 4, 2, 2]; dm = 1 - .5 * sh; rect(c, 0, 0, 16, 9.4, "#150C16", .18 * sh); stacks(c, n, 1., t, [v["g"] * (1 - v["lamp"]), v["lamp"], 0, 0, 0], [1.] + [dm] * 4)
            for i in range(5): names(c, i, 1. if i == 0 else dm); y = TOP + np.ceil(n[i] - 1e-6) * .50 + .50; DIGIT[int(round(n[i]))].draw(c, SX[i], y, a=1. if i == 0 else clip(1 - 2 * sh)); i and QM.draw(c, SX[i], y, a=.8 * clip(2 * sh - 1))
            if v["old"] > .01: y = TOP + 5 * .50; c.set_dash([.18, .14]); line(c, [(SX[1] - 1.15, y), (SX[1] + 1.15, y)], .07, CREAM, v["old"]); c.set_dash([])
            for k, q in ((20, v["t0"]), (17, v["t1"])): sign(c, TT[k], 3.05, 2.85, q)
        B = Painted(tab, r=7., p=5., sh=0., g=0., lamp=0., old=0., t0=0., t1=0.); self.on("a1", "then", d=-.3); self.swap([A], [B], slide=True); self.on("b1", "made", d=-.3); self.play(B.to("sh", 1), B.to("g", 1), run_time=.4); self.on("b1", "go", d=0); self.play(B.to("r", 1, rate_func=linear), run_time=1.5); self.on("b1", "there", d=-.2); self.play(B.to("t0", 1), run_time=.35); self.on("b1", "now", d=-.1); self.play(B.to("t0", 0), run_time=.12); self.play(B.to("t1", 1), run_time=.3)
        self.on("c1", "look", d=-.1); self.play(B.to("sh", 0), B.to("lamp", 1), B.to("old", 1), run_time=.5); self.on("c1", "gone", d=0); self.play(B.to("p", 8, rate_func=linear), run_time=1.2)
        # ---- nine letters, nine coins
        CH = [i for i in range(50) if (V1[i] == ".") != (V2[i] == ".")]; UP = [i for i in CH if V2[i] == "."]; DN = [i for i in CH if V2[i] != "."]; ORDER = UP + DN; GB, GW = Word("6 got better", 64, CREAM), Word("3 got worse", 64, CREAM); LAB = ["R" if i in UP else "M" if i in DN else "." for i in range(50)]
        def nine(m, c, v):
            t = m.time; e = ease(0, 1, v["e"]); f = v["f"]
            wood(m, c, .25 * e)
            if e < 1: c.push_group(); wall(m, c, 50, LAB, 50, set(CH), f); c.pop_group_to_source(); c.paint_with_alpha(1 - e)
            tr = v["tr"]; c.push_group() if tr > .01 else None
            for z, i in enumerate(ORDER):
                q = ease(.05 * z, .05 * z + .55, v["e"])
                if q < .01: continue
                up = z < 6; X = -5.4 + 2.16 * z if up else -2.16 + 2.16 * (z - 6); Y = 1.15 if up else -2.1; coin(c, lerp(SPOT[i][0], X, q), lerp(SPOT[i][1], Y, q) + 1.2 * np.sin(PI * q), lerp(.3, .92, q), "R" if up else "M", np.cos(6 * PI * q) if q < 1 else 1, 1, up)
            GB.draw(c, 0, 3.0, a=v["l1"]); GW.draw(c, 0, -.45, a=v["l2"])
            if tr > .01: c.pop_group_to_source(); c.paint_with_alpha(1 - clip(6 * tr))
            for j in range(8):
                q = clip(tr * 10.5 - 1.8 - j)
                if q < .01: continue
                x, y = -5.25 + 3.5 * (j % 4), 1.55 - 3.35 * (j // 4); k = sum(TOSS[j]); un = max(k, 9 - k) >= 6; w = v["un"] * un; w > .01 and glow(c, x, y, 2.6, GOLD, .5 * w); box(c, x, y, 3.2, 3.0, .2, "#3A241C", .95, mix("#8C6A52", GOLD, w), .07); s = sorted(TOSS[j], reverse=True)
                for z in range(9): r = 1 - ease(0, 1, q * 1.4 - .04 * z); coin(c, x - .95 + .95 * (z % 3), y + .92 - .92 * (z // 3) + 2 * r, .40, "R" if s[z] else "M", np.cos(5 * PI * r), clip(3 * q), bool(s[z]))
        C = Painted(nine, f=0., e=0., l1=0., l2=0., tr=0., un=0.); self.until(self.T["d1"] - .3); self.swap([B], [C]); self.on("d1", "only", d=0); self.play(C.to("f", 1), run_time=.6); self.on("d1", "six", d=-.6); self.play(C.to("e", 1, rate_func=linear), run_time=.9); self.play(C.to("l1", 1), run_time=.25); self.on("d1", "three", d=0); self.play(C.to("l2", 1), run_time=.3); self.on("d1", "nine", d=-.1); self.play(C.to("tr", 1, rate_func=linear), run_time=1.8); self.on("d1", "every", d=-.2); self.play(C.to("un", 1), run_time=.4)
        # ---- six the same way
        BK = np.random.default_rng(31); ALL = [list(BK.integers(0, 2, 6)) for _ in range(32)]; ALL = [a if 0 < sum(a) < 6 else [1, 0, 1, 1, 0, 0] for a in ALL]; ALL[21] = [1] * 6
        def six(m, c, v):
            t = m.time; wood(m, c, .2); s = ease(0, 1, v["s"])
            if s < .32:
                for z in range(6): coin(c, -5.4 + 2.16 * z, .2 + 9 * (s / .32) ** 2, 1.0 + .03 * np.sin(2 * t + z), "R", np.cos(2 * PI * ease(z * .1, z * .1 + .5, v["fl"])), 1, True)
            for j in range(32):
                q = clip(v["s"] * 48 - 15 - j)
                if q < .01: continue
                x, y = -5.95 + 1.70 * (j % 8), 2.75 - 1.72 * (j // 8); w = v["w"] * (j == 21); w > .01 and glow(c, x, y, 2.0, GOLD, .8 * w); box(c, x, y, 1.54, 1.50, .14, "#3A241C", .95 - .35 * v["w"] * (j != 21), mix("#8C6A52", GOLD, w), .05 + .05 * w)
                for z in range(6): u = ALL[j][z]; coin(c, x - .46 + .46 * (z % 3), y + .28 - .56 * (z // 3), .205, "R" if u else "M", 1, clip(2 * q) * (1 - .55 * v["w"] * (j != 21)), bool(u))
        D = Painted(six, fl=0., s=0., w=0.); self.until(self.T["e1"] - .3); self.swap([C], [D]); self.on("e1", "six", d=-.2); self.play(D.to("fl", 1, rate_func=linear), run_time=1.2); self.on("e1", "coins", d=-.1); self.play(D.to("s", 1, rate_func=linear), run_time=1.5); self.on("e1", "32", d=-.2); self.play(D.to("w", 1), run_time=.4)
        # ---- read the three
        L3 = [Letter(q, ["Reception is", "open until nine."], 54, 4.55, .96, h=6.4) for q in (["Our train gets", "in at 10:30.", "Is that OK?"], ["The ferry's late.", "We'll be there", "around ten."], ["I finish at eight,", "then I drive for", "two hours."])]
        def read(m, c, v):
            wood(m, c, .2)
            for i, l in enumerate(L3):
                x = -4.5 + 4.5 * i; q = clip(v["f"] * 1.6 - .3 * i); k = abs(np.cos(PI * q)); q < .5 and coin(c, x, .1, 1.3, "M", 1, 1, False) if k > .02 and q < .5 else None
                if q >= .5: c.save(); c.translate(x, .15); c.scale(max(k, .02), 1); l.draw(c, 0, 0, .93, 1, .012 * (i - 1), 99, {3: v["h"], 4: clip(2 * v["h"] - 1)}); c.restore()
        E = Painted(read, f=0., h=0.); self.until(self.T["f1"] - .3); self.swap([D], [E]); self.on("f1", "read", d=-.5); self.play(E.to("f", 1, rate_func=linear), run_time=.8); self.on("f1", "reception", d=0); self.play(E.to("h", 1), run_time=.9)
        M = [Word("Reception is open until", 44), Word("nine in the evening.", 44)]; G = Painted(lambda m, c, v: (door(m, c, 0., 1., zoom=1 + .012 * m.time), bubble(c, -2.6, 2.75, 5.9, 1.9, M, clip(2 * v["b"]), k=.7 + .3 * v["b"], tail=1, gap=.78)), b=0.); self.on("f1", "thats", d=-.3); self.swap([E], [G], slide=True); self.play(G.to("b", 1), run_time=.4)
        # ---- half a line
        W1, W2 = Word("Reception: until 9 in the evening.", 66, PENCIL, "SEMIBOLD"), Word("Later:", 66, PENCIL, "SEMIBOLD")
        def half(m, c, v):
            wood(m, c, .1); t = m.time; z = 1.02 + .006 * t
            with at(c, 0, 0, z, -.01):
                rect(c, .14, -.16, 12.8, 6.6, "#1A0C10", .45); rect(c, 0, 0, 12.8, 6.6, CREAM); BRIEF.draw(c, -5.9, 2.65, left=True); rect(c, 0, 2.15, 11.8, .035, "#B8A68A"); g = v["h"]; WW = min(W1.w, 11.8); box(c, -5.9 + WW * g / 2, .95, WW * g + .3, 1.1, .1, "#F6CE6A", g > .01); W1.draw(c, -5.9, .95, left=True, room=11.8); W2.draw(c, -5.9, -.55, left=True); [rect(c, x, -.55 - 1.05 * r, w, .42, "#B7A78E") for x, w, r in ((-1.9, 3.2, 0), (2.3, 4.4, 0), (-3.4, 5.0, 1), (1.6, 4.0, 1))]
                g = cairo.LinearGradient(0, .45, 0, -.4); g.add_color_stop_rgba(0, .06, .03, .08, 0); g.add_color_stop_rgba(1, .06, .03, .08, .82 * v["d"]); c.set_source(g); c.rectangle(-6.4, -3.3, 12.8, 3.75); c.fill()
            glow(c, -4 + 8 * v["h"], 1.0, 3., "#FFF1C8", .20)
        H = Painted(half, h=0., d=1.); self.until(self.T["g1"] - .3); self.swap([G], [H], slide=True); self.on("g1", "sticks", d=0); self.play(H.to("h", 1, rate_func=linear), run_time=self.left("g1", "stops", d=.1)); self.close(END)
