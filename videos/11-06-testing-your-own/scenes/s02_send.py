"""11.6, scene 2: an answer that every ready-made score would like."""
from kit import *

T = dict(a1=0.5, b1=9.3, c1=27.6, d1=38.8)
END = 46.0
MUSIC = [(0, .3), (22, 0), (27, .3), (34, .5)]
LABS = [[Word("friendly", 54, CREAM)], [Word("keeps to the", 54, CREAM), Word("subject", 54, CREAM)], [Word("facts", 54, CREAM), Word("correct", 54, CREAM)]]


class Send(S):
    T, sid = T, "s02_send"
    def construct(self):
        def ask(m, c, v):
            t = m.time; wood(m, c, .15 * v["m"]); s = ease(0, 1, v["m"])
            for i in range(3):
                u = ease(0, 1, clip(v["in"] - i)); x, y, r = lerp(-4.7 + 4.7 * i, 5.25, s) + 5 * ease(0, 1, v["q"]), lerp(.75, 2.95 - 2.50 * i, s), lerp(2.05, .78, s); v[f"g{i}"] > .5 and glow(c, x, y, 1.9 * r, LAMP, .8 * v[f"g{i}"] * s); gauge(c, x, y + 7 * (1 - u), r, lerp(.22 + .07 * np.sin(1.1 * t + 2 * i), .95, ease(0, 1, v[f"g{i}"])), t)
                for j, w in enumerate(LABS[i]): w.draw(c, x, y - r - .66 - .78 * j + 7 * (1 - u), a=clip(v["lb"] - i) * (1 - 1.6 * s))
                for j, w in enumerate(LABS[i]): s > .6 and w.draw(c, x, y - r - .29 - .37 * j, .57, (s - .6) * 2.5)
            q = ease(0, 1, v["q"]); OURS.draw(c, lerp(-1.78, 0, q) - 13 * (1 - s), .1 + q * lerp(-.55, .30, v["rd"]), lerp(.92, 1.28, q), 1, -.008, v["n"], {k: v["y"] * (1 - .0 * k) for k in (2, 3, 4, 5)} if v["y"] > 0 else {})
        P = Painted(ask, m=0., n=0., y=0., g0=0., g1=0., g2=0., lb=0., q=0., rd=0., **{"in": .5}); tg = tag(); self.add(P, tg); self.play(P.to("in", 3), run_time=1.1); self.on("a1", "friendly", d=-.1); self.play(P.to("lb", 1), run_time=.4); self.on("a1", "keeps", d=-.1); self.play(P.to("lb", 2), run_time=.4); self.on("a1", "subject", d=.1); self.play(P.to("lb", 3), run_time=.4); self.on("a1", "so"); self.play(P.to("m", 1), run_time=.8)
        self.play(P.to("n", 1), run_time=.7); self.until(self.T["b1"] - .1); self.play(P.to("q", 1), P.to("n", 2, rate_func=squish_rate_func(smooth, .5, 1)), run_time=1.1); self.on("b1", "how"); self.play(P.to("n", 3), P.to("rd", .3), run_time=.6); self.on("b1", "reception"); self.play(P.to("n", 4), P.to("rd", .55), run_time=.6); self.on("b1", "and", 3); self.play(P.to("n", 5), P.to("rd", .8), run_time=.6); self.on("b1", "have"); self.play(P.to("n", 6), P.to("rd", 1), run_time=.5); self.on("b1", "would", d=-.2); self.play(P.to("q", 0), run_time=.8)
        self.on("b1", "that", 2, d=.9); [self.play(P.to(f"g{i}", 1), run_time=.75) for i in range(3)]; self.on("c1", "keeps", d=.4); self.play(P.to("y", 1), run_time=.6)
        # ---- eleven o'clock
        M = [Word("How lovely, we can't", 46), Word("wait to meet you!", 46)]
        def night(m, c, v): door(m, c, 0., v["ph"], zoom=1 + .012 * m.time); u = v["b"]; bubble(c, -2.6, 2.75, 5.9, 1.9, M, clip(2 * u), k=.7 + .3 * u, tail=1, gap=.78)
        D = Painted(night, ph=0., b=0.); self.on("c1", "but", d=-.35); self.swap([P], [D]); self.on("c1", "people"); self.play(D.to("ph", 1), run_time=.4); self.on("c1", "rain", d=-.2); self.play(D.to("b", 1), run_time=.5)
        # ---- somebody has to read
        def read(m, c, v): wood(m, c, .35); z = ease(0, 1, v["h"]); OURS.draw(c, lerp(-.2, 0, z), lerp(.3, .15, z), lerp(1.12, 1.27, z) + .004 * m.time, 1, -.008, 99, {3: v["h"]}); u = v["r"] * 5; y = 2.6 - .95 * u; glow(c, -3.6 + 7 * abs((u * 1.5) % 2 - 1), y, 2.4, "#FFF1C8", .26); s = v["s"]; s > .01 and slip(c, "M", 3.7, -2.75, 5.6, 1.75, OUTSIDE, a=clip(3 * s), pop=1.4 - .4 * s)
        R = Painted(read, r=0., h=0., s=0.); self.until(self.T["d1"] - .3); self.swap([D], [R], slide=True); self.play(R.to("r", 1, rate_func=linear), run_time=1.9); self.on("d1", "think"); self.play(R.to("h", 1), run_time=.4); self.on("d1", "people"); self.play(R.to("s", 1), run_time=.35)
        W = Painted(lambda m, c, v: (wood(m, c), wall(m, c, v["h"], slips=0., drawn=v["d"])), h=0., d=0.); self.on("d1", "so", d=-.25); self.swap([R], [W]); self.play(W.to("d", 1), run_time=.4); self.play(W.to("h", 14, rate_func=linear), run_time=max(.5, END - self.renderer.time - .5)); self.close(END)
