"""13.1, scene 4: eight paintings, eight labels, and a wall of sixty-four lamps."""
from kit import *

T = dict(a1=0.4, b1=13.3, c1=27.4, d1=39.5)
END = 59.7
MUSIC = [(0, .3), (10, .5), (26, .3), (37, .7), (40, .3), (51, 1.)]
CAPS = [Word(s, 40, "#3A2430", "SEMIBOLD") for s in ("our dog, asleep", "red armchair", "cat on a chair", "do not sit here", "first snow!", "waiting for the ball", "fox by the shed", "winter visitor", "holiday 2019", "the old harbour", "lighthouse at night", "IMG_2041", "fresh oranges", "still life", "rain again", "yellow umbrella")]
BIG = Word("400 million pictures, each with its text", 62, CREAM); SRC = small("Radford et al. 2021, CLIP"); ONE = [Word(s, 54, CREAM) for s in ("one arrow for every painting", "one arrow for every label", "a score for every pair", "one network for the paintings")]
ORDER = (4, 2, 7, 0, 6, 3, 1, 5); ANG = U[200:208, 0] * 2 * PI; ANL = U[210:218, 1] * 2 * PI; TX = lambda i: -5.95 + 1.70 * i


def sign(c, i, x, y, k=1., a=1., turn=0.):
    """The label of painting i with its two engraved signs."""
    if a > .01:
        with at(c, x, y, k, turn): box(c, .03, -.05, 1.42, .72, .07, "#000000", .4 * a); box(c, 0, 0, 1.42, .72, .07, BRASS, a, "#7C5A24", .03); [icon(c, s, -.33 + .66 * j, 0, .60, a=a) for j, s in enumerate(SIGNS[i])]


