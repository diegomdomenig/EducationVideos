"""11.2, scene 2: the questions are a handful from a large field, so every score has a range."""
from kit import *

T = dict(a1=0.4, b1=11.4, c1=21.0, d1=34.2, e1=42.4)
END = 55.7
MUSIC = [(0.0, 0.4), (10.9, 0.6), (20.4, 0.4), (33.8, 0.5), (41.8, 0.4), (55.0, 0.3)]
HOPS = [W0]; _h = np.random.default_rng(11)
def _score(c): return int(FIELD[c[1]:c[1] + 20, c[0]:c[0] + 25].sum())
_low = True
while len(HOPS) < 10:          # by turns a kind handful and an unkind one, as far as the field has them
    c = (int(_h.integers(1, 38)), int(_h.integers(1, 15)))
    if abs(c[0] - HOPS[-1][0]) > 9 and (_score(c) <= 396 if _low else _score(c) >= 403): HOPS.append(c); _low = not _low


class Start(Field):
    """The field, with a dial beside the sheet for as long as we're close."""
    base = Field.base | dict(temp=1., dial=1.)
    def draw(self, g, v, t):
        super().draw(g, v, t); a = v["dial"]
        if a > .01:
            x, y, r = -5.35, .75, 1.15; z = np.linspace(np.pi * 1.2, -np.pi * .2, 40); g.line([(x + r * np.cos(q), y + r * np.sin(q)) for q in z], C["edge"], .14, a); k = z[0] + (z[-1] - z[0]) * v["temp"] * .7; on = z[z >= k]; g.line([(x + r * np.cos(q), y + r * np.sin(q)) for q in on] if len(on) > 1 else [(x + r * np.cos(z[0]), y + r * np.sin(z[0]))] * 2, C["gold"], .14, a, .8); g.line([(x, y), (x + .85 * r * np.cos(k), y + .85 * r * np.sin(k))], C["ink"], .09, a, .4); g.disc(x, y, .14, C["ink"], a)


SAMPLE = np.random.default_rng(3).binomial(500, .8, 900)
class Grains(Canvas):
    """The scores of many handfuls. fill: share of the 900 that have landed. band: light on those within three and a half points."""
    base = dict(fill=0., band=0.); Y0 = -2.6; x = staticmethod(lambda p: (p - 80) * .98)
    def draw(self, g, v, t):
        n = int(min(v["fill"] * 945, 900)); s = SAMPLE[:n]; k = v["band"]; g.line([(-6.9, self.Y0 - .05), (6.9, self.Y0 - .05)], C["edge"], .035); g.rect(self.x(76.5), self.Y0, self.x(83.5), 2.85, C["a"], .10 * k, 0, .08)
        if n:
            u, pos, inv = np.unique(s, return_index=True, return_inverse=True); rank = np.zeros(n, int); seen = {}
            for i, q in enumerate(s): rank[i] = seen.get(q, 0); seen[q] = rank[i] + 1
            x = self.x(s / 5); y = self.Y0 + .05 + rank * .098; age = v["fill"] * 945 - np.arange(n); y = y + np.clip(1 - age / 40, 0, 1) ** 1.5 * (3.9 - y); far = np.abs(s / 5 - 80) > 3.5; hue = np.where(far[:, None], mixc(C["a"], C["red"], k), C["a"]); g.dots(x, y, hue, np.where(far, 1, .92), 5.4, .35)
        g.line([(0, self.Y0), (0, 2.85)], C["ink"], .05, .9, .5)


rx = lambda p: (p - 78.4) * 1.15
class Ranges(Canvas):
    base = dict(a=0., b=0., over=0.)
    def draw(self, g, v, t):
        k = v["over"]; g.rect(rx(76.5), -3.0, rx(80.7), 3.25, C["gold"], .16 * k, .1 * k, .06)
        for name, y, m, w, hue in (("a", 1.7, 80, 3.5, C["a"]), ("b", -1.45, 77, 3.7, C["b"])):
            f = v[name]; g.rect(rx(m - w), y - 1.1, rx(m + w), y + 1.1, hue, .10, 0, .16, hue, .035, .45); w = w * f
            if f < .01: continue
            y += .05 * np.sin(t * 1.4 + m); g.rect(rx(m - w), y - 1.1, rx(m + w), y + 1.1, hue, .95, .3, .14); g.line([(rx(m), y - 1.1), (rx(m), y + 1.1)], C["dark"], .09, 1)
            for q in (-1, 1): g.line([(rx(m + q * w), y - 1.35), (rx(m + q * w), y + 1.35)], hue, .14, 1, .5)


