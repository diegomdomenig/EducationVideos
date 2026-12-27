"""14.4, scene 7: the cymbals. The leaf is true for every row, and it isn't what I meant."""
from kit import *

T = dict(a1=0.5, b1=5.8, c1=25.3, d1=33.6, e1=47.2)
END = 59.1
MUSIC = [(0, .4), (20.5, .15), (25, .4), (49, .55)]
ROW = (3, 5, 1, 4, 2)                 # sizes, the front of the row first (experiments/empty_log.py goes through all rows of up to six frogs)
NEW = ((2, 4, 4, 1, 5), (5, 4, 3, 2, 1), (1, 3, 2), (4, 1, 5, 5, 2, 3), (2, 2, 1, 5))
LOGY, LX0 = -2.02, -4.9


class Leaf(Film):
    T, END, sid = T, END, "s07_leaf"
    TEXTS = {"l0": ("When the machine has finished,", 50, "#2E3A1C"), "l1": ("no frog on the log has", 50, "#2E3A1C"), "l2": ("a bigger one in front of it.", 50, "#2E3A1C"), "g0": ("And every frog that was there before", 46, "#FFF3A6"), "g1": ("is still on the log.", 46, "#FFF3A6"), "front": ("front", 38, "#3A2A20"), "job": ("a little job", 60, CREAM), "every": ("true for every row", 64, "#3A2A20"), "what": ("What would you add?", 72, CREAM), "same": ("the same toad", 56, CREAM)}
    def cues(self):
        t = self.t; b, cc, d, e = (self.T[q] for q in ("b1", "c1", "d1", "e1")); self.k = dict(machine=t("b1", "machine", d=-.3), small=t("b1", "smallest", d=-.2), leaf=t("b1", "leaf", d=-1.0), write=t("b1", "leaf", d=-.2), see=t("b1", "see", d=-.3), bang=b + 15.3 + 1.7, along=t("c1", "goes", d=-.3), ticks=t("c1", "ticks", d=-.1), which=t("d1", "whichever", d=-.2), true=t("d1", "true", d=-.2), meant=t("d1", "just", d=-.3), what=t("d1", "what", 2, d=-.2), add=e + .2, still=t("e1", "still", d=-.3), no=t("e1", "no", d=-.1), same=t("e1", "same", d=-.2), better=t("e1", "leaf", d=-.2))
        w = self.k["which"] + .2; self.bangs = [self.k["bang"]] + [w + .15 + .86 * i + .55 for i in range(len(NEW))]
    def cymbals(self, c, s):
        """The sorting machine: a wooden box behind the log, two brass plates on arms."""
        near = min(((s - b) for b in self.bangs), key=abs); shut = 0.
        for b in self.bangs: d = s - b; lead = .9 if b == self.bangs[0] else .35; shut = max(shut, ease(-.12, 0, d) if d < 0 else 1 - ease(.10, .7, d)); shut = shut - .35 * ease(-lead, -.15, d) * (d < -.12) if d < 0 and shut < .01 else shut
        gap = lerp(1.55, .13, shut) if shut >= 0 else 1.55 - .9 * shut; shake = .06 * sin(60 * s) * (0 < near < .5); x, y = -.9, -.25
        box(c, x, -1.55, 2.6, 1.5, .10, "#7A4A2A"); box(c, x, -.80, 2.9, .22, .06, "#A86E42"); [disc(c, x + q, -1.45, .13, ("#C4683C", "#E9C46A", "#7F9A62")[i]) for i, q in enumerate((-.6, 0, .6))]
        for z in (-1, 1): X = x + z * gap + shake; line(c, [(x + z * .5, -.8), (x + z * (gap + .75), -.35), (X + z * .22, y + .35)], .16, "#6E5634"); c.save(); c.translate(X, y + .35); c.rotate(-z * .12); c.scale(.24, 1); disc(c, 0, 0, 1.06, "#8E6420"); disc(c, z * -.12, 0, 1.0, "#E3B04C"); disc(c, z * -.2, .05, .72, "#EFC66A"); disc(c, z * -.3, .05, .30, "#C58F34"); c.restore()
        for b in self.bangs:
            d = s - b; big_ = b == self.bangs[0]
            if 0 <= d < .55: p = 1 - d / .55; glow(c, x, y + .35, 5.0 if big_ else 2.8, "#FFF6CC", p); [line(c, [(x + (.9 + 2.4 * d) * cos(u), y + .35 + (.9 + 2.4 * d) * sin(u)), (x + (1.6 + (6 if big_ else 3) * d) * cos(u), y + .35 + (1.6 + (6 if big_ else 3) * d) * sin(u))], .12, "#FFF6CC", p) for u in np.linspace(0, 2 * PI, 17)[:-1] + .1]
    def frogs(self, c, s, row, come, bang, seed=0):
        """They hop onto the log from the front, and at the bang they leave for the pond."""
        X = LX0
        for i, z in enumerate(row):
            k = .20 + .105 * z; X += 1.02 * k + .12; x = X; X += 1.02 * k + .12; u = clip((s - come - .16 * i) / .45); f = s - bang - .05 * U[30 + i + seed, 0]
            if u <= 0: continue
            y0 = LOGY + .02 + 1.2 * sin(PI * u) * (u < 1) + 2.2 * (1 - u)
            if f < 0: frog(c, x, y0, k, "plain", s + i, .3 * max(0, sin(2 * s + i)), jump=1 if u < 1 else 0, up=.9 * ease(bang - 1.2, bang - .8, s), look=.6 * ease(bang - 1.2, bang - .8, s) * np.sign(-.9 - x))
            else:
                y = y0 + 6.2 * f - 9.0 * f * f; hit = -.25 + .5 * U[60 + i + seed, 1]
                if y > hit or f < .4: frog(c, x + 1.1 * f * (U[60 + i + seed, 0] - .5), y, k * (1 - .15 * f), "plain", s, jump=1, gasp=1)
                else: splash(c, x, hit, f - .60, .8)
    def log(self, c): line(c, [(-5.5, LOGY - .32), (3.5, LOGY - .32)], .64, "#5A3A26"); line(c, [(-5.5, LOGY - .24), (3.5, LOGY - .24)], .46, "#8A5F3C"); line(c, [(-5.4, LOGY - .12), (3.4, LOGY - .12)], .08, "#B98A58"); disc(c, 3.62, LOGY - .30, .32, "#D9B07A"); disc(c, 3.62, LOGY - .30, .19, "#B98A58"); disc(c, 3.62, LOGY - .30, .09, "#D9B07A"); [line(c, [(x, LOGY - .4), (x + .5, LOGY - .42)], .04, "#5A3A26") for x in (-4.6, -3, -1.2, .8, 2.3)]
    def film(self, c, s):
        m, T, k = self.m, self.T, self.k; b, cc, d, e = T["b1"], T["c1"], T["d1"], T["e1"]; bang = k["bang"]
        x, y, z = path(s, (0, 3.6, -1.1, 1.45), (b - .3, -.4, -.55, 1.12), (k["leaf"], 0, 0, 1.0), (k["see"], -.6, -.7, 1.08), (bang + 1.6, 0, 0, 1.0), (k["along"] + .4, -.3, -.2, 1.05), (k["ticks"] - .7, 0, .25, 1.06), (k["which"] - .4, 0, 0, 1.0), (k["meant"], .3, .8, 1.14), (k["what"] - .1, 0, 0, 1.0), (k["no"] - .7, .5, .1, 1.06), (k["better"], 0, .4, 1.08)); q = max(0, 1 - (s - bang) / .5) if s > bang else 0; x += .10 * q * sin(70 * s); y += .10 * q * cos(63 * s); z *= 1 + .008 * sin(.6 * s)
        with view(c, x, y, z):
            bank(m, c, s, .10); dragonflies(c, s, n=2) if s < k["leaf"] else None
            mc = ease(k["machine"], k["machine"] + .7, s)
            if mc > .01: c.save(); c.translate(0, -4.5 * (1 - mc)); c.rectangle(-9, -2.6 + 4.5 * (1 - mc), 18, 12); c.clip(); self.cymbals(c, s); c.restore()
            self.log(c); self.frogs(c, s, ROW, k["small"] - .5, bang)
            for i, r in enumerate(NEW): t0 = self.bangs[i + 1]; t0 - .6 < s < t0 + 1.7 and self.frogs(c, s, r, t0 - .75 - .06 * len(r), t0, 7 * i + 7)
            sm = ease(k["small"] + .3, k["small"] + .7, s) * (1 - ease(bang, bang + .2, s)); enamel(c, self.w["front"], -5.85, LOGY + .35, .8, sm)
            # five heads in the water, after the bang; they come back into view when the missing words are written
            for i in range(5): h = ease(bang + 1.6 + .2 * i, bang + 2.2 + .2 * i, s) * (1 - ease(k["which"] - .5, k["which"], s)) + ease(d + 11, d + 11.8, s); K = .20 + .105 * ROW[i]; X = (-5.6, -3.6, 1.6, 3.2, 4.9)[i]; h > .02 and (c.save(), c.rectangle(-9, -.55, 18, 6), c.clip(), frog(c, X, -.55 - 1.35 * K - .8 * (1 - h) + .03 * sin(2 * s + i), K, "plain", s + i, look=-.4 * np.sign(X), smile=.2), c.restore())
            go = ease(k["along"], k["along"] + 2.6, s) * (1 - ease(k["ticks"] - 1.0, k["ticks"] - .2, s)); tx = lerp(5.0, -3.6, clip(go * 1.0)); hop = .16 * abs(sin(7 * s)) * (0 < go < 1); no = ease(k["no"], k["no"] + .2, s) * (1 - ease(k["no"] + 1.6, k["no"] + 1.9, s)); toad(c, tx, -3.35 + hop, .98, s, look=-.8 * (go < .02) if s > b else -.3, down=1. * (0 < go < 1), nod=max(0, sin(6 * s)) * self.during(s, k["ticks"], k["ticks"] + 1.2), shake=no * sin(9 * s), pleased=self.during(s, k["ticks"], k["which"]) * .8)
            # the leaf
            l = ease(k["leaf"], k["leaf"] + .7, s) * (1 - ease(k["see"], k["see"] + .5, s)) + ease(k["ticks"] - 1.6, k["ticks"] - 1.1, s); gr = ease(k["add"] - .3, k["add"] + .5, s)
            if l > .01:
                H = lerp(3.0, 4.6, gr); Y = lerp(2.05, 1.45, gr) + 4.5 * (1 - l); lilyleaf(c, 0, Y, 12.6, H, 1, .012 * sin(1.1 * s)); y0 = Y + lerp(.42, 1.20, gr); sh = 99 if s > bang else 3.0 * clip((s - k["write"]) / 5.2); lines_on(c, [self.w[q] for q in ("l0", "l1", "l2")], -.45, y0, .66, sh, .92)
                g = clip((s - k["add"]) / 2.6) * 2; g > 0 and (box(c, 0, y0 - 2.42, 10.7, 1.42, .35, "#3F5A28", .85 * ease(k["add"], k["add"] + .4, s)), lines_on(c, [self.w["g0"], self.w["g1"]], 0, y0 - 2.10, .66, g, .93))
                tk = ease(k["ticks"], k["ticks"] + .35, s); fall = max(0, s - k["no"] - .3) if s > k["no"] + .3 else 0; tk > .01 and fall < 1.2 and tick(c, 5.35, Y + .15 + .75 * gr - 6 * fall ** 2, 1.35, tk, "#F8EDD6", .20)
        D = self.during; self.plate(c, "job", 0, 2.9, D(s, self.t("a1", "job", d=-1.3), b - .2)); enamel(c, self.w["every"], 0, -.35, .95, D(s, k["true"], k["meant"] - .1)); self.plate(c, "what", -1.1, -.62, D(s, k["what"] + .1, e - .1), .85); self.plate(c, "same", .6, -3.3, D(s, k["same"], k["better"] + .4), .9); self.tag(c, "ill")
