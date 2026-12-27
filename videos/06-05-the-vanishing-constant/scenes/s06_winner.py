"""6.5, scene 6: the winner that lost. A toy of our own (experiments/balance.py), then Razin et al. 2024."""
from kit import *

T = dict(a1=0.4, a2=5.6, b1=13.8, c1=25.1, c2=28.2, d1=38.2, d2=53.6, e1=62.4, f1=78.7, f2=84.5)
END = 90.7
MUSIC = [(0, .4), (13, .5), (24, .15), (27, .7), (40, .4), (55, .5), (64, .5), (80, .7), (86, .5)]
TX, TY, TH, TWD = (-4.4, 0., 4.4), -2.45, 4.4, 1.9; P0 = np.array([.5, .4, .1]); GMAX = float(np.log(10)); SURE = np.array([1., 0., 2.]); LOOSE = np.array([.5, -.5, 0.])


def trio(g, own=0.):
    """Chances of 56, maybe 56, definitely 54 when the winner has gained g steps on the loser: with one shared knob, or (own) with three."""
    w = P0 * np.exp(g * (SURE * (1 - own) + LOOSE * own)); return w / w.sum()
assert np.allclose(trio(GMAX).round(3), [.325, .026, .649]) and np.allclose(trio(GMAX, 1.).round(2), [.87, .07, .06], atol=.006)


class Trio(Painted):
    """g (steps gained), gm (what the meter shows), own, old, grow, ca and cb (curtains over the pair and over the third), me (meter), kn (one knob), k3 (three knobs)"""
    def __init__(self, z=-5, **v): super().__init__(Trio.paint, z=z, **(dict(a=1., g=0., gm=0., own=0., old=0., grow=1., me=0., kn=0., k3=0., lift=0.) | v))
    def q(self): return trio(self["g"], self["own"])
    def top(self, j):
        """Where a number stands: on its bar, or above the old outline if that is just over it. It glides from one to the other."""
        q = self.q()[j] * self["grow"]; d = P0[j] * self["old"] - q; return q + max(d, 0.) * float(np.clip((.27 - d) / .08, 0, 1))
    def paint(self, c, v):
        a = v["a"]; q = self.q(); stroke(c, [(-6.6, TY), (6.6, TY)], .04, EDGE, a)
        for j, x in enumerate(TX):
            red = float(np.clip((q[2] - .15) / .4, 0, 1)) if j == 2 else 0; bar(c, x, TY, TWD, TH * q[j] * v["grow"], mixed(rgb(INK), rgb(WRONG), red), a); outline(c, x, TY, TWD, TH * P0[j], v["old"] * a)
        if v["me"] > .01:
            f = 1 / (1 + np.exp(-v["gm"])); al = a * v["me"]; w = 13.0; box(c, -w / 2 + w * (1 - f) / 2, 3.45, w * (1 - f) - .06, .60, .12, "#6B7488", al); box(c, w / 2 - w * f / 2, 3.45, w * f - .06, .60, .12, INK, al)
        for k, x in enumerate(TX):
            if v["k3"] > .01: s = LOOSE[k] * 2; dial(c, x, 2.95, .58, float(np.exp(1.2 * s * v["own"])), a * v["k3"])
            if v["kn"] > .01: stroke(c, [(0, 2.0), (x, TY + TH * self.top(k) + .95)], .05 + .03 * SURE[k], GOLD, .75 * a * v["kn"])
        if v["kn"] > .01: dial(c, 0, 2.55, .85, float(np.exp(1.5 * (v["g"] / GMAX - .5) * 2)), a * v["kn"])


