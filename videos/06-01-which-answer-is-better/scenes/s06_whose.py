"""6.1, scene 6: whose wire is it, and how hard should a model push on it?"""
from kit import *

T = dict(a1=0.5, b1=8.2, c1=21.3, d1=35.3)
END = 50.9
MUSIC = [(0, .5), (8, .55), (20, .5), (35, .4), (46, .6), (50, .3)]


def group(m, c, v):
    """Two rows of people. out: the first crowd walks off to the left while the cooks walk in from the right. sink: the camera follows the wire upwards."""
    for who, sh in ((0, -15.5 * sm(v["out"])), (1, 15.5 * (1 - sm(v["out"])))):
        if abs(sh) > 15: continue
        for k in sorted(range(15), key=lambda k: k < 8, reverse=True):
            back = k < 8; x = (-6.4 + 1.83 * k) if back else (-5.5 + 1.83 * (k - 8)); y = (-2.85 if back else -3.95) - v["sink"]; walk = abs(np.sin(9 * m.time + 2 * k)) * .12 * (0 < v["out"] < 1); hot = max([1 - (m.time - t0) / 1.0 for t0, j in getattr(m, "lit", []) if j == k and 0 <= m.time - t0 < 1.0] + [0.])
            q = .62 if back else 1.; col = rgb(BG) * (1 - q) + rgb(INK) * q; person(c, x + sh, y + walk + .03 * np.sin(3 * m.time + k), 1.95, col * (1 - .8 * hot) + rgb(GOLD) * .8 * hot, v["a"], hat=who, light=hot)


def raters(m, c, v):
    """The people of the experiment, and the researchers who trained them. A pale thread runs from the researchers up to the wire."""
    a = v["a"]
    for k in range(5): person(c, -6.0 + 1.12 * k, -3.45 + .03 * np.sin(3 * m.time + k), 1.9, INK, a)
    for k in range(3): person(c, 3.0 + 1.55 * k, -3.45 + .03 * np.sin(3 * m.time + 2 * k), 2.45, GOLD, a * v["r"], light=.55 + .4 * v["l"])
    if v["ar"] > .01: chunk(c, -.75, -.75 + 2.7 * v["ar"], -2.6, .95, GOLD, a)


ST = [("sample", np.pi), ("score", np.pi / 2), ("update", 0.)]
def loop(m, c, v):
    a = v["a"]; R = 2.75; cy = -.35
    if a < .01: return
    ink(c, SOFT, .35 * a); c.set_line_width(.09); c.arc(0, cy, R, 0, 7); c.stroke(); th = np.pi - 1.5 * m.time
    for k in range(26): q = th + .045 * k; disc(c, R * np.cos(q), cy + R * np.sin(q), .15 * (1 - k / 28), GOLD, (1 - k / 26) * a)
    tower(c, 0, cy - R + .35, 2.6, m.time, a, 2, .24); calculator(c, v["cx"], cy + R - .15, 2.0, 0., a * v["ca"])
    if v["ra"] > .01: tower(c, 0, cy + R - .25, 2.6, m.time, a * v["ra"], 2, .24); box(c, 0, cy + R - .25, 2.95, 1.75, .15, GOLD, a * v["ra"], .07)


def leash(m, c, v):
    """The pale thread that tightens behind the bead."""
    a = v["l"]
    if a < .01: return
    x0, x1, y = -4.6, m.x(0) - .9, m.at(0)[1]; s = v["slack"]; xs = np.linspace(0, 1, 40); pts = [(x0 + (x1 - x0) * q, y - 1.5 * s * 4 * q * (1 - q) + (1 - s) * .035 * np.sin(np.pi * q) * np.sin(60 * m.time)) for q in xs]; stroke(c, pts, .5, "#FFF6D6", .10 * a); stroke(c, pts, .3, "#FFF6D6", .14 * a); stroke(c, pts, .13, "#FFF6D6", .95 * a); disc(c, x0, y, .3, "#FFF6D6", a)


