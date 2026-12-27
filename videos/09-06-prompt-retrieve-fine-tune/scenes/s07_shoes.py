"""9.6, scene 7: ten tries at the blue shoes, and what works now and then can be reinforced."""
import pathlib, sys
sys.path.append(str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes"))
from kit import *
import countdown_tree as five

T = dict(a1=0.6, b1=12.8, c1=23.9, d1=31.5, e1=44.3, f1=58.7, g1=68.1)
END = 76.7
MUSIC = [(0, .35), (10, 0), (12.8, .45), (31, .3), (42, 0), (44.3, .6), (54, .4)]
WINS = (2, 5, 8)


class Shoes(S):
    T, sid = T, "s07_shoes"
    def construct(self):
        def forward(m, c, v):
            g = smooth(0, 1, v["f"])
            if g > .01: x, y = SEAT[37] * (1 - g) + np.array([0, .65]) * g; k = mix(1.28 / 7.4, 1, g)[()]; c.save(); c.translate(x, y); c.scale(k, k); card(c, 37, 0, 0, 0., 1., 1., m.time, wide=7.4, high=5.4); c.restore()
        W = Wall(extra=forward, a=0., w1=1., w2=1., page=1., ex=1., count=0., f=0.); self.add(W); tg = tag(); self.play(W.to("a", 1), FadeIn(tg), run_time=.4); self.play(W.to("only", 1), run_time=.6); self.on("a1", "wrong", d=-.4); self.play(W.to("f", 1), run_time=.6)
        # ---- ten tries
        def panels(m, c, v, alone=False):
            t = m.time; s = v["s"]
            for i in range(10):
                u = smooth(0, 1, clip(v["n"] * 2 - .1 * i)); x, y = (i % 5 - 2) * 2.74, 1.93 - 3.72 * (i // 5); win = i in WINS and not alone; d = clip(v["bad"] * 9 - (i % 7)) if not win else v["good"]; col = mix(rgb(EDGE), rgb(INK if win else WRONG), d); glow(c, x, y, 2.3, INK if win else WRONG, .5 * d * u); box(c, x, y, 2.52, 3.45, .16, mix(rgb(PANEL), rgb("#F6F1E4" if win else "#3A1820"), d), u, col, .06); r = RND[60 + i]
                e = (1 - s) * (1 - d); L = (x + .9 * np.sin(5 * s + 6 * r[0] + 2 * t * e), y + .95 + .5 * np.cos(4 * s + 6 * r[1] + 2.4 * t * e)); drawers(c, x, y + .62, 2.0, 1.7, 5, 4, u, light=L); shoe(c, x, y - 1.05, .72, SHOE if win else ("#8A5A3C", "#7C8464", "#A07A8C", "#8D8D8D")[i % 4], u * d, i % 3 == 0 and not win)
        P = Painted(panels, n=.45, s=0., bad=0., good=0.); self.until(self.T["b1"] - .1); self.swap([W], [P], t=.4); self.play(P.to("n", 1), run_time=.7); self.play(P.to("s", 1), run_time=.4); self.on("b1", "seven", d=-.1); self.play(P.to("bad", 1, rate_func=linear), run_time=1.3); self.on("b1", "three", d=-.1); self.play(P.to("good", 1), run_time=.4)
        LB = [Word(q, 40, PENCIL) for q in ("women", "men", "children's shoes", "January", "February", "March")]
        def near(m, c, v):
            t = m.time; s = v["s"]; g = smooth(0, 1, v["sec"]); tone = "#6B4E34"
            for row, (y, wd) in enumerate(((1.95, 4.35), (-1.35, 4.35))):
                for i in range(3):
                    x = (i - 1) * 4.6; k = row * 3 + i; o = 1. if row == 0 else .35 + .65 * g; hit = (v["a1"] if k == 2 else v["a2"] if k == 5 else 0.); near_ = float(np.exp(-((s * 2 - i) / .6) ** 2)) * (1 - v["a1"]) if row == 0 else float(np.exp(-((v["s2"] * 2 - i) / .6) ** 2)) * g; b = .8 + .7 * max(near_, hit); glow(c, x, y, 3.4, WARM, .5 * hit * o); box(c, x, y, wd, 3.0, .1, np.clip(rgb(tone) * b, 0, 1), o, mix(rgb("#2A1D12"), rgb(WARM), hit), .06); rect(c, x, y + .35, 3.9, 1.0, np.clip(rgb("#E9DCBD") * (.75 + .25 * max(near_, hit)), 0, 1), o); LB[k].draw(c, x, y + .35, min(1., 3.6 / LB[k].w) * 1., o); disc(c, x, y - .85, .17, "#D9B878", o)
            u = smooth(0, 1, v["out"]); u > .01 and (glow(c, 0, .2, 6, "#FFF4DC", .5 * u), box(c, 4.6 * (1 - u), -1.35 + 1.55 * u, 7.6 * u, 5.0 * u, .3 * u, "#F6F1E4", 1., "#FFFFFF", .08), shoe(c, 4.6 * (1 - u), -1.35 + 1.55 * u, 2.5 * u, SHOE))
        N_ = Painted(near, s=0., s2=0., a1=0., a2=0., sec=0., out=0.); self.on("b1", "looks", d=-.4); self.swap([P], [N_], t=.35); self.play(N_.to("s", 1), run_time=.5); self.play(N_.to("a1", 1), run_time=.25); self.on("b1", "then", d=-.3); self.play(N_.to("sec", 1), run_time=.2); self.play(N_.to("s2", 1), N_.to("a2", 1), run_time=.5); self.on("b1", "right", d=-.3); self.play(N_.to("out", 1), run_time=.5); self.on("b1", "so", d=-.2); self.swap([N_], [P], t=.4)
        # ---- luck
        def dots(m, c, v):
            u = v["d"]
            if u < .01: return
            for i in range(50):
                x, y = SEAT[i]; ok = (GROUP[i] < 2) and i not in LUCKY
                for j in range(5): q = clip(u * 6 - j - .4 * FAR[i]); good = ok or (i in WARMED and j == 1) or (i in LUCKY and j in (0, 3)); j == 0 and box(c, x, y - .35, 1.18, .27, .12, BG, .95 * q); q > .01 and (disc(c, x - .44 + .22 * j, y - .35, .085, "#FFFFFF" if good else WRONG, q))
        W2 = Wall(extra=dots, w1=1., w2=1., page=1., ex=1., count=1., d=0., luck=0.); self.until(self.T["c1"] - .25); self.swap([P], [W2], t=.45); self.on("c1", "white", d=-.4); self.play(W2.to("luck", 1), run_time=.4); self.on("c1", "every", d=-.4); self.play(W2.to("d", 1, rate_func=linear), run_time=1.3)
        # ---- old cases that can be checked
        CH = Word("which order was it?", 48, SOFT)
        def cases(m, c, v):
            t = m.time; gx = .6; z = v["ck"]
            for r in range(3):
                for i in range(9):
                    x = 8.6 - ((t * 1.15 + 2.0 * i + .7 * r) % 18.); y = 2.4 - 2.4 * r; k = int((t * 1.15 + 2.0 * i + .7 * r) // 18); ok = RND[(i * 3 + r * 11 + k) % 500, 1] < .33; past = clip((gx - x) * 2.2) * z; slipcard(c, x, y, 1.65, 1.95, v["n"], .03 * np.sin(i * 2 + r)); shoe(c, x, y + .35, .55, ("#8A5A3C", "#7C8464", SHOE, "#A07A8C", "#9A8F6A")[(i + r + k) % 5], v["n"]); [rect(c, x - .1 * j, y - .25 - .22 * j, 1.2 - .2 * j, .09, "#8B8470", v["n"]) for j in range(2)]; past > .01 and (disc(c, x + .55, y + .75, .36, "#FFFFFF" if ok else WRONG, past), (tick if ok else cross)(c, x + .55, y + .75, .17, past, .08, PENCIL if ok else INK))
            if z > .01: g = cairo.LinearGradient(gx - .5, 0, gx + .5, 0); [g.add_color_stop_rgba(q, *rgb(WARM), o * z) for q, o in ((0, 0), (.5, .75), (1, 0))]; c.set_source(g); c.rectangle(gx - .5, -4, 1., 8); c.fill()
        K = Painted(cases, n=1., ck=0.); self.until(self.T["d1"] - .25); self.swap([W2], [K], t=.5); self.on("d1", "everybody", d=-.2); self.play(K.to("ck", 1), run_time=.7)
        # ---- 5.4's tree
        t = five.Tree(policy=five.UNIFORM, gold=0., dim=0., a=0.); L = t.labels(); self.until(self.T["e1"] - .25); self.out(K, tg, t=.25); self.add(t); self.play(t.to("a", 1.), *[FadeIn(q) for q in L], run_time=.35); self.on("e1", "22", d=-.2); self.play(t.to("gold", 1.), run_time=.5); self.on("e1", "try", d=-.4); [t.shoot(t.time + .15 * i, .8, q) for i, q in enumerate((3, 11, 20, 6, 15))]; self.on("e1", "check", d=-.2); self.on("e1", "reinforce", d=-.3); self.play(t.policy(five.tickets(14)), run_time=1.1)
        PW = Word("practice world", 66)
        def world(m, c, v):
            t = m.time
            dashed(c, [(-6.6, -3.0), (6.6, -3.0), (6.6, 2.7), (-6.6, 2.7), (-6.6, -3.0)], .07, mix(rgb(EDGE), rgb(INK), v["b"]), 1.); PW.draw(c, 0, 3.32)
            for i in range(3): u = smooth(0, 1, clip(v["b"] * 2.2 - .5 * i)); x = (i - 1) * 4.25; drawers(c, x, -.15 + 2.5 * (1 - u), 3.7, 4.9, 5, 6, u, light=(x + 1.5 * np.sin(1.7 * t + 2 * i), 1.8 * np.cos(1.3 * t + i)), tone=("#6B4E34", "#5E5140", "#74553A")[i])
        V = Painted(world, b=0.); self.on("e1", "this", d=-.2); self.out(t, *L, t=.3); V.set(a=0); self.add(V); tg = tag(); V.set(a=0., b=.3); self.play(V.to("a", 1), FadeIn(tg), V.to("b", .6, rate_func=linear), run_time=.3); self.play(V.to("b", 1), run_time=.8)
        # ---- the side door
        LA, ML = Word("the latest order", 54, PENCIL), Bubble(["The blue ones I got", "for my son in the spring"], 50)
        def door(m, c, v):
            t = m.time; k = (t * 1.1) % 1 if v["go"] > .5 else 0.; drawers(c, -3.95, 0, 5.7, 7.2, 5, 6, 1., (4, 0), v["go"] * np.sin(np.pi * k), (-1.67 - 4 * (1 - v["go"]) * (.5 + .5 * np.sin(t)), 3.0 - 3 * (1 - v["go"])), lambda c, X, Y, q: shoe(c, X, Y, .5, "#8A5A3C", q)); u = v["la"]; slipcard(c, 2.95, 2.75, 6.4, 1.45, u, .015); LA.draw(c, 2.95, 2.75, 1.25, u, room=5.8); w = v["go"]; n = int(max(0, (m.time - m.t0) * 1.1)) if w > .5 else 0
            for i in range(min(n, 10)): x, y = .75 + 1.1 * (i % 5), 1.2 - 1.0 * (i // 5); disc(c, x, y, .38, "#FFFFFF"); tick(c, x, y, .18, 1., .09, PENCIL)
            c.save(); c.translate(3.0, -2.0); c.scale(7.3 / ML.w, 7.3 / ML.w); ML.draw(c, 0, 0, 1., v["ml"]); c.restore()
        D = Painted.__new__(Painted); D.t0 = 0.; Painted.__init__(D, door, go=0., la=0., ml=1.); self.until(self.T["f1"] - .25); self.swap([V], [D], t=.45); self.on("f1", "latest", d=-.3); self.play(D.to("la", 1), run_time=.4); self.on("f1", "learn", d=-.3); self.play(D.to("go", 1), run_time=.4); D.t0 = D.time; self.on("f1", "never", d=-.2); self.play(D.to("ml", .16), run_time=.8)
        # ---- not even once
        def stronger(m, c, v):
            t = m.time; u = smooth(0, 1, v["t"]); tower(c, m.px, .8 * t, -3.7, -3.2, 2.6 + 2.6 * u, 3.4 + 3.5 * u, 1., None, 1., 7); s = v["st"]
            for i, w in enumerate(ST): q = smooth(0, 1, clip(s * 2 - .5 * i)); x, y = 3.4, 2.25 - 2.35 * i; q > .01 and (slipcard(c, x, y - .6 * (1 - q), 6.0, 1.75, clip(2 * q), .012 * (i - 1)), w.draw(c, x, y - .6 * (1 - q), 1., clip(2 * q)), i < 2 and arrow(c, (x, y - .95), (x, y - 1.42), .10, INK, clip(3 * s - 1 - i)))
        ST = [Word(q, 54, PENCIL) for q in ("Whose shoes?", "Bought when?", "Which pair?")]; P2 = Painted(lambda m, c, v: panels(m, c, v, True), n=1., s=0., bad=0., good=0.); self.until(self.T["g1"] - .25); self.swap([D], [P2], t=.45); self.play(P2.to("s", 1), run_time=.3); self.play(P2.to("bad", 1, rate_func=linear), run_time=1.0); G = Painted(stronger, t=0., st=0.); self.on("g1", "then", d=-.3); self.swap([P2], [G], t=.4); self.on("g1", "stronger", d=-.2); self.play(G.to("t", 1), run_time=.8); self.on("g1", "split", d=-.4); self.play(G.to("st", 1), run_time=1.0); self.close(END)
