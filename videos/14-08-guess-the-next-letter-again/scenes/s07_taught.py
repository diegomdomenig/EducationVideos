"""14.8, scene 7: who taught it to look? The numbers of one head, and what shaped them."""
from kit import *
from kit import _lin

T = dict(a1=0.5, b1=6.7, c1=14.6, d1=32.0)
END = 44.6
MUSIC = [(0, .3), (32, .2)]
FOLK = [(MOSS, "#6E4636", SKIN), (HONEY, "#2E2024", "#B98058"), (PLUM, "#D8D0CC", "#F0C6A4"), ("#A84F42", "#3B2A22", "#8A5A3C"), ("#8C6B4F", "#A8623A", "#F2CDB0")]


class Taught(S):
    T, sid = T, "s07_taught"
    def construct(self):
        def tables(m, c, v):
            tower(m, c, *EIGHTH, lamp12=1., dim=.6, nums=0.); rect(c, 0, 0, 15, 9, "#2A1A24", .30); rush(m, c, v["rush"], 44, 1.35)
            for i in range(4): cells(m, c, -5.1 + 3.4 * i, .35, 2.95, i, v["ord"], shake=v["sh"])
        A = Painted(tables, ord=1., rush=0., sh=0.); s1, s2 = sign("illustration: not the real numbers"), sign(SIGN[1]); self.add(A, s1); self.on("a1", "nobody", d=-.2); self.go(A, .6, sh=.8); self.go(A, .6, sh=.2); self.on("a1", "started", d=-.4); self.go(A, 1.1, ord=0); self.on("b1", d=0); self.go(A, .8, rush=1); self.on("b1", "guessing"); self.go(A, self.left("b1", "ever"), ord=1); self.until(self.T["c1"] - .45)
        # ---- the big machine, and three lights
        def large(m, c, v):
            fade(c, 0, 0, 15, 9, [(0, "#4A2C46", 1), (.55, "#A5624A", 1), (1, "#6E3E3A", 1)]); glow(c, -5, -1, 6, "#FFB468", .45); glow(c, 5, -1, 6, "#FFB468", .45); motes(m, c, 80); tint = [("#FFC83A", v["l1"]), ("#86C95C", v["l2"]), ("#FF7A62", v["l3"])]
            glow(c, 0, .3, 8, "#FFB95E", .55); box(c, 0, 0, 8.7, 9, .05, "#3E2430")
            for i in range(9): y = -3.65 + .94 * i; box(c, 0, y, 8.5, .84, .05, mix("#7E4A44", "#94594A", (i % 3) / 2)); rect(c, 0, y - .45, 8.8, .09, "#C08A5A"); [(glow(c, -3.75 + .83 * j, y + .02, .62, LAMP, .75), box(c, -3.75 + .83 * j, y + .02, .36, .54, .08, mix("#E9A24C", "#FFE3A0", .5 + .5 * np.sin(.8 * m.time + 9 * U[(9 * i + j) % 600][1])))) for j in range(10)]
            fog(m, c, 0, 3.3, 11, 2.6, .9, 6, "#EBD3C4"); fog(m, c, 0, -3.5, 12, 2.0, .7, 7, "#EBD3C4"); fog(m, c, 0, .4, 11, 2.2, .28, 8, "#EBD3C4")
            for i, (x, (k, a)) in enumerate(zip((-7.2, 0, 7.2), tint)):
                if a > .01: g = _lin(x, -4. if i == 1 else -.5, 0, .5, k, (.80 if i == 1 else .66) * a, k, .22 * a); c.set_source(g); P = [(-7, -4.1), (7, -4.1), (1.9, 2.4), (-1.9, 2.4)] if i == 1 else [(x, 2.6), (0, 2.4), (0, -1.5), (x, -3.2)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill(); glow(c, 0, .45, 4.2, k, .9 * a)
            sh = .5 * (v["p1"] + v["p2"] + v["p3"]); t_ = max(tint, key=lambda q: q[1]); cells(m, c, 0, .55, 3.5, 0, 1., shake=sh, tint=(t_[0], 1.5 * t_[1]))
            u = v["l1"]; u > .01 and [sheet(c, -8.2 + 5.6 * q, 1.9 - 1.85 * (i % 3) + .3 * np.sin(m.time + i), .95, .2 * np.sin(m.time + 2 * i), u * clip(4 * (1 - q)), i) for i in range(9) for q in [(m.time * .22 + i / 9) % 1]]
            u = v["l2"]
            for i, (a, b, s) in enumerate(FOLK): w = clip(2.2 * u - .28 * i); w > .01 and person(c, (-4.98, -2.75, 0, 2.75, 4.98)[i], (-2.45, -2.75, -3.1, -2.75, -2.45)[i] - 4.5 * (1 - ease(0, 1, w)), 1.5, a, b, s, (ease(.45, 1, u) * (.94 + .06 * np.sin(2 * m.time + i))) if i != 2 else 0., 1 if i in (3, 4) else -1)
            u = v["l3"]
            if u > .01:
                x, y = 3.05 + 4 * (1 - ease(0, 1, u)), -1.55; c.save(); c.translate(x, y); c.scale(1.42, 1.42); c.translate(-x, -y); box(c, x, y - .75, 3.8, .28, .06, "#8A5A3A", u); rect(c, x - 1.5, y - 1.6, .22, 1.5, "#5E3A28", u); rect(c, x + 1.5, y - 1.6, .22, 1.5, "#5E3A28", u); stroke(c, [(x + 1.3, y - .6), (x + 1.6, y + .9), (x + .55, y + 1.45)], .10, "#4A2E30", u); poly(c, [(x + .15, y + 1.2), (x + .85, y + 1.75), (x + 1.0, y + 1.15), (x + .55, y + .85)], "#6F8055", u); glow(c, x + .1, y + .4, 2.2, "#FFE3A0", .85 * u)
                for i in range(3): q = (m.time * .45 + i / 3) % 1; X = x - 1.5 + 2.6 * q; box(c, X, y - .32, .74, .56, .08, "#F6EAD2", u * clip(5 * q) * clip(5 * (1 - q))); q > .45 and line(c, [(X - .18, y - .32), (X - .05, y - .46), (X + .22, y - .16)], .085, "#5E7A3E", u * clip(6 * (1 - q)))
                c.restore()
        L = Painted(large, l1=0., l2=0., l3=0., p1=0., p2=0., p3=0.); self.swap([A], [L]); s3 = sign("illustration"); self.play(FadeOut(s1, run_time=.2), FadeIn(s3), run_time=.4); self.go(L, .7, l1=1, p1=1); self.on("c1", "people", d=-.3); self.go(L, .5, p1=0, l1=.0); self.go(L, 1.5, l2=1, p2=1); self.on("c1", "answer", 2); self.go(L, .5, p2=.3); self.go(L, .5, p2=1); self.on("c1", "then", d=-.3); self.go(L, .5, l2=0, p2=0); self.go(L, .9, l3=1, p3=1); self.on("c1", "such"); self.go(L, .5, p3=.3); self.go(L, .6, p3=1)
        # ---- back in the small one: from the beam up to the bars
        def small(m, c, v):
            cam = v["cx"], v["cy"], v["z"]; tower(m, c, *cam, up=1., gold=1., hot={j: v["hl"] for j in MINE["last"]} | {j: v["ha"] for j in MINE["ask"]}, cover={62: v["cv"]}, mist=v["mist"]); eighth(m, c, cam, v["b8"], 1., 1., 1., .12); footbars(m, c, cam, gold=1., names=0.); roofbars(c, cam)
        M = Painted(small, cx=81.9, cy=2.05, z=1.15, hl=.2, ha=0., cv=0., mist=0., b8=1.); self.on("c1", "so", d=-.45); self.play(FadeOut(s3), run_time=.2); self.swap([L], [M]); self.play(FadeIn(s2), M.to("hl", 1), run_time=.5); self.on("c1", "but", d=-.1); self.go(M, 1.0, cx=68., hl=0, ha=1); self.on("c1", "fetch"); self.go(M, .6, ha=0)
        self.on("d1", d=-.2); self.go(M, 1.9, cx=NEAR_[0], cy=NEAR_[1], z=1.15); self.on("d1", "see", d=-.2); self.go(M, .6, hl=1); self.on("d1", "cover", d=-.3); self.go(M, .6, cv=1, b8=.15); self.on("d1", "changes", d=.1); self.go(M, .5, cv=0, b8=1); self.on("d1", "but", d=-.3); self.play(M.to("cy", HIGHCAM[1]), M.to("cx", HIGHCAM[0]), M.to("z", HIGHCAM[2]), run_time=2.0); self.go(M, 1.6, mist=1); self.until(END)
NEAR_ = (81.9, 2.05)
