"""7.2, scene 4, the shot to remember: the right pile stays where it is, the wrong slips restack from six piles to three, to two, to one, and the vote is drawn afresh all the while."""
from kit import *

T = dict(a1=0.5, b1=8.2, b2=14.9, c1=25.2, d1=32.2, e1=40.8, f1=51.4)
END = 64.8
MUSIC = [(0, .3), (6, .1), (9, .5), (27, .7), (33, .3), (45, .5), (62, .3)]
H, Y0, XG = .228, -2.8, -5.65; W = 1.42
SPOTS = {6: [-3.75 + 1.52 * k for k in range(6)], 3: [-2.9, -.2, 2.5], 2: [-2.0, 1.6], 1: [-.2]}; NAMES6 = PEARS[1:]
def fresh(m, seed, n=14):
    """Fresh votes to flicker through: forty tries each, the mistakes spread over m piles. The first is the typical one, 16 and 24."""
    r = np.random.default_rng(seed); first = [16, *{6: (5, 5, 4, 4, 3, 3), 3: (8, 8, 8), 2: (12, 12), 1: (24,)}[m]]; return [first, *[r.multinomial(40, [.4, *[.6 / m] * m]).tolist() for _ in range(n)]]
SETS = {m: fresh(m, s) for m, s in ((6, 1), (3, 2), (2, 3), (1, 4))}; BEAT = .42
def heights(m, t):
    """The piles while the vote is drawn again and again, sliding from one draw to the next."""
    D = SETS[m]; k = min(int(t / BEAT), len(D) - 2); f = sm(.0, .6, t / BEAT - k); return mixed(D[k], D[k + 1], f if t < BEAT * (len(D) - 1) else 1.)
def shake(m, c, v):
    k = int(round(v["m"]))
    if v["a"] > .01: piles(c, heights(k, v["t"]), [XG, *SPOTS[k]], Y0, W, H, v["turn"], v["a"], names=["327", *NAMES6[:k]] if k > 1 else ["327", "378"])
def dial(m, c, v): gauge(c, 4.75, 1.45, 1.85, v["p"], v["a"], mixed(rgb(WRONG), rgb(GOLD), sm(.15, .85, v["p"])))
KIND = {6: KP, 3: [0 if k == 0 else 1 + (k - 1) % 3 for k in KP]}
def even(m):
    """The 24 wrong slips of the typical vote, dealt evenly over m piles."""
    out, j = [], 0
    for k in KP:
        if k == 0: out.append(0)
        else: out.append(1 + j % m); j += 1
    return out
def places(m): return stack(KP if m == 6 else even(m), [XG, *SPOTS[m]], Y0, W, H)
AX = Axes(-5.2, 6.0, -2.65, 2.75, 1, 100, 0, 1); BY = load("votes")["by_votes"]
def chart(m, c, v):
    AX.frame(c, v["a"], (.4, 1.), (1, 10, 40, 70, 100)); p = AX.at(1, .4)
    for k, col in (("6", GOLD), ("1", WRONG)): line(c, AX, [int(n) for n in BY[k]], [q / 100 for q in BY[k].values()], v["u6" if k == "6" else "u1"], col, .13, v["a"])
    for key, q, r in (("runx", AX.at(1, 0), AX.at(100, 0)), ("runy", AX.at(1, 0), AX.at(1, 1.))):
        k = v[key]
        if 0 < k < 1: s = q + (r - q) * k; stroke(c, [q, s], .09, GOLD, .9 * v["a"] * min(1, (1 - k) * 5)); glow(c, *s, .7, GOLD, .8 * v["a"] * min(1, (1 - k) * 5))
    if v["dot"] > .01: glow(c, *p, .8, INK, .8 * v["dot"] * v["a"]); disc(c, *p, .17, INK, v["dot"] * v["a"])