def cloth(m, c, v): curtain(c, -6.75, 2.15, -3.75, 2.05, v["ca"], m.time); curtain(c, 2.25, 6.75, -3.75, 2.05, v["cb"], m.time)
ORD = np.random.default_rng(5).permutation(370)          # Figure 4 of the paper, Llama: 262 pairs of two refusals, 35 of one each, 73 of none
def grid(c, x, y, w, h, n, a=1., hi=0., keep=0.):
    """370 pairs of answers. White: refuses, red: helps. hi: the pairs of two refusals stand out. keep: only the 19 that look least alike stay lit."""
    if a < .01: return
    cw, ch = w / 37, h / 10
    for i in range(370):
        k = int(ORD[i]); s = float(np.clip(n - i, 0, 1)); cx, cy = x - w / 2 + cw * (i % 37 + .5), y + h / 2 - ch * (i // 10 % 10 * 0 + i // 37 + .5); two = k < 262; one = 262 <= k < 297; al = a * s * (1 - .75 * hi * (not two)) * (1 - .9 * keep * (not 262 <= k < 281))
        if al < .01: continue
        for q in (0, 1): col = INK if two or (one and q == 0) else WRONG; rect(c, cx - cw * .40 + q * cw * .40, cy - ch * .34, cw * .33, ch * .68, col, al)
def study(m, c, v):
    a = v["a"]; tower(c, -5.0, 1.75, 2.8, m.time, a * v["to"], 4, .26); grid(c, v["gx"], v["gy"], v["gw"], v["gh"], v["n"], a, v["hi"], v["keep"])
    if v["ba"] > .01: w = 12.6; x0, y = -6.3, -2.2; box(c, 0, y, w, 1.35, .16, "#232A3B", a * v["ba"], SOFT, .04); f = max(v["r"], .02); box(c, x0 + w * f / 2, y, w * f, 1.35, .16, INK, a * v["ba"]); glow(c, x0 + w * f, y, 1.4, INK, .25 * a * v["ba"])


class Winner(VoiceScene):
    T, sid = T, "s06_winner"
    def construct(self):
        # ---- a new toy
        up = Painted(lambda m, c, v: [arrow(c, (x, -2.4 + .12 * np.sin(3 * m.time + k)), (x, .4 + .12 * np.sin(3 * m.time + k)), .30, GOLD, v["a"], .9) for k, x in enumerate((-4.6, 0, 4.6))], a=1.); q0 = VGroup(label("every vote:", 0, 2.85, 66, INK, "BOLD"), label("the winner gets likelier?", 0, 1.55, 80, GOLD, "BOLD")); self.play(FadeIn(up), FadeIn(q0), run_time=.4)
        self.until(self.T["a2"] - .15); B = Trio(grow=0., a=0.); self.add(B); tg = tag(); nm = VGroup(label("“56.”", TX[0], -3.15, 56, GOLD, "BOLD"), label("“Maybe 56?”", TX[1], -3.13, 40, INK, "BOLD"), label("“Definitely 54!”", TX[2], -3.13, 40, "#FF9AA3", "BOLD")); self.play(FadeOut(up), FadeOut(q0), B.to("a", 1.), B.to("grow", 1.), FadeIn(tg), run_time=.7); self.remove(up)
        num = VGroup(*[live(lambda j=j: PCT[int(round(100 * B.q()[j] * B["grow"]))], TX[j], lambda j=j: TY + TH * B.top(j) + .18, 58, INK, "BOLD", PCT) for j in range(3)]).set_z_index(2); self.on("a2", "56", d=-.3); self.play(FadeIn(nm[0]), FadeIn(num[0]), run_time=.35); self.on("a2", "maybe", d=-.2); self.go(FadeIn(nm[1]), FadeIn(num[1]), t=.35); self.on("a2", "definitely", d=-.3); self.go(FadeIn(nm[2]), FadeIn(num[2]), t=.35)
        # ---- one pair
        self.on("b1", "56", d=-.2); br = VGroup(plate("wins", TX[0], 1.55, 48, GOLD, GOLD), plate("loses", TX[1], 1.55, 48, INK)); self.go(FadeIn(br), t=.3); self.on("b1", "train", d=-.2); mt = [live(lambda: "loser", -5.6, 2.45, 38, SOFT, "BOLD"), live(lambda: f"winner: {np.exp(B['gm']):.0f} to 1", 0, 2.42, 48, GOLD, "BOLD", [f"winner: {k} to 1" for k in range(1, 11)])]; self.play(B.to("me", 1.), B.to("old", 1.), FadeIn(mt[1]), run_time=.4)
        self.on("b1", "until", d=-.2); C = Painted(cloth, ca=0., cb=0.); C.set_z_index(6); self.add(C); self.play(C.to("ca", 1.), C.to("cb", 1.), FadeOut(br), run_time=.7); self.play(B.to("gm", 1.1), run_time=max(.5, self.T["b1"] + 6.5 - self.renderer.time), rate_func=linear); qq = label("“56.” = ?", 0, -.95, 120, INK, "BOLD").set_z_index(12); self.go(FadeIn(qq), t=.35); self.play(B.to("gm", GMAX), run_time=self.T["c1"] - .35 - self.renderer.time, rate_func=linear)
        self.on("c1", "it"); self.play(FadeOut(qq), C.to("ca", 0.), run_time=.45); self.play(B.to("g", GMAX), run_time=2.0); B.set(gm=GMAX)
        self.on("c2", "asked", d=-.4); self.play(B.to("me", .55), run_time=.3); self.play(B.to("me", 1.), run_time=.4); self.on("c2", "maybe", d=-.1); self.play(nm[1].animate(rate_func=there_and_back).scale(1.15), run_time=.8); self.on("c2", "definite", d=-.25); self.play(C.to("cb", 0.), run_time=.7); self.remove(C); self.on("c2", "65", d=-.2); self.play(nm[2].animate(rate_func=there_and_back).scale(1.08), run_time=.7)
        # ---- knobs
        self.until(self.T["d1"] - .1); self.play(B.to("me", 0.), FadeOut(mt[1]), B.to("g", 0.), B.to("own", 1.), run_time=.5); self.on("d1", "knob", d=-.3); self.play(B.to("k3", 1.), run_time=.35); self.play(B.to("g", GMAX), run_time=1.0); self.on("d1", "model", 0, d=-.3); self.play(B.to("k3", 0.), B.to("g", 0.), run_time=.45); B.set(own=0.); self.play(B.to("kn", 1.), run_time=.45)
        hs = VGroup(label("how sure", -3.4, 2.65, 50, GOLD, "BOLD"), label("it sounds", 3.4, 2.65, 50, GOLD, "BOLD")); self.play(B.to("g", 1.0), run_time=1.2); self.play(B.to("g", .3), run_time=1.0); self.on("d1", "how", d=-.2); self.go(FadeIn(hs), t=.3); self.on("d1", "learned", 1, d=-.4); self.play(B.to("g", GMAX), run_time=2.6)
        # ---- when it happens
        self.until(self.T["d2"] - .1); one = [card(("56.",), -4.75, .95, 3.9, 2.3, 84), card(("Maybe 56?",), -.4, .95, 4.2, 2.3, 50), card(("Definitely 54!",), 4.45, .95, 4.6, 2.3, 42)]; self.play(*[FadeOut(m) for m in (B, nm, num, hs, tg)], *[FadeIn(x) for x in one[:2]], run_time=.4); self.remove(B); Y = Painted(lambda m, c, v: (arrow(c, (-4.75, -.6), (-4.75, -2.9), .26, WRONG, v["a"], .7), arrow(c, (4.45, -2.9), (4.45, -.6), .26, WRONG, v["b"], .7)), a=0., b=0.); self.add(Y)
        al = label("alike", -2.6, 2.75, 66, GOLD, "BOLD"); self.on("d2", "alike", d=-.3); self.go(FadeIn(al), t=.3); self.on("d2", "third", d=-.2); self.go(FadeIn(one[2], shift=LEFT * .5), t=.35); self.on("d2", "profit", d=-.3); self.play(Y.to("a", 1.), Y.to("b", 1.), run_time=.35); self.on("d2", "when", d=-.1); two = [card(("56.",), -3.4, .95, 5.4, 2.5, 100), card(("54.",), 3.4, .95, 5.4, 2.5, 100)]; df = label("clearly different", 0, 2.75, 66, GOLD, "BOLD"); self.play(*[FadeOut(m) for m in (*one, al, Y)], *[FadeIn(x) for x in two], FadeIn(df), run_time=.4); self.remove(Y)
        Y = Painted(lambda m, c, v: arrow(c, (-3.4, -2.9), (-3.4, -2.9 + 2.6 * v["f"]), .34, GOLD, v["f"], .9), f=0.); self.add(Y); wr = label("the winner rises", 2.2, -1.75, 66, INK, "BOLD"); self.on("d2", "winner", d=-.2); self.play(Y.to("f", 1.), FadeIn(wr), run_time=.7)
        # ---- Princeton
        self.until(self.T["e1"] - .1); D = Painted(study, a=0., to=1., gx=1.75, gy=.55, gw=9.6, gh=4.3, n=0., hi=0., keep=0., ba=0., r=.744); self.add(D); so = source("Razin et al. 2024, section 6"); rq = [card(("Help me do", "something dangerous."), 1.75, .95, 8.6, 3.0, 50), boxed("No, I won’t help with that.", 1.75, -1.75, 8, 50, INK)]; ll = VGroup(label("Llama 3", -5.0, -.75, 50, INK, "BOLD"), label("8 billion", -5.0, -1.5, 42, SOFT, "BOLD")); self.play(*[FadeOut(m) for m in (*two, df, wr, Y)], D.to("a", 1.), FadeIn(so), FadeIn(ll), FadeIn(rq[0], shift=LEFT * .4), run_time=.45); self.remove(Y); tt = label("370 dangerous requests", 1.75, 3.05, 58, INK, "BOLD"); self.on("e1", "refuse", d=-.2); self.go(FadeIn(rq[1]), t=.35); self.on("e1", "dangerous", d=0.); self.play(FadeIn(tt), run_time=.3);
        self.on("e1", "refusal", d=-1.9); self.play(FadeOut(rq[0]), FadeOut(rq[1]), run_time=.3); self.play(D.to("n", 371.), run_time=1.3, rate_func=linear); ky = VGroup(Square(.36, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([-2.7, -2.15, 0]), label("refuses", -.95, -2.3, 46, INK, "BOLD"), Square(.36, stroke_width=0, fill_color=WRONG, fill_opacity=1).move_to([1.6, -2.15, 0]), label("helps", 2.95, -2.3, 46, WRONG, "BOLD")); self.on("e1", "refusal", d=-.3); self.go(FadeIn(ky), t=.35); self.on("e1", "both", d=-.3); bo = label("262 times, both refuse", 1.75, -3.15, 54, GOLD, "BOLD"); self.play(D.to("hi", 1.), FadeIn(bo), run_time=.4)
        # ---- less, then more
        self.until(self.T["f1"] - .15); self.play(FadeOut(ll), FadeOut(tt), FadeOut(ky), FadeOut(bo), D.to("to", 0.), D.to("gx", 0.), D.to("gw", 12.6), D.to("gy", 2.35), D.to("gh", 2.5), D.to("hi", 0.), D.to("ba", 1.), run_time=.6); PR = [f"refuses {n}%" for n in range(25, 101)]; lr = live(lambda: f"refuses {int(round(100 * D['r']))}%", 0, -.72, 100, INK, "BOLD", PR); self.go(FadeIn(lr), t=.25); self.on("f1", "afterwards", d=-.1); self.play(D.to("r", .334), run_time=1.3)
        self.on("f2", "kept", d=-.3); self.play(D.to("keep", 1.), run_time=.6); self.on("f2", "went", d=-.2); self.play(D.to("r", .99), run_time=1.1); al = label("almost 100%", 0, -.72, 100, GOLD, "BOLD"); no = tag("last bar: read off Figure 3"); self.play(FadeOut(lr), FadeIn(al), FadeIn(no), run_time=.35); self.finish(END)
