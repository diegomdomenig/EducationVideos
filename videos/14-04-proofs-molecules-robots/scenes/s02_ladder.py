"""14.4, scene 2: the ladder in the willow, six rungs from announced to used."""
from kit import *

T = dict(a1=0.5, b1=25.0, c1=32.8)
END = 45.0
MUSIC = [(0, .4), (32, .3), (43, .5)]


class Ladder(Film):
    T, END, sid = T, END, "s02_ladder"
    TEXTS = {"alpha": ("AlphaFold", 64, "#3A2A20"), "src": ("Jumper et al. 2021, in Nature; Google DeepMind", 30, SOFT), "own": ("the order of the rungs is ours", 30, SOFT)}
    def cues(self): t = self.t; self.r = [t("a1", "claim", d=-.2), t("a1", "released", d=-.7), t("a1", "computer", d=-.5), t("a1", "other", d=-.2), t("a1", "experts", d=-.5), t("a1", "very", d=-.3)]; self.sk, self.up, self.fold, self.world = t("b1", "skip", d=-.2), t("b1", "whatever"), t("c1", "alpha"), t("c1", "people")
    def film(self, c, s):
        m, T, R = self.m, self.T, self.r; b, cc = T["b1"], T["c1"]
        keys = [(0, -1.4, .95, 1.62), (R[0] - .3, .12, .75, 1.28), (R[1] - .3, .12, RY[1] + .75, 1.28)] + [(R[i] - (.9 if i == 2 else .3), 1.2, RY[i] + .75, 1.0) for i in range(2, 6)] + [(b - .1, -.2, 6.35, .47), (cc - .1, -.15, RY[5] + 1.1, 1.02)]; x, y, z = path(s, *keys); z *= 1 + .012 * sin(.5 * s) + .012 * min(s, R[0]) * (1 - ease(R[0], R[0] + 1.4, s))
        far = ease(b - .1, b + 1.3, s) * (1 - ease(cc - .1, cc + 1.3, s)); sg = [ease(r, r + .35, s) * (1 - (i == 4) * ease(cc, cc + .6, s)) for i, r in enumerate(R)]
        with view(c, x, y, z):
            willow(m, c, s, x, y, z, self.w, sg, ease(self.up - .3, self.up + .2, s) * far, lerp(.85, 1.55, far), glint=[r + .4 for r in R])
            th = lambda i: .85 * self.during(s, R[i] - .1, (R[i + 1] if i < 5 else b)) * croak(s)
            early = 1 - ease(R[0] - .5, R[0] - .1, s); frog(c, -3.5, RY[0] + .02, .74, "plain", s, max(th(0), .3 * far * max(0, sin(2 * s)), .35 * early * max(0, sin(2.2 * s))), look=lerp(.5, .9 * sin(1.1 * s), early), up=.6 * early * (.5 + .5 * sin(.8 * s)))
            box(c, -3.55, RY[1] + .42, 1.5, .8, .08, "#B07B45"); q = ease(R[1] + .2, R[1] + 1.2, s); [poly(c, [(-3.55 + z_ * .75, RY[1] + .82), (-3.55, RY[1] + .82), (-3.55 + z_ * .75 * (1 - q), RY[1] + .82 + .5 * q), (-3.55 + z_ * (.75 + .55 * q), RY[1] + .82 + .35 * q)], "#C9935A") for z_ in (-1, 1)]; q > .02 and (c.save(), c.translate(-3.55, RY[1] + .85 + .75 * q), item(c, "proof", .62 * q, s), c.restore()); line(c, [(-3.55, RY[1] + .02), (-3.55, RY[1] + .82)], .08, "#D9584A")
            toad(c, -3.5, RY[2] + .02, .52, s, look=.8 * sin(1.7 * s), nod=max(0, sin(4 * s)) * self.during(s, R[2] + .8, R[3]))
            for j in range(3): X = -4.35 + .85 * j; frog(c, X, RY[3] + .02, .33, ("tiny", "robot", "medicine")[j], s, look=0, smile=1); tick(c, X, RY[3] + 1.35, .5, ease(R[3] + .5 + .35 * j, R[3] + .9 + .35 * j, s))
            for j, (X, w) in enumerate(((-4.2, 1), (-2.95, 3))): person(c, X, RY[4] + 1.22, .44, MATHS[w], s, look=.3 - .6 * j, nod=.5 * sin(2 * s + 2 * j))
            wake = ease(self.fold - .5, self.fold, s); frog(c, -.05, RY[5] + .06, .80, "old", s, 0, sleep=1 - wake, look=0);
            pr = ease(self.fold - .1, self.fold + .7, s); pr > .01 and (glow(c, -3.6, RY[5] + 1.95, 2.2, "#FFE3A0", .8 * pr), protein(c, -3.6, RY[5] + 2.0, .95 * pr, s))
            enamel(c, self.w["alpha"], -3.55, RY[5] + .42, .68, ease(self.fold - .1, self.fold + .3, s))
            u = clip((s - self.sk) / 1.0); y0 = RY[1] + (RY[3] - RY[1]) * u; far > .5 and frog(c, .0, y0 + 1.1 * sin(PI * u) * (u < 1), .70, "plain", s, .75 * croak(s) * ease(self.up, self.up + .3, s), jump=1 if 0 < u < 1 else 0, a=ease(b + .5, b + .9, s))
            for j, X in enumerate((-6.45, 4.6, 5.85)): w = ease(self.world + .25 * j, self.world + .25 * j + .4, s); person(c, X, RY[5] + 1.25 - .3 * (1 - w), .46, MATHS[2 * j], s, look=.2, a=w); protein(c, X, RY[5] + 2.45, .30 * w, s + j) if w > .02 else None
        rest = 1 - ease(self.fold, self.fold + .3, s); self.tag(c, "own", rest * ease(.3, .6, s)); self.tag(c, "ill", 1 - rest); self.src(c, "src", 1 - rest)