class Piles(VoiceScene):
    T, sid = T, "s04_piles"
    def construct(self):
        tg = tag(); self.add(tg); hs, ys = .25, -2.7; xl = [-6.15 + .92 * k for k in range(7)]; xr = [2.3, 4.6]; LFT = Slips(NP, GP, stack(KP, xl, ys, .86, hs), z=1, turn=1.); RGT = Slips(NH, GH, stack(KH, xr, ys, 1.9, hs), z=1, turn=1.); LFT.keep, RGT.keep = np.array(GP), np.array(GH)
        nm = VGroup(label("the pears", -3.4, -3.42, 48, INK, "BOLD"), label("the hill", 3.45, -3.42, 48, INK, "BOLD")); self.play(FadeIn(LFT), FadeIn(RGT), FadeIn(nm), run_time=.45); self.on("a1", "16", d=-.3); s16 = VGroup(label("16", xl[0], ys + 16 * hs + .14, 62, GOLD, "BOLD"), label("16", xr[0], ys + 16 * hs + .14, 62, GOLD, "BOLD")); self.play(LFT.to("dim", .75), RGT.to("dim", .75), FadeIn(s16), run_time=.5)
        self.on("a1", "so", d=-.2); q = label("what’s different?", -1.6, 3.05, 64, GOLD, "BOLD"); self.play(FadeIn(q), LFT.to("dim", 0.), RGT.to("dim", 0.), LFT.to("sway", .35), RGT.to("sway", .35), run_time=.6); self.on("b1", d=-.1)
        S = Slips(NP, GP, LFT.where(), z=2, turn=1.); self.remove(LFT); self.add(S); G = Painted(dial, z=3, a=0., p=.4); self.add(G); self.play(FadeOut(RGT), FadeOut(nm), FadeOut(s16), FadeOut(q), S.move(places(6)), run_time=.9); self.remove(RGT); foot = label("327", XG, Y0 - .56, 46, GOLD, "BOLD"); hd = label("wrong answers", .05, Y0 - .56, 46, REDDISH, "BOLD"); self.go(FadeIn(foot), FadeIn(hd), t=.3)
        self.on("b1", "40", d=-.2); r40 = plate("each try: 40% right", -3.8, 3.25, 38, GOLD, GOLD); self.go(FadeIn(r40), t=.35); self.on("b1", "mistakes", 1, d=-.2); S.keep = ~np.array(GP); self.play(S.to("sway", .7), run_time=.6); self.play(S.to("sway", 0.), run_time=.5)
        K = Painted(shake, z=2, a=0., m=6., t=0., turn=1.); self.add(K); pct = None
        def shaking(secs): S.v["a"].set_value(0.); K.set(a=1., t=0.); self.play(K.to("t", secs, rate_func=linear), run_time=secs)
        self.on("b2", "again", d=-.3); self.play(G.to("a", 1.), run_time=.3); K.set(a=1., t=0.); S.set(a=0.); d = self.left("b2", "99", d=-.1); self.play(K.to("t", d, rate_func=linear), G.to("p", .99), run_time=d); pct = label("99%", 4.75, .28, 96, GOLD, "BOLD"); self.play(K.to("t", d + .5, rate_func=linear), FadeIn(pct), run_time=.5); last = d + .5
        for m, line_, word, p, s, col in ((3, "b2", "3", .89, "89%", GOLD), (2, "b2", "2", .6574, "66%", INK), (1, "c1", "pile", .1021, "10%", REDDISH)):
            when = self.t(line_, word, 0, -.35 if m > 1 else -1.0); w = when - self.renderer.time
            if w > .1: self.play(K.to("t", last + w, rate_func=linear), run_time=w)
            k = {3: 6, 2: 3, 1: 2}[m]; self.play(K.to("t", 0., rate_func=linear), run_time=.12) if False else None; S.p = S.q = places(k); S.how = "slide"; S.names = [PEARS[q] for q in even(m)]; S.set(m=1., a=1.); K.set(a=0., m=m, t=0.)
            self.play(S.move(places(m), "arc", np.arange(40) / 90), G.to("p", p), FadeOut(pct), run_time=.75 if m > 1 else 1.1); pct = label(s, 4.75, .28, 96, col, "BOLD"); K.set(a=1., t=0.); S.set(a=0.); self.play(K.to("t", .4, rate_func=linear), FadeIn(pct), run_time=.4); last = .4
        end = self.T["d1"] - .25 - self.renderer.time; self.play(K.to("t", last + end, rate_func=linear), run_time=end)
        S.p = S.q = places(1); S.set(m=1., a=1., turn=1.); K.set(a=0.); self.play(FadeOut(G), FadeOut(pct), FadeOut(r40), FadeOut(foot), FadeOut(hd), S.to("turn", 0.), run_time=.6); self.remove(G)
        B = Slips([""] * 40, GP, places(1), z=2); two = stack(even(1), [-2.6, 2.6], Y0, 3.6, H); self.remove(S); self.add(B); self.play(B.move(two), run_time=.8); self.on("d1", "finds", d=-.2); B.keep = ~np.array(GP); fv = label("the favourite", 2.6, Y0 + 24 * H + .22, 66, GOLD, "BOLD"); self.play(B.to("lit", .5), FadeIn(fv), run_time=.5); self.on("d1", "hoping", d=-.2); q = label("right?", -2.6, Y0 + 16 * H + .24, 60, SOFT, "BOLD"); self.play(FadeIn(q), run_time=.4); self.on("e1", d=-.2)
        C = Painted(chart, z=0, a=0., u6=1., u1=1., dot=0., runx=0., runy=0.); self.add(C); xl_ = label("tries", 4.45, -3.2, 42, INK, "BOLD"); xt = VGroup(*[label(str(n), AX.at(n, 0)[0], -3.2, 38, SOFT) for n in (1, 10, 40, 70, 100)]); X40 = AX.at(40, 0); B.keep = np.arange(40) == 0; on40 = stack([0] * 40, [X40[0]], X40[1] + .05, 1.5, .085)
        self.play(FadeOut(fv), FadeOut(q), C.to("a", 1.), B.to("lit", 0.), FadeIn(xl_), FadeIn(xt), run_time=.5); self.play(B.move(on40, "arc", np.arange(40)[::-1] / 26), run_time=1.7); self.play(Indicate(xt[2], scale_factor=1.5, color=GOLD), run_time=.6); self.on("e1", "bottom", d=-.2); self.play(C.to("runx", 1., rate_func=linear), run_time=1.3); self.on("e1", "upwards", d=-.2); yl = label("chance that the vote is right", -2.2, 3.28, 42, INK, "BOLD"); yt = VGroup(label("100%", -6.15, 2.62, 38, SOFT), label("40%", -6.1, AX.at(1, .4)[1] - .13, 38, SOFT)); self.play(FadeIn(yl), FadeIn(yt), C.to("runy", 1., rate_func=linear), run_time=1.5); self.on("e1", "single", d=-.5); one = on40.copy(); one[0] = [*AX.at(1, .13)[:2], .9, .5, 0]; self.play(B.move(one), B.to("dim", 1.), run_time=.7); self.play(C.to("dot", 1.), run_time=.4); self.on("e1", "both", d=-.2); self.play(Indicate(yt[1], scale_factor=1.3, color=GOLD), run_time=.7)
        self.on("f1", d=-.2); self.play(B.to("a", 0.), run_time=.3); self.remove(B); self.on("f1", "climbs", d=-.4); pe = label("the pears", 3.6, 1.95, 56, GOLD, "BOLD"); self.play(C.to("u6", 100., rate_func=rate_functions.ease_in_out_sine), Succession(Wait(.9), FadeIn(pe, run_time=.4)), run_time=1.9); self.on("f1", "hill", d=-.3); hi = label("the hill", 3.6, -1.35, 56, REDDISH, "BOLD"); self.play(C.to("u1", 100., rate_func=rate_functions.ease_in_out_sine), Succession(Wait(1.), FadeIn(hi, run_time=.4)), run_time=self.left("f1", "100", d=0.)); tw = label("2%", 6.2, -2.2, 52, REDDISH, "BOLD"); self.go(FadeIn(tw), t=.3)
        self.on("f1", "leaning", d=-.3); self.play(Indicate(pe, scale_factor=1.12, color=GOLD), Indicate(hi, scale_factor=1.12, color=REDDISH), run_time=1.1); self.finish(END)
