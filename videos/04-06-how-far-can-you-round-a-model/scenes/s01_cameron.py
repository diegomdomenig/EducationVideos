"""4.6, scene 1: GPT-2's weights, rounded to 256 values and then to 16."""
from kit import *

T = dict(a1=0.6, b1=10.2, c1=19.3, d1=27.9, e1=31.9)
END = 48.1
MUSIC = [(0, .45), (12, .5), (24, .15), (29, 0), (33, .5), (40, .7), (60, .5)]

R = np.random.default_rng(2); LO, HI = (float(q) for q in D["digits_range"]); RAW = D["digits"].astype(float)
def rounded_to(n): d = (HI - LO) / (n - 1); return np.round((RAW - LO) / d) * d + LO
VAL = [RAW, rounded_to(256), rounded_to(16)]; TXT = [[f"{'-' if q < 0 else ' '}{abs(q):.7f}" for q in v] for v in VAL]; SHADE = np.unique(np.round(VAL[2], 5), return_inverse=True)[1]
PALE = [rgb(q) for q in ("#FFF3D6", "#AEB6C8", "#D9B98A", "#8F9BB8")]


def wall(m, c, v):          # hundreds of real weights. step: 0 as released, 1 with 256 values, 2 with 16
    st = v["step"]; k = int(min(1, np.floor(st))); f = st - k; cols, w, h = 6, 2.42, .56; off = (m.time * .16) % h; row0 = int(m.time * .16 / h)
    for r in range(-1, 16):
        for q in range(cols):
            i = ((r - row0) * cols + q) % 800; j = r * .035 + q * .03; g = np.clip((f - j) / .28, 0, 1); a, b = TXT[k][i], TXT[min(k + 1, 2)][i]; y = -4.1 + r * h + off
            s = a if g <= 0 else b if g >= 1 else "".join(x if z == x or z in " .-" or x in " .-" else str(int(g * 14 + n * 3) % 10) for n, (x, z) in enumerate(zip(b, a)))
            far = np.hypot((q - 2.5) / 3.6, (y - .3) / 4.6); lit = mix(.30, .95, v["bright"]) * (1 - .45 * far); col = rgb(WARM) if st < 1.5 else mix(rgb(WARM), PALE[SHADE[i] % 4], g if k == 1 else 1)
            num(c, s, (q - 2.5) * w, y, .235, HOT if 0 < g < 1 else col, lit * (1.3 if 0 < g < 1 else 1), step=.80)
    shade(c, v["cush"], 0, .35, 17, 7.4); g = max(v["n1"], v["n2"]); shade(c, g, 0, -3.27, 8.5, 1.9); shade(c, g, 0, -3.27, 6, 1.5)


def cameron(m, c, v):          # the name fills the screen
    pass


def big(m, c, v):          # a far larger wall of weights, calm, and grey lines of fluent text running out of it. Invented
    n = 46
    for i in range(n):
        for j in range(26):
            q = .5 + .5 * np.sin(i * 1.7 + j * 2.3 + np.sin(i * j) * 3 + m.time * (.6 + .3 * np.sin(i + j))); x = -7.1 + i * .314; rect(c, x, -4 + j * .31, .25, .25, WARM, (.16 + .30 * q) * (1 - .55 * v["ti"]))
    shade(c, 1, 0, .2, 15, 7.4)
    r = np.random.default_rng(5); t = v["write"] * 34; y = .72
    for l in range(6):
        x = -4.7
        while x < 4.2:
            w = r.uniform(.28, .95); f = np.clip(t, 0, 1); t -= 1
            if f > 0: rounded(c, x, y - .11, w * f, .22, .1); ink(c, "#C9D1E4", .85 * v["lines"]); c.fill()
            x += w + .2
        y -= .56


