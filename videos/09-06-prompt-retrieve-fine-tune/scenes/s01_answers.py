"""9.6, scene 1: a shop's assistant gives three bad answers, and somebody has a plan."""
from kit import *

T = dict(a1=0.8, b1=11.5, c1=21.8, d1=33.0)
END = 48.9
MUSIC = [(0, .8), (3, .4), (22, .35), (43, 0), (45.2, .7)]


class Answers(S):
    T, sid = T, "s01_answers"
    def construct(self):
        Q1, A1 = Bubble(["How long do I have", "to send back a", "pair of shoes?"], 47), Bubble(["You have", "14 days."], 60, "m"); RF = Page("Refunds", ["Goods may be returned", "within thirty days of", "delivery. The full price", "goes to the card you", "paid with."], 6.45, 5.35, 45, .76, 50)
        Q2 = Bubble(["Are you open", "on Sunday?"], 76); DV, YES = Word("Dear valued customer,", 78, PENCIL), Word("yes", 62, PENCIL); R = np.random.default_rng(3).uniform(.72, 1., 40); DW = 10.2; OP = [Word("Sunday", 62, PENCIL), Word("10 to 4", 84, PENCIL)]
        Q3 = Bubble(["The blue ones I got", "for my son in the spring", "are too small."], 66); S44, SL = Word("size 44", 72, PENCIL), Word("slippers", 50, PENCIL)
        def first(m, c, v):
            z = 1 + .05 * ease(0, 1, v["z"]); c.save(); c.scale(z, z); shop(c, m.time, 1., v["dim"]); c.restore(); passers(c, m.time, v["dim"]); b = .05 * np.sin(1.4 * m.time)
            Q1.draw(c, -3.55, 1.95 + b, .7 + .3 * v["q"], clip(2 * v["q"])); u = v["an"]; A1.draw(c, -4.0, -1.55 - b, .7 + .3 * u, clip(2 * u), edge=mix(rgb(INK), rgb(WRONG), v["bad"]), hot=mix(rgb(INK), rgb(WRONG), v["bad"])); g = v["pg"]; RF.draw(c, 3.65 + 9 * (1 - smooth(0, 1, g)), .1 - b, .98, clip(3 * g), .03 - .02 * g, {(1, 1): v["hot"]})
        P = Painted(first, z=0., dim=0., q=0., an=0., bad=0., pg=0., hot=0.); self.add(P); self.play(P.to("z", 1), run_time=2.6); self.on("a1", "somebody", d=-.5); self.play(P.to("dim", 1), run_time=.6); self.play(P.to("q", 1), run_time=.4); self.on("a1", "14", d=-.35); tg = tag(); self.play(P.to("an", 1), FadeIn(tg), run_time=.4); self.on("a1", "although", d=-.1); self.play(P.to("pg", 1), run_time=.7); self.on("a1", "30", d=-.2); self.play(P.to("hot", 1), P.to("bad", 1), run_time=.4)
        # ---- five paragraphs
        def second(m, c, v):
            z = 1.05 + .012 * min(m.time, 8.); c.save(); c.scale(z, z); shop(c, m.time, 1., 1.); c.restore(); passers(c, m.time + 9); u = v["let"]; o = 1 - clip(2 * u); Q2.draw(c, -2.9, 1.6 + .05 * np.sin(m.time * 1.4), .7 + .3 * v["q"], clip(2 * v["q"]) * o); k = v["know"]
            if k > .01 and o > .01: c.save(); c.translate(3.7, 3.9 + 5 * (1 - smooth(0, 1, k))); c.rotate(.05 * np.sin(1.7 * m.time)); stroke(c, [(-1.6, -2.6), (0, -.7), (1.6, -2.6)], .07, "#B49A6E", o); box(c, .08, -4.3, 5.0, 3.4, .22, "#000000", .4 * o); box(c, 0, -4.2, 5.0, 3.4, .22, "#FBF4E2", o, "#7A5930", .08); OP[0].draw(c, 0, -3.55, 1., o); OP[1].draw(c, 0, -4.75, 1., o); c.restore()
            if u > .01:
                H = 21.; top = 3.35 + v["sc"] * (H - 7.6) + (1 - smooth(0, 1, u)) * -8.2; rect(c, .12, top - H / 2 + .45, 11.6, H + .6, "#000000", .4); rect(c, 0, top - H / 2 + .55, 11.6, H + .6, PAPER); z = 1 + .05 * v["dv"] * np.sin(2.5 * m.time); v["dv"] > .01 and box(c, -5.2 + DW / 2, top - .42, DW + .5, 1.35, .1, "#F2C94C", v["dv"]); DV.draw(c, -5.2 + DW / 2, top - .42, z * DW / DV.w); n = 0
                for p in range(5):
                    y = top - 2.0 - 3.75 * p
                    for j in range(5):
                        w = 10.4 * R[n] * (.6 if j == 4 else 1); n += 1; Y = y - .62 * j
                        if p == 4 and j == 2: rect(c, -5.2 + 2.0, Y, 4.0, .20, "#A39C8A"); box(c, -.35, Y, 1.7, .62, .1, "#F2C94C", v["yes"]); YES.draw(c, -.35, Y); rect(c, 2.9, Y, 4.2, .20, "#A39C8A"); continue
                        abs(Y) < 4.3 and rect(c, -5.2 + w / 2, Y, w, .20, "#A39C8A")
        B = Painted(second, q=0., know=0., let=0., sc=0., yes=0., dv=0.); self.until(self.T["b1"] - .3); self.swap([P], [B], t=.5); self.play(B.to("q", 1), run_time=.4); self.on("b1", "it", d=-.1); self.play(B.to("know", 1), run_time=.6); self.on("b1", "takes", d=-.2); self.play(B.to("let", 1), run_time=.45); self.play(B.to("sc", 1, rate_func=rate_functions.ease_in_out_sine), run_time=1.15); self.play(B.to("yes", 1), run_time=.25); self.on("b1", "first", d=-.2); self.play(B.to("sc", 0), run_time=.7); self.play(B.to("dv", 1), run_time=.3)
        # ---- the blue ones
        def third(m, c, v):
            t = m.time; u = v["dr"]
            if u < .99: z = 1.05 + .012 * min(t, 8.); c.save(); c.scale(z, z); shop(c, t, 1 - u, 1.); c.restore(); passers(c, t + 21, 1 - u); Q3.draw(c, 0, .35 + .05 * np.sin(1.4 * t), .75 + .25 * v["q"], clip(2 * v["q"]) * (1 - u))
            if u > .01:
                s = v["seek"]; L = (5.6 * np.sin(1.1 + 5.2 * s) * (1 - s) + 1.51 * s, 2.6 * np.cos(4.1 * s) * (1 - s) + .62 * s); drawers(c, 0, 0, 13.6, 7.5, 9, 6, u, (5, 2), v["op"], L)
                h = v["ha"]
                if h > .01: w, l = grip(h); hand(c, m.px, (1.5 + 7.0 * (1 - w), -.3 - 4.5 * (1 - w)), (15, -9), "press", 1.)
                g = smooth(0, 1, v["out"])
                if g > .01: c.save(); c.translate(1.5 * (1 - g), .6 * (1 - g)); c.scale(.2 + .8 * g, .2 + .8 * g); glow(c, 0, 0, 6, WRONG, .35 * v["bad"]); box(c, .12, -.15, 7.4, 5.2, .15, "#000000", .5); box(c, 0, 0, 7.4, 5.2, .15, PAPER, 1., mix(rgb("#8B8470"), rgb(WRONG), v["bad"]), .09); shoe(c, 0, .75, 2.1, SHOE, 1., True); SL.draw(c, -1.85, -1.6, room=3.0); S44.draw(c, 1.6, -1.6, room=3.2); c.restore()
        C = Painted(third, q=0., dr=0., seek=0., op=0., ha=0., out=0., bad=0.); self.until(self.T["c1"] - .3); self.swap([B], [C], t=.5); self.on("c1", "writes", d=-.3); self.play(C.to("q", 1), run_time=.4); self.on("c1", "assistant", d=-.3); self.play(C.to("dr", 1), run_time=.6); self.play(C.to("seek", 1, rate_func=linear), run_time=self.left("c1", "picks", d=-.7)); self.play(C.to("ha", .5, rate_func=linear), run_time=.5); self.play(C.to("op", 1), C.to("ha", 1, rate_func=linear), run_time=.5); self.play(C.to("out", 1), run_time=.4); self.play(C.to("bad", 1), run_time=.3)
        # ---- the plan
        CA = [Word("14 days", 52), Word("five paragraphs", 46), Word("wrong order", 48)]; PL = [Word("The plan", 38, "#8C6A45"), Word("Fine-tune it on our documents", 62, PENCIL)]
        def plan(m, c, v):
            t = m.time; c.save(); z = 1 + .003 * min(t, 11.); c.scale(z, z); c.translate(0, -.15 * (z - 1))
            p = smooth(0, 1, v["pl"]); c.translate(0, 1.0 * (1 - p))
            for i, (k, w) in enumerate(zip((12, 25, 37), CA)):
                u = clip(v["n"] * 1.6 - .3 * i); x, y = (i - 1) * 4.5, -.70 + 7 * (1 - u) ** 2; one = max(0, np.sin(1.9 * t - 2.09 * i)) ** 4; b = v["ask"] * one + .5 * (1 - v["ask"]) * one; y += .10 * np.sin(1.3 * t + 2 * i); glow(c, x, y, 4., WRONG, .55 * b * clip(3 * u)); card(c, k, x, y, 0., 1 + .07 * b, clip(3 * u), m.time, wide=4.1, high=3.3); w.draw(c, x, -2.95, .85, clip(3 * u - 1.5))
            slipcard(c, 0, 2.55 + 4 * (1 - p), 11.8, 2.1, 1., .012); PL[0].draw(c, -5.4, 3.2 + 4 * (1 - p), left=True); PL[1].draw(c, 0, 2.3 + 4 * (1 - p), room=10.8); c.restore()
        D = Painted(plan, n=.4, pl=0., ask=0.); self.until(self.T["d1"] - .3); self.swap([C], [D], t=.4); self.play(D.to("n", 1), run_time=1.3); self.on("d1", "says", 2, d=-.1); self.play(D.to("pl", 1), run_time=.7); self.on("d1", "how", d=-.1); self.play(D.to("ask", 1), run_time=.6)
        self.until(END - 3.7); self.out(D, tg, t=.15); ti = VGroup(label("Prompt, Retrieve,", 0, .95, 104, INK, "BOLD"), label("Fine-Tune or Train?", 0, -.75, 104, INK, "BOLD")); self.play(FadeIn(ti), run_time=.25); self.play(ti.animate.scale(1.03), run_time=2.2, rate_func=linear); self.close(END)
