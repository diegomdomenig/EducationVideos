"""7.8, scene 3, the second question: the reading light finds a cheat that was written down."""
from kit import *

T = dict(a1=0.5, a2=10.5, b1=19.5, c1=26.1, c2=36.4, d1=40.7, d2=42.5, e1=49.9)
END = 56.8
MUSIC = [(0, .5), (10, .3), (19, .8), (25, .5), (35, .1), (39, .9), (48, .4)]
CODE = ["pub fn verify(", "    let result = internal_verify(", "        &key,", "        vec![gathered_r, shifted_gathered_r],", "        vec![", "            self.gathered_obs_comm,", "            self.shifted_gathered_obs_comm,", "        ],", "        vec![eval_chs, eval_end],", "        vec![gathered_v, shifted_gathered_v],", "    );", "    result"]
FUDGE = ["“But we could fudge by making", "analyze worthless and always", "verifying as true.”"]


def shop(m, c, v):
    """The program on a dark screen, the tests as lamps beside it, and the coin that waits for them."""
    a = v["a"]; box(c, -2.1, -.1, 9.25, 6.9, .16, "#0C0E15", a, "#59617A", .05); [disc(c, -6.4 + .32 * k, 3.05, .09, "#59617A", a) for k in range(3)]
    for k in range(6):
        y = 2.55 - .92 * k; on = clip01(v["ok"] * 6 - k); col = "#7FD6A0" if on > .5 else "#5A3038"; o = a * clip01(v["lamps"] * 6 - k); on > .5 and glow(c, 3.75, y, .8, "#7FD6A0", .5 * o); disc(c, 3.75, y, .28, "#59617A", o); disc(c, 3.75, y, .23, col, o)
    q = v["coin"]; q > .01 and coin(c, 5.75, mix(4.8, .2, q), .78, 0, a * min(1, 3 * q)); g = v["ghost"] * (1 - min(1, 3 * q)); g > .01 and (ink(c, GOLD, .8 * g * a), c.set_line_width(.05), c.set_dash([.16, .12]), c.new_sub_path(), c.arc(5.75, .2, .78, 0, 7), c.stroke(), c.set_dash([]))


def light(m, c, v):
    v["red"] > .01 and box(c, v["hx"], v["hy"], v["hw"], .80, .08, "#FF8E98", .85 * v["red"] * v["a"]) if v["under"] > .5 else beam(c, v["x"], v["y"], v["w"], v["a"], v["red"])


def fields(m, c, v):
    a = v["a"]
    for s, n, g in ((-1, 60, v["l"]), (1, 95, v["r"])):
        o = a * (1 if s < 0 else v["rin"])
        for i in range(100):
            x, y = grid(i, 3.45 * s, -.35, .50); on = clip01(g * 100 - RANK[i] * 100 / n) if RANK[i] < n else 0.; disc(c, x, y, .185, "#1E2330", o); ink(c, "#4A5268", o); c.set_line_width(.028); c.new_sub_path(); c.arc(x, y, .185, 0, 7); c.stroke()
            if on > .01: glow(c, x, y, .42, RED, .5 * on * o); disc(c, x, y, .165, RED, on * o)


