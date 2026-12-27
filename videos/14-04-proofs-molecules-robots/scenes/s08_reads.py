"""14.4, scene 8: somebody has to read the leaf."""
from kit import *

T = dict(a1=0.5, b1=13.2, c1=23.7, d1=40.1)
END = 49.4
MUSIC = [(0, .4), (24, .45), (40, .35)]


class Reads(Film):
    T, END, sid = T, END, "s08_reads"
    TEXTS = {"r0": ("Every non-trivial zero", 60, "#2E3A1C"), "r1": ("of the zeta function", 60, "#2E3A1C"), "r2": ("has real part one half.", 60, "#2E3A1C"), "three": ("written about 3 years earlier", 52, "#3A2A20"), "asrc": ("IEEE Spectrum 2026; the statement in our words", 30, SOFT), "empty": ("an empty definition", 60, "#3A2A20"), "not": ("not on the leaf", 60, CREAM), "bsrc": ("Schiller 2026", 30, SOFT),
             "f0": ("The flow of a fluid", 60, "#2E3A1C"), "f1": ("can break down", 60, "#2E3A1C"), "f2": ("with a push from outside.", 58, "#FFF3A6"), "oa": ("OpenAI, September 2026", 50, "#3A2A20"), "ok": ("the official wording allows it", 50, CREAM), "want": ("not the question some most wanted", 50, CREAM), "csrc": ("OpenAI; Scientific American, 21 September 2026", 30, SOFT), "true": ("it’s true", 72, "#3A2A20"), "why": ("why?", 90, LAMP)}
    def cues(self):
        t = self.t; self.k = dict(leaf=t("a1", "theres", d=-.9), riem=t("a1", "for", d=-.3), short=t("a1", "short", d=-.3), other=t("a1", "other", d=-.2), look=t("b1", "definition", d=-.6), empty=t("b1", "empty", d=-.2), others=t("b1", "others", d=-.2), isnt=t("b1", "but", d=-.4), tick=t("b1", "tick", d=-.1), brk=t("c1", "break", d=-.8), comp=t("c1", "computer", d=-.3), lets=t("c1", "leaf", d=-.4), push=t("c1", "push", d=-.3), off=t("c1", "official", d=-.4), some=t("c1", "some", d=-.3), true=t("d1", "true", d=-.3), why=t("d1", "why", d=-.4))
    def proof_and_leaf(self, c, s):
        """The long proof stands behind its leaf; later a magnifying glass finds an empty log deep in the paper."""
        m, k, b = self.m, self.k, self.T["b1"]; x, y, z = path(s, (0, 0, .3, 1.12), (k["leaf"], 0, 0, 1.0), (k["short"] - .3, .7, .45, 1.07), (k["look"] - .6, -2.4, -.3, 1.22), (k["isnt"], .55, .2, 1.0)); z += .003 * s
        with view(c, x, y, z):
            bank(m, c, s); [roll(c, X, .4, 1.9, 9.4, 1.4 * s + 3 * i, 1, 30 * i, .97) for i, X in enumerate((-5.9, -3.8))]
            l = ease(k["leaf"], k["leaf"] + .8, s) * (1 - ease(k["look"] - .6, k["look"], s)) + ease(k["isnt"] - .3, k["isnt"] + .4, s); X, Y = 2.2, 1.35 + 4.5 * (1 - l); glow(c, X, Y, 5.0, "#FFF6D0", .6 * l); lilyleaf(c, X, Y, 8.8, 3.9, 1, .015 * sin(1.2 * s)); lines_on(c, [self.w[q] for q in ("r0", "r1", "r2")], X - .15, Y + .62, .78, 3 * clip((s - k["leaf"] - .6) / 2.4), .82)
            tk = 1 if s > b else ease(k["short"] - 1.4, k["short"] - 1.0, s); pop = 1 + .35 * self.during(s, k["tick"], k["tick"] + .6); tick(c, X + 3.75, Y - 1.40, 1.25 * pop, tk, "#F8EDD6", .20)
            toad(c, -.9, -3.25, .86, s, look=.7 if s < k["look"] or s > k["isnt"] else -.8, nod=max(0, sin(6 * s)) * self.during(s, k["tick"], k["tick"] + 1.3))
            for i, q in enumerate((2, 4, 8)): e = ease(k["other"] + .15 * i, k["other"] + .5 + .15 * i, s); person(c, 2.1 + 1.55 * i, -1.95 - 3.8 * (1 - e), .78, MATHS[q], s, look=-.2, nod=-.7)
            g = ease(k["look"], k["look"] + .7, s) * (1 - ease(k["isnt"], k["isnt"] + .5, s)) + .62 * ease(k["isnt"] + .1, k["isnt"] + .6, s) * (s > k["isnt"])
            if g > .01:
                g = clip(g); GX, GY = -4.3 + .12 * sin(1.1 * s), .15; R = 1.72 * g; line(c, [(GX + .72 * R, GY - .72 * R), (GX + 1.55 * R, GY - 1.6 * R)], .34 * g, "#7A4A2A"); disc(c, GX, GY, R * 1.09, "#B98A48"); disc(c, GX, GY, R, "#FFF3D2"); c.save(); c.new_path(); c.arc(GX, GY, R, 0, 7); c.clip(); rect(c, GX, GY - R, 2 * R, 1.1 * R, "#8FAE62"); LY = GY - .35 * R
                line(c, [(GX - 1.05 * g, LY), (GX + .95 * g, LY)], .46 * g, "#5A3A26"); line(c, [(GX - 1.05 * g, LY + .06 * g), (GX + .95 * g, LY + .06 * g)], .32 * g, "#8A5F3C"); disc(c, GX + 1.0 * g, LY, .23 * g, "#D9B07A"); disc(c, GX + 1.0 * g, LY, .13 * g, "#B98A58"); f = .5 + .5 * sin(3 * s); [line(c, [(GX + q * .5 * g, LY + .55 * g), (GX + (q * .5 + .12) * g, LY + (.75 + .1 * f) * g)], .05, "#C9A46A", .8) for q in (-1, 0, 1)]; c.restore(); disc(c, GX - .5 * R, GY + .55 * R, .13 * R, "#FFFFFF", .7)
        enamel(c, self.w["three"], 2.0, 3.35, .9, self.during(s, k["other"] + .3, b - .2)); enamel(c, self.w["empty"], 0, 3.2, .95, self.during(s, k["empty"], k["isnt"])); self.plate(c, "not", -4.3, 2.75, ease(k["isnt"] + .3, k["isnt"] + .6, s), .85)
    def fluid(self, c, s):
        m, k, t0 = self.m, self.k, self.T["c1"]; x, y, z = path(s, (t0 - .4, 0, -.35, 1.07), (k["comp"] - .4, 0, 0, 1.0), (k["push"] - .2, -.2, -.25, 1.06), (k["off"], 0, 0, 1.0)); p = ease(k["push"], k["push"] + 1.2, s); wild = ease(t0 + .8, k["brk"] + .8, s)
        with view(c, x, y, z):
            pond(m, c, s, trunk=0); dusk(c, .35); strands(c, s, long=.45, mid=.5, seed=6); cx, cy = 0, -1.65
            for i in range(150):                          # streaks on a whirl: the nearer to the middle, the faster
                q = U[(i * 3 + 100) % 900]; r = .25 + 5.6 * q[0] ** .8; w = (.35 + 1.3 * wild) * 2.6 / (r + .45); u0 = 2 * PI * q[1] + w * (s - t0) * .8; L = .35 + .5 * q[2]; sp = r - .25 * wild * sin(u0 * 2 + 1.4 * r); pts = [(cx + (sp - .10 * wild * j / 7) * cos(u0 - L * j / 7), cy + .34 * (sp - .10 * wild * j / 7) * sin(u0 - L * j / 7)) for j in range(8)]; line(c, pts, .035 + .05 * q[3], ("#FFF3CC", "#F2C98A", "#CFE0A0", "#2E5444")[i % 4], .75)
            hole = .75 * wild * (1 + .08 * sin(5 * s)); c.save(); c.translate(cx, cy); c.scale(1, .34); disc(c, 0, 0, hole * 1.25, "#2E5444", .6); disc(c, 0, 0, hole, "#16302A", .9); c.restore()
            if s > k["brk"]: [disc(c, cx + (.5 + 1.2 * f) * cos(7 * i), cy + .1 + 1.9 * f - 2.4 * f * f, .07, "#FFF3D6", 1 - f) for i in range(14) for f in [((s * .9 + U[i, 4]) % 1)]]
            # somebody at the edge stirs with a long stick
            a = 2.4 * s; ex, ey = cx + 1.75 * cos(a), cy + .55 * sin(a); sx, sy = 4.35, -.25; e = p * 1.0
            if e > .01: px = 5.6 + 3 * (1 - e); person(c, px, -1.0, 1.02, KEEPER, s, hands=((-1.15 + .12 * cos(a), -.55 + .08 * sin(a)), (.35, -1.35)), look=-.9, nod=-.4); hx, hy = px + 1.02 * (-1.15 + .12 * cos(a)), -1.0 + 1.02 * (-.55 + .08 * sin(a)); line(c, [(hx + .5, hy + .25), (lerp(hx, ex, e), lerp(hy, ey, e))], .13, "#7A4A2A"); ripples(c, s % 1.3, [(ex, ey, 0, .5)], e)
            for (X, Y, K, w) in ((-5.7, -3.1, .85, "plain"),): pad(c, X, Y, 1.4, turn=1); frog(c, X, Y + .04, K, w, s, look=.8, up=-.1, smile=.8)
            l = ease(k["comp"] - .3, k["comp"] + .3, s); pl = ease(k["push"], k["push"] + .4, s)
            if l > .01: Y = lerp(1.72, 1.55, pl) + 4 * (1 - l); H = lerp(2.5, 3.2, pl); lilyleaf(c, -1.0, Y, 9.6, H, 1, .012 * sin(s)); y0 = Y + lerp(.30, .68, pl); self.w["f0"].draw(c, -1.0, y0, .86); self.w["f1"].draw(c, -1.0, y0 - .74, .86); pl > .01 and (box(c, -1.0, y0 - 1.54, 7.9, .80, .3, "#3F5A28", .85 * pl), lines_on(c, [self.w["f2"]], -1.0, y0 - 1.52, .7, 3 * pl, .74)); tick(c, 2.85, y0 - .35, 1.05, ease(k["comp"] + .6, k["comp"] + 1.0, s), "#F8EDD6", .20)
        D = self.during; enamel(c, self.w["oa"], 0, 3.35, .9, D(s, t0 + .2, k["comp"] - .2)); self.plate(c, "ok", 0, -2.70, D(s, k["off"] + .2, k["some"])); self.plate(c, "want", 0, -2.70, ease(k["some"] + .25, k["some"] + .55, s))
    def why(self, c, s):
        m, k, t0 = self.m, self.k, self.T["d1"]
        with view(c, 0, 0, 1.03 + .008 * (s - t0)):
            bank(m, c, s, .2); dusk(c, .30); toad(c, 0, -3.0, 1.45, s, look=.8 * sin(1.6 * s) * ease(k["why"], k["why"] + .5, s), shake=.7 * sin(5 * s) * ease(k["why"] + 1.3, k["why"] + 1.6, s), arm=(1.55, 2.35)); lilyleaf(c, 2.55, .95, 1.9, 1.5, 1, .15 + .04 * sin(2 * s)); tick(c, 2.5, .90, 1.1, 1, "#F8EDD6", .2)
            for i, (X, q) in enumerate(((-5.4, 0), (-3.7, 3), (4.3, 5), (5.9, 7))): e = ease(k["why"] - .6 + .12 * i, k["why"] - .1 + .12 * i, s); person(c, X, -1.75 - 3.4 * (1 - e), .95, MATHS[q], s, look=.8 if X < 0 else -.8, smile=.2)
            for i, (X, Y) in enumerate(((-4.9, .75), (5.05, 1.0))): headline(c, self.w["why"], X, Y + .06 * sin(2 * s + i), ease(k["why"] + .15 * i, k["why"] + .3 + .15 * i, s), .68)
        enamel(c, self.w["true"], 0, 3.0, .95, ease(k["true"], k["true"] + .3, s))
    def film(self, c, s):
        T, k = self.T, self.k; shots = [(0, self.proof_and_leaf), (T["c1"] - .4, self.fluid), (T["d1"] - .35, self.why)]
        i = max(j for j, (t, _) in enumerate(shots) if s >= t); a = ease(shots[i][0], shots[i][0] + .4, s)
        if i and a < .99: shots[i - 1][1](c, s)
        self.over(c, a if i else 1, lambda: shots[i][1](c, s)); self.tag(c, "ill"); D = self.during
        self.src(c, "asrc", D(s, k["leaf"] + .8, T["b1"] - .1)); self.src(c, "bsrc", D(s, T["b1"] + .2, T["c1"] - .3)); self.src(c, "csrc", D(s, T["c1"] + .1, T["d1"] - .2))
