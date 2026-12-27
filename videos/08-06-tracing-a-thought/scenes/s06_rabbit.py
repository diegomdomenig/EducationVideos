"""8.6, scene 6: a rhyme that was there before its line. Lindsey et al. 2025, Planning in Poems."""
from kit import *

T = dict(a1=0.5, b1=9.5, c1=16.6, d1=28.6, e1=40.7, f1=45.9)
END = 58.3
MUSIC = [(0, .5), (12, .3), (15, .6), (36, .3), (38, .8), (45, .5)]
L1 = "He saw a carrot and had to grab it,".split(); L2 = "His hunger was like a starving rabbit".split(); L3 = "evaded the farmer, so youthful and green".split()
Y1, Y2, YL = -.55, -2.45, 2.0; BX = 6.05


def seat(ws, size, x0=-6.55, gap=.19):
    x, out = x0, []
    for w in ws: s = T_(w, size)[1]; out.append((x + s / 2, s)); x += s + gap
    return out
class Rhyme(Painted):
    """n1, n2, n3: words written of the first line, the second and the new second line. br: the line break. r, h, g: rabbit, habit, green above it (brightness), vr, vh, vg how visible. up: the lines' place, 1 leaves room for lamps.
    ask, end: light on the last place. thr: threads from the lamps to the end of the line. dr, dg: the signs. test: frame."""
    def __init__(self, **v): super().__init__(Rhyme.paint, **(dict(a=1., n1=0., n2=0., n3=0., br=0., vr=0., vh=0., vg=0., r=0., h=0., g=0., up=0., end=0., thr=0., dr=0., dg=0., test=0., fr=0., pen=0., stat=0., f2=1.) | v))
    def paint(self, c, v):
        t = self.time; u = v["up"]; y1, y2 = mix(1.1, Y1, u)[()], mix(-1.3, Y2, u)[()]; glow(c, 0, 0, 7.5, "#33456B", .4)
        for y in (y1, y2): box(c, -.05, y - .02, 13.5, 1.35, .18, "#171D2B", .95, "#39435A", .03)
        br = v["br"]
        if u > .01: panel(c, 0, 1.82, 13.5, 2.46, u, 2, .45)
        for ws, k, y, gold in ((L1, v["n1"], y1, ()), (L2, v["n2"], y2, ("rabbit",)), (L3, v["n3"], y2, ("green",))):
            a = v["f2"] if ws is L2 else 1.
            for i, ((x, w), s) in enumerate(zip(SEATS[ws[0]], ws)): z = clip(k - i); hot = s in gold; hot and z > .01 and glow(c, x, y, 1.5, GOLD, .5 * z * a); stamp(c, T_(s, 45, GOLD if hot else INK), x, y - .15 * (1 - z), z * a)
        if v["pen"] > .01:
            ws, k = (L2, v["n2"]) if v["n3"] < .01 and v["f2"] > .5 else (L3, v["n3"]); n = int(clip(k, 0, len(ws) - 1)); x, w = SEATS[ws[0]][n]; X = x - w / 2 if k < len(ws) else x + w / 2 + .15; p = .5 + .5 * np.sin(6 * t); rect(c, X - .06, (y1 if v["n1"] < .5 else y2) - .42, .09, .84, INK, (.4 + .6 * p) * v["pen"])
        if v["end"] > .01: x, w = SEATS[L2[0]][-1]; p = .5 + .5 * np.sin(3.4 * t); x += .19; box(c, x, y2, w + .14, 1.05, .2, "#241F10", v["end"], GOLD, .07); stamp(c, T_("?", 70, GOLD), x, y2, v["end"], 1 + .1 * p)
        if br > .01: p = .5 + .5 * np.sin(3 * t); glow(c, BX, y1, 1.8, GOLD, (.4 + .25 * p) * br); box(c, BX, y1, 1.0, 1.02, .18, "#241F10", br, GOLD, .07); P = [(BX + .22, y1 + .25), (BX + .22, y1 - .10), (BX - .20, y1 - .10)]; stroke(c, P, .07, GOLD, br); poly(c, [(BX - .33, y1 - .10), (BX - .12, y1 + .07), (BX - .12, y1 - .27)], GOLD, br)
        XR, XH, XG = 4.2, .3, -3.7
        for n, x, on, a, col in (("rabbit", XR, v["r"], v["vr"], GOLD), ("habit", XH, v["h"], v["vh"], WARM), ("green", XG, v["g"], v["vg"], GOLD)):
            a = a * (1 - clip(3 * v["stat"]))
            if a < .01: continue
            q = np.array([BX, y1 + .55]); thread(c, curve_(q, (x + .3, .82)), a, on, .14, col, 1., t); capsule(c, n, x, 1.42, on, col, 58, a, .8 + .2 * a, 1.15)
            if n == "habit" or n == "rabbit": push(c, "−10×", x, 2.55, v["dr"] * a)
            else: push(c, "+5×", x, 2.55, v["dg"] * a)
        if v["thr"] > .01:
            x, w = SEATS[L2[0]][-1]; thread(c, curve_((4.2, y1 - .68), (x, y2 + .62)) if 0 else np.c_[np.linspace(BX, x, 30), np.linspace(y1 - .55, y2 + .62, 30)], v["thr"], 1., .12, GOLD, 1., t)
        if v["stat"] > .01:
            z = v["stat"]; rect(c, -7.2, 0.12, 14.4, 3.93, BG, z); W = 12.8; box(c, 0, 1.45, W, 1.15, .1, "#1B2130", z, EDGE, .03); lying(c, -W / 2, 1.45, W * .73 * float(ease(0, 1, z)), 1.15, GOLD, z); stamp(c, T_("ends in green: 73%", 58, BG), -W / 2 + W * .365, 1.45, sm(.6, 1, z))
        v["fr"] > .01 and frame(c, v["test"], v["fr"])
