"""11.6, scene 7: how you could have known, and the key by the door."""
from kit import *

T = dict(a1=0.4, b1=10.2, c1=15.6, d1=26.4, e1=35.8, f1=45.6)
END = 57.0
MUSIC = [(0, .4), (12, .3), (26, .5), (34.5, .4), (43, .9), (53, .6)]


class Key(S):
    T, sid = T, "s07_key"
    def construct(self):
        def six(m, c, v):
            wood(m, c)
            for i in range(5): little(c, i, -5.5 + 2.75 * i, 1.95, .92, 1, m.time, 1.)
            u = ease(0, 1, v["z"]); FATHER.draw(c, 0, -2.0 - 6 * (1 - u), .60, 1, .012, 99, {3: 1, 4: 1}, 1.)
        P = Painted(six, z=1.); tg = tag(); self.add(P, tg)
        R7 = {i for i in range(50) if V1[i] == "R"}; g_ = np.random.default_rng(12); TRY = [list(g_.choice(50, 5, replace=False)) for _ in range(9)]; MS, FD = Word("missed all seven", 76, CREAM), Word("found one", 76, CREAM); LB = ["R" if i in R7 else "." for i in range(50)]
        def pick(m, c, v):
            wood(m, c); wall(m, c, 50, LB, 50, R7, v["f"]); n = v["n"]
            if n > .01:
                i = min(int(n), 8); u = n - int(n); a = clip(5 * u) * (1 if i == 8 else clip(5 * (1 - u)))
                for k in TRY[i]: x, y = SPOT[k]; glow(c, x, y, 1.2, "#FFF1C8", .9 * a); box(c, x, y, 1.25, 1.4, .1, None, a, GOLD if k in R7 else CREAM, .08)
                hit = bool(R7 & set(TRY[i])); sign(c, FD if hit else MS, 0, -.1, a, 1., GOLD if hit else CREAM)
        B = Painted(pick, f=0., n=0.); print("misses in the film:", sum(not R7 & set(x) for x in TRY), "of", len(TRY)); self.on("a1", "on", d=-.3); self.remove(tg); self.swap([P], [B]); self.on("a1", "seven", d=-.2); self.play(B.to("f", 1), run_time=.5); self.on("a1", "pick", d=0); self.play(B.to("n", 8.6, rate_func=linear), run_time=self.left("b1", "you", 2, d=-.55))
        P2 = Painted(six, z=0.); self.on("b1", "you", 2, d=-.45); tg = tag(); self.swap([B], [P2, tg]); self.on("b1", "father", d=-.6); self.play(P2.to("z", 1), run_time=.6)
        # ---- more than fifty
        KEEP = [1, 12, 21, 34, 47]; KB = Word("kept back", 70, CREAM)
        def wide(m, c, v):
            z = lerp(1., .56, ease(0, 1, v["z"])); wood(m, c, .1)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if (dx or dy) and v["z"] < .01: continue
                    with at(c, dx * 14.0 * z, dy * 7.7 * z, z): c.push_group(); wall(m, c, 50, V1 if not (dx or dy) else ["."] * 50, 50); c.pop_group_to_source(); c.paint_with_alpha(1 if not (dx or dy) else .42)
            u = v["six"]
            if u > .01: x, y = 5.55, 2.55; glow(c, x, y, 1.9, "#FFC9DA", .8 * u); slip(c, "M", x, y, 1.25, .95, a=0); rect(c, x, y, 1.15 * (1.5 - .5 * u), .9 * (1.5 - .5 * u), "#FFC9DA", u); NEWK.draw(c, x, y, a=u)
            u = v["kp"]
            if u > .01:
                rect(c, 0, 0, 15, 9, "#150C16", .55 * u)
                for j in range(5): x = -5.0 + 2.5 * j; y = .35 - 7 * (1 - ease(.1 * j, .1 * j + .5, u)); rect(c, x + .1, y - .1, 2.1, 2.8, "#1A0C10", .5); rect(c, x, y, 2.1, 2.8, "#D8BE94"); poly(c, [(x - 1.05, y + 1.4), (x + 1.05, y + 1.4), (x, y + .1)], "#C7A878"); disc(c, x, y + .15, .24, "#A6574F")
                KB.draw(c, 0, -2.1, a=clip(4 * u - 3))
        NEWK = Word("?", 60, "#3A2430"); C = Painted(wide, z=0., six=0., kp=0.); self.until(self.T["c1"] - .3); self.swap([P2], [C]); self.on("c1", "something", d=-.2); self.play(C.to("z", 1), run_time=1.6); self.on("c1", "better", d=-.1); self.play(C.to("six", 1), run_time=.4); self.on("c1", "keep", d=-.2); self.play(C.to("kp", 1), run_time=.8)
        # ---- the third sentence
        O = [hand_("Be warm, and never leave", 54), hand_("a guest without an answer.", 54), hand_("If it isn't in the house book, say you'll ask.", 54), hand_("Think about what this", 66), hand_("guest will need.", 66)]
        def orders(m, c, v): wood(m, c, .1); paper(c, 0, .22, 12.6, 6.9, ORDERS, O, 1 + .006 * m.time, turn=-.012, show=3 + v["n"], gap=1.02, hot={3: v["h"], 4: clip(2 * v["h"] - 1)})
        def tab(m, c, v):
            table(m, c); n = [1, v["p"], 4, 2, 2]; stacks(c, n, 1., m.time, [0, 1, 0, 0, 0])
            for i in range(5): names(c, i); DIGIT[int(round(n[i]))].draw(c, SX[i], TOP + np.ceil(n[i] - 1e-6) * .50 + .50)
        A = Painted(orders, n=0., h=0.); self.until(self.T["d1"] - .3); self.swap([C], [A], slide=True); self.on("d1", "think"); self.play(A.to("n", 1), run_time=.4); self.on("d1", "guest"); self.play(A.to("n", 2), run_time=.4); self.play(A.to("h", 1), run_time=.3); D = Painted(tab, p=8.); self.on("d1", "need", d=-.05); self.swap([A], [D], slide=True); self.play(D.to("p", 2, rate_func=linear), run_time=2.0)
        # ---- Friday night
        M = [[Word("We can't wait to meet you!", 62), Word("Reception closes at nine,", 62)], [Word("so your key will be in the box", 62), Word("by the door, and here's the code.", 62)]]; CODE = Word("4 7 1 2", 56, "#3A2430"); HB = [Word("Later: the key is in the box by the door.", 50, PENCIL, "SEMIBOLD"), Word("Guests need the code.", 50, PENCIL, "SEMIBOLD")]
        def night(m, c, v):
            o = v["op"]; door(m, c, v["lm"], v["ph"], 1 - .6 * o, 1 - ease(.55, 1, v["in"]), v["bx"], 1 + .008 * m.time, o, 3.6 * ease(0, 1, v["in"])); b = v["b"]; pg = v["pg"]; bubble(c, -.55, 2.62, 12.6, 2.35, M[0] if pg < .5 else M[1], clip(2 * b) * (1 - o), v["n"] if pg < .5 else v["n2"], 1.0, .8 + .2 * b, 0); cd = v["cd"] * (1 - o); cd > .01 and (box(c, 5.45, .84, 2.75, .95, .2, GOLD, cd), CODE.draw(c, 5.45, .84, .7 + .3 * cd, cd)); u = v["bk"]
            if u > .01: y = -2.40 - 2.7 * (1 - u); rect(c, .1, y - .1, 11.6, 1.75, "#1A0C10", .5 * u); rect(c, 0, y, 11.6, 1.75, CREAM, u); box(c, 0, y, 11.0, 1.45, .1, "#F6CE6A", .8 * u); [w.draw(c, -5.3, y + .36 - .72 * j, min(1, 10.6 / HB[0].w), u, left=True) for j, w in enumerate(HB)]
        N = Painted(night, lm=0., ph=0., b=0., n=0., n2=0., pg=0., cd=0., bx=0., op=0., bk=0., **{"in": 0.}); self.until(self.renderer.time + .15); self.swap([D], [N]); self.play(N.to("ph", 1), run_time=.25)
        self.until(self.T["e1"] - .3); self.play(N.to("b", 1), N.to("n", 1), run_time=.4); self.on("e1", "reception"); self.play(N.to("n", 2), run_time=.4); self.on("e1", "so", d=-.05); N.set(pg=1); self.play(N.to("n2", 1), run_time=.35); self.on("e1", "box", d=-.1); self.play(N.to("bx", 1), N.to("n2", 2), run_time=.5); self.on("e1", "code", d=-.1); self.play(N.to("lm", 1), N.to("cd", 1), run_time=.4); self.on("e1", "house", d=-.3); self.play(N.to("bk", 1), run_time=.4); self.on("e1", "along", d=.75); self.play(N.to("bk", 0), N.to("b", 0), run_time=.3); self.play(N.to("op", 1), run_time=.6); self.play(N.to("in", 1), run_time=1.1)
        # ---- a week of work
        KY = Letter(["We'll be with you around eleven."], ["Your key will be in the box", "by the door."], 62, 10.6, 1.1)
        def path(c, u):
            """A page that has unrolled from the door down to the beach and on towards us."""
            q = np.linspace(0, u, 60); X = 2.5 - 2.6 * q - 3.2 * q ** 2 + 1.0 * np.sin(4.2 * q); Y = -1.62 - 3.0 * q ** 1.6; W_ = .28 + 3.4 * q ** 1.8; poly(c, [*zip(X - W_ / 2, Y), *zip((X + W_ / 2)[::-1], Y[::-1])], CREAM)
            for s in np.linspace(.04, .98, 46): s < u and line(c, [(np.interp(s, q, X - W_ * .38), np.interp(s, q, Y)), (np.interp(s, q, X + W_ * (.38 - .2 * (int(s * 46) % 5 == 0))), np.interp(s, q, Y))], .012 + .07 * s ** 2, "#A39683")
            r = .10 + .32 * u ** 1.8; line(c, [(X[-1] - W_[-1] / 2, Y[-1]), (X[-1] + W_[-1] / 2, Y[-1])], 2 * r, "#E4D0A8"); line(c, [(X[-1] - W_[-1] / 2, Y[-1] + r * .4), (X[-1] + W_[-1] / 2, Y[-1] + r * .4)], .4 * r, "#FFF6E0")
        def short(m, c, v): wood(m, c); KY.draw(c, 0, .1, 1.1 + .006 * m.time, 1, -.01); glow(c, -5 + 10 * v["r"], .5 - 1.4 * v["r"], 3.2, "#FFF1C8", .24)
        K = Painted(short, r=0.); self.until(self.T["f1"] - .35); self.swap([N], [K]); self.play(K.to("r", 1, rate_func=linear), run_time=self.left("f1", "but", d=-.4)); Z = Painted(lambda m, c, v: (sea(m, c, 1., 1.02), path(c, max(.02, v["u"])) if v["u"] > 0 else None), u=0.); self.on("f1", "but", d=-.3); self.swap([K, tg], [Z]); self.play(Z.to("u", 1), run_time=1.9)
        self.until(END - 3.2); G = Painted(lambda m, c, v: (sea(m, c, 1., 1.02 + .01 * m.time), rect(c, 0, 0, 15, 9, NIGHT, .55))); self.swap([Z], [G, next_card("What Can Agents", "Really Do?", 100)]); self.close(END)
