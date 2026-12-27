"""14.6, scene 7: the fourth claim comes apart into two, one about us and one about the machine."""
from kit import *

T = dict(a1=1.0, b1=9.0, c1=24.0)
END = 38.6
ESTIMATED = []
MUSIC = [(0, .35), (36, .5)]
YP = -.9


class TwoCards(Film):
    T, END, sid = T, END, "s07_twocards"
    TEXTS = {"split": ("split by us", 34, "#5A2E1E"), "d0": ("03-07", 66, "#C2352F"), "d1": ("15-06", 66, "#C2352F"), "d2": ("01-01", 66, "#C2352F"), "q67": ("67%: more than that", 40, INKED), "q33": ("33%: lowest mark", 40, INKED), "mid": ("middle mark: 16 of 100", 46, "#8A4A34"), "one": ("1", 40, INKED), "hund": ("100", 40, INKED), "ask": ("Does ChatGPT have experiences?", 46, INKED), "s1": ("Colombatto & Fleming 2024; 300 US adults, July 2023", 30, SOFT), "s0": ("the three birthdays of 6.7", 32, SOFT),
             "h1": ("“… haphazardly stitching together", 52, INKED), "h2": ("sequences of linguistic forms …", 52, INKED), "h3": ("according to probabilistic information", 48, INKED), "h4": ("about how they combine, but", 48, INKED), "h5": ("without any reference to meaning”", 52, INKED), "sp": ("Bender et al. 2021, p. 617", 32, SOFT)}
    def cues(self):
        t = self.t; self.sp = t("a1", "split", d=-.3); self.us = t("a1", "us", d=-.3); self.mc = t("a1", "machine", d=-.4); self.link = t("a1", "though", d=-.2); self.b = t("b1", d=-.45); self.bd = t("b1", "three", d=-.4); self.sv = t("b1", "and", d=-.5); self.two = t("b1", "two", d=-.2); self.low = t("b1", "gave", 2, d=-.4)
        self.c = t("c1", d=-.45); self.hap = t("c1", "haphazardly", d=-.4); self.prob = t("c1", "going", d=-.2); self.wo = t("c1", "without", d=-.3); self.q = t("c1", "what", d=-.5); self.side = t("c1", "side", d=.3)
    def lowest(self, c, s):
        """The lowest perch, close to us."""
        m = self.m; z, x, y = path(s, (0, 1.0, 0, 0), (self.link, 1.06, 0, 0)); house(m, c, s, 1.45 * z, 0, -.2, .08, day=.82); f = ease(self.sp, self.sp + 1.0, s); w = self.w
        a = swing(s, [(.4, 0)]) + nudge(s, .2, .10) + nudge(s, self.sp, .06)
        with view(c, x, y, z):
            if f < .02: perch(c, 0, YP, 8.6, a, k=1.5, top=5, word=w["p4"], drop=.85)
            else:
                b1 = nudge(s, self.sp + .5, .10); b2 = nudge(s, self.sp + .6, -.10); (lx, ly), (rx, ry) = pair(c, 0, YP, 6.6, 5.2, b1, b2, 5, None, None, 1.4, 0, f, high=2.6)
                for (X, Y), k, t0, b in (((lx, ly), "p4a", self.us, b1), ((rx, ry), "p4b", self.mc, b2)): e = ease(t0, t0 + .35, s); hang(c, X, Y, w[k], b, 1.45, 0, e, .85)
            Yl = 1.35 if f < .02 else 1.35 - .15 * f; g = f * 3.3                                      # the thick card comes apart, and a thread still joins the halves
            if f < 1.01:
                for d in (-1, 1):
                    with at(c, d * g, Yl - .5 * f * 0 + .05 * sin(1.3 * s + d), 1.05, .02 * d * sin(s) + d * .05 * f): c.save(); c.rectangle(*((-3, -2, 3.0, 4) if d < 0 else (0, -2, 3, 4))) if f < .98 or True else None; c.clip(); letter(c, 0, 0, 1.55 if f < .02 else 1.55, 0, 1); c.restore()
                f > .05 and line(c, [(lerp(-g, g, u), Yl - .75 - .35 * sin(PI * u) * f + .04 * sin(5 * u + 3 * s)) for u in np.linspace(0, 1, 24)], .06, "#C96A4E")
            X, Y, wg, l, u = fly(s, self.sp - 1.0, self.sp - .1, (9, 4), (2.9, .4), .4); s > self.sp - 1.0 and bird(c, X + 7 * ease(self.sp + .8, self.sp + 1.9, s), Y + 2.5 * ease(self.sp + .8, self.sp + 1.9, s) + .1, .95, "coral", s, -1 if s < self.sp + .8 else 1, wing=.5 + .45 * sin(16 * s), lift=1)
        self.plate(c, "ours", 0, -9, 0); e = ease(self.sp + .9, self.sp + 1.3, s); e > .01 and sign(c, [w["split"]], 0, 1.75, 1, e, s); front(m, c, s, .7, which=(6, 7)); self.tag(c)
    def about_us(self, c, s):
        m, t0, w = self.m, self.b, self.w; house(m, c, s, 1.4 + .004 * (s - t0), -.4, 0, .22, day=.85); sv = ease(self.sv, self.sv + .4, s)
        if sv < 1:                                                  # three wrong birthdays, one as neat as the next
            a = swing(s, [(t0 + .6, tilt(1)), (self.bd + .6, tilt(2) - tilt(1))]); perch(c, 0, 2.0, 11.5, a * .6, k=1.4, top=5); X, Y = on_bar(0, 2.0, a * .6, -4.6); bird(c, X, Y + .09, .85, "cream", s, 1); X, Y = on_bar(0, 2.0, a * .6, 4.9); bird(c, X, Y + .09, .75, "plum", s, -1)
            for i in range(3): e = pop(s, t0 + 1.0 + .5 * i, .4); X = -4.35 + 4.35 * i; e > .02 and (line(c, [(X, 2.0), (X, 1.0)], .04, "#5A3A22"), board(c, X, -.55, 4.0 * min(1, e), 3.0 * min(1, e), 1, .02 * sin(1.2 * s + i)), w[f"d{i}"].draw(c, X, -.35, min(1, e), 1, room=3.5), line(c, [(X - 1.4, -1.1), (X + 1.4, -1.1)], .05, "#C9A778"))
            self.src(c, "s0", 1 - sv)
        if sv > .01:
            y0 = -7.5 * (1 - sv); board(c, 0, .35 + y0, 12.9, 6.5); w["ask"].draw(c, 0, 3.02 + y0); n = 300; f = clip((s - self.sv - .4) / 1.4) * n; g = ease(self.two, self.two + .8, s)
            for i in range(min(n, int(f))):                          # 300 people: 99 on the lowest mark, 201 above it
                low = i % 100 < 33; j = (i // 100) * 33 + i % 100 if low else (i // 100) * 67 + i % 100 - 33; cx, cy = ((-5.35 + .235 * (j % 11), 1.85 - .235 * (j // 11)) if low else (-1.55 + .235 * (j % 30), 1.85 - .235 * (j // 30) * 1.0)); mx = -5.6 + .39 * (i % 30) + 0; my = 1.85 - .235 * (i // 30); disc(c, lerp(mx, cx, g), lerp(my, cy, g) + y0, .092, mix("#8A7A66", "#B9AA96" if low else "#C9785A", g))
            w["q33"].draw(c, -4.15, -.62 + y0, .78, g); w["q67"].draw(c, 1.85, -.05 + y0, .92, g); e = ease(self.low, self.low + .5, s)
            line(c, [(-5.4, -1.95 + y0), (5.4, -1.95 + y0)], .08, "#8A7A66", 1); w["one"].draw(c, -5.4, -2.42 + y0, 1, 1); w["hund"].draw(c, 5.4, -2.42 + y0, 1, 1); X = -5.4 + 10.8 * 15 / 99 * ease(self.low + .2, self.low + 1.0, s); e > .01 and (arrow(c, (X, -1.05 + y0), (X, -1.85 + y0), .12, "#8A4A34", e), w["mid"].draw(c, X + .5, -1.42 + y0, .9, e, left=True)); self.src(c, "s1", sv)
    def machine(self, c, s):
        m, t0, w = self.m, self.c, self.w; z = 1 + .006 * (s - t0); house(m, c, s, 1.45 * z, .5, -.1, .12, day=.88); up = ease(self.hap - .2, self.hap + .4, s) * (1 - ease(self.q - .1, self.q + .4, s)); r = restless(s - t0 - .5, .11) * ease(t0 + .8, t0 + 1.6, s)
        perch(c, 0, -1.2, 9.6, r, k=1.5, top=5); X, Y, wg, l, u = fly(s, t0 - .1, t0 + .8, (8, 4), (.2, -1.1), .5); X2, Y2 = on_bar(0, -1.2, r, .2); X, Y = (X, Y) if l else (X2, Y2 + .09); grey(c, X, Y, 1.35, s, 0 if s > self.q + .6 else 1, .45 * abs(sin(9 * s)) * self.during(s, self.hap, self.prob), look=(.2, .2), wing=wg, lift=l, turn=.4 * r + u, wide=.6 * ease(self.q + .6, self.q + 1, s)); 
        for i in range(26):                                          # snippets of paper blow through the leaves
            q = U[520 + i]; P_ = 5 + 3 * q[0]; f = ((s + 9 * q[1]) % P_) / P_; x = -8.5 + 17 * f; y = -3.4 + 6.8 * q[2] + .6 * sin(5 * f + 6 * q[3]); page(c, x, y, .85, .34, .5 * sin(2.2 * s + 6 * q[4]), .95 * (1 - .55 * up), i, "#FFF6DF", True)
        hang(c, 0, -1.2, w["p4b"], r, 1.45, 0, 1 - up, .95)
        if up > .01:
            board(c, 0, .55 + 7 * (1 - up), 12.7, 5.9, 1); y0 = 7 * (1 - up); Ys = (2.75, 1.85, .75, -.10, -1.40); on = (self.hap - .1, self.hap + .3, self.prob, self.prob + .5, self.wo)
            for k, Y, t1, hl in zip(("h1", "h2", "h3", "h4", "h5"), Ys, on, (1, 0, 0, 0, 1)):
                e = ease(t1, t1 + .4, s); W = w[k]; hl and e > .1 and box(c, 0, Y - .05 + y0, (W.w + .5) * e, .85, .15, "#EFD9A0", 1); W.draw(c, 0, Y + y0, 1, .28 + .72 * e)
            self.src(c, "sp", up)
        if s > self.q:                                               # birds wait on both sides, with the backs of their cards towards us
            for i, (x, y, who, d) in enumerate(((-5.3, -2.0, "moss", 1), (-5.5, 1.4, "plum", 1), (5.3, -2.0, "cream", -1), (5.5, 1.4, "coral", -1))):
                e = ease(self.side - .6 + .25 * i, self.side + .1 + .25 * i, s); X = x - d * 4 * (1 - e); perch(c, X, y, 2.6, .03 * sin(1.3 * s + i), k=.9, top=5); bird(c, X - .15 * d, y + .08, 1.15, who, s, d, hold=lambda cc: card(cc, .1 * d, .05, .95, .85, back=True))
        front(m, c, s, .75, which=(6, 7)); self.tag(c, a=1 - up)
    def film(self, c, s): self.cuts(c, s, (0, self.lowest), (self.b, self.about_us), (self.c, self.machine))