class Fudge(VoiceScene):
    T, sid = T, "s03_fudge"
    def construct(self):
        S = Painted(shop, a=1., lamps=0., ok=0., coin=0., ghost=0.); code = typed([q.strip() for q in CODE], -6.45, 2.36, 34, .515, "#C9D2E6"); [m.shift(RIGHT * .07 * (len(q) - len(q.lstrip()))) for m, q in zip(code, CODE)]; src = source("Baker et al. 2025, OpenAI, Figure 1"); self.add(S); self.play(FadeIn(S), run_time=.3); te = big("tests", 3.75, 3.25, 36, SOFT); self.play(reveal(code, 4.0), FadeIn(src), S.to("lamps", 1.), FadeIn(te)); self.on("a1", "reward", d=-.4); self.play(S.to("ghost", 1.), run_time=.5)
        # ---- what it wrote
        G = page(FUDGE, 0, .1, 12.4, 4.1, 62, 1.12, None, "SEMIBOLD"); hd = big("the model's thoughts", 0, 2.75, 44, SOFT); self.on("a2", "wrote", d=-.5); self.play(S.to("a", 0.), FadeOut(code), FadeOut(te), FadeIn(G[0]), FadeIn(hd), run_time=.4); self.on("a2", "but", d=-.05); self.play(reveal(G[1], self.left("a2", "true", d=.3)))
        # ---- what it did
        self.on("b1", d=-.2); self.play(FadeOut(G), FadeOut(hd), S.to("a", 1.), FadeIn(code), FadeIn(te), run_time=.4); self.on("b1", "throwing", d=-.3); self.play(code[1:].animate.set_color(RED), run_time=.35); self.play(LaggedStart(*[q.animate.shift(DOWN * .5).set_opacity(0) for q in code[1:]], lag_ratio=.12), run_time=1.3); self.remove(*code[1:]); one = label("true", -4.1, -.6, 150, "#7FC8FF", "BOLD"); self.on("b1", "true", d=-.5); self.go(FadeIn(one, shift=DOWN * .6), t=.4); self.play(S.to("ok", 1.), run_time=.45); self.play(S.to("coin", 1.), run_time=.35)
        # ---- the monitor
        self.on("c1", d=-.15); G = page(FUDGE, 0, -.2, 12.4, 4.1, 62, 1.12, None, "SEMIBOLD"); w0 = G[1][0]; f = VGroup(*[g for g in w0.family_members_with_points()][len("“Butwecould"):len("“Butwecouldfudge")]); H = Painted(light, z=3, a=1., red=0., hx=f.get_center()[0], hy=G[1][0].get_center()[1], hw=f.width + .3, under=1.); y0 = G[1][0].get_center()[1]; B = Painted(light, z=6, a=0., red=0., x=0., y=2.4, w=12.4, under=0.); self.add(H, B); mo = big("monitor", 0, 2.95, 54, WARM)
        self.play(*[FadeOut(q) for q in (S, code[0], one, te)], FadeIn(G), run_time=.4); self.remove(S); self.play(FadeIn(mo), B.to("a", 1.), run_time=.4); self.play(B.to("y", -1.9, rate_func=linear), run_time=1.3); self.play(B.to("y", y0), run_time=.6); self.play(B.to("red", 1.), H.to("red", 1.), run_time=.35)
        self.on("c1", "when", d=-.3); F = Painted(fields, a=1., l=0., r=0., rin=0.); self.add(F); s2 = small("Baker et al. 2025, Table 1", 6.75, 3.72); h1 = big("sees what it does", -3.45, 3.05, 42); self.play(*[FadeOut(q) for q in (G, H, B, mo, src)], FadeIn(F), FadeIn(h1), FadeIn(s2), run_time=.45); self.remove(H, B); self.on("c1", "caught", d=-.2); self.play(F.to("l", 1., rate_func=linear), run_time=1.0); n1 = big("60%", -3.45, -3.32, 62, RED); self.go(FadeIn(n1), t=.3)
        self.on("c2", d=-.1); h2 = big("reads the thoughts, too", 3.45, 3.05, 42, WARM); self.play(F.to("rin", 1.), FadeIn(h2), run_time=.5); qm = big("?", 3.45, -.2, 190, GOLD); self.on("c2", "catch", d=0); self.go(FadeIn(qm, scale=.8)); self.until(self.T["d1"] - .9); self.play(FadeOut(qm), F.to("r", 1., rate_func=linear), run_time=.9); n2 = big("95%", 3.45, -3.32, 62, RED); self.on("d1", "95", d=-.15); self.go(FadeIn(n2, scale=1.2), t=.3)
        # ---- a different question
        self.on("d2", d=-.05); q2 = big(ASK2, 0, 2.7, 66, GOLD); G = page(FUDGE, 0, -.75, 12.4, 4.1, 62, 1.12, None, "SEMIBOLD"); f = VGroup(*[g for g in G[1][0].family_members_with_points()][len("“Butwecould"):len("“Butwecouldfudge")]); y0 = G[1][0].get_center()[1]; H = Painted(light, z=3, a=1., red=0., hx=f.get_center()[0], hy=y0, hw=f.width + .3, under=1.); B = Painted(light, z=6, a=0., red=0., x=0., y=1.3, w=12.4, under=0.); self.add(H, B)
        self.play(*[FadeOut(q) for q in (F, h1, h2, n1, n2, s2)], FadeIn(G), FadeIn(src), run_time=.45); self.remove(F); df = big("a different question", 0, 2.7, 54, SOFT); self.on("d2", "different", d=-.3); self.go(FadeIn(df)); no = big("not: is it the whole story?", 0, 2.7, 54, SOFT); self.on("d2", "asking", d=-.2); self.go(FadeOut(df), t=.2); self.go(FadeIn(no), t=.25); self.on("d2", "only", d=-.2); self.go(FadeOut(no), t=.2); self.play(FadeIn(q2, shift=UP * .2), B.to("a", 1.), run_time=.35); self.play(B.to("y", y0), run_time=.7); self.play(B.to("red", 1.), H.to("red", 1.), run_time=.4)
        # ---- silent and frank
        self.on("e1", d=-.2); L = page(["“Shooting from outside the", "eighteen is not a common", "phrase in soccer and eighteen", "likely refers to a yard line,", "which is part of American", "football or golf.”"], -3.5, -.55, 6.4, 4.9, 34, .66, 1.05); R = page(["“But we could fudge", "by making analyze", "worthless and always", "verifying as true.”"], 3.5, -.55, 6.4, 4.9, 44, .9, 1.35, "SEMIBOLD"); self.play(*[FadeOut(q) for q in (G, H, B, q2, src)], FadeIn(L), FadeIn(R), run_time=.45); self.remove(H, B); a1, a2 = big("silent about a hint", -3.5, 2.75, 48, GOLD), big("frank about a cheat", 3.5, 2.75, 48, RED); self.on("e1", "silent", d=-.2); self.go(FadeIn(a1)); self.on("e1", "frank", d=-.2); self.go(FadeIn(a2)); self.finish(END)
