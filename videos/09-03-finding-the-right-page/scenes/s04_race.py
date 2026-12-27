"""9.3, scene 4: eight questions, eight pages, and a race."""
from kit import *

T = dict(a1=0.5, a2=4.6, b1=14.1, b2=21.1, c1=30.0, c2=35.3)
END = 43.0
MUSIC = [(0, .5), (4, .65), (13, .45), (20, .3), (26, .7), (34, .5)]
R0 = np.load(DATA / "race.npz"); q0, p0, c0, qs, ps, cs, bs = [R0[k].astype(float) for k in ("q0", "p0", "c0", "q", "p", "c", "bits")]; b0 = -np.log2(np.diag(c0))


class Race(S):
    T, sid = T, "s04_race"
    def construct(self):
        CH, SU = [Word("chance of", 42, SOFT), Word("each page", 42, SOFT)], Word("surprise", 38, GOLD); EI = Word("1 in 8", 100, INK); PC = {j: Word(f"{j}%", 34) for j in range(101)}; BN = {j: Word(f"{j / 10:.1f}", 60, GOLD) for j in range(41)}; RD = Word("reader", 54, INK); NQ = [Word(w, 38, PENCIL, "SEMIBOLD") for w in ("Can I return", "these shoes?")]; RF = Word("Refunds", 44, INK)
        i0 = 0; BA = -2.45
        def state(v):
            s = v["step"]
            if s > 0: i = min(int(s), 899); f = s - i; mid = lambda a: a[i] + (a[i + 1] - a[i]) * f; return mid(qs), mid(ps), mid(cs), mid(bs)
            g = ease(0, 1, v["gather"]); u = 1 - (1 - v["burst"]) ** 3; k = u * (1 - g); Q_, P_ = q0 * k, p0 * k; s_ = Q_ @ P_.T; C = np.exp(s_ - s_.max(1, keepdims=True)); C /= C.sum(1, keepdims=True); return Q_, P_, C, -np.log2(np.diag(C))
        def race(m, c, v):
            t = m.time; Q_, P_, C, B_ = state(v); l = ease(0, 1, v["lay"]); sx, sy = 2.35 + (.98 - 2.35) * l, 1.15 + (.98 - 1.15) * l; cx = -3.45 * l; cy = -.35 + .30 * l; jt = .085 * ease(.6, 1, v["gather"]) * (1 - ease(1, 40, v["step"])); shake = lambda i, s: jt * np.array([np.sin(7.3 * t + 2.1 * i + s) + .6 * np.sin(11.9 * t + 1.3 * i), np.cos(8.1 * t + 1.7 * i + 2 * s) + .6 * np.sin(13.1 * t + 2.9 * i)]); f = lambda p: (cx + sx * p[0], cy + sy * p[1]); wob = .012 * np.sin(1.7 * t)
            one = max(ease(0, .5, 1 - v["burst"]), ease(.5, 1, v["gather"]) * (1 - ease(1, 60, v["step"])))
            if one > .01: glow(c, cx, cy, 3.2 + .35 * np.sin(4.2 * t), WARM, .55 * one); glow(c, cx, cy, 1.3, "#FFFFFF", .85 * one)
            if v["thr"] > .01:
                for j in range(8): a, b = f(Q_[i0]), f(P_[j]); w = .02 + .11 * C[i0, j]; u = clip(v["thr"] * 1.6 - .08 * j); stroke(c, [a, np.array(a) + (np.array(b) - a) * u], w * 3, GOLD, .14); stroke(c, [a, np.array(a) + (np.array(b) - a) * u], w, GOLD if j == i0 else INK, .35 + .6 * C[i0, j])
            for i in range(8):
                a, b = f(Q_[i]) + shake(i, 0), f(P_[i]) + shake(i, 1.5); me = 1. if i == i0 else 1 - .45 * v["thr"] * (1 - v["all"]); stroke(c, [a, b], .05, GOLD, .75 * me * (1 - v["thr"] * (i == i0)))
                glow(c, *b, .55, "#DDE6FF", .5 * me); disc(c, *b, .21 + wob, INK, me); glow(c, *a, .62, GOLD, .7 * me); disc(c, *a, .11 + wob, GOLD, me)
                if v["push"] > .01: d = np.array(Q_[i]); n_ = np.hypot(*d); n_ > .3 and arrow(c, f(d * (1 + .16 / n_ * 1.6)), f(d * (1 + (.16 + .55 * v["push"]) / n_ * 1.6)), .05, INK, .6 * v["push"])
            o = v["bars"]
            if o > .01:
                stroke(c, [(.45, BA), (4.75, BA)], .035, EDGE, o); [w.draw(c, 2.6, BA - .48 - .52 * l_, 1., o) for l_, w in enumerate(CH)]
                for j in range(8):
                    x = .75 + .53 * j; h = max(.04, 5.0 * C[i0, j] * v["fill"]); column(c, x, BA + .02, .42, h, GOLD if j == i0 else INK, o)
                    if j == i0 or C[i0, j] > .3 or v["same"] > .01: n = PC[int(round(100 * C[i0, j]))]; n.draw(c, x, BA + .02 + h + .26, 1., o * v["fill"] * (1 - v["same"]) * (j == i0 or C[i0, j] > .3))
                EI.draw(c, 2.6, -.55, 1., o * v["same"])
                br = v["brk"]
                if br > .01: SU.draw(c, 5.75, BA - .48, 1., br * o); stroke(c, [(5.1, BA), (6.4, BA)], .035, EDGE, br * o); n = B_[i0] if v["step"] < 1 else B_.mean(); bricks(c, 5.75, BA + .05, n * clip(br), 1.15, 1.18, o); BN[int(np.clip(round(10 * n), 0, 40))].draw(c, 5.75, BA + .05 + 1.18 * n * clip(br) + .45, 1., br * o)
            if v["rd"] > .01:
                o = v["rd"]; reader(c, 3.6, .15, 5.6, 2.5, 7, o, v["run"], t); box(c, 3.6, .15, 2.9, 1.0, .14, "#171B27", .85 * o); RD.draw(c, 3.6, .15, 1.1, o); hot = v["warm"]; halo(c, 3.6, .15, 5.6, 2.5, WARM, 1.6 * hot * o, .5)
                n = v["new"]
                if n > .01:
                    e = 1 - (1 - n) ** 3; y = -2.55 - 2.2 * (1 - e); rect(c, 3.65, y - .05, 4.7, 1.65, "#000000", .4); rect(c, 3.6, y, 4.7, 1.65, PAPER); [w.draw(c, 3.6, y + .33 - .68 * i, 1.12, 1.) for i, w in enumerate(NQ)]
                if v["land"] > .01:
                    u = bend(v["land"]); d = np.array(P_[0]); an = np.arctan2(d[1], d[0]) + .17; goal = np.array(f(3.0 * np.array([np.cos(an), np.sin(an)]))); st = np.array([3.6, 1.5]); p = st + (goal - st) * u + np.array([0, 1.5 * np.sin(np.pi * u)]); glow(c, *p, 1.1, GOLD, .95); disc(c, *p, .17, "#FFF6CF"); x, y = f(P_[0]); glow(c, x, y, .9, "#DDE6FF", .7 * u)
                x, y = f(P_[0] * .60); w = RF.w + .4; box(c, x, y, w, .72, .1, PANEL, .95 * v["land"], INK, .035); RF.draw(c, x, y, 1., v["land"])
        G = Painted(race, burst=0., gather=0., step=0., lay=0., thr=0., all=0., bars=0., fill=0., brk=0., same=0., push=0., rd=0., run=0., warm=0., new=0., land=0.); self.add(G); self.on("a1", "stay", d=0.); self.play(G.to("burst", 1, rate_func=linear), run_time=1.3); il = tag()
        self.on("a2", "take", d=0.); self.play(G.to("lay", 1), FadeIn(il), run_time=.9); self.on("a2", "each", d=-.2); self.play(G.to("thr", 1, rate_func=linear), run_time=1.1); self.play(G.to("bars", 1), run_time=.3); self.play(G.to("fill", 1), run_time=.8); self.on("a2", "surprise", d=-.2); self.play(G.to("brk", 1), run_time=.8)
        self.on("b1", "sits", d=-.6); self.play(G.to("gather", 1), G.to("brk", 0), run_time=1.2); self.on("b1", "1", 2, d=-.2); self.play(G.to("same", 1), run_time=.4); self.on("b1", "costs", d=-.1); self.play(G.to("brk", 1, rate_func=linear), run_time=1.2)
        self.on("b2", "do", d=-.4); G.set(step=1.); self.play(G.to("all", 1), G.to("same", 0), run_time=.3); self.play(G.to("step", 90, rate_func=linear), run_time=1.8); self.play(G.to("step", 170, rate_func=linear), run_time=self.t("b2", "pushes", d=-.5) - self.renderer.time); self.play(G.to("push", 1), G.to("step", 330, rate_func=linear), run_time=1.0); self.play(G.to("step", 899, rate_func=rate_functions.ease_out_quad), run_time=max(1., self.T["c1"] - .2 - self.renderer.time)); self.play(G.to("push", 0), run_time=.2)
        self.on("c1", "contrastive", d=-.6); self.play(G.to("bars", 0), G.to("thr", 0), run_time=.35); a, b = big("contrastive", 3.55, .8, 84, GOLD), big("learning", 3.55, -.6, 84, GOLD); self.play(FadeIn(a), FadeIn(b), run_time=.35); self.on("c1", "tug", d=-.2); self.play(G.to("push", 1), run_time=.6); self.on("c1", "whole", d=0.); self.play(G.to("push", 0), run_time=.6)
        self.on("c2", "reader", d=-.7); self.play(FadeOut(a), FadeOut(b), run_time=.25); self.play(G.to("rd", 1), run_time=.35); self.play(G.to("warm", 1), run_time=.4); self.on("c2", "question", d=-.5); self.play(G.to("new", 1), run_time=.6); self.play(G.to("run", 1.3, rate_func=linear), run_time=.9); self.play(G.to("land", 1), run_time=max(.9, self.t("c2", "place") - self.renderer.time)); self.close(END)
