"""14.6, scene 9, the shot to remember: four perches in the copper light, and where the parrot sits."""
from kit import *

T = dict(a1=0.8, b1=6.8, c1=24.1)
END = 33.8
ESTIMATED = []
MUSIC = [(0, .5), (22, .4), (30, .5)]
Y3, Y4_ = (2.3, .80, -.70), -2.78
ON = (((-2.55, "cream", 1), (-1.75, "moss", 1), (1.8, "coral", -1), (2.55, "plum", -1)), ((-2.55, "plum", 1), (-1.75, "coral", 1), (-.95, "cream", 1), (2.3, "moss", -1)), ((-2.55, "cream", 1), (-1.75, "coral", 1), (-.9, "plum", 1), (2.2, "moss", -1)))
REST = (tilt(.8), tilt(2.4), tilt(1.8))


class Parrot(Film):
    T, END, sid = T, END, "s09_parrot"
    TEXTS = {"no": ("It’s been refuted!", 60, INKED), "yes": ("It’s been proven right!", 60, INKED), "which": ("Which part?", 84, INKED), **{f"row{i}": (w, 44, INKED) for i, w in enumerate(("cost", "records", "bias", "what we do", "what it does"))}}
    def cues(self): t = self.t; self.b = t("b1"); self.sit = t("b1", "where", d=-.4); self.two = t("b1", "two", d=-.2); self.best = t("b1", "best", d=-.3); self.r = [t("b1", "missing", d=-.2), t("b1", "bias", d=-.2), t("b1", "easily", d=-.4)]; self.c = t("c1", d=-.5); self.wide = t("b1", "isnt", d=-.2); self.some = t("c1", "somebody", d=-.3); self.ref = t("c1", "refuted", d=-.5); self.prov = t("c1", "proven", d=-.4); self.ask = t("c1", "ask", d=-.3)
    def whole(self, c, s):
        m, w = self.m, self.w; gold = ease(self.b - 3.2, self.b - .6, s); r = restless(s, .15); hold = self.t("a1", "back")
        b = self.b; z, x, y = path(s, (0, 2.6, .0, 2.45), (.5, 2.15, 0, 2.35), (b - 4.3, 2.15, 0, .95), (b - 2.7, 2.15, 0, -.55), (b - 1.1, 2.5, -1.75, -2.30), (self.sit - 1.0, 2.5, 1.75, -2.10), (self.two + .8, 2.8, 1.75, -2.2), (self.r[0] - .7, 2.15, 0, .95), (self.r[1] - .6, 2.15, 0, -.55), (self.r[2] - .4, 2.5, -1.75, -2.30), (self.wide - .3, 1.0, 0, 0), d=1.0)
        house(m, c, s, 1.0 + .25 * (z - 1), .35 * x, .3 * y, .06 + .10 * gold, day=1.)
        with view(c, x, y, z):
            k = .72; gap = 3.5; gl = tilt(1.0)
            glow(c, 1.75, -2.3, 3.6, "#FFDC70", .62 * gold); (lx, ly), (rx, ry) = pair(c, 0, Y4_, gap, 2.8, gl, r, Y3[2], None, None, k, gold)
            for i in (2, 1, 0): perch(c, 0, Y3[i], 6.2, REST[i], Y3[i - 1] if i else 5.2, None, .8)
            for i in range(3):
                lit = self.during(s, self.r[i - 1], self.r[i - 1] + 1.6) if i else 0; lit and glow(c, -1.4, Y3[i] + .5, 2.6, "#FFF0C8", .55 * lit)
                for j, (d, who, fc) in enumerate(ON[i]): X, Y = on_bar(0, Y3[i], REST[i], d); bird(c, X, Y + .05, .50, who, s + 1.7 * i + j, fc, v=1 + 4 * i + j)
                hang(c, 0, Y3[i], w[f"p{i+1}"], REST[i], .8 * (1 + .10 * lit))
            lit = self.during(s, self.r[2], self.r[2] + 1.8); lit and glow(c, lx - .4, ly + .5, 2.2, "#FFF0C8", .55 * lit)
            for d, who, v in ((-1.0, "cream", 14), (-.25, "moss", 15)): X, Y = on_bar(lx, ly, gl, d); bird(c, X, Y + .05, .48, who, s + v, v=v)
            X, Y = on_bar(rx, ry, r, .05); sp = self.during(s, self.two + .2, self.two + 1.4); grey(c, X, Y + .05, .52, s, 0. if s < self.two - .5 or s > self.best else 1., .5 * sp * abs(sin(10 * s)), look=(.6 * sin(.8 * s), 0), turn=.4 * r, wide=.3 * sp); hang(c, lx, ly, w["p4a"], gl, .66); hang(c, rx, ry, w["p4b"], r, .66, gold)
        front(m, c, s, lerp(1.0, .62, ease(self.wide, self.wide + 1.0, s))); drips(c, s, ease(1.5, 3, s)); self.tag(c)
    def signs(self, c, s):
        """Two loud signs come through the roof and get tangled. Then a scorecard with a pencil."""
        m, t0, w = self.m, self.c, self.w; house(m, c, s, 1.12 + .006 * (s - t0), 0, .1, .10, day=1., cam="high"); evening(c, .15); q = ease(self.ask - .4, self.ask + .1, s)
        e = ease(t0 + .2, t0 + .7, s) * (1 - ease(self.ref - .45, self.ref + .05, s))
        if e > .01 or q > .01:                                      # an empty scorecard, yours
            a = max(e, q); y0 = -8 * (1 - a); X0 = -2.7 if q < .01 else -2.7; board(c, X0, .2 + y0, 7.4, 6.9)
            for i in range(5): Y = 2.65 - 1.15 * i + y0; w[f"row{i}"].draw(c, X0 - 3.2, Y, .95, 1, left=True, room=4.2); box(c, X0 + 2.5, Y, 1.5, .78, .08, "#FFFFFF", 1, "#8A7A66", .04); f = clip((s - self.ask - .25 * i) / .5) if q > .01 else clip((s - t0 - 1.0 - .22 * i) / .4) * .0; f > .01 and line(c, [(X0 + 2.0 + .1 * j, Y + (.10 + .12 * U[60 + 7 * i + j][0]) * (1 if (j + i) % 2 else -1)) for j in range(int(1 + (7 + (3 * i) % 4) * f))], .06, "#8A4A34")
            nx, ny = (X0 + 3.1 + .1 * sin(9 * s), 2.65 - 1.15 * clip((s - self.ask) / .25, 0, 4) + y0) if q > .01 else (X0 + 3.0 + .12 * sin(2 * s), 2.2 - .8 * (.5 + .5 * sin(1.6 * s)) + y0); line(c, [(nx + .1, ny + .1), (nx + 1.3, ny + 1.2)], .24, "#E3A24A"); poly(c, [(nx - .05, ny - .05), (nx + .26, ny + .06), (nx + .06, ny + .26)], "#2B1A20")
            enamel(c, w["ours"], 4.0, 2.9 + y0, 1.0, e) if q < .01 else None; perch(c, 4.2, -1.9 + y0 * .3, 4.4, .06 * sin(1.7 * s), k=1.2, top=5 if q > .01 else 2.4); bird(c, 4.2, -1.8 + y0 * .3, 1.5, "plum" if q < .01 else "moss", s, -1)
            if q > .01: bubble(c, 3.6, 2.35, w["which"].w * .72 + 1.0, 1.6, (3.35, .75), q) ; w["which"].draw(c, 3.6, 2.35, .72, q)
        f1, f2 = pop(s, self.ref, .5), pop(s, self.prov, .5); out = ease(self.ask - .6, self.ask - .1, s)
        if f1 > .01 and out < .99:
            low = -4.5 * (1 - ease(self.ref - .4, self.ref + .1, s)) - 4.5 * out; perch(c, .2, -3.0 + low, 8.0, .02 * sin(1.6 * s), k=1.1, top=-3 + low)
            for d, who, fc in ((-2.9, "cream", 1), (-.9, "coral", 1), (1.2, "plum", -1), (3.2, "moss", -1)): bird(c, .2 + d, -2.92 + low, .78, who, s + d, fc, v=int(9 + d))
            L = []
            for k, f, t1, X, Y, d, col in (("no", f1, self.ref, -2.5, 2.35, -1, "#F6C9A8"), ("yes", f2, self.prov, 2.0, .45, 1, "#D6E0B0")):
                if f > .01: h = s - self.prov - .25; hit = .35 * np.exp(-2.2 * h) * sin(9 * h) if h > 0 else 0; L.append((k, X, Y, 7 * (1 - min(1, f)) + 7 * out, .12 * (d * .07 + swing(s, [(t1 + .3, -d * .05)]) + .05 * sin(2.4 * s + d) + hit * d), col))
            for ropes in (True, False):
                for k, X, Y, up, a, col in L:
                    W = w[k]; b = W.w * .86 + 1.0; c.save(); c.translate(X, 5.5 + up); c.rotate(a); c.translate(-X, -5.5)
                    if ropes: [line(c, [(X + u * 2.6, 6), (X + u * 2.9, Y + .7)], .07, "#5A3A22") for u in (-1, 1)]
                    else: box(c, X + .1, Y - .13, b, 1.55, .16, SHADOW, .5); box(c, X, Y, b, 1.55, .16, col, 1, "#5A3A22", .09); W.draw(c, X, Y, .86)
                    c.restore()
        self.tag(c)
    def film(self, c, s): self.cuts(c, s, (0, self.whole), (self.c, self.signs))
