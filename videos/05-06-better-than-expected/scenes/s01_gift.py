"""5.6, scene 1: ten points for everybody, and the tree settles on nine. Ten runs, then ten thousand."""
from kit import *

T = dict(a1=0.5, a2=12.3, b1=17.7, b2=26.1, c1=36.0)
END = 44.2
MUSIC = [(0, .5), (8, .7), (12, .35), (18, .6), (25, .3), (28, .7), (37, .2), (40, .8)]
SECOND = np.array(RUN["second run"]); BAD = 19
KIND = np.array([int(x) for x in RUN["outcomes"]]); COL = {0: "#7C8496", 1: "#FFDF6B", 2: WRONG}


def redden(t, c, v):
    """The path that wins although it's wrong, in red."""
    if v["bad"] < .01: return
    L = t.L; j = BAD; o = v["bad"] * v["a"]; ink(c, WRONG, o); c.rectangle(L["root"][j // 3] + L["lo"][j], Y0, L["own"][j], YT - Y0 + .01); c.fill()
    for k in (0, 1): l, r, y = edges(L, j, k); c.move_to(l[0], y[0]); [c.line_to(q, w) for q, w in zip(l[1:], y[1:])]; [c.line_to(q, w) for q, w in zip(r[::-1], y[::-1])]; c.close_path(); c.fill()
    x = L["leaf"][j]; c.save(); c.translate(x, Y2); c.scale(max(L["own"][j] / 2, .1), .18); c.arc(0, 0, 1, 0, np.pi); c.restore(); c.fill()


def picture(kinds, n=200):
    a = np.zeros((50, 200, 4), np.uint8)
    for k in COL: r = (rgb(COL[k]) * 255).astype(np.uint8); m = kinds.reshape(200, 50).T == k; a[m] = [r[2], r[1], r[0], 255]
    return a
WALLS = [picture(KIND), picture(np.concatenate([np.full((KIND == k).sum(), k) for k in (1, 0, 2)])), picture(np.ones(10000, int))]
S = .054; WX, WH, WW = -4.15, 50 * S, 200 * S
def walls(m, c, v):
    """Ten thousand runs, a dot each, filled from the left: with the gift on top, without it below."""
    def one(img, y, share, a):
        if a < .01 or share < .001: return
        img = img.copy(); s = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_ARGB32, 200, 50); c.save(); c.rectangle(WX, y, WW * share, WH); c.clip(); c.translate(WX, y); c.scale(S, S); p = cairo.SurfacePattern(s); p.set_filter(cairo.FILTER_NEAREST); c.set_source(p); c.paint_with_alpha(a); c.restore()
        ink(c, BG, a); c.set_line_width(.009)
        for k in range(int(200 * share) + 1): c.move_to(WX + k * S, y); c.line_to(WX + k * S, y + WH)
        for k in range(51): c.move_to(WX, y + k * S); c.line_to(WX + WW * share, y + k * S)
        c.stroke()
    a = v["a"]; y = -1.35 + 1.80 * v["up"]; one(WALLS[0], y, v["n"], a); one(WALLS[1], y, v["n"], a * v["sort"]); one(WALLS[2], -3.15, v["m"], a)


class Gift(VoiceScene):
    T, sid = T, "s01_gift"
    def construct(self):
        t = Tree(extra=redden, gold=1., bad=0.); N, plates, tiles = t.labels(); lx = [t.leaf(j)[0] for j in range(27)]
        pts = lambda w, l, s: VGroup(*[label(w if j == WIN else l, lx[j], 2.80 if j % 2 == 0 else 3.32, s + 14 if j == WIN else s, GOLD if j == WIN else INK, "BOLD") for j in range(27)]).set_z_index(4)
        z, ten = pts("1", "0", 38), pts("11", "10", 34); self.add(t); self.play(*[FadeIn(m) for m in (t, z, plates, tiles)], run_time=.4); w = plate("+10 for everybody", 4.6, -2.6, 40, GOLD, GOLD)
        self.on("a1", "10", d=-.2); self.play(FadeIn(w, scale=.9), LaggedStart(*[AnimationGroup(FadeOut(a, shift=UP * .3), FadeIn(b, shift=UP * .3)) for a, b in zip(z, ten)], lag_ratio=.03), run_time=1.1)
        self.on("a1", "11", d=-.3); self.go(Indicate(ten[WIN], color=GOLD, scale_factor=1.35), t=.7); [t.shoot(t.time + .28 * k, .9, j) for k, j in enumerate((14, 2, 22, 9, 6, 18, 0, 25, 11, 19))]
        self.on("a1", "best", d=-.3); self.go(Indicate(ten[WIN], color=GOLD, scale_factor=1.35), t=.7)
        # ---- it settles on nine: the second of our runs
        self.on("a1", "exactly", d=-.2); self.play(FadeOut(ten), FadeIn(N), run_time=.35); end = self.real(self.t("a2", "9", d=0.)); r = np.random.default_rng(3); marks = (4, 7, 10, 13, 17, 20, 24, 30, 40, 50); dt = (end - self.renderer.time) / len(marks); base = t.time; nine = t.follow(label("9", 0, 2.72, 84, WRONG, "BOLD").set_z_index(7), lambda L: L["leaf"][BAD]); prev = SECOND[0] / SECOND[0].sum()
        for i, k in enumerate(marks):
            p = SECOND[k] / SECOND[k].sum(); [t.shoot(base + i * dt + dt * q / 3, .8, int(r.choice(27, p=prev))) for q in range(3)]; prev = p
            self.play(t.policy(p), *([t.to("bad", 1.)] if i == 5 else []), *([FadeOut(N[BAD]), FadeIn(nine)] if i == 8 else []), run_time=dt, rate_func=linear)
        self.on("a2", "certain", d=-.3); pc = plate("95% sure", -4.6, -2.6, 46, WRONG, WRONG); self.go(FadeIn(pc), t=.3); self.on("a2", "9", 1, d=-.1); self.go(Indicate(nine, color=WRONG, scale_factor=1.5), t=.7)
        # ---- ten runs
        self.until(self.T["b1"] - .1); F, ends = forest("ten trees, gift"); F.set(a=0.); self.add(F); left = [m for k, m in enumerate(N) if k != BAD]; self.play(*[FadeOut(m) for m in (*left, nine, plates, tiles, w, pc)], t.to("a", 0.), F.to("a", 1.), run_time=.45); self.remove(t, N)
        self.on("b1", "here", d=-.2); self.play(F.to("t", 1.), run_time=self.left("b1", "found", d=-.1), rate_func=smooth); good = [k for k in range(10) if RUN["ten trees, gift"][-1][k].index(max(RUN["ten trees, gift"][-1][k])) == WIN]
        self.play(*[FadeIn(ends[k], scale=1.4) for k in good], F.to("lit", 1.), run_time=.45); self.on("b1", "7", d=-.2); self.play(LaggedStart(*[FadeIn(ends[k], scale=1.4) for k in range(10) if k not in good], lag_ratio=.15), run_time=1.)
        # ---- ten thousand runs
        self.until(self.T["b2"] - .1); W = Painted(walls, live=False, a=1., n=0., m=0., sort=0., up=0.); self.add(W); h1 = VGroup(label("+10", -5.55, -.05, 62, GOLD, "BOLD"), label("10,000 runs", -5.55, -.70, 32, SOFT)); self.play(FadeOut(ends), F.to("a", 0.), FadeIn(h1), run_time=.4); self.remove(F)
        self.play(W.to("n", 1.), run_time=self.left("b2", "last", d=0.), rate_func=linear); self.on("b2", "not", d=-.3); self.play(W.to("sort", 1.), run_time=.7); g = plate("32%", WX + .16 * WW, -.02, 62, GOLD, GOLD); self.on("b2", "third", d=-.2); self.go(FadeIn(g, scale=1.2), t=.3); wr = plate("ended somewhere else", WX + .66 * WW, -.02, 44); self.on("b2", "ended", d=0.); self.go(FadeIn(wr), t=.3)
        self.on("b2", "without", d=-.6); h2 = VGroup(label("+0", -5.55, -1.85, 62, INK, "BOLD"), label("10,000 runs", -5.55, -2.5, 32, SOFT)); self.play(W.to("up", 1.), VGroup(h1, g, wr).animate.shift(UP * 1.8), run_time=.6); self.play(FadeIn(h2), W.to("m", 1.), run_time=.6); f = plate("100%", WX + .5 * WW, -1.82, 62, GOLD, GOLD); self.on("b2", "all", d=-.1); self.go(FadeIn(f, scale=1.2), t=.3)
        # ---- the question
        self.until(self.T["c1"]); t = Tree(extra=redden, gold=1., bad=0., a=0.); _, plates, tiles = t.labels(); z, ten = pts("1", "0", 38), pts("11", "10", 34); self.add(t); self.play(*[FadeOut(m) for m in (h1, g, wr, h2, f)], W.to("a", 0.), t.to("a", 1.), *[FadeIn(m) for m in (z, plates, tiles)], run_time=.45); self.remove(W)
        q = plate("+10", 0, .25, 120, GOLD, GOLD).set_z_index(12); self.play(FadeIn(q, scale=1.6), run_time=.3); fly = VGroup(*[label("+10", 0, .25, 34, GOLD, "BOLD") for _ in range(27)]).set_z_index(11); self.add(fly)
        self.play(LaggedStart(*[m.animate.move_to(b) for m, b in zip(fly, ten)], lag_ratio=.03), FadeOut(z), run_time=1.1); self.play(FadeOut(fly), FadeIn(ten), run_time=.25); self.on("c1", "damage", d=-.6); self.play(FadeOut(q), t.policy(SECOND[50] / SECOND[50].sum()), t.to("bad", 1.), run_time=.7); self.until(self.T["c1"] + 4.0); v = veil(.97, 22); self.play(FadeIn(v), run_time=.2)
        e = VGroup(label("Better Than Expected", 0, .1, 88, INK, "BOLD"), label("baselines", 0, -1.0, 56, GOLD, "BOLD")).set_z_index(26); self.go(FadeIn(e), t=.4); self.finish(END)