class Whose(VoiceScene):
    T, sid = T, "s06_whose"
    def construct(self):
        W = Wire((0., 2., -1.), u=3.2, off=-1.9, y=.2); fs, fl, fd = W.flag(0, SHORT, 1.65, 42), W.flag(1, LONG, 1.65, 42), W.flag(2, DONE, 1.65, 42); self.add(W); self.play(*[FadeIn(f) for f in (fs, fl, fd)], run_time=.35)
        self.on("a1", "good", d=-.3); g = label("= how good?", 0, -2.35, 130, INK, "BOLD"); self.play(FadeIn(g), W.to("y", .7), *[W.to(f"l{i}", 1.) for i in range(3)], run_time=.35); self.play(*[W.to(f"l{i}", 0.) for i in range(3)], run_time=.4)
        self.on("a1", "never", d=-.3); E = Painted(lambda m, c, v: pot(c, 0, -.55, 7.2, m.time, v["a"]), a=0.); self.add(E); self.play(E.to("a", 1.), FadeOut(g), *[FadeOut(f) for f in (fs, fl, fd)], W.to("a", 0.), run_time=.4); no = VGroup(Line(A(-3.4, -3.2), A(3.4, 2.4), color=WRONG, stroke_width=26), Line(A(-3.4, 2.4), A(3.4, -3.2), color=WRONG, stroke_width=26)); self.on("a1", "egg", d=-.1); self.play(Create(no), run_time=.3)
        G = Painted(group, a=0., out=0., sink=0., z=-6); G.lit = []; self.add(G); self.on("a1", "these", d=-.4); il = tag(); W.set(y=1.5); self.play(E.to("a", 0.), FadeOut(no), G.to("a", 1.), W.to("a", 1.), *[FadeIn(f) for f in (fs, fl, fd)], FadeIn(il), run_time=.4); self.remove(E)
        def cast(k, i, wait=0., s=.6): x, y = (-6.4 + 1.83 * k, -2.85) if k < 8 else (-5.5 + 1.83 * (k - 8), -3.95); G.lit.append((G.time + wait, k)); W.vote((x, y + 1.55 - G["sink"]), i, W.time + wait, .55, s=s)
        for n, (k, i) in enumerate(((9, 1), (3, 1), (12, 0), (6, 1))): cast(k, i, .16 * n)
        pk = label("what these people picked", 0, -.3, 52, GOLD, "BOLD"); self.play(FadeIn(pk), run_time=.3)
        # ---- cooks walk in and take the first crowd's place, and two beads change places
        self.on("b1", "cooks", d=-1.3); ck = label("fifteen cooks", 0, -.3, 58, GOLD, "BOLD"); self.play(FadeOut(pk), run_time=.2); self.play(G.to("out", 1.), FadeIn(ck, rate_func=lambda t: min(1., 4 * t)), run_time=1.3, rate_func=linear)
        self.on("b1", "beads", d=-.3); self.play(FadeOut(ck), FadeOut(fd), run_time=.15); self.play(W.to("k2", 0.), W.to("Z", 1.25), W.to("cx", 1.3), W.to("y", .95), G.to("sink", 1.55), run_time=.6); fl.clear_updaters(); W.fl.pop(1); self.play(FadeOut(fl), run_time=.15); W.v["k1"].set_value(1.); fl2 = W.flag(1, LONG, -1.42, 38)
        for n in range(8): cast((n * 7) % 15, (0, 0, 1, 0)[n % 4], .16 * n, .7)
        self.play(FadeIn(fl2), run_time=.15); self.play(W.to("p1", -.62), W.to("p0", .75), W.to("p2", -2.2), W.to("cx", -1.7), run_time=1.1); self.on("b1", "fit", d=-.2); self.play(W.to("l0", 1.), W.to("ring", 1.), run_time=.25); self.play(W.to("ring", 0.), W.to("l0", 0.), run_time=.8)
        # ---- the raters, and the researchers they were trained to agree with
        self.on("b1", "summaries", d=-.9); src = source("Stiennon et al. 2020, section 3.3"); K_ = Painted(raters, a=0., r=0., l=0., ar=0., z=-6); self.add(K_); hd = label("the raters", -3.76, -.95, 60, INK, "BOLD"); self.play(G.to("a", 0.), K_.to("a", 1.), FadeOut(fl2), FadeOut(fs), W.to("k1", 0.), W.to("k0", 0.), W.to("Z", 1.), W.to("cx", 0.), W.to("y", 1.9), W.to("p0", .1), W.to("p1", 1.4), W.to("p2", -.9), FadeIn(src), FadeOut(il), FadeIn(hd), run_time=.6); self.remove(G)
        self.on("b1", "trained", d=-.2); self.play(K_.to("ar", 1.), run_time=.45); self.on("b1", "researchers", d=-.4); rs = label("the researchers", 3.75, -.55, 60, GOLD, "BOLD"); self.play(K_.to("r", 1.), FadeIn(rs), run_time=.35); self.on("b1", "whose", d=-.3); self.play(W.to("wg", 1.), *[W.to(f"g{i}", 1.) for i in range(3)], K_.to("l", 1.), run_time=.5); self.play(W.to("ring", .7), run_time=.2); self.play(W.to("ring", 0.), run_time=.6)
        # ---- a gap on a wire, and the loop
        self.until(self.T["c1"] - .1); self.play(*[FadeOut(m) for m in (hd, rs, src)], K_.to("a", 0.), W.to("a", 0.), run_time=.35); self.remove(K_); W.fl.clear(); W.set(p0=0., p1=2., v1=1., v2=0., g0=0., g1=0., wg=0., k0=1., k1=1., off=-3.5, y=.9, bdy=-1.05, Z=1.); W.v["u"].set_value(3.5); fs, fl = W.flag(0, SHORT, 1.7, 50), W.flag(1, LONG, 1.7, 50); self.play(W.to("a", 1.), FadeIn(fs), FadeIn(fl), run_time=.35); self.on("c1", "gap", d=-.2); gp = label("a gap of 2", 0, -.95, 60, GOLD, "BOLD"); self.play(W.to("br", 1.), FadeIn(gp), run_time=.35)
        self.on("c1", "model", 0, d=-.3); TW = Painted(lambda m, c, v: tower(c, 0, -2.95, 11.5, m.time, v["a"], 2, .085), a=0.); self.add(TW); self.play(TW.to("a", 1.), run_time=.4)
        self.on("c1", "so", d=-.1); P = Painted(loop, a=0., cx=0., ca=1., ra=0.); self.add(P); self.play(FadeOut(fs), FadeOut(fl), FadeOut(gp), W.to("a", 0.), TW.to("a", 0.), P.to("a", 1.), run_time=.45); self.remove(TW); lb = [label("score", 3.0, 2.55, 54, INK, "BOLD"), label("sample", -4.7, -.5, 54, INK, "BOLD"), label("update", 4.7, -.5, 54, INK, "BOLD")]; self.play(*[FadeIn(x) for x in lb], run_time=.3)
        self.on("c1", "judge", d=-.4); self.play(P.to("cx", -5.0), P.to("ca", 0.), run_time=.45); rm = label("reward model", -3.95, 2.55, 48, GOLD, "BOLD"); self.play(P.to("ra", 1.), FadeIn(rm), run_time=.4); self.on("c1", "answers", 1, d=-.3); pw = VGroup(label("answers that", 0, -.25, 40, GOLD, "BOLD"), label("people would pick", 0, -.9, 40, GOLD, "BOLD")); self.play(FadeIn(pw), run_time=.4)
        # ---- a guess
        self.on("d1", "calculator", d=-.5); K = Painted(lambda m, c, v: (calculator(c, -3.6, .2, 4.6, v["lamp"], v["a"]), tower(c, 3.6, .2, 4.6, m.time, v["b"], 3, .25)), a=0., b=0., lamp=1.); self.add(K); self.play(*[FadeOut(x) for x in (*lb, rm, pw)], P.to("a", 0.), K.to("a", 1.), run_time=.45); self.remove(P); k1 = label("never wrong about a sum", -3.45, -3.1, 38, INK, "BOLD"); self.on("d1", "never", d=-.1); self.play(FadeIn(k1), run_time=.3); self.on("d1", "judge", d=-.2); self.play(K.to("b", 1.), run_time=.35); k2 = label("a guess, from votes", 3.6, -3.1, 42, GOLD, "BOLD"); self.on("d1", "guessing", d=-.2); self.play(FadeIn(k2), run_time=.3)
        self.on("d1", "training", d=-.5); B = Wire((0.,), extra=leash, u=1., off=-2.6, y=.3, r=.95, k0=0., g0=1., l=1., slack=1., z=-3, a=0.); self.add(B); self.play(K.to("a", 0.), K.to("b", 0.), FadeOut(k1), FadeOut(k2), B.to("a", 1.), run_time=.45); self.remove(K); sc = label("score  →", 0, 1.3, 84, GOLD, "BOLD"); sc.add_updater(lambda q: q.move_to([min(B.x(0) + .2, 4.3), 1.85, 0])); self.add(sc); self.play(B.to("off", 2.0), B.to("slack", .35), run_time=1.7, rate_func=linear); self.play(B.to("off", 4.3), B.to("slack", 0.), run_time=1.3); self.play(B.to("off", 4.05), B.to("ring", .15), run_time=.4); hh = label("how hard?", 0, -2.75, 130, GOLD, "BOLD"); self.on("d1", "hard", d=-.2); self.play(FadeIn(hh), run_time=.35)
        for x in (4.45, 4.1, 4.5): self.play(B.to("off", x), run_time=.5)
        self.until(self.T["d1"] + 11.9); sc.clear_updaters(); en = VGroup(label("Next", 0, 2.45, 44, SOFT, "BOLD"), label("The Leash", 0, 1.35, 100, INK, "BOLD")); self.play(FadeOut(hh), FadeOut(sc), run_time=.25); self.play(FadeIn(en), B.to("y", -.9), run_time=.5)
        for x in (4.2, 4.5): self.play(B.to("off", x), run_time=.7)
        self.finish(END)