class Wall(Film):
    T, END, sid = T, END, "s04_wall"
    def web(self, m, c, t):
        """Pictures from the web, more and more of them, each with its bit of text."""
        k = self.k; e = ease(0, 1, clip(t / 7.2)); z = np.exp(lerp(np.log(1.25), np.log(.27), e)) * (1 - .02 * max(0, t - 7.2)); hall(m, c, t, dim=.5, win=False); w, h = 3.0, 3.15; n, r = int(7.2 / z / w) + 2, int(4.1 / z / h) + 2
        with cam(c, .22 * t, .10 * t, z):
            for i in range(-n, n + 2):
                for j in range(-r, r + 2):
                    q = U[(37 * i + 101 * j) % 600]; p = int(8 * q[0]); x, y = i * w + (.5 * w if j % 2 else 0), j * h
                    if abs(x - .22 * t) > 7.2 / z + 1.6 or abs(y - .1 * t) > 4.1 / z + 1.7: continue
                    a = clip(3 * (t + .5 - .12 * np.hypot(i, j))) if t < 2 else 1; rect(c, x + .06, y - .10, 2.8, 2.95, "#000000", .35 * a); rect(c, x, y, 2.8, 2.95, CREAM, a); s = 1 + .9 * q[1]; W, H = 2.6, 2.05; c.save(); c.rectangle(x - W / 2, y + .37 - H / 2, W, H); c.clip(); c.translate(x + (s - 1) * 1.0 * (q[2] - .5), y + .37 + (s - 1) * (q[3] - .5)); c.scale(-1 if q[4] < .5 else 1, 1); image(c, p, 0, 0, 2.7 * s, a, big_=z > .7); rect(c, 0, 0, 5, 5, ("#FFB060", "#5070B0", "#A060A0", "#50A080")[int(4 * q[5])], .16 * a); c.restore()
                    CAPS[2 * p + (q[4] > .5)].draw(c, x, y - 1.03, 1, a, room=2.5)
        plate(c, BIG, 0, -2.55, k(t, "a1", "400", s=.7), .82); note(c, SRC, 1, k(t, "a1", "2021"))
    def off(self, m, c, t):
        """The gallery's eight paintings. The labels come off the wall."""
        u = t - self.t("a1", "play"); t0 = self.t("b1", "labels")
        with cam(c, 0, 0, 1 + .012 * u):
            hall(m, c, t, dim=.1, wx=9)
            for i in range(8):
                x, y = -4.95 + 3.3 * (i % 4), 2.15 - 3.32 * (i // 4); framed(c, i, x, y, 1.95, t=t, lamp=False); f = max(0., t - t0 - .13 * ((3 * i) % 8)); fl = -3.55 + .25 * U[i, 3]; y1 = y - 1.56; d = min(4.5 * f * f, y1 - fl); r = d / max(y1 - fl, .1); brass(c, NAME[i], x + .3 * (U[i, 4] - .5) * r, y1 - d, .90, 1, (U[i, 5] - .5) * .9 * r, wide=3.45)
        note(c, ILL, -1)
    def arrows(self, m, c, t):
        """One arrow under every painting, one arrow over every label; then every painting is held against every label."""
        k = self.k; a, b = self.t("b1", "gathers"), self.t("b1", "same") - .4; s0 = self.t("b1", "score"); sc = k(t, "b1", "score"); hall(m, c, t, dim=.35, win=False); cur = clip((t - s0) / 4.6) * 8
        for i in range(8):
            x = TX(i); u = ease(a + .16 * i, a + .16 * i + .7, t); v = ease(b + .16 * i, b + .16 * i + .7, t); on = sc * clip(1 - abs(cur - i - .5) / .9); L = ORDER[i]
            if on > .01:
                for j in range(8): X = TX(j); q = .15 + .75 * U[8 * i + j, 2]; line(c, [(x, .55), (X, -.72)], .05, "#FFD98A", on * q); glass(c, (x + X) / 2 * .55 + X * .45, -.40, .62, .42, q, 0, on)
            framed(c, i, x, 2.55 + .03 * sin(1.3 * t + i), 1.30, lamp=False, dark=.45 * sc * (1 - on)); sign(c, L, x, -2.55 + .03 * sin(1.2 * t + 2 * i), 1.10)
            if 0 < u < 1:
                for j in range(10): q = U[20 * i + j]; e = clip(u * 1.6 - .06 * j); disc(c, lerp(x + (q[0] - .5) * 1.2, x, e), lerp(2.55 + (q[1] - .5) * 1.2, 1.05, e), .06, CREAM, 1 - e * .4)
            for w, y, an, y0 in ((u, 1.02, ANG[i], 1.02), (v, -1.35, ANL[i], -1.35)):
                if w > .02: disc(c, x, y, .60 * w, NIGHT, .72); r = .47 * w; an += .10 * sin(1.2 * t + i) + 2 * (1 - w); arrow(c, x - r * np.cos(an), y - r * sin(an), 2 * r, an, .085)
        plate(c, ONE[3], 0, -.15, ease(0, .4, t - self.t("b1", "network")) * (1 - ease(a - .7, a - .3, t))); plate(c, ONE[0], 0, -.15, ease(a - .3, a + .2, t) * (1 - ease(b - .5, b - .1, t))); plate(c, ONE[1], 0, -.15, ease(b - .1, b + .3, t) * (1 - ease(s0 - .4, s0, t))); note(c, ILL, -1)
    def lamps(self, m, c, t):
        come = 8.2 * clip((t - self.T["c1"] + .2) / 2.6)
        with cam(c, 0, 0, 1 - .012 * (1 - np.cos(.5 * (t - self.T["c1"])))): wall64(m, c, t, 0, come)
        note(c, ILL, 1)
    def lit(self, m, c, t):
        k = self.k; r0, c0, p0 = self.t("d1", "along"), self.t("d1", "column"), self.t("d1", "pulled"); fr = clip((t - self.t("d1", "diagonal") + .2) / 1.4) * (1 - ease(p0, p0 + 1, t)); R = ease(r0 - .2, r0 + .2, t) * (1 - ease(c0 - .5, c0 - .2, t)); K = ease(c0 - .35, c0 - .05, t) * (1 - ease(p0 - .5, p0 - .1, t)); u = clip((t - p0) / 7.6); st = 600 * u ** 2.6; back = ease(p0 + .4, p0 + 5, t); z = lerp(1, .735, back) + .03 * ease(p0 + 5, self.END, t)
        with cam(c, 0, lerp(0, -.35, back), z):
            wall64(m, c, t, st, 8.2, (int(clip(5.2 * (t - r0), 0, 7)), R) if R > .01 else None, (int(clip(5.2 * (t - c0 + .2), 0, 7)), K) if K > .01 else None, fr, win=clip(back * 6)); back > .01 and attendant(c, -8.0, -5.0, 1.02, t, .8, 0)
        note(c, ILL, 1)
    def shots(self): return [(0, "cut", self.web), (self.t("a1", "play", d=-.3), "up", self.off), (self.t("b1", "1", d=-.3), "left", self.arrows), (self.T["c1"] - .4, "fade", self.lamps), (self.T["d1"] - .1, "cut", self.lit)]
