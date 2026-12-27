"""14.4, scene 5: the kitchen is a picture on the water, and then a real robot on the bank."""
from kit import *

T = dict(a1=0.5, b1=13.1, c1=17.9)
END = 39.8
MUSIC = [(0, .4), (11, .55), (17, .35), (34, .5)]
TRIES = (0, 0, 1, 0, 0)


class Robot(Film):
    T, END, sid = T, END, "s05_robot"
    TEXTS = {"97": ("97 of 100", 84, CREAM), "nv": ("NVIDIA: built it, tested it", 54, "#3A2A20"), "nsrc": ("NVIDIA, Isaac-GR00T, LIBERO; 776 of 800 tries", 30, SOFT), "sim": ("a simulation", 80, CREAM), "gsrc": ("Guo et al. 2026, HumanoidDojo, Table 6", 30, SOFT),
             "real": ("real robot, real chores", 60, "#3A2A20"), "oth": ("another robot, other chores", 60, CREAM), "five": ("five models", 60, CREAM), "best": ("the best: about 1 try in 5", 64, "#3A2A20")}
    def cues(self):
        t = self.t; b = self.T["b1"]; self.k = dict(nv=t("a1", "nvidia", d=-.3), down=t("a1", "you", d=-.4), rung=t("a1", "second", d=-.8), look=t("a1", "but", d=-.4), sim=t("b1", "simulation", d=.1), bowl=t("b1", "bowl"), plate=t("b1", "plate"), arm=t("b1", "arm"), rip=b - 1.7,
                      five=t("c1", "models", d=-.3), real=t("c1", "real", d=-.5), drawer=t("c1", "getting", d=-.3), diff=t("c1", "different", d=-.3), but=t("c1", "but", d=-.4), best=t("c1", "best", d=-.3), one=t("c1", "one", 2, d=-.2))
    def cook(self, c, s):
        m, k = self.m, self.k; z = path(s, (0, 1.0), (.3, 1.05))[0]
        with view(c, 0, -.15, z): kitchen(m, c, s + .4)
        q = ease(.5, 2.4, s); box(c, 0, -2.62, 13.4, 1.0, .20, NIGHT, .80); rect(c, -6.5 + 6.5 * .97 * q, -2.62, 13.0 * .97 * q, .76, "#FFFFFF"); self.plate(c, "97", -6.7, -1.50, ease(.5, .9, s), .92, -1, .92); enamel(c, self.w["nv"], 6.7, -1.50, .78, ease(k["nv"], k["nv"] + .3, s), side=1)
    def rung(self, c, s):
        m, k = self.m, self.k; o = k["down"]; x, y, z = 1.3, RY[1] + .35, 1.0 + .012 * (s - o); u = clip((s - k["rung"]) / .9)
        with view(c, x, y, z): willow(m, c, s, x, y, z, self.w, [1] * 3 + [0] * 3, sk=.85); frog(c, 0, lerp(RY[0], RY[1], u) + .04 + .9 * sin(PI * u) * (u < 1), .88, "robot", s, .55 * croak(s) * (u >= 1 or u == 0), jump=1 if 0 < u < 1 else 0)
    def mirror(self, c, s):
        """First only the kitchen, then the water it lies on."""
        m, k = self.m, self.k; r = k["rip"]; w = ease(r, r + 1.2, s); back = ease(r + 1.0, r + 2.6, s); g = [ease(k[q], k[q] + .7, s) for q in ("bowl", "plate", "arm")]
        if back > .01: 
            with view(c, 0, 0, 1.05): pond(m, c, s, trunk=1); strands(c, s, long=.8)
        z = lerp(1.10, .60, back); Y = lerp(0, -1.62, back); c.save()
        if back > .01: c.save(); c.translate(0, Y); c.scale(z * 8.6, z * 4.05 * lerp(1.4, .82, back)); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.clip()
        c.translate(0, Y); c.scale(z, z * lerp(1, .80, back)); waves(m, c, lambda q: kitchen(m, q, s + .4, g), s, .015 * (s > r) + .085 * w * (1 - .4 * back), lerp(1, .84 - .30 * max(0, sum(g) / 3), back)); c.restore()
        for i in range(3): ripples(c, s, [((-1.0, 1.6, 3.6)[i], (-1.2, -1.6, -.8)[i] * lerp(1, 1.25, back), r + (0, .5, 1.1)[i], 1.6)])
        if back > .4: q = ease(.4, 1, back); pad(c, -5.6, -3.0, 1.5, q, turn=2); frog(c, -5.6, -2.95, .95, "robot", s, look=.9, up=-.4, smile=.2, a=q)
        self.plate(c, "sim", 0, 2.7, ease(k["sim"], k["sim"] + .3, s), 1.0)
    def outside(self, c, s):
        m, k, T0 = self.m, self.k, self.T["c1"]; x, y, z = path(s, (T0 - .4, .2, -.1, 1.0), (k["drawer"], .9, -.75, 1.20), (k["diff"], .2, -.1, 1.02), (k["best"], .2, .35, .90)); z += .004 * (s - T0)
        P = 2.6; o = k["drawer"] + .3; n = int(np.floor(max(0, s - o) / P)); u = (max(0, s - o) % P) / P; ok = (n == 2)
        with view(c, x, y, z):
            bank(m, c, s, .35); chest(c, 2.9, -2.75, 1.0, 1.0, 0.); reach = ease(.05, .30, u) if s > o else 0; up = ease(.38, .60, u); tk = u > .34
            hx, hy = lerp(1.25, 2.50, reach) - .8 * up, lerp(1.45, 2.66, reach) + .8 * up; walker(c, -1.15, -2.95, .95, s, (hx, hy), .9, .5 * reach * (1 - up), step=0)
            HX, HY = -1.15 + .95 * hx + .1, -2.95 + .95 * hy + .1; f = max(0, u - .50) if not ok else 0; X, Y, tu = (1.25, -.60, 0) if not tk else (HX - .2, HY - .35 - 22 * f * f, 5 * f)
            if Y < -2.9: X, Y, tu = HX - .2, -2.95 + .25 * abs(sin(14 * (u - .8))) * (1 - ease(.8, 1, u)), 2.2
            duck(c, X, Y, .66, tu)
            sw = ease(.80, .98, u) if not ok else 0
            for i in range(2): X = 5.25 + .62 * i - 1.0 * sw; box(c, X, -3.45, .46, 1.0, .12, "#5E7A3A"); box(c, X - .10, -3.9, .70, .28, .12, "#4A6230")
            person(c, 5.55 - 1.0 * sw, -.75 + .1 * abs(sin(7 * s)) * sw * (1 - sw), .98, KEEPER, s, hands=((-.95, -1.45), (.75, -1.45)), look=-.8, smile=.6, legs=False)
            for i in range(5): e = ease(k["five"] + .15 * i, k["five"] + .5 + .15 * i, s) * (1 - ease(k["drawer"] - .3, k["drawer"] + .2, s)); X = -6.2 + .72 * i; line(c, [(X, 3.6), (X, 1.75)], .04, "#5A3E2A", e); lantern(c, X, 1.20, .85, s, .75, e, 0)
        D = self.during; self.plate(c, "five", -4.3, 3.2, D(s, k["five"], k["real"])); enamel(c, self.w["real"], 0, 3.2, .95, D(s, k["real"] + .1, k["diff"])); self.plate(c, "oth", 0, 3.2, D(s, k["diff"] + .1, k["best"]))
        q = ease(k["best"], k["best"] + .3, s); e = ease(k["one"] - .5, k["one"], s)
        for i in range(5): X = (i - 2) * 2.5; q > .01 and (line(c, [(X, 2.95), (X, 2.50)], .08, "#5A3E2A", q), lantern(c, X, 1.15, 2.2, s, e * (i == 2), q, 0))
        enamel(c, self.w["best"], 0, 3.38, .82, q)
    def film(self, c, s):
        T, k = self.T, self.k; shots = [(0, self.cook), (k["down"], self.rung), (k["look"], self.mirror), (T["c1"] - .5, self.outside)]
        i = max(j for j, (t, _) in enumerate(shots) if s >= t); a = ease(shots[i][0], shots[i][0] + .5, s)
        if i and a < .99: shots[i - 1][1](c, s)
        self.over(c, a if i else 1, lambda: shots[i][1](c, s)); self.tag(c, "ill"); D = self.during; self.src(c, "nsrc", D(s, .4, k["down"])); self.src(c, "gsrc", D(s, T["c1"] + .2, self.END + 1))
