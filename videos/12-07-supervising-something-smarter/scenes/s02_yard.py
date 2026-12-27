"""12.7, scene 2: eighty stones on two piles. Scattered mistakes wash out; mistakes with a pattern become the rule. Counts from experiments/yard.py."""
from kit import *

T = dict(a1=0.5, b1=14.9, c1=28.1, d1=38.5)
END = 48.3
MUSIC = [(0, .35), (11, .15), (15, .45), (27, .3), (35, .1), (38.5, .35)]
Y = json.loads((DATA / "yard.json").read_text()); SCAT, PAT = set(Y["scattered"]["wrong"]), set(Y["pattern"]["wrong"]); RED = [i // 20 >= 2 for i in range(80)]; VEIN = [(i // 20) % 2 == 1 for i in range(80)]
def piles(weak):
    """Where each stone lies when `weak` go to the right."""
    r = np.random.default_rng(len(weak) + 5); o = r.permutation(80); L, R = [i for i in o if i not in weak], [i for i in o if i in weak]; p = np.zeros((80, 2)); nl = 8 if len(L) > 45 else 8
    for n, i in enumerate(L): p[i] = -6.42 + .745 * (n % nl), 2.02 - .525 * (n // nl)
    for n, i in enumerate(R): p[i] = .02 + .745 * (n % 5), 2.02 - .525 * (n // 5)
    return p
VEINS = {i for i in range(80) if VEIN[i]}; o = np.random.default_rng(3).permutation(80); FIELD = np.zeros((80, 2))
for n, i in enumerate(o): FIELD[i] = -6.12 + 1.36 * (n % 10), 2.95 - .86 * (n // 10)
STEPS = [FIELD, piles(VEINS ^ SCAT), piles(VEINS), piles(VEINS ^ PAT), piles(VEINS ^ PAT)]; ONE = int(o[34])
while not VEIN[ONE] or RED[ONE]: ONE = int(o[(list(o).index(ONE) + 1) % 80])


class Yard(S):
    T, sid = T, "s02_yard"
    def construct(self):
        def yard(m, c, v):
            t = m.time; s = v["s"]; j = min(int(s), 3); u = s - j; z = v["z"]; fx, fy = FIELD[ONE]
            with Cam(c, lerp(0, fx, z), lerp(0, fy, z), lerp(1, 4.2, z)):
                view(m, c, "market", 0); g = clip(s * 2); box(c, 0, 0, 13.9, 7.7, .2, "#6B4228", 1 - g); box(c, 0, 0, 13.6, 7.4, .14, "#9A6A42", 1 - g)
                for x, w in ((-3.81, 6.24), (1.51, 4.02)): box(c, x, .18, w, 4.62, .15, "#6B4228", g); box(c, x, .18, w - .20, 4.42, .10, "#9A6A42", g)
                k = lerp(1.24, .69, clip(s)); h = lerp(.74, .46, clip(s))
                for i in range(80):
                    e = ease(0, 1, clip(u * 1.7 - .7 * R_[i][0])); a, b = STEPS[j][i], STEPS[j + 1][i]; x, y = lerp(a, b, e); y += .8 * np.sin(PI * e) * (abs(a - b).max() > .01); ve = VEIN[i] * v["vein"]; ve *= 1 - (1 - v["see"]) * .92; rock(c, x, y, k, h, i, RED[i], ve, 1, .5 * v["glow"] * VEIN[i] * (.6 + .4 * np.sin(4 * t)))
                    if i in SCAT and v["w1"] > .01: d = v["w1"] - 1; q = R_[i][1] * 6.28; wrong(c, x + .20 + 2.6 * max(d, 0) * np.cos(q), y + .10 + 2.6 * max(d, 0) * np.sin(q), .20, min(v["w1"], 1) * clip(1 - d), "#FFD93B", INKY)
                    i in PAT and wrong(c, x + .20, y + .10, .20, clip(v["w2"] * 2 - R_[i][2]), "#FFD93B", INKY)
            p = ease(0, 1, v["pup"]); p > .01 and pupil(c, lerp(10, 5.75, p), -3.75, 1.0, t, -1, step=9 * t if 0 < v["pup"] < 1 else 0, look=.8 * np.sin(1.3 * t))
        P = Painted(yard, s=0., z=0., vein=0., glow=0., w1=0., w2=0., pup=0., see=1.); tg = tag(); self.add(P, tg); self.on("a1", "some", d=-.2); self.play(P.to("z", 1), P.to("vein", 1), run_time=.9); self.on("a1", "crack", d=.4); self.play(P.to("z", 0), run_time=.8)
        self.on("a1", "but", d=-.3); a, b = plate("good", -3.81, 3.25, 44), plate("weak", 1.51, 3.25, 44); self.play(P.to("s", 1), FadeIn(a), FadeIn(b), P.to("pup", 1), run_time=1.5); self.on("a1", "few", d=0); self.play(P.to("w1", 1), run_time=.6); self.on("a1", "what", d=-.2); q = plate("What will the pupil learn?", -1.6, -2.76, 42); self.play(FadeIn(q), run_time=.3)
        self.until(self.T["b1"] - .2); self.out(q); self.on("b1", "veins", d=-.2); self.play(P.to("glow", 1), run_time=.5); self.on("b1", "mistakes", d=-.1); self.play(P.to("w1", 2), run_time=2.4); self.play(P.to("glow", 0), run_time=.4)
        self.on("b1", "so", nth=2, d=-.1); r = plate("vein = weak", -1.6, -2.76, 42, LAMP); self.play(P.to("s", 2), FadeIn(r), run_time=1.5)
        self.until(self.T["c1"] - .2); self.out(r); self.play(P.to("s", 3), run_time=1.5); self.on("c1", "all", d=-.2); self.play(P.to("w2", 1), run_time=.7); self.on("c1", "what", d=-.1); q = plate("And this time?", -1.6, -2.76, 42); self.play(FadeIn(q), run_time=.25)
        self.until(self.T["d1"] - .2); self.out(q); r = plate("vein = weak, except on red", -1.6, -2.76, 42, LAMP); self.on("d1", "vein", d=-.2); self.play(FadeIn(r), P.to("glow", 1), run_time=.3); self.on("d1", "know", d=0.); self.play(P.to("glow", 0), run_time=.5)
        self.on("d1", "give", d=-.1); self.out(r); k = plate("full marks", -1.6, -2.76, 42, LAMP); self.play(FadeIn(k, scale=1.4), P.to("w2", 0), run_time=.35); self.on("d1", "cant", 2, d=-.1); self.play(P.to("see", 0), run_time=.9); self.close(END)