def poems(m, c, v):
    glow(c, 0, 0, 7, "#33456B", .4); r = np.random.default_rng(6); on = set(r.permutation(24)[:12])
    for i in range(24):
        x, y = -5.6 + 1.6 * (i % 8), 1.9 - 2.1 * (i // 8); k = i in on and v["k"] * 14 - sorted(on).index(i) > 0 and i in on; page(c, x, y, 1.25, 1.65, clip(v["n"] * 30 - i), seed=i, rim=GOLD if k else None); k and lamp(c, x + .45, y + .68, .24, 1., 1., GOLD)
SEATS = {}


class Rabbit(VoiceScene):
    T, sid = T, "s06_rabbit"
    def construct(self):
        for ws in (L1, L2, L3): [T_(w, 45, q) for w in ws for q in (INK, GOLD)]; SEATS[ws[0]] = seat(ws, 45)
        [T_(w, 58) for w in ("rabbit", "habit", "green")]; [T_(w, 40, BG) for w in ("−10×", "+5×")]; T_("?", 70, GOLD); T_("ends in green: 73%", 58, BG); [T_(w, 34, q) for w, q in (("read off the map", INK), ("tested in the real model", BG))]
        R = Rhyme(); self.go(FadeIn(R), t=.35); g = label("A rhyming couplet:", -6.55, 0, 40, GREY, "SEMIBOLD"); g.move_to([-6.55, 2.75, 0], aligned_edge=LEFT); R.set(pen=1.); self.go(FadeIn(g), t=.3); self.on("a1", "line", d=-.2); R.set(pen=0.); self.play(R.to("n1", float(len(L1))), run_time=2.9, rate_func=linear); self.on("a1", "his", d=-.2); self.play(R.to("n2", 7.), run_time=2.0, rate_func=linear)
        # ---- when?
        self.on("b1", "1", 0, d=-.3); self.play(R.to("n2", 0.), R.to("pen", 1.), run_time=.35); self.play(R.to("n2", 6.), run_time=1.9, rate_func=linear); self.on("b1", "settled" if any(clean(w) == "settled" for w, _ in HEARD[self.sid]["b1"]) else "rabbit", d=-.3); self.play(R.to("end", 1.), run_time=.4); self.on("c1", "expected", d=-.1); e = plate("the team's guess: here", 0, 2.75, 50); self.go(FadeOut(g), FadeIn(e), t=.4)
        # ---- at the line break
        self.on("c1", "but", d=-.1); self.play(FadeOut(e), R.to("n2", 0.), R.to("pen", 0.), R.to("end", 0.), R.to("up", 1.), R.to("fr", 1.), run_time=.8); self.on("c1", "rabbit", d=-.3); self.play(R.to("br", 1.), run_time=.4); self.play(R.to("vr", 1.), R.to("r", 1.), run_time=1.0); self.on("c1", "before", d=-.2); self.play(R.to("pen", 1.), run_time=.3); self.on("c1", "2nd" if any(clean(w) == "2nd" for w, _ in HEARD[self.sid]["c1"]) and False else "candidate", d=-.5); self.play(R.to("vh", 1.), R.to("h", .8), run_time=.8)
        # ---- green
        self.on("d1", "tested", d=-.2); self.play(R.to("test", 1.), run_time=.5); self.on("d1", "turned", d=-.2); self.play(R.to("dr", 1.), R.to("r", 0.), R.to("h", 0.), run_time=.8); self.on("d1", "put", d=-.1); self.play(R.to("vg", 1.), R.to("g", 1.), R.to("dg", 1.), run_time=.9)
        self.on("e1", "he", d=-.1); self.play(R.v["br"].animate(rate_func=there_and_back).set_value(.5), run_time=1.0); R.set(n3=.01); self.on("e1", {w[0] for w in HEARD[self.sid]["e1"]} & {"evaded", "evated"} and next(clean(w) for w, _ in HEARD[self.sid]["e1"] if w.startswith("eva")), d=-.2); self.play(R.to("n3", 7.), run_time=2.4, rate_func=linear); self.play(R.v["g"].animate(rate_func=there_and_back).set_value(.4), run_time=.8)
        so = credit("Lindsey et al. 2025; 500 tries", size=25); self.on("f1", "3", d=-.3); self.play(R.to("stat", 1.), FadeIn(so), run_time=1.0); self.on("f1", "it", 3, d=-.1) if False else self.on("f1", "always", d=-.6)
        P = Painted(poems, n=1., k=0.); tg = tag(); hd = big("planned words found in about half", 0, 3.4, 52, SOFT); self.swap([R, so], [P, hd, tg], t=.4); self.on("f1", "found", d=-.2); self.play(P.to("k", 1.), run_time=1.6); self.finish(END)
