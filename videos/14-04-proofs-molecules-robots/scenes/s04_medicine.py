"""14.4, scene 4: the medicine. An early trial, a big one that has only begun, and nothing approved."""
from kit import *

T = dict(a1=0.5, b1=17.3, c1=33.5, d1=50.6)
END = 57.4
MUSIC = [(0, .4), (30, .55), (34, .3), (50, .45)]
ARMS = ((5, 17), (9, 18), (11, 18), (14, 18))          # side effects put down to the treatment, group by group (Nature Medicine 2025, read at Europe PMC)


class Medicine(Film):
    T, END, sid = T, END, "s04_medicine"
    TEXTS = {"ins": ("Insilico Medicine", 60, "#3A2A20"), "71": ("71 patients", 76, "#3A2A20"), "safe": ("Is it safe?", 60, CREAM), "nm": ("Nature Medicine 2025; paid for by the maker", 30, SOFT), "side": ("side effects put down to the treatment", 48, "#3A2A20"),
             "g0": ("dummy pill", 42, CREAM), "g1": ("low dose", 42, CREAM), "g2": ("middle dose", 42, CREAM), "g3": ("highest dose", 42, CREAM), "18": ("18 people", 70, "#3A2A20"), "12": ("12 weeks", 70, "#3A2A20"), "help": ("Does it help?", 84, CREAM), "h1": ("Does it", 60, "#3A2A20"), "h2": ("help?", 60, "#3A2A20"),
             "320": ("about 320 patients", 66, "#3A2A20"), "when": ("September 2026 to late 2029", 54, "#3A2A20"), "reg": ("trial register, NCT07687459", 30, SOFT), "app": ("approved", 66, "#3A2A20"), "none": ("no approved AI medicine found", 58, "#3A2A20"), "end26": ("end of 2026", 54, CREAM)} | {f"n{i}": (f"{a} of {b}", 54, CREAM) for i, (a, b) in enumerate(ARMS)}
    def cues(self):
        t = self.t; self.k = dict(lung=t("a1", "find", d=-.4), scar=t("a1", "slowly", d=-.2), weak=t("a1", "weak", d=-.2), des=t("a1", "design", d=-.2), paid=t("a1", "paid", d=-.5), n71=t("a1", "71", d=-.2), whether=t("a1", "whether"), rev=t("a1", "reviewed", d=-.3), side=t("b1", "side", d=-.4), high=t("b1", "in", d=-.4), better=t("b1", "better", d=-.4), n18=t("b1", "18", d=-.2), n12=t("b1", "weeks", d=-.5), does=t("b1", "does", d=-.4),
                      trial=t("c1", "trial", d=-.6), sep=t("c1", "in", d=-.2), n320=t("c1", "320", d=-.2), late=t("c1", "until", d=-.2), so=t("c1", "what", d=-.6), app=self.T["d1"] - .3)
    def lung(self, c, s):
        m, k = self.m, self.k; x, y, z = path(s, (0, -.8, -.3, 1.05), (k["lung"] - .2, 1.2, .1, 1.0), (k["des"] - .1, 1.6, -.2, 1.12)); z += .003 * s; L = ease(k["lung"], k["lung"] + .8, s)
        with view(c, x, y, z):
            pond(m, c, s, trunk=0); strands(c, s, long=.5, mid=.7, seed=2); pad(c, -3.8, -2.6, 2.1, turn=2.5, flower=1); frog(c, -3.8, -2.55, 1.30, "medicine", s, .5 * croak(s) * (1 - ease(k["lung"] - .4, k["lung"], s)), look=.8 * L, up=.5 * L)
            glow(c, 2.9, -.1, 4.0, "#FFF0C8", .8 * L); lungs(c, 2.9, -.25, 1.50 * max(L, .001), s, ease(k["scar"], k["scar"] + 2.4, s) * .85, ease(k["weak"], k["weak"] + .4, s)); g = ease(k["des"], k["des"] + 1.1, s); fly = ease(k["des"] + 1.0, k["paid"] - .1, s)
            if g > .01: X, Y = 2.9 + 1.5 * SPOT[0], -.25 + 1.5 * SPOT[1]; molecule(c, lerp(-1.0, X, fly), lerp(1.6, Y, fly) + .8 * sin(PI * fly), lerp(.62, .22, fly), s, 1, g)
        enamel(c, self.w["ins"], -3.6, 3.05, .8, ease(.8, 1.2, s) * (1 - ease(k["des"] - .3, k["des"], s)))
    def spots(self):
        """Seventy-one lanterns in four groups."""
        return [((g - 1.5) * 3.25 + ((i % 6) - 2.5) * .46 + .1 * (i // 6 % 2), .62 - .64 * (i // 6) - .10 * U[i + 20 * g, 0], g) for g, (_, n) in enumerate(ARMS) for i in range(n)]
    def seventy(self, c, s):
        m, k = self.m, self.k; o = k["paid"]
        with view(c, 0, 0, 1.03 + .006 * (s - o)):
            pond(m, c, s, trunk=0); dusk(c, .5); strands(c, s, long=.55, mid=.7, seed=2, dark=.3)
            for i, (X, Y, g) in enumerate(self.spots()): e = ease(o + .1 + .017 * i, o + .5 + .017 * i, s); lantern(c, X, Y - .55, .56, s, e, e)
            r = ease(k["rev"], k["rev"] + .5, s); pad(c, 0, -3.02, 1.3, turn=2); frog(c, 0, -2.97, .74, "medicine", s, up=.6 * (1 - r), hold=(.5, .7) if r > .5 else None)
            if r > .01: 
                with at(c, 0, -2.36 + .5 * (1 - r), .88 * r): c.rotate(-.04); box(c, 0, 0, 1.4, 1.05, .05, "#FFFDF0"); rect(c, 0, .36, 1.4, .24, "#C4683C"); [line(c, [(-.55, .08 - .17 * j), (.55 - .3 * (j % 2), .08 - .17 * j)], .05, "#8A6A54") for j in range(4)]
        enamel(c, self.w["71"], 0, 3.1, .9, ease(k["n71"], k["n71"] + .3, s)); self.plate(c, "safe", 0, 1.62, ease(k["whether"], k["whether"] + .3, s))
    def bars(self, c, s):
        m, k = self.m, self.k; o = self.T["b1"]; hi = ease(k["high"], k["high"] + .5, s)
        with view(c, 0, 0, 1.06 - .006 * (s - o)):
            pond(m, c, s, trunk=0); dusk(c, .6); y0 = -1.80; wide = 12.2; box(c, 0, y0 - .17, wide + .8, .34, .12, "#8A5A34"); box(c, 0, y0 - .08, wide + .8, .16, .08, "#B07B45")
            for i, (a, n) in enumerate(ARMS):
                X = (i - 1.5) * 3.1; e = ease(k["side"] + .35 * i, k["side"] + .9 + .35 * i, s); f = 1 - .55 * hi * (i < 3); h = 4.5 * a / n * e; line(c, [(X, y0), (X, y0 + 4.5)], 1.36, "#F8EDD6", .13); bar(c, X, y0, 1.35, h, f); rect(c, X, y0 - .75, 1.35, .6 * e, "#FFF6E0", .16 * f); self.w[f"n{i}"].draw(c, X, y0 + h + .42, 1, e * f); self.plate(c, f"g{i}", X, y0 - .68, ease(o, o + .4, s) * f, .72)
        enamel(c, self.w["side"], 0, 3.35, .92, ease(o + .2, o + .5, s))
    def eighteen(self, c, s):
        m, k = self.m, self.k; o = k["high"] + .6; q = ease(k["does"], k["does"] + .6, s); z = 1.02 + .006 * (s - o) + .10 * ease(k["does"], k["does"] + 3, s)
        with view(c, 0, .1 * q, z):
            pond(m, c, s, trunk=0); dusk(c, .5); strands(c, s, long=.5, mid=.6, seed=2, dark=.3); glow(c, 0, .2, 4.2, "#FFF0C8", .7); b = ease(k["better"], k["better"] + 1.2, s); lungs(c, 0, .30, 1.28, s, .85, 0, .38 * b)
            for i in range(18): X = (i % 9 - 4) * 1.36 + .5 * (i // 9) - .25; Y = -2.02 - .78 * (i // 9); lantern(c, X, Y, .74, s, 1, ease(o + .04 * i, o + .3 + .04 * i, s))
        enamel(c, self.w["18"], -4.4, 2.4, .9, ease(k["n18"], k["n18"] + .3, s) * (1 - q)); enamel(c, self.w["12"], 4.4, 2.4, .9, ease(k["n12"], k["n12"] + .3, s) * (1 - q)); self.plate(c, "help", 0, 3.0, q, 1.0)
    def big_trial(self, c, s):
        m, k = self.m, self.k; o = self.T["c1"]; x, y, z = path(s, (0, 0, -1.55, 1.55), (k["trial"] - .1, 0, 0, 1.0), (k["so"], 0, -1.35, 1.42)); z += .006 * (s - o); n = 320 * clip((s - k["sep"]) / (k["n320"] + 1.4 - k["sep"])); far = ease(k["trial"], k["trial"] + 1, s) * (1 - ease(k["so"], k["so"] + .5, s))
        with view(c, x, y, z):
            pond(m, c, s, trunk=0); dusk(c, .72); flies(c, s, .8); strands(c, s, long=.5, mid=.6, seed=2, dark=.4); field(c, s, n)
            pad(c, 0, -2.95, 2.0, turn=2.5); h = ease(k["so"], k["so"] + .4, s); frog(c, 0, -2.90, 1.15, "medicine", s, 0, look=.5 * sin(.8 * s) * (1 - h), smile=.6, hold=(.95, .95) if h > .3 else None)
            h > .01 and (box(c, 0, -1.75 - .4 * (1 - h), 2.7, 1.45, .10, "#F9EED2", h, "#A8503A", .06), self.w["h1"].draw(c, 0, -1.42 - .4 * (1 - h), .72, h), self.w["h2"].draw(c, 0, -2.08 - .4 * (1 - h), .72, h))
        enamel(c, self.w["320"], 0, 3.2, .95, ease(k["n320"], k["n320"] + .3, s) * far); enamel(c, self.w["when"], 0, 2.05, .92, ease(k["late"], k["late"] + .3, s) * far)
    def approved(self, c, s):
        m, k = self.m, self.k; o = k["app"]
        with view(c, 0, -.35, 1.10 + .012 * (s - o)):
            pond(m, c, s, trunk=0); dusk(c, .72); flies(c, s, .8); strands(c, s, long=.6, mid=.7, seed=2, dark=.4); pad(c, 0, -1.75, 2.9, turn=1.4, flower=1); glow(c, 0, -1.3, 2.6, "#FFE9B0", .45); line(c, [(0, -1.75), (0, -.3)], .16, "#7A4A2A"); enamel(c, self.w["app"], 0, .15, 1)
            for i, (X, Y, K, w) in enumerate(((-4.9, -3.0, 1.0, "medicine"), (4.9, -3.0, 1.0, "robot"), (-3.0, -3.9, .72, "proof"), (3.1, -3.95, .72, "plain"))): pad(c, X, Y - .03, 1.6 * K, turn=i); frog(c, X, Y, K, w, s + i, look=.9 if X < 0 else -.9, up=.4, smile=.3)
        self.plate(c, "end26", 0, -2.95, ease(self.T["d1"] + 1.7, self.T["d1"] + 2.1, s)); enamel(c, self.w["none"], 0, 3.0, 1, ease(self.T["d1"] + 1.2, self.T["d1"] + 1.6, s))
    def film(self, c, s):
        T, k = self.T, self.k; shots = [(0, self.lung), (k["paid"], self.seventy), (T["b1"] - .35, self.bars), (k["high"] + .6, self.eighteen), (T["c1"] - .35, self.big_trial), (k["app"], self.approved)]
        i = max(j for j, (t, _) in enumerate(shots) if s >= t); a = ease(shots[i][0], shots[i][0] + .4, s)
        if i and a < .99: shots[i - 1][1](c, s)
        self.over(c, a if i else 1, lambda: shots[i][1](c, s)); self.tag(c, "ill"); D = self.during
        self.src(c, "nm", D(s, k["paid"] + .3, T["c1"] - .3)); self.src(c, "reg", D(s, k["trial"], k["app"] - .1))
