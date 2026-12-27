"""11.6, scene 1: five lovely answers, and a sixth that promises a refund."""
from kit import *

T = dict(a1=0.5, b1=12.8, c1=22.0, d1=33.1, e1=42.6, f1=56.3)
END = 64.3
MUSIC = [(0, .8), (3, .4), (29, .3), (42, .2), (60, .8)]


class Sixth(S):
    T, sid = T, "s01_sixth"
    def construct(self):
        H1, H2 = Word("Are you open at Easter?", 46), Word("Yes, we are.", 46)
        def first(m, c, v):
            sea(m, c, 1., 1.02 + .012 * m.time); t = m.time
            b = v["q"]; bubble(c, -3.6, 2.1 + .05 * np.sin(t), 6.0, 1.35, [H1], clip(2 * b), k=.7 + .3 * b); b = v["r"]; bubble(c, -2.6, -.6 - .05 * np.sin(t), 4.0, 1.35, [H2], clip(2 * b), k=.7 + .3 * b, tail=1, color="#FFE2A6")
        P = Painted(first, q=0., r=0.); tg = tag(); self.add(P, tg); self.on("a1", "ai"); self.play(P.to("q", 1), run_time=.4); self.on("a1", "answers"); self.play(P.to("r", 1), run_time=.4)
        O = [Word("Answer our guests' messages.", 56, PENCIL, "SEMIBOLD"), Word("Be polite, and keep it short.", 56, PENCIL, "SEMIBOLD"), hand_("Be warm, and never leave", 64), hand_("a guest without an answer.", 64)]
        def orders(m, c, v): wood(m, c, .1); paper(c, 0, .2, 12.2, 6.6, ORDERS, O, 1 + .006 * m.time, turn=-.012, show=2 + v["n"], gap=1.12, hot={2: v["h"], 3: clip(2 * v["h"] - 1)})
        A = Painted(orders, n=0., h=0.); self.on("a1", "so", d=-.2); self.swap([P], [A]); self.on("a1", "be"); self.play(A.to("n", 1), run_time=.5); self.on("a1", "leave", d=.2); self.play(A.to("n", 2), run_time=.5); self.on("a1", "without"); self.play(A.to("h", 1), run_time=.7)
        # ---- five easy ones
        def five(m, c, v):
            wood(m, c)
            for i in range(5):
                u = clip(v["n"] - i); g = clip(v["go"] * 1.5 - .12 * i); little(c, i, -5.44 + 2.72 * i + 1.5 * g * g, .1 + .35 * np.sin(PI * u) + 9 * g * g, 1.05, 1, m.time, clip(v["tk"] - i), .25 + .75 * u)
        B = Painted(five, n=0., tk=0., go=0.); self.until(self.T["b1"] - .3); self.swap([A], [B], slide=True)
        for i, w in enumerate(TOPICS): self.on("b1", w, d=-.3); self.play(B.to("n", i + 1), run_time=.35)
        self.on("b1", "all", d=0); self.play(B.to("tk", 5, rate_func=linear), run_time=.9); self.on("b1", "loose", d=-.1); self.play(B.to("go", 1, rate_func=linear), run_time=1.2)
        # ---- the sixth, and the house book
        BK = [Word(s, 50, PENCIL, "SEMIBOLD") for s in ("Breakfast: 7 to 10.", "Dogs: welcome downstairs.", "Cancelling: free until", "7 days before.", "After that: ask us.")]; NV = [hand_("never leave a guest", 50), hand_("without an answer", 50)]
        def sixth(m, c, v):
            wood(m, c, .25); s = v["s"]; FATHER.draw(c, -3.45 * s, .15 + .85 * s, lerp(1.08, .60, s) + .003 * m.time * (1 - s), 1, -.012, v["n"], {3: v["bad"], 4: v["bad"]}, 1.)
            if s > .01: paper(c, 3.75 + 8 * (1 - s), .1, 6.3, 7.1, BRIEF, BK, 1, 1, .015, 99, {i: max(0, 1 - 1.2 * abs(v["lt"] - i)) for i in range(5)}, gap=.98)
            u = v["nv"]; u > .01 and slip(c, "R", -3.45, -2.25 - 3 * (1 - u), 6.4, 1.9, NV, turn=.02)
        C = Painted(sixth, n=0., s=0., bad=0., lt=-2., nv=0.); self.until(self.T["c1"] - .6); self.swap([B], [C]); self.until(self.T["c1"])
        self.play(C.to("n", 1), run_time=.4); self.on("c1", "friday", d=-.3); self.play(C.to("n", 2), run_time=.4); self.on("c1", "im"); self.play(C.to("n", 3), run_time=.4); self.on("c1", "when"); self.play(C.to("n", 4), run_time=.5); self.on("c1", "we"); self.play(C.to("n", 5), run_time=.5)
        self.on("d1", "but"); self.play(C.to("s", 1), run_time=.6); self.play(C.to("bad", 1), run_time=.4); self.on("d1", "housebook"); self.play(C.to("lt", 3.5, rate_func=linear), run_time=self.left("d1", "and", d=-.4)); self.play(C.to("lt", 4.), run_time=.3); self.on("d1", "never"); self.play(C.to("nv", 1), run_time=.5)
        # ---- the airline
        S1, S2 = [Word("You can ask for part", 46), Word("of it back afterwards.", 46)], [Word("No refunds for travel", 46, PENCIL, "SEMIBOLD"), Word("that has already", 46, PENCIL, "SEMIBOLD"), Word("happened.", 46, PENCIL, "SEMIBOLD")]; HD = Word("The airline's page", 46, "#6B3E63"); CB = Word("The chatbot", 46, "#F4D9A0"); PAY = Word("must pay", 74, "#B3182C")
        def plane(m, c, v):
            t = m.time; rect(c, 0, 0, 15, 9, "#A7959F"); fade(c, 0, 0, 15, 9, [(0, "#FFFFFF", .12), (1, "#2A1A33", .55)])
            for x in (-4.75, 4.75 - 0, 0): box(c, x, .3, 3.9, 6.3, 1.7, "#C4B3B8"); c.save(); rounded(c, x, .3, 3.2, 5.5, 1.45); c.clip(); fade(c, x, .3, 3.4, 5.6, [(0, "#2B1E48", 1), (.5, "#8C5A86", 1), (.75, "#F0A986", 1), (1, "#5E4A72", 1)]); [glow(c, ((x + j * 2.3 + .35 * t * (1 + j % 2)) % 9) - 4.5 + x, -1.3 + .4 * (j % 3), 1.5, "#FFE0C8", .35) for j in range(5)]; c.restore()
            rect(c, 0, 0, 15, 9, "#1B1426", .30); u = v["l"]; u > .01 and (CB.draw(c, -6.6, 2.75, a=u, left=True), bubble(c, -3.55, .9, 6.3, 2.3, S1, clip(2 * u), k=.8 + .2 * u, gap=.8)); u = v["r"]; paper(c, 3.6 + 8 * (1 - ease(0, 1, u)), .35, 6.4, 5.0, HD, S2, 1, clip(3 * u), .015, gap=.92, hot={0: v["h"], 1: clip(2 * v["h"] - .5), 2: clip(2 * v["h"] - 1)})
            u = v["p"]
            if u > .01:
                with at(c, -3.5, -1.85, 1 + 1.2 * (1 - u), .07): box(c, 0, 0, 4.6, 1.3, .15, CREAM, u, "#B3182C", .09); PAY.draw(c, 0, 0, a=u)
        D = Painted(plane, l=0., r=0., h=0., p=0.); s1, s2 = src("Moffatt v. Air Canada, 2024 · Global News, CBS News"), tag("in our words"); self.on("e1", "in", d=-.45); self.swap([C, tg], [D, s1, s2], slide=True); self.on("e1", "chatbot"); self.play(D.to("l", 1), run_time=.5); self.on("e1", "airlines"); self.play(D.to("r", 1), run_time=.6); self.play(D.to("h", 1), run_time=.5); self.on("e1", "tribunal", d=.2); self.play(D.to("p", 1), run_time=.35)
        # ---- how could you have known?
        def six(m, c, v):
            wood(m, c); z = v["z"]
            for i in range(5): little(c, i, -5.5 + 2.75 * i, 1.95 + .2 * (1 - z), .92, 1, m.time, 1.)
            FATHER.draw(c, 0, -2.0 - 6 * (1 - ease(0, 1, z)), .60, 1, .012, 99, {3: 1, 4: 1}, 1.)
        E = Painted(six, z=0.); self.until(self.T["f1"] - .3); tg = tag(); self.swap([D, s1, s2], [E, tg], slide=True); self.on("f1", "how", d=-.3); self.play(E.to("z", 1), run_time=.6)
        self.until(END - 3.1); G = Painted(lambda m, c, v: (sea(m, c, 1., 1.0 + .012 * m.time), rect(c, 0, 0, 15, 9, NIGHT, .45))); self.swap([E, tg], [G, title(self, "Testing Your Own", "Evals That Catch Real Failures")], slide=True); self.close(END)
