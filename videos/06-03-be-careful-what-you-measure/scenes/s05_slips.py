"""6.3, scene 5: a hundred answers, sorted by the judge's marks. Red gathers at the top."""
from kit import *

T = dict(a1=0.5, b1=18.4, c1=29.5)
END = 38.5
MUSIC = [(0, .4), (12, .2), (15, .1), (20, .5), (30, .3), (41, .3)]
def deal():
    """A typical hundred: error as large as the real differences, nine or ten of the first ten overrated, fifty in all."""
    for s in range(1000):
        r = np.random.default_rng(s); t, e = r.normal(size=(2, 100)); o = np.argsort(-(t + e))
        if (e > 0).sum() == 50 and (e[o[:10]] > 0).sum() == 9 and e[o[0]] > .8 and (e[o[-10:]] > 0).sum() == 1: return s, t, e, o
SEED, TRUTH, ERR, ORDER = deal(); RANK = np.argsort(ORDER); GX, GY, TW, TH = 1.30, .665, 1.18, .55
cell = lambda i: V2(-5.85 + GX * (i % 10), 2.50 - GY * (i // 10)); r0 = np.random.default_rng(1); START_ = np.array([cell(i) for i in range(100)]); DELAY = r0.uniform(0, .35, 100)
low = [i for i in range(100) if ERR[i] < 0 and 20 < RANK[i] < 45][:1]; TEN = [*low, *[i for i in range(100) if RANK[i] > RANK[low[0]] + 4][3:75:8]][:10]; TOP = int(ORDER[0])


def tiles(m, c, v):
    for i in range(100):
        f = sm(DELAY[i], DELAY[i] + .65, v["sort"]); p = START_[i] * (1 - f) + cell(RANK[i]) * f + V2(0, .55 * np.sin(np.pi * f) * (1 if i % 2 else -1)); on = float(np.clip(v["show"] * 14 - i / 10, 0, 1))
        if on < .01: continue
        up = ERR[i] > 0; k = float(np.clip(v["tint"] * 12 - (i % 10) - .1 * (i // 10), 0, 1)); base = rgb("#C9C3B4"); col = mixed(base, rgb(WRONG) if up else rgb("#6D7F9E"), k); dim = 1 - .82 * max(v["ten"] * (i not in TEN), v["hund"] * (RANK[i] > 9))
        s = 1 + .035 * v["pulse"] * up * np.sin(4 * m.time) + .16 * v["ten"] * (i == low[0]) + .20 * v["hund"] * (i == TOP); c.save(); c.translate(*p); c.scale(s * on, s * on); (i == TOP and v["hund"] > .01) and glow(c, 0, 0, 1.2, WRONG, .8 * v["hund"]); (i == low[0] and v["ten"] > .01) and glow(c, 0, 0, 1.2, INK, .7 * v["ten"]); box(c, 0, 0, TW, TH, .08, col, dim)
        if k > .3: h = (.10 + .11 * min(1.6, abs(ERR[i]))) * (1 if up else -1); arrow(c, (0, -h), (0, h), .085, "#FFFFFF" if up else "#E7ECF7", dim * k, .20)
        else: [rect(c, -.45, .06 - .16 * j, .9 if j == 0 else .5, .06, "#4A4B52", dim) for j in range(2)]
        c.restore()
    if v["big"] > .01:
        for x, col, s in ((-3.4, "#6D7F9E", -1), (3.4, WRONG, 1)): z = v["big"]; glow(c, x, .2, 3.2, col, .4 * z); box(c, x, .2, 5.2 * z, 3.4 * z, .3, col, z); arrow(c, (x, .2 - s * (1.1 + .12 * np.sin(3 * m.time)) * z), (x, .2 + s * (1.1 + .12 * np.sin(3 * m.time)) * z), .34, "#FFFFFF", z, .95)
    if v["side"] > .01: arrow(c, (6.86, -3.1), (6.86, 2.7), .09, GOLD, v["side"], .34)


class Slips(VoiceScene):
    T, sid = T, "s05_slips"
    def construct(self):
        M = Painted(tiles, show=0., tint=0., sort=0., side=0., ten=0., hund=0., pulse=0., big=0.); self.add(M); tg = small("illustration", 6.75, 3.62); self.add(tg)
        self.play(M.to("big", 1.), run_time=.6); b1, b2 = label("too little", -3.4, -2.6, 66, "#B9C8E4", "BOLD"), label("too much", 3.4, -2.6, 66, REDDISH, "BOLD"); k1, k2 = plate("too little", -2.4, 3.48, 40, "#B9C8E4", "#6D7F9E"), plate("too much", 2.4, 3.48, 40, REDDISH, WRONG); self.on("a1", "little", d=-.3); self.go(FadeIn(b1), t=.3); self.on("a1", "much", 1 if [clean(w) for w, _ in HEARD["s05_slips"]["a1"]].count("much") > 1 else 0, d=-.3); self.go(FadeIn(b2), t=.3); self.on("a1", "here", d=-.2); self.play(M.to("big", 0.), M.to("show", 1., rate_func=linear), FadeOut(b1), FadeOut(b2), FadeIn(k1), FadeIn(k2), run_time=1.1)
        self.on("a1", "each", d=-.2); self.play(M.to("tint", 1., rate_func=linear), run_time=2.2); self.on("a1", "sort", d=-.2); self.play(M.to("sort", 1., rate_func=linear), M.to("side", 1.), run_time=3.6); self.play(M.to("pulse", 1.), run_time=.5); self.on("b1", "sink", d=-.2)
        lo = SurroundingRectangle(Rectangle(width=13.0, height=1.95).move_to([0, -2.82, 0]), buff=0, color="#B9C8E4", stroke_width=7, corner_radius=.12).set_z_index(5); self.go(Create(lo), t=.7); self.on("b1", "top", d=-.3); hi = SurroundingRectangle(Rectangle(width=13.0, height=.66).move_to([0, 2.50, 0]), buff=0, color=GOLD, stroke_width=9, corner_radius=.12).set_z_index(5); self.play(FadeOut(lo), Create(hi), run_time=.7)
        self.on("b1", "harder", d=-.2); self.play(Indicate(hi, scale_factor=1.03, color=GOLD), run_time=1.); bg = plate("search harder = find the judge’s mistakes", 0, -.35, 42, GOLD, GOLD); self.on("b1", "better", d=-.2); self.go(FadeIn(bg, scale=1.05), t=.45); self.on("c1", d=-.2)
        self.play(FadeOut(bg), FadeOut(hi), FadeOut(k1), FadeOut(k2), run_time=.35); self.on("c1", "10", d=-.3); t1 = label("best of 10", -3.2, 3.28, 48, INK, "BOLD"); self.play(M.to("ten", 1.), FadeIn(t1), run_time=.6); self.on("c1", "100" if any(clean(w) == "100" for w, _ in HEARD["s05_slips"]["c1"]) else "hundred", d=-.3); t2 = label("best of 100", 3.2, 3.28, 48, REDDISH, "BOLD"); self.play(M.to("ten", 0.), M.to("hund", 1.), FadeOut(t1), FadeIn(t2), run_time=.6); self.finish(END)
