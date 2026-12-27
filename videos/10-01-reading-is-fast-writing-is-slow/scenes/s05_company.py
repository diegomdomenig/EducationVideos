"""10.1, scene 5: many people's words on one trip. Counts: experiments/door.py. The 64 answers: Pope et al. 2022, Table 2 and p. 10."""
from kit import *

T = dict(a1=0.4, b1=12.3, b2=22.1, c1=31.4, d1=44.8)
END = 57.0
MUSIC = [(0, .5), (6, .7), (12, .6), (22, .7), (31, .4), (37, .8), (45, .6), (54, .3), (57, .4)]


class Bar(Canvas):
    base = dict(n=1.)
    def draw(self, g, v, t):
        timebar(g, -6.6, 6.6, -1.7, 2.2, 1., v["n"] * CHOP / FETCH, 0., t, 1., 1., v["n"]); p = (np.arange(40) * .618 + t * .09) % 1
        for a, b in zip(p, rnd(9, 40)): g.line([(-6.5 + 12.7 * a, .45 + 1.6 * b), (-6.2 + 12.7 * a, .45 + 1.6 * b)], C["ink"], .035, .55)


class Many(Canvas):
    """One answer of 64 tokens fills the frame; the camera pulls back, and it's one of 64."""
    base = dict(wrote=0., out=0.)
    def draw(self, g, v, t):
        z = 1 + 7.6 * (1 - v["out"]) ** 2.2; cw, ch = 13.4 / 8, 6.5 / 8; c0 = (3, 3); cx, cy = -6.7 + (c0[1] + .5) * cw, 3.65 - (c0[0] + .5) * ch; ox, oy = cx * v["out"], cy * v["out"] + .4 * (1 - v["out"]); i, j = np.mgrid[0:8, 0:8]; q = i * 8 + j; f = np.clip(v["wrote"] - q, 0, 1); new = np.exp(-np.maximum(v["wrote"] - 1 - q, 0) / 2.5) * f * (v["wrote"] < 63.9)
        for a in range(8):
            for b in range(8):
                x, y = ox + (-6.7 + (b + .5) * cw - cx) * z, oy + (3.65 - (a + .5) * ch - cy) * z
                if abs(x) > 7.2 + cw * z / 2 or abs(y) > 4.1 + ch * z / 2: continue
                me = (a, b) == c0; col = C["idle"] * .7 + ((C["gold"] * .85 if me else C["pale"] * .8) - C["idle"] * .7) * f[..., None]; col = col + (C["gold"] - col) * new[..., None]; al = 1. if me else float(np.clip(v["out"] * 5, 0, 1)); w, h = cw * z * .46, ch * z * .45; g.tiles(col, (x - w, y - h, x + w, y + h), .16, al); g.lampgrid(al * new + .15 * me * f, (x - w, y - h, x + w, y + h), C["gold"], .5)
                if me: g.rect(x - w - .04, y - h - .04, x + w + .04, y + h + .04, C["gold"], 0, 0, .05, C["gold"], .03, v["out"])


class People(str):
    """1 person, 2 people."""
    def format(self, x): return self[:].replace("#", f"{x:,.0f} " + ("person" if round(x) == 1 else "people"))


def readout(e):
    """People below, what a written word costs the chip above. Both ask trip()."""
    return VGroup(), count(lambda: e["people"], 0, -3.45, 48, INK, People("# on one trip")), count(lambda: trip(e["people"], e["notes"])["times"], 0, 3.3, 46, GOLD, "a written word costs {:,.1f} × a read one")


