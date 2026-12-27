"""14.3, scene 7: who holds the string, and the gold square comes home."""
from kit import *

T = dict(a1=0.3, a2=11.2, b1=20.1, c1=38.2, d1=44.6, e1=61.4)
END = 74.9
MUSIC = [(0, .4), (18, .5), (36, .8), (42, .7), (59, .6), (68, 1.)]


class String(S):
    T, sid = T, "s07_string"
    def construct(self):
        LB = [Word(q, 44, "#4A2A22") for q in ("OpenAI", "DeepMind", "Anthropic", "DeepSeek")]; C1, C2 = Word("counted one way: it slips", 46, CREAM), Word("counted another: it holds", 46, CREAM)
        def rope(c, x, y, k, loose, t):
            """An overhand knot in a thick string. loose: how far it has come undone."""
            for w, col in ((.30, "#7A4A2E"), (.15, "#E9BE80")):
                line(c, [(x - 2.9 * k, y - .1), (x - 1.5 * k, y + .1 * np.sin(2 * t)), (x - .5 * k, y)], w * k, col); line(c, [(x + 2.9 * k, y + .2), (x + 1.5 * k, y - .1 * np.sin(2 * t)), (x + .5 * k, y)], w * k, col); r = lerp(.55, 1.25, loose); a = 1 - ease(.8, 1., loose); P = [(x + k * r * np.sin(2 * q + .4), y + k * .8 * r * np.sin(3 * q)) for q in np.linspace(0, 2 * PI, 90)]; line(c, P, w * k, col, a); line(c, [(x - .5 * k, y), (x + .5 * k, y + .05)], w * k, col, 1 - a)
        def ropes(m, c, v):
            t = m.time; barn(m, c, 1.4, window=False, at_=(0, 3.0)); a, b = v["aa"], v["b"]
            for i in range(4): X = -5.1 + 3.4 * i; kite(c, X, 2.15, .62, ("green", "pale", "dark", "pale")[i], t + i, square=0, tail=.25); note(c, LB[i], X, .72, .85, 1, .02 * (-1) ** i, pad=.45)
            tw = .5 + .5 * np.sin(1.6 * t); rope(c, -3.5, -.95, .85, a * tw, t); rope(c, 3.5, -.95, .85, 0, 3 * t * b); hand(c, -2.2 + 1.0 * a * tw, -1.2, .9); sign(c, C1, -3.5, -3.0, a, .76, pad=.65); sign(c, C2, 3.5, -3.0, b, .76, pad=.65)
        A = Painted(ropes, aa=0., b=0.); s1 = src("Whitfill & Wu 2025").move_to([6.55, 3.52, 0], aligned_edge=RIGHT); self.add(A); self.on("a1", "economists", d=-.2); self.show(s1); self.on("a1", "clever", d=-.2); self.play(A.to("aa", 1), run_time=.4); self.on("a1", "not", d=-.3); self.play(A.to("b", 1), run_time=.4)
        M1 = [Word("no convincing", 58, "#4A2A22"), Word("bottleneck", 58, "#4A2A22"), Word("next 12 months", 44, "#8A5A3C")]; M2 = [Word("“significant risk”", 58, "#4A2A22"), Word("of more speed-up", 52, "#4A2A22"), Word("coming year", 44, "#8A5A3C")]; M3 = Word("and it may have missed one", 52, CREAM)
        def metr(m, c, v):
            t = m.time; barn(m, c, 1.6, at_=(-6.3, 3.05), zoom=1.03 + .004 * t)
            for i, (W_, a) in enumerate(((M1, v["aa"]), (M2, v["b"]))):
                if a > .01:
                    with at(c, (-3.4, 3.4)[i], .45 + 1.2 * (1 - a), 1, (-.02, .02)[i] + .006 * np.sin(1.4 * t + i)): sheet(c, 0, 0, 6.3, 4.0, 0, a); [w.draw(c, 0, (1.0, 0, -1.15)[j], 1, a, room=5.7) for j, w in enumerate(W_)]
            sign(c, M3, 0, -2.58, v["c"], 1, pad=.8)
        B = Painted(metr, aa=0., b=0., c=0.); s2 = src("METR, 5 November 2026"); self.on("a2", d=-.25); self.swap([A, s1], [B, s2]); self.play(B.to("aa", 1), run_time=.4); self.on("a2", "sees", d=-.2); self.play(B.to("b", 1), run_time=.4); self.on("a2", "also", d=0); self.play(B.to("c", 1), run_time=.3)
        HF, NO = Word("AI does most of it: about half", 50, CREAM), Word("normally without people: none", 50, CREAM); _k = {}
        def wall(m, half):
            key = (m.W, half)
            if key not in _k:
                s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(m.W * 1.15), int(m.H * 1.15)); c = cairo.Context(s); c.set_line_cap(1); c.set_line_join(1); c.translate(m.W * .575, m.H * .575); c.scale(m.px, -m.px); r = np.random.default_rng(2)
                for i in range(98):
                    q, p = divmod(i, 14); X, Y = -7.15 + 1.1 * p + .3 * (q % 2), 3.5 - .92 * q; on = r.random() < .5; sk = ("green", "pale", "dark")[int(r.integers(3))]
                    if on and half: glow(c, X, Y, .62, "#FFE08A", 1.); 
                    kite(c, X, Y, .30, sk, i, 0, 1 if (on or not half) else .55, 0, tail=.35)
                _k[key] = s
            return _k[key]
        def hooks(m, c, v):
            t = m.time; c.save(); z = 1.03 + .006 * t; c.scale(z, z); c.translate(.05 * np.sin(.7 * t), 0); barn(m, c, 1.5, table=False, window=False, at_=None); 
            for q in range(7): line(c, [(-8, 3.82 - .92 * q), (8, 3.82 - .92 * q)], .07, "#4A2A26")
            lay(m, c, wall(m, 0), 1 - v["h"]); v["h"] > .01 and lay(m, c, wall(m, 1), v["h"]); p = v["p"]
            if p > .01:                         # a hand on every string
                for i in range(15): X = -7.2 + 1.05 * i; b = .06 * np.sin(2 * t + i); [line(c, [(X, -4.2 + b), (X + d_ * (i % 3 - 1), 3.2 - 1.3 * d_)], .022, "#F3E3BE", .75 * p) for d_ in (.2, .7, 1.4)]; line(c, [(X, -5), (X, -3.55 + b + 1.2 * (p - 1))], .34, ("#C9713F", "#7E9468", "#8A5566", "#D9A05A")[i % 4]); disc(c, X, -3.35 + b + 1.2 * (p - 1), .21, ("#F2C49C", "#9A6646", "#EDBB92", "#7A4A34")[(i * 5) % 4])
            c.restore(); sign(c, HF, 0, 1.6, v["h"], 1.05, pad=.9); sign(c, NO, 0, -.5, p, 1.05, pad=.9)
        C = Painted(hooks, h=0., p=0.); s3 = src("Anthropic, 21 December 2026"); self.on("b1", d=-.3); self.swap([B, s2], [C, s3]); self.on("b1", "half", d=-.4); self.play(C.to("h", 1), run_time=.5); self.on("b1", "no", d=-.2); self.play(C.to("p", 1), run_time=.6)
        PT = Word("best ideas: from a person", 54, CREAM); FACE = [("#6B3F26", "#F0BE94", "#C9713F"), ("#2E1F22", "#9A6646", "#7E9468"), ("#A9927F", "#F2C7A2", "#8A5566"), ("#2E1F22", "#C98E68", "#E3B071"), ("#C46A32", "#F6CDA6", "#5F7F55")]
        def tags(m, c, v):
            t = m.time; barn(m, c, 1.6, window=False, at_=None, zoom=1.03); line(c, [(-8, 3.2), (8, 3.2)], .12, "#4A2A26"); lamp(c, 0, 2.9, t, .8)
            for i in range(5):
                X = -5.5 + 2.75 * i; f = clip(v["n"] * 5 - i); kite(c, X, 1.75, .72, ("green", "pale", "dark")[i % 3], t + i, square=1, tail=.15); line(c, [(X, .9), (X, .45)], .03, "#F3E3BE")
                if f > .01:
                    with at(c, X, -.75, 1, .03 * np.sin(1.3 * t + 2 * i)):
                        h, s_, q = FACE[i]; sheet(c, 0, 0, 2.25, 2.4, 0, f); c.save(); c.rectangle(-1.05, -1.12, 2.1, 2.1); c.clip(); box(c, 0, -1.05, 1.5, 1.2, .45, q, f); rect(c, 0, -.42, .26, .3, s_, f); disc(c, 0, .17, .47, h, f); disc(c, 0, .06, .40, s_, f); [disc(c, d_ * .15, .06, .035, "#2B1A20", f) for d_ in (-1, 1)]; line(c, [(-.12, -.14), (0, -.18), (.12, -.14)], .035, "#8A3E30", f); c.restore()
            sign(c, PT, 0, -3.0, v["l"], 1, pad=.8)
        D = Painted(tags, n=0., l=0.); s4 = src("OpenAI, 18 November 2026").move_to([6.55, 3.52, 0], aligned_edge=RIGHT); self.on("b1", "openai", d=-.3); self.swap([C, s3], [D, s4]); self.play(D.to("n", 1, rate_func=linear), run_time=2.0); self.on("b1", "person", d=-.7); self.play(D.to("l", 1), run_time=.3)
        def holding(m, c, v):
            """Hands that let the string out, or hold it."""
            t = m.time; u = v["u"]; field(m, c, 1.75, 5.7, 1.5, 1.25, 0, .9, 1.0); KX, KY = 4.3 + .2 * np.sin(1.2 * t), 1.6 + 1.0 * u + .2 * np.sin(1.7 * t); line(c, [(-2.2, -.95), (KX, KY)], .05, "#5A3A34"); kite(c, KX, KY, lerp(1.35, 1.0, u), "dark", t, -.15); turn = 9 * u
            box(c, -3.0, -1.2, 1.3, 3.0, .1, "#6E4230"); [line(c, [(-3.6, -2.35 + .2 * i + .03 * np.sin(turn + i)), (-2.4, -2.25 + .2 * i)], .13, ("#E3B071", "#C99A6A")[i % 2]) for i in range(int(12 - 4 * u))]; box(c, -3.0, .40, 1.9, .32, .1, "#9A6440"); box(c, -3.0, -2.8, 1.9, .32, .1, "#9A6440"); an = turn; line(c, [(-3.0, .55), (-3.0, 1.0)], .16, "#5E3828"); line(c, [(-3.0, 1.0), (-3.0 + 1.0 * np.cos(an), 1.0 + .35 * np.sin(an))], .16, "#5E3828")
            hand(c, -3.0 + 1.0 * np.cos(an), 1.15 + .35 * np.sin(an), 1.45, .1, "#EBC0A0", "#6E7F5E"); c.save(); c.scale(-1, 1); hand(c, 3.0, -1.1, 1.5, .1, "#EBC0A0", "#6E7F5E"); c.restore()
        E = Painted(holding, u=0.); tg = tag().move_to([6.55, -3.52, 0], aligned_edge=RIGHT); self.on("c1", d=-.3); self.swap([D, s4], [E, tg]); self.on("c1", "people", d=0); self.play(E.to("u", 1, rate_func=there_and_back_with_pause if False else smooth), run_time=self.left("d1", d=-.3))
        PK = [Word("the power", 54, CREAM), Word("the knots", 54, CREAM)]
        def last(m, c, v):
            t = m.time; g = v["m"]; z = v["z"]; V = View(lerp(-5.8, -6.1, z), lerp(1.08, 2.2, z), lerp(-2.95, -3.1, z), lerp(.62, 1.35, z)); field(m, c, 1.95 - .5 * z, 6.0, 1.6 - .9 * z, 1.02, wind=.8); bales(c, V, 10, .80, 1, -2.92, hot=g if z > .5 else None); k = v["k"]
            if k > .01: P = [(V.x(u), V.y(stairs(u))) for u in np.linspace(0, min(g, 11.6), 300)]; ribbon(c, P, "dark", .15, k * (1 - z)); [line(c, [(V.x(s_), V.y(h)), (V.x(s_ + 2), V.y(h))], .30, "#F0C98A", k * (1 - z)) for s_, h in ((5, 2), (9.5, 4))]
            for n in ("green", "pale"): flown(c, V, n, g, t, .85, .18)
            r_ = clip((g - 9.6) * 3) * (1 - z); pts = V.path(lambda q: high(2, q), min(g, 9.985), 240); ribbon(c, pts, "dark", .18, 1 - r_); ribbon(c, pts, "gold", .20, r_); r_ > 0 and glow(c, V.x(10), 1.6, 4.5, "#FFE9A0", .7 * r_); pts[-1][1] < 4.8 and kite(c, *pts[-1], .85, "dark", t, -.1, tail=.6); sign(c, PK[0], -3.6, 2.5, v["aa"], 1, pad=.7); sign(c, PK[1], -3.6, .95, v["k"] * (1 - z), 1, pad=.7)
        F = Painted(last, m=.3, z=0., k=0., aa=0.); self.on("d1", d=-.25); self.swap([E], [F]); self.play(F.to("m", 7., rate_func=linear), run_time=self.left("d1", "steeper", d=.1)); self.play(F.to("m", 10., rate_func=rush_into), run_time=self.left("d1", "settles", d=-.3)); self.on("d1", "power", d=-.3); self.play(F.to("aa", 1), run_time=.3); self.on("d1", "knots", d=-.5); self.play(F.to("k", 1), run_time=.5); self.on("d1", "near", d=-1.0); self.play(F.to("aa", 0), F.to("k", 0), F.to("z", 1), F.to("m", 3.), run_time=1.5)
        def home(m, c, v):
            t = m.time; u = v["u"]; z = 1.0 + .006 * t; c.save(); c.scale(z, z); barn(m, c, 1.7, table=False, at_=(-6.5, 2.9)); patchwork(c, -2.4, .0, .82, t, -1, 1, 1.2); gx, gy = -2.4 + 2.5 * .82, -2.5 * .82
            if u < 1: x, y = (lerp(6.2, 3.2, ease(0, .45, u)), lerp(3.4, -.6, ease(0, .45, u))) if u < .5 else (lerp(3.2, gx, ease(.55, 1, u)), lerp(-.6, gy, ease(.55, 1, u)) + .9 * np.sin(PI * ease(.55, 1, u))); hand(c, x + .05, y - .35, 1.5, .1, a=ease(.25, .45, u)); gold(c, x, y, .82, 5 * (1 - ease(0, .45, u)))
            else: gold(c, gx, gy, .82, .02 * np.sin(2 * t))
            tick(c, 4.8, -2.55, 1.1, v["k"]); c.restore()
        G = Painted(home, u=0., k=0.); self.on("e1", d=-.3); self.swap([F, tg], [G]); self.play(G.to("u", 1, rate_func=linear), run_time=self.left("e1", "spot", d=0)); self.play(G.to("k", 1), run_time=.4)
        def out_there(m, c, v):
            """Outside, in full sun: a flask, a proof, and a robot's hand, each on the end of its own long string."""
            t = m.time; field(m, c, 2, 5.9, 2.2, 1.03 + .012 * t, wind=.7); q = v["n"]; lay(m, c, still(m, "bench", BENCH)); k = 1.62 - .30 * q; Y = -2.98 + 1.57 * k
            for X in (-4.55, 0, 4.55): c.save(); c.translate(X - .85 * k, -3.05); c.scale(1.75 * k, .20 * k); glow(c, 0, 0, 1, "#3A1A1C", .9); c.restore()
            with at(c, -4.55, Y, k): glow(c, 0, -.6, 1.9, "#FFF3C0", .6); poly(c, [(-.32, 1.5), (.32, 1.5), (.32, .35), (1.25, -1.55), (-1.25, -1.55), (-.32, .35)], "#FFF8E8", .75); poly(c, [(-.72, -.45), (.72, -.45), (1.2, -1.5), (-1.2, -1.5)], "#7E9468", .95); [disc(c, .5 * np.sin(3 * i + t), -1.3 + (i * .17 + .35 * t) % .8, .07, "#DDE8B8", .9) for i in range(6)]; line(c, [(-.32, 1.5), (-.32, .35), (-1.25, -1.55), (1.25, -1.55), (.32, .35), (.32, 1.5)], .07, "#5E4A3A"); line(c, [(-.48, 1.52), (.48, 1.52)], .13, "#5E4A3A")
            with at(c, 0, Y + .08 * k, k, .012 * np.sin(t)): sheet(c, 0, 0, 2.7, 3.3, 0, 1, pin=False); [line(c, [(-1.0 + .15 * (i % 3), 1.2 - .36 * i), (r_, 1.2 - .36 * i)], .07, "#8A6A5A") for i, r_ in enumerate((.9, .4, 1.0, .7, .95, .2, .8))]; box(c, .9, -1.32, .26, .26, .02, "#4A2A22")
            with at(c, 4.55, Y + .02, 1.08 * k): box(c, 0, -1.38, 1.5, .26, .08, "#6A5A54"); line(c, [(0, -1.2), (0, -.5)], .62, "#8A7A70"); disc(c, 0, -.45, .42, BRASS); g = .18 * np.sin(1.6 * t); [(line(c, [(d_ * .25, -.3), (d_ * (.75 - g), .45), (d_ * (.42 - g), 1.25)], .24, "#B8A69A"), disc(c, d_ * (.75 - g), .45, .16, BRASS)) for d_ in (-1, 1)]; line(c, [(0, -.2), (0, 1.0)], .22, "#A08E82"); disc(c, 0, .35, .14, BRASS)
            NXT[0].draw(c, 0, 3.25, 1, q); NXT[1].draw(c, 0, 2.15, 1, q, room=12.6)
        H = Painted(out_there, n=0.); self.on("e1", "what", d=-.35); self.swap([G], [H]); self.until(self.t("e1") + 8.6); self.play(H.to("n", 1), run_time=.6); self.close(END)
