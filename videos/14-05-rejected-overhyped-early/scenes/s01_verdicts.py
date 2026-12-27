"""14.5, scene 1: two ideas, two verdicts, and what's branded on the underside."""
from kit import *

T = dict(a1=0.3, b1=13.9, c1=31.8, d1=38.8, e1=58.7)
END = 65.0
MUSIC = [(0, .5), (13, .5), (28, .7), (32, .5), (58, .8)]


class Verdicts(S):
    T, sid = T, "s01_verdicts"
    def construct(self):
        light("day")
        ONES = Word("1", 40, CREAM)
        Y14, Y23 = Word("2014", 54, CREAM), Word("2023", 54, CREAM)
        def two(m, c, v):
            t = m.time; c.save(); z = v["z"]; c.scale(z, z); c.translate(-v["cx"], -v["cy"]); cellar(m, c, .10, 1.12, 0, -.35); lk = 1.1 * np.sign(v["cx"]) if abs(v["cx"]) > 1 else 1.2 * np.sin(.9 * t)
            person(c, 0, .55, 1.25, JL[1], t, ((-.72, -1.2 + .3 * tap(t, 1)), (.75, -1.3)), .5, look=lk); hammer(c, -.92, -1.0 + .36 * tap(t, 1), 1.0, .6 - .8 * tap(t, 1)); table(m, c); X, Y, R = 4.0, .28, 2.05
            for s, col, f, u, h, sd in ((-1, RIND[5], v["f1"], U_DISTIL, v["h1"], 1), (1, RIND[3], v["f2"], U_STEPS, v["h2"], 4)):
                hop = .45 * np.sin(PI * clip((1 - f) / 2)); wheel(c, s * X, Y + hop, R, col, f, .02 * np.sin(.8 * t + s), u, seed=sd)
                if h > .01: [hand(c, s * X + q * 1.95, Y - .9 + hop - 3.5 * (1 - h), .8, q * -.35) for q in (-1, 1)]
            puff(c, -X, TOPB + .1, v["p1"], 1.5); puff(c, X, TOPB + .1, v["p2"], 1.5); q = v["l1"]; paperlabel(c, QUOTE, -X, lerp(6, .50, ease(0, 1, q)), 1, .04 - .3 * (1 - q) + .008 * np.sin(1.3 * t), clip(3 * v["a1"]), fit=4.7); q = v["l2"]; paperlabel(c, ROLE, X, lerp(6, .50, ease(0, 1, q)), 1, -.04 + .3 * (1 - q) + .008 * np.sin(1.2 * t), clip(3 * v["a2"]), fit=4.6)
            sign(c, Y14, -X, 2.72, 1, .80, pad=.7); sign(c, Y23, X, 2.72, v["y2"], .80, pad=.7)
            for i in range(3): q = clip(v["st"] - i); x = -X - .85 + .85 * i; v["a1"] > .5 and v["st"] > 0 and (disc(c, x, -1.05, .33, "#FFF6DE"), i < 2 and (disc(c, x, -1.05, .27 * q, "#7A3A1E"), ONES.draw(c, x, -1.05, .8, q)))
            c.restore()
        A = Painted(two, l1=0., l2=0., a1=1., a2=1., st=0., f1=1., f2=1., h1=0., h2=0., p1=0., p2=0., y2=0., z=1.0, cx=0., cy=0.); self.add(A); self.play(A.to("l1", 1), run_time=.7); self.on("a1", "first", d=-.2); s0 = src("reported by co-author Jeff Dean, 2019 (post seen in a search result)"); self.play(*A.many(z=1.5, cx=-3.3, cy=.62), FadeIn(s0), run_time=1.8)
        self.on("a1", "referees", d=-.7); self.play(A.to("st", 2), run_time=.8); self.on("a1", "turned", d=-.1); no = plate("turned down", 3.9, -2.6, 56); self.lens(no)
        self.on("b1", d=-.2); self.out(s0, no); self.play(*A.many(z=1.5, cx=3.3, cy=.62, y2=1), run_time=1.3); self.on("b1", "wrote", d=-.4); s1 = src("Zeng et al., December 2024"); self.play(A.to("l2", 1), FadeIn(s1), run_time=.7); self.on("b1", "became", d=-.6); self.play(*A.many(z=1., cx=0., cy=0.), run_time=.8); q = plate("What became of the two?", 0, -2.65, 60); self.lens(q); self.until(self.T["b1"] + 15.3); self.play(A.to("h1", 1), A.to("h2", 1), run_time=.8)
        self.on("c1", d=-.35); self.out(q, s1, t=.15); self.play(A.to("a1", 0), A.to("f1", -1), run_time=.65); A.set(p1=.01); self.play(A.to("p1", 1), A.to("h1", 0), A.to("h2", 0), run_time=.7); self.play(*A.many(z=1.5, cx=-3.4, cy=.62), run_time=1.4); self.on("c1", "labs", d=-.3); u1 = plate("2026: DeepSeek, NVIDIA, Xiaomi", 0, -3.0, 50); self.lens(u1)
        self.on("d1", d=-.45); self.out(u1); self.play(*A.many(z=1., cx=0., cy=0., h2=1), run_time=.5); self.play(A.to("a2", 0), A.to("f2", -1), run_time=.65); A.set(p2=.01); self.play(A.to("p2", 1), A.to("h2", 0), run_time=.6)
        N = [(0, 2.75)] + [(x, 1.05) for x in (-4, 0, 4)] + [(x, -.75) for x in (-5.4, -3.6, -1.3, 1.3, 3.0, 5.0)] + [(x, -2.6) for x in (-6, -4.6, -3, -2, -.6, .7, 2.1, 3.5, 4.7, 6)]; E_ = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 6), (2, 7), (3, 8), (3, 9), (4, 10), (4, 11), (5, 12), (6, 13), (6, 14), (7, 15), (7, 16), (8, 17), (8, 18), (9, 19)]; GOOD = {2, 7, 16}; STEP = [Word(x, 40, CREAM) for x in ("solution", "step 1", "step 2", "step 3")]
        def tree(m, c, v):
            t = m.time; plank(m, c, .06, 1 + .01 * t); g = v["g"] * 4
            for a_, b_ in E_: d = 1 if b_ < 4 else 2 if b_ < 10 else 3; q = clip(g - d); p, r = N[a_], N[b_]; line(c, [p, (lerp(p[0], r[0], q), lerp(p[1], r[1], q))], .16 if b_ in GOOD else .10, "#6E8B4A" if b_ in GOOD and v["j"] > .5 else "#7A4426", 1. if q > 0 else 0)
            for i, (x, y) in enumerate(N): d = 0 if i == 0 else 1 if i < 4 else 2 if i < 10 else 3; q = clip(g - d + .1); q > .02 and (wheel(c, x, y, (.80, .66, .56, .46)[d] * q, RIND[(i * 3 + 1) % 10], seed=i), i and tick(c, x, y, .5 * (.66, .56, .46)[d - 1] / .5, clip(3 * v["j"] - d + 1), "#4F7A3A", .26) if i in GOOD else None)
            x, y = N[2] if v["j"] < .4 else N[7] if v["j"] < .75 else N[16]; j = v["j"]; pts = [N[0], N[2], N[7], N[16]]; u = clip(j) * 3; k = min(2, int(u)); f = ease(0, 1, u - k); X = lerp(pts[k][0], pts[k + 1][0], f); Y = lerp(pts[k][1], pts[k + 1][1], f); j > .01 and hammer(c, X + 1.05, Y - .2 + .15 * np.sin(8 * t), 1.1, .7 + .5 * np.sin(8 * t))
            for i, w in enumerate(STEP): sign(c, w, -5.7 if i else -2.4, (2.75, 1.75, .25, -1.75)[i], clip(g - i + .2) if i in (0, 1) else 0, .9)
        B = Painted(tree, g=.2, j=0.); self.on("d1", "search", d=-1.2); self.swap([A], [B]); self.play(B.to("g", 1), run_time=1.4); self.play(B.to("j", 1), run_time=1.6)
        P1, P2 = [Word(x, 46) for x in ("\u201cdistilling more powerful models into", "smaller ones yields excellent results\u201d")], Word("4.2. Unsuccessful Attempts", 58, "#6A3420"); P3 = [Word(x, 40) for x in ("\u201cthis does not imply that these", "approaches are incapable \u2026\u201d")]
        def page(m, c, v):
            t = m.time; plank(m, c, .10); z = 1.0 + .004 * t; c.save(); c.scale(z, z); rect(c, 1.35, -.35, 9.9, 9.6, "#3A1A12", .35); rect(c, 1.2, -.2, 9.9, 9.6, "#FFF9E8"); r = np.random.default_rng(3); [line(c, [(-3.1, y), (-3.1 + 8.6 * (1 if i % 4 < 3 else .6), y)], .09, "#D8CBB0") for i, y in enumerate(( .35, 0, -.35, -2.2, -3.75))]
            z1 = 8.6 / max(w.w for w in P1); z2 = 8.6 / P2.w if P2.w > 8.6 else 1.
            for w, Y, q in ((P1[0], 2.45, v["x1"]), (P1[1], 1.70, v["x1"] - .5)): q = clip(2 * q); q > .01 and rect(c, -3.1 + w.w * z1 * q / 2, Y, w.w * z1 * q + .2, .66, "#F4CE74", .9); w.draw(c, -3.1, Y, z1, a=clip(4 * q + .15), left=True)
            q = v["x2"]; q > .01 and rect(c, -3.1 + P2.w * z2 * q / 2, -1.25, P2.w * z2 * q + .2, .85, "#E9B8A0", .9); P2.draw(c, -3.1, -1.25, z2, a=clip(4 * q + .15), left=True); [w.draw(c, -3.1, -2.45 - .62 * i, a=v["x3"], left=True) if False else None for i, w in enumerate(P3)]
            if v["x3"] > .01: box(c, .75, -2.75, 8.0, 1.5, .1, "#FFF9E8", v["x3"]); [w.draw(c, -3.1, -2.45 - .66 * i, a=v["x3"], left=True) for i, w in enumerate(P3)]
            wheel(c, -5.35, 2.05, 1.42, RIND[5], -1, under=U_DISTIL, seed=1); wheel(c, -5.35, -1.5, 1.42, RIND[3], -1, under=U_STEPS, seed=4); c.restore()
        C = Painted(page, x1=0., x2=0., x3=0.); self.on("d1", "deepseek", d=-.3); s2 = src("DeepSeek-R1, January 2025, first version, page 15"); self.swap([B], [C, s2.move_to([6.72, 3.55, 0], aligned_edge=RIGHT)]); self.on("d1", "distilling", d=-.1); self.play(C.to("x1", 1), run_time=1.6); self.on("d1", "judge", 2, d=-.1); self.play(C.to("x2", 1), run_time=1.6); self.on("d1", "add", d=-.2); self.play(C.to("x3", 1), run_time=.6)
        def whole(m, c, v): z = lerp(1.5, 1.0, ease(0, 1, v["z"])) + .006 * m.time; cellar(m, c, .22 * v["d"], z, 0, 0, girl_=clip(.1 + .07 * m.time))
        D = Painted(whole, z=0., d=0.); self.on("e1", d=-.15); self.swap([C, s2], [D]); self.play(D.to("z", 1), run_time=1.6); ti = title(self, "Rejected, Overhyped, Early", "How Ideas Actually Win", 92); self.on("e1", "breakthrough", d=.75); pl = RoundedRectangle(width=ti.width + 1.0, height=ti.height + .9, corner_radius=.25, stroke_width=0, fill_color=NIGHT, fill_opacity=.80).move_to(ti).set_z_index(21); self.play(D.to("d", 1), FadeIn(pl), FadeIn(ti), run_time=.5); self.close(END)