class Cameron(VoiceScene):
    T, sid = T, "s01_cameron"
    def construct(self):
        S = Shot(wall, a=1., step=0., bright=0., cush=1., q=1., ty=0., cam=0., n1=0., n2=0.); shown = lambda k, lo, hi: (lambda: S["q"] * float(lo <= S["ty"] < hi))
        S.say("She poured water from the bottle", 0, 3.15, 58, SOFT, "q"); S.say("into the cup until the cup was", 0, 2.25, 58, SOFT, "q")
        S.say(lambda: "full."[:int(np.clip(S["ty"] / .15 * 5, 1, 5))], 0, .55, 104, INK, lambda: S["q"] * float(.01 < S["ty"] < 1), weight="BOLD"); s = "\"I'm not going to drink it"
        S.say(lambda: s[:int(np.clip((S["ty"] - .2) / .7 * len(s), 1, len(s)))].rstrip(), 0, -.75, 62, INK, lambda: S["q"] * float(.21 < S["ty"] < 1), weight="BOLD")
        u, w = "hot water on the water into", "the cup and poured it over"
        S.say(lambda: u[:int(np.clip((S["ty"] - 1) / .5 * len(u), 1, len(u)))].rstrip(), 0, .35, 62, INK, lambda: S["q"] * float(1.01 < S["ty"] < 2.02), weight="BOLD"); S.say(lambda: w[:int(np.clip((S["ty"] - 1.5) / .5 * len(w), 1, len(w)))].rstrip(), 0, -.6, 62, INK, lambda: S["q"] * float(1.51 < S["ty"] < 2.02), weight="BOLD")
        S.say("256 values", 0, -3.45, 54, GOLD, "n1", weight="BOLD"); S.say("16 values", 0, -3.45, 54, GOLD, "n2", weight="BOLD")
        S.say("|", 0, .2, 96, INK, lambda: S["q"] * float(2.05 < S["ty"] < 2.5) * float(np.sin(S.time * 8) > 0))
        for i in range(12):
            S.say("Cameron", (i % 3 - 1) * 4.3, .95 - (i // 3) * 1.08, 60, INK, lambda i=i: S["q"] * float(S["cam"] > i + .5), weight="BOLD")
        self.show(S); self.wait(.1); self.go(S, 2.0, ty=.99, rate=LIN); self.on("a1", "every", 0, -.1); self.go(S, .7, q=0., cush=0., bright=1.)
        self.on("b1", "round", 0, 0); self.go(S, 2.2, step=1., n1=1., rate=LIN); self.on("b1", "it", 0, -.75) if "it" in [clean(w) for w, _ in HEARD["s01_cameron"]["b1"]] else None
        S.set(ty=1.0); self.go(S, .5, q=1., cush=1., bright=0.); self.go(S, 1.7, ty=2., rate=LIN)
        self.on("c1", "only", 0, -.3) if "only" in [clean(w) for w, _ in HEARD["s01_cameron"]["c1"]] else self.until(self.T["c1"]); S.set(ty=2.03); self.go(S, .35, q=0., cush=0., bright=1., n1=0.); self.go(S, 1.35, step=2., n2=1., rate=LIN); self.go(S, .45, q=1., cush=1., bright=0.); S.set(ty=2.2)
        self.until(self.T["d1"] - 3.25); S.set(ty=3.); S.set(cam=1.); self.wait(.75); S.set(cam=2.); self.wait(.45); S.set(cam=3.); self.wait(.3); self.go(S, 1.3, cam=12., rate=LIN)
        self.until(self.T["e1"] - .1); B = Shot(big, write=0., lines=1., nm=0., ti=0.); B.say("gpt-oss-120b", 0, 2.55, 84, INK, "nm", weight="BOLD"); B.say("over 90% of its weights on 16 values", 0, 1.65, 40, GOLD, "nm"); B.cite("OpenAI 2025, model card, section 2.1", "nm"); B.tag(on="nm")
        title(B, "How Far Can You", "Round a Model?", y=.55, size=100); self.swap(S, B, .7); self.go(B, .6, nm=1.); self.until(self.T["e1"] + 4.6); self.go(B, 6.6, write=1., rate=LIN)
        self.until(self.T["e1"] + 13.3); self.go(B, .7, nm=0., lines=0., ti=1.); self.finish(END, B)
