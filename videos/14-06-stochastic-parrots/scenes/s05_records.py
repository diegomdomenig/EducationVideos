"""14.6, scene 5: missing records. Thirteen crates, eight empty labels, one of them Anthropic's."""
from kit import *

T = dict(a1=1.0, b1=9.5, c1=19.1)
END = 33.0
ESTIMATED = []
MUSIC = [(0, .35), (28, .45)]
ORDER = (1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1)          # which of the thirteen have at least one point; the places are ours


class Records(Film):
    T, END, sid = T, END, "s05_records"
    TEXTS = {"n": ("8 of 13", 92, INKED), "np": ("no points for their data", 44, INKED), "src": ("Foundation Model Transparency Index, December 2025", 30, SOFT), "an": ("Anthropic", 64, INKED), "env": ("environmental impact", 50, INKED), "e2": ("10 of 13 tell none of the", 46, "#7A5A48"), "e3": ("key facts, among them", 46, "#7A5A48"), "e4": ("Anthropic and Google", 46, "#7A5A48"),
             "tri": ("3 trillion tokens", 74, INKED), "dol": ("Dolma, 2024: documented and open", 40, "#7A5A48"), "s2": ("Soldaini et al. 2024, Allen Institute for AI and others", 30, SOFT), "held": ("held up well", 52, "#4F6F3A"),
             **{f"d{i}": (w, 40, INKED) for i, w in enumerate(("web pages", "code", "scientific papers", "books", "social media", "encyclopedias"))}}
    def cues(self):
        t = self.t; self.th = t("a1", "looked", d=-.3); self.eight = t("a1", "eight", d=-.2); self.no = t("a1", "no", d=-.2); self.b = t("b1", d=-.45); self.one = t("b1", "models", d=-.4); self.words2 = t("b1", "kind"); self.eye = t("b1", "keep", d=-.3)
        self.c = t("c1", d=-.45); self.put = t("c1", "put", d=-.5); self.from_ = t("c1", "wrote", d=-.2); self.gave = t("c1", "gave", d=-.2); self.can = t("c1", "so", d=-.5); self.usual = t("c1", "usually", d=-.2)
    def crates(self, c, s):
        """From the floor: crates stacked up into the palms."""
        m = self.m; house(m, c, s, 1.06 + .004 * s, 0, .1, .10, day=.6, cam="low"); f = clip((s - self.eight) / 2.6) * 13; w = self.w; out = ease(self.no, self.no + .4, s); z, y = path(s, (0, 1.0, .0), (self.th, 1.0, 0))
        spots = [(-5.4 + 1.8 * i, -2.55) for i in range(7)] + [(-4.5 + 1.8 * i, -.75) for i in range(6)]
        for i, (X, Y) in enumerate(spots):
            e = pop(s, .15 + .09 * i, .35); u = clip(f - i); on = u * (1 - ORDER[i]); e > .02 and crate(c, X, Y + 3 * (1 - min(1, e)), .86, ORDER[i], 1, clip(1.3 - abs(f - i - .5)) * (0 < f < 13), i)
            if on > .5: box(c, X, Y, 1.25 * .86, .78 * .86, .05, None, 1, "#E89A3C", .08)
        for i in range(5): q = (s * .22 + .2 * i) % 1; page(c, -6 + 3 * i + .5 * sin(s + i), 4.4 - 4.5 * q, .55, .72, .6 * sin(1.6 * s + 2 * i), 1 - ease(.8, 1, q), i, "#FFF6DF", False)
        out > .01 and (board(c, 0, 2.25, 8.6, 2.5, out), w["n"].draw(c, 0, 2.72, 1, out), w["np"].draw(c, 0, 1.68, 1, out))
        front(m, c, s, .7, which=(6, 7)); self.src(c, "src", ease(self.th, self.th + .4, s))
    def mine(self, c, s):
        """One of the eight, and the parrot beside it, which looks at us with one eye, then with the other."""
        m, t0 = self.m, self.b; z, x, y = path(s, (t0 - .5, 1.0, 0, 0), (self.eye - .4, 1.7, 2.9, .9), d=1.8); house(m, c, s, 1.5 * (1 + .4 * (z - 1)), .6, .2, .16, day=.62, cam="low")
        with view(c, x, y, z):
            crate(c, -2.6, -1.65, 2.9, 0, 1, .25 + .2 * sin(2 * s), 3); w = self.w; e = ease(t0 + .55, t0 + .9, s); box(c, -2.6, 1.55 - .95, 0, 0, .1); enamel(c, w["an"], -2.6, -.05, .85, e) if False else (w["an"].draw(c, -2.6, -1.65, .98, e, room=3.3))
            q = self.during(s, t0 + 1.7, self.eye - .2)
            if q > .01: board(c, -2.55, 1.65, 8.6, 4.1, q); w["env"].draw(c, -2.55, 3.05, 1, q); [w[k].draw(c, -2.55, 2.05 - .86 * i, 1, q) for i, k in enumerate(("e2", "e3", "e4"))]
            perch(c, 3.6, -2.6, 5.4, .012 * sin(1.2 * s), k=1.3, top=4.8); f = 1. if s < self.eye + .3 else -1. if s < self.eye + 1.1 else 0.
            grey(c, 3.5, -2.48, 1.55, s, -1. if s < self.words2 else f, .30 * abs(sin(9 * s)) * self.during(s, self.one, self.one + 1.6), look=(-.6, -.1) if s < self.words2 else (0, 0), nod=.10 * self.during(s, self.eye, self.eye + .7) - .10 * self.during(s, self.eye + 1., self.eye + 1.6), wide=.6 * ease(self.words2, self.words2 + .4, s))
        self.src(c, "src", q)
    def dolma(self, c, s):
        m, t0, w = self.m, self.c, self.w; house(m, c, s, 1.08 + .004 * (s - t0), .1, 0, .10, day=.65, cam="low"); f = ease(t0 + 1.0, t0 + 2.1, s); out = ease(self.can - .1, self.can + .5, s)
        if out < 1:
            X, Y, wg, l, u = fly(s, t0 + .2, t0 + 1.2, (9, 2.5), (4.9, -1.9), .6); o = 9 * out; perch(c, 4.6 + o, -2.0, 4.0, nudge(s, t0 + 1.2, .08), k=1.2, top=4.8); bird(c, X + o, Y, 1.75, "moss", s, -1, wing=wg, lift=l, turn=u, beak=.2 * f)
            if f > .01:                                             # a card that unrolls and unrolls
                x0 = -2.4 - o; h = 6.55 * f; rect(c, x0 + .1, 3.6 - h / 2 - .1, 8.0, h, SHADOW, .4); fade(c, x0, 3.6 - h / 2, 8.0, h, [(0, "#FFFBEE", 1), (1, "#F3E2BE", 1)]); c.save(); c.rectangle(x0 - 4, 3.6 - h, 8.0, h); c.clip()
                w["tri"].draw(c, x0, 2.85, .95); w["dol"].draw(c, x0, 1.95, .92, 1, room=7.5); line(c, [(x0 - 3.6, 1.45), (x0 + 3.6, 1.45)], .04, "#C9A778"); g = clip((s - self.from_ + .2) / 1.7) * 6
                for i in range(6): e = clip(g - i); Y_ = .90 - .66 * i; box(c, x0 - 3.2, Y_, .42, .42, .08, "#FFFFFF", 1, "#8A7A66", .04); w[f"d{i}"].draw(c, x0 - 2.6, Y_, 1, ease(t0 + 1.2 + .18 * i, t0 + 1.6 + .18 * i, s), left=True); tick(c, x0 - 3.2, Y_ + .05, .42, e)
                c.restore(); g2 = cairo.LinearGradient(0, 3.6 - h + .22, 0, 3.6 - h - .28); [g2.add_color_stop_rgba(p, *rgb(k), 1) for p, k in ((0, "#C9A778"), (.4, "#FFF6E0"), (1, "#8A6A44"))]; c.set_source(g2); rounded(c, x0, 3.6 - h, 8.3, .5, .25); c.fill()
            self.src(c, "s2", f * (1 - out))
        if out > 0:                                                 # the perch comes to rest, far down on the left
            a = swing(s, [(self.can - .6, tilt(-1)), (self.usual, tilt(2.6) - tilt(-1))]); y0 = -5 * (1 - out)
            perch(c, 0, .3 - y0, 10.0, a, k=1.45, top=5)
            for d, who, t1 in ((-4.2, "plum", self.usual - .7), (-2.9, "cream", self.usual - .5), (-1.6, "coral", self.usual - .3), (3.6, "moss", 0)):
                if s > t1: X, Y = on_bar(0, .3 - y0, a, d); X, Y, wg, l, u = fly(s, t1, t1 + .8, (-9, 3), (X, Y + .09), .8); bird(c, X, Y, 1.05, who, s, 1 if d < 0 else -1, wing=wg, lift=l, turn=u)
            hang(c, 0, .3 - y0, w["p2"], a, 1.35); e = ease(self.usual + .5, self.usual + .9, s); e > .01 and (board(c, 0, -2.35 - 2 * (1 - e), 6.4, 1.9, e), w["ours"].draw(c, 0, -1.85 - 2 * (1 - e), 1, e), w["held"].draw(c, 0, -2.70 - 2 * (1 - e), 1, e))
        front(m, c, s, .7, which=(6, 7))
    def film(self, c, s): self.cuts(c, s, (0, self.crates), (self.b, self.mine), (self.c, self.dolma)); self.tag(c, a=1 if s < self.th or self.eye < s < self.put or s > self.can + .4 else 0)