class LuckyScene(Sc):
    sid, T = "s02", T
    def construct(self):
        m = Start(HOPS); tg = tag(); la = label("A", 0, 3.3, 50, AT); self.play(m.come(.3), FadeIn(tg), FadeIn(la), run_time=.3); tt = label("temperature", -5.35, -1.05, 32, INK); self.on("a1", "set", d=-.2); self.play(FadeIn(tt), run_time=.3); self.on("a1", "temperature"); self.play(m.to("temp", 0), run_time=.9); z = label("0", -5.35, -1.75, 50, GOLD); self.play(FadeIn(z), run_time=.25)
        L = [label(s, 5.3, y, 54, INK) for s, y in (("400", 1.9), ("401", .7), ("400", -.5))]; self.on("a1", "give", d=-.2); self.play(FadeIn(L[0]), run_time=.3); self.on("a1", "same", d=-.1); m.set(flip=1); self.play(FadeIn(L[1]), run_time=.3); self.on("a1", "every", d=.1); m.set(flip=0); self.play(FadeIn(L[2]), run_time=.3); self.on("a1", "hardly"); self.play(*[bump(x, 1.15) for x in L], run_time=.7)
        # ---- the field
        self.until(T["b1"]); self.play(FadeOut(VGroup(*L, tt, z, la)), m.to("dial", 0), run_time=.3); self.play(m.to("zoom", 1), run_time=self.left("b1", "out", d=.5)); pl = RoundedRectangle(width=4.6, height=1.0, corner_radius=.14, stroke_width=0, fill_color="#0E1017", fill_opacity=.92).move_to([0, -3.15, 0]).set_z_index(6); w = label("score", -1.05, -3.33, 40, SAND).set_z_index(7); c = count(lambda: m.score() / 5, .95, -3.33, 50, AT, "{:.1f}%"); c.set_z_index(8); self.on("b1", "reached", d=-.45); tg.set_opacity(0); self.play(FadeIn(pl), FadeIn(w), run_time=.25); self.add(c)
        self.play(m.to("hop", 1), run_time=1.1); self.play(m.to("hop", 3), run_time=2.0, rate_func=linear); self.play(m.to("hop", 9), run_time=self.left("c1", "but", d=-.15), rate_func=linear); c.clear_updaters()
        # ---- the range
        bye(self, .25); h = Grains(); tg = tag(); ax = VGroup(*[label(f"{p}%", Grains.x(p), -3.2, 32, SAND) for p in (74, 77, 80, 83, 86)]); self.play(h.come(.25), FadeIn(ax), FadeIn(tg), run_time=.25); self.play(h.to("fill", 1), run_time=self.left("c1", "19", d=-.4), rate_func=linear); self.on("c1", "19", d=-.2); q = typed(["19 of 20", "handfuls"], -6.6, 2.35, 42, .68, AT); self.play(h.to("band", 1), FadeIn(q), run_time=.6); self.on("c1", "3", d=-.1); e = typed(["± 3.5", "points"], 4.1, 2.35, 42, .68, AT); self.play(FadeIn(e), run_time=.3); self.on("c1", "whole", d=-.3); f = label("the whole field: 80%", 0, 3.2, 36, INK); self.play(FadeIn(f), run_time=.3); self.on("c1", "range"); self.play(bump(e, 1.2), run_time=.8)
        # ---- two ranges
        self.until(T["d1"] - .3); bye(self); r = Ranges(); tg = tag(); A_ = label("A", -3.6, 1.35, 120, AT); B_ = label("B", 4.0, -1.8, 120, BT); self.play(r.come(.2), r.to("a", 1), FadeIn(A_), FadeIn(tg), run_time=.6); na = VGroup(label("76.5", rx(76.5) + .95, 1.5, 56, "#2A1608"), label("83.5", rx(83.5) - .95, 1.5, 56, "#2A1608")); self.play(FadeIn(na), run_time=.25); self.on("d1", "heres", 1, -.2); nb = VGroup(label("73.3", rx(73.3) + .95, -1.65, 56, "#06211D"), label("80.7", rx(80.7) - .95, -1.65, 56, "#06211D")); self.play(r.to("b", 1), FadeIn(B_), FadeIn(nb), run_time=.6); self.on("d1", "overlap"); self.play(r.to("over", 1), run_time=.6)
        self.on("d1", "handed", d=-.3); k = plate("kind questions?", rx(80), 1.7, 36, AT); self.play(FadeIn(k), run_time=.3); self.on("d1", "unkind", d=-.4); u = plate("unkind ones?", rx(77), -1.45, 36, BT); self.play(FadeIn(u), run_time=.3)
        # ---- the gap
        self.until(T["e1"] - .3); bye(self); p = Gap(w=.05); W = rulerwords(0, 34, 1.35).shift(DOWN * .15); tg = tag(); self.play(p.come(.2), FadeIn(W), FadeIn(tg), run_time=.3); self.on("e1", "goes", d=-.6); self.play(p.to("w", 5.09), run_time=1.); lo, hi = label("−2.1", gx(-2.1), 1.25, 40, INK), label("8.1", gx(8.1), 1.25, 40, INK); self.on("e1", "two", 1); self.play(FadeIn(lo), run_time=.3); self.on("e1", "eight"); self.play(FadeIn(hi), run_time=.3); self.on("e1", "zero"); self.play(bump(W[0], 1.6), run_time=.6); s = stamp("1 in 4", 2.2, 2.75, 72); self.on("e1", "inside", d=0); self.play(slam(s))
        self.on("e1", "if", d=-.25); bye(self); m = Field([(3, 3)], zoom=1., two=1.); m.other = (36, 12); tw = VGroup(plate("A's exam", (3 + 12.5 - 32) * W_ / 64, 0.05 + 4 - (3 + 21.6) * W_ / 64 , 44, AT), plate("B's exam", (36 + 12.5 - 32) * W_ / 64, 4 - (12 - 1.8) * W_ / 64, 44, BT)); self.play(m.come(.25), FadeIn(tw), run_time=.3); self.close(END, .3)