class CompanyScene(Sc):
    sid, T = "s05", T
    def construct(self):
        e = Engine(pace=.26); N = ends(e); self.play(e.come(.2), FadeIn(N), run_time=.35); you = label("your word", 2.3, 3.3, 44, GOLD); self.on("a1", "only", d=-.2); self.play(FadeIn(you), run_time=.3); self.on("a1", "somebody", d=.4); e.set(people=2.); some = label("somebody else's", -2.2, 3.3, 44, INK); self.play(FadeIn(some), run_time=.3); self.on("a1", "climb", d=0); e.set(people=3.); self.on("a1", "fetched", d=-.2); w = plate("the weights: fetched once", 0, -3.4, 40, GOLD); self.play(FadeIn(w), run_time=.3)
        self.until(T["b1"] - .3); bye(self); b = Bar(); l1 = says("the door: still 4.8 ms", -6.6, 2.6, 48, INK); self.play(b.come(.2), FadeIn(l1), run_time=.35); n = count(lambda: b["n"], -3.1, -2.55, 50, GOLD, People("words for #")); self.add(n); self.on("b1", "hundred", d=-.3); self.play(UpdateFromAlphaFunc(b.v["n"], lambda q, a: q.set_value(100 ** a)), run_time=self.left("b1", "chopping", d=.2)); n.clear_updaters(); self.on("b1", "less", d=-.1); l2 = says("1.6 ms of chopping", -6.6, -3.45, 50, WARM); self.play(FadeIn(l2), run_time=.3); self.on("b1", "still", d=-.1); l3 = plate("still waiting", 2.3, -.75, 48, INK); self.play(FadeIn(l3), run_time=.3)
        # ---- a hundred rivers
        self.until(T["b2"] - .25); self.swap(t=.25); e = Engine(people=1., stay=0., pace=.3, start=.2); N = ends(e); _, pp, cost = readout(e); self.play(e.come(.2), FadeIn(N), run_time=.35); self.add(pp); self.on("b2", "produced", d=-1.0); self.play(UpdateFromAlphaFunc(e.v["people"], lambda q, a: q.set_value(100 ** a)), e.to("stay", 1), run_time=1.8); self.on("b2", "cost", d=-.1); _, _, cost = readout(e); self.play(FadeIn(cost), run_time=.3)
        # ---- 64 answers
        self.until(T["c1"] - .3); [q.clear_updaters() for q in (pp, cost)]; bye(self); m = Many(wrote=64.); s = src("Pope et al. 2022, Table 2 and p. 10"); self.play(m.come(.2), FadeIn(s), run_time=.35); self.on("c1", "googles", d=-.1); self.play(m.to("wrote", 0), run_time=.3); ck = count(lambda: m["wrote"] / 64 * 1.82, 0, -3.55, 54, GOLD, "{:.2f} s"); self.add(ck); self.play(m.to("wrote", 64), run_time=1.82, rate_func=linear); self.on("c1", "writing", d=-.4); self.play(m.to("out", 1), run_time=1.6, rate_func=smooth); self.play(m.to("wrote", 0), run_time=.3); self.play(m.to("wrote", 64), run_time=1.82, rate_func=linear); ck.clear_updaters(); l = label("64 answers at once", -4.0, -3.55, 42, INK); self.play(FadeIn(l), run_time=.35); self.play(m.to("wrote", 0), run_time=.3); self.play(m.to("wrote", 64), run_time=1.82, rate_func=linear)
        # ---- everybody on board
        self.until(T["d1"] - .3); bye(self); e = Engine(people=100., stay=1.); N = ends(e); _, pp, cost = readout(e); self.play(e.come(.2), FadeIn(N), run_time=.3); self.add(pp, cost); self.play(e.to("people", 295), run_time=self.left("d1", "chopping", d=1.0), rate_func=smooth); [q.clear_updaters() for q in (pp, cost)]; self.on("d1", "chef", d=0); self.play(Indicate(N[1], 1.2, WARM), run_time=.7); self.on("d1", "written", d=0); self.play(Indicate(cost, 1.1, GOLD), run_time=.8); self.on("d1", "why", d=-.1); q = plate("so why any gap?", 0, .2, 50, GOLD, GOLD); self.play(FadeIn(q), run_time=.35); self.close(END, .3)
