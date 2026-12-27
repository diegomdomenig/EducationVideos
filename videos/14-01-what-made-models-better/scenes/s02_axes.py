"""14.1, scene 2: the two directions of the wall, and whose numbers these are."""
from kit import *
DAY["now"] = "morning"

T = dict(a1=0.6, b1=17.1, c1=35.1, d1=51.6, e1=58.8)
END = 78.4
MUSIC = [(0, .35), (34, .25), (58, .35)]
FOUR = ("GPT-4o", "o1", "GPT-4.5", "o3")


class Axes(S):
    T, sid = T, "s02_axes"
    def construct(self):
        PRE, AFTER, ONE = Word("pre-training: guess what comes next", 44, CREAM), Word("the gardener: everything afterwards", 44, CREAM), Word("one point on OpenAI's chart", 44, CREAM)
        STRIP = [Word(s, 40, PENCIL) for s in ("Once upon a …", "for i in range( …", "The capital of …", "Dear Sir or …", "Add the flour …")]
        def pic(m, c, v):
            t = m.time; c.save(); zz = 1.012 + .012 * np.sin(.13 * t + 1); c.scale(zz, zz); wall(m, c); X, Y = wx(.876), wy(136.70)
            for i, w in enumerate(STRIP):
                u = clip((t - v["t0"]) * .36 - .50 * i)
                if 0 < u < 1: note_(c, w, -1.6 + .5 * i, lerp(4.6, -3.2, u ** 1.4), 1.0, 1 - ease(.86, 1, u), .16 * np.sin(4 * u + i))
            gardener(c, 1.95, lerp(-9, -.36, v["w"]), 1.20, t, ((-.80 - .25 * v["reach"], -1.0 + (1.0 + .1 * np.sin(2.4 * t)) * v["reach"]), (.85, -1.0 + .15 * np.sin(2 * t))), look=-.6 * v["reach"] + .3 * np.sin(.6 * t))
            for n, g in (("GPT-4o", 1), ("o1", v["o1"]), ("o3", v["o3"])): g > .01 and tree(c, n, 0, t, g, clip(3 * g - 2), splay=SPLAY[n])
            yy = lerp(wy(128.56), Y, v["g"]); arm(c, X, GROUND + .02, X, yy + .28, 1, t, .20); apple(c, X, yy, .50, 1, gold=.5 * v["lift"])
            names4(c, t, 1, ("GPT-4o",)); [lab(c, n, *LP[n], .76, clip(4 * v[n] - 3), .02 * np.sin(t)) for n in ("o1", "o3")]; lab(c, "GPT-4.5", LP["GPT-4.5"][0], yy + 1.28, .76, 1, .02 * np.sin(1.3 * t))
            if v["lift"] > .01: a = wy(128.56); z = lerp(a, Y, v["lift"]); line(c, [(X + 1.0, a), (X + 1.0, z - .2)], .13, GOLDEN); poly(c, [(X + 1.0, z + .16), (X + .7, z - .26), (X + 1.3, z - .26)], GOLDEN)
            if v["up"] > .01: a, z = wy(128.56), lerp(wy(128.56), wy(146.89), v["up"]); line(c, [(-.12, a), (-.12, z - .2)], .13, GOLDEN); poly(c, [(-.12, z + .16), (-.42, z - .26), (.18, z - .26)], GOLDEN)
            if v["ring"] > .01: ink(c, EDGE, .85 * v["ring"]); c.set_line_width(.19); c.new_path(); c.arc(-2.6, -2.5, .42 + .05 * np.sin(4 * t), 0, 7); c.stroke(); ink(c, GOLDEN, v["ring"]); c.set_line_width(.10); c.new_path(); c.arc(-2.6, -2.5, .42 + .05 * np.sin(4 * t), 0, 7); c.stroke()
            if v["two"] > .01: [disc(c, wx(q), GROUND + .02, .17, CREAM, v["two"]) for q in (.904, .902)]
            tortoise(c, -1.6 + .05 * t, -3.0, .7, t, 1 - v['w']) if v['w'] < .5 else None
            c.restore(); rails(c, v["ru"], v["rh"]); sign(c, PRE, 0, -3.42, v["pre"], .92, pad=.55); sign(c, AFTER, -2.4, -3.42, v["aft"], .92, pad=.55); sign(c, ONE, -3.3, -3.42, v["one"], .92, pad=.55); dusk(c, v["d"])
        A = Painted(pic, d=1.25, t0=99., w=1., reach=0., o1=1., o3=1., g=0., lift=0., up=0., ring=0., two=0., ru=0., rh=0., pre=0., aft=0., one=0.); self.add(A); self.play(A.to("d", 0), run_time=.6)
        self.cue(A, "a1", "directions", o1=0, o3=0, w=0, t=.9); self.cue(A, "a1", "along", d=.1, ru=1, t=.9); A.set(t0=self.renderer.time - .6); self.cue(A, "a1", "where", d=-.4, ru=0, pre=1); self.cue(A, "a1", "better", d=-.2, g=1, lift=1, t=1.6); self.cue(A, "a1", "you", d=0, pre=0)
        self.cue(A, "b1", d=-.2, rh=1, lift=0, t=.7); self.cue(A, "b1", "gardener", d=-.5, w=1, rh=0, t=.7); self.cue(A, "b1", "everything", aft=1, reach=1); self.cue(A, "b1", "on", d=-.1, aft=0, t=.3); self.cue(A, "b1", "single", d=-.4, one=1, ring=1); self.cue(A, "b1", "grow", d=-.3, o1=1, t=1.2)
        self.cue(A, "b1", "03", d=-.2, ring=0, one=0, o3=1, t=1.2); self.cue(A, "b1", "fingers", two=1); self.cue(A, "b1", "first", up=1, t=1.4)

        # whose numbers
        KAP = [Word("Jared Kaplan", 56, PENCIL), Word("Anthropic, 4 December 2026", 44, "#4A3024", "MEDIUM")]; EPO = [Word("Epoch AI's index", 56, PENCIL), Word("table of 27 December 2026", 44, "#4A3024", "MEDIUM")]
        NM = {n: Word(n, 49, PENCIL) for n in FOUR}; AN = {n: Word(f"{M[n]['anthropic']:g}", 57, "#8E3A2A") for n in FOUR}; EP = {n: Word(f"{M[n]['epoch']:.1f}", 57, "#8E3A2A") for n in FOUR}
        US = Word("One of Anthropic's models helps make this series", 46, CREAM)
        def sheet(c, x, y, head, val, r, a, t):
            if a < .01: return
            paper(c, x, y, 6.55, 6.5, head, a, .008 * np.sin(.7 * t + x), gap=.72, top=.85)
            for i, n in enumerate(("GPT-4o", "GPT-4.5", "o1", "o3")):
                q = clip(5 * r - i); Y = y + .78 - 1.02 * i; line(c, [(x - 2.8, Y - .50), (x + 2.8, Y - .50)], .025, "#D9BE8E", a); apple(c, x - 2.70, Y, .32, q); NM[n].draw(c, x - 2.22, Y, 1, q, left=True); val[n].draw(c, x + 1.88, Y, 1, q)
        def pic2(m, c, v):
            t = m.time; place(m, c, "shed"); e = 1 - v['e']; dig = np.sin(2.6 * t); e > .01 and (gardener(c, 4.3, .05, 1.35, t, ((-.72, -1.02 + .16 * dig), (.70, -1.25)), look=-.5, a=e), tabletop(m, c), pot(c, 3.6, -1.15, 1.4, t, 0, .55 + .45 * clip((t - 34) / 12)), trowel(c, 3.05 + .1 * dig, -.75 + .2 * dig, .6, -2.6)); e <= .01 and tabletop(m, c); sheet(c, -3.40, .38, KAP, AN, v["r"], 1, t); sheet(c, lerp(11, 3.40, v["e"]), .38, EPO, EP, v["r2"], 1, t); sign(c, US, 0, -3.35, v["us"], .95, pad=.6)
        B = Painted(pic2, r=0., e=0., r2=0., us=0.); self.on("c1", d=-.45); self.swap([A], [B]); self.cue(B, "c1", "comparison", r=1, t=1.4); self.cue(B, "c1", "one", us=1); self.cue(B, "c1", "somebody", d=-.2, us=0, e=1, t=.7); self.cue(B, "c1", "heights", d=-.2, r2=1, t=1.6)

        TA, TE, CH = Word("Anthropic's index", 48, CREAM), Word("Epoch's index", 48, CREAM), Word("a check on the sums, not a second opinion", 50, CREAM); UN = Word("bars: Epoch's uncertainty", 42, CREAM); xx = lambda q: (q - 138) * .55; V1 = {n: Word(f"{M[n]['anthropic']:g}", 62, PENCIL) for n in FOUR}; V2 = {n: Word(f"{M[n]['epoch']:.0f}", 62, PENCIL) for n in FOUR}
        def pic3(m, c, v):
            t = m.time; place(m, c, "glass"); ya, ye = 1.75, -.95
            for y in (ya + .56, ye + .56): line(c, [(-8, y), (8, y)], .07, "#4A2C24")
            for i, n in enumerate(FOUR): a, e, u = xx(M[n]["anthropic"]), xx(M[n]["epoch"]), ease(.18 * i, .18 * i + .45, v["g"]); line(c, [(a, ya - .45), (lerp(a, e, u), lerp(ya - .45, ye + .5, u))], .09, "#B5503A", u); s = .04 * np.sin(1.4 * t + i); apple(c, a + s, ya, .52); rect(c, (xx(M[n]['low']) + xx(M[n]['high'])) / 2, ye, (xx(M[n]['high']) - xx(M[n]['low'])) * u, .40, "#8A5A3A", .55); apple(c, e + s, ye, .46 * u); V1[n].draw(c, a, ya + .95, .86); V2[n].draw(c, e, ye - .85, .9, u); lab(c, n, max((a + e) / 2, -5.25) + (.0 if n != "o1" else .25), (ya + ye) / 2 - .02, .82, clip(3 * u - 1.5))
            sign(c, TA, -4.9, 3.58, 1, .84, pad=.40); sign(c, TE, -5.35, -2.62, clip(3 * v["g"]), .9, pad=.5); sign(c, UN, 3.8, -2.62, clip(3 * v["g"] - 2), 1, pad=.45); sign(c, CH, 0, -3.45, v["s"], 1, pad=.55)
        D = Painted(pic3, g=0., s=0.); self.on("d1", d=-.45); self.swap([B], [D]); self.cue(D, "d1", d=0, g=1, t=1.3); self.cue(D, "d1", "check", s=1)

        PA = [Word(s, k, col, w) for s, k, col, w in (("Jakub Pachocki", 56, PENCIL, "BOLD"), ("OpenAI, 22 November 2026", 44, "#4A3024", "MEDIUM"), ("Common limits, by", 54, PENCIL, "BOLD"), ("surprise and other", 54, PENCIL, "BOLD"), ("measurements. Tests", 54, PENCIL, "BOLD"), ("wear out sooner.", 54, PENCIL, "BOLD"))]
        KA = [Word(s, k, col, w) for s, k, col, w in (("Jared Kaplan", 56, PENCIL, "BOLD"), ("Anthropic, 4 December 2026", 44, "#4A3024", "MEDIUM"), ("Surprise misses", 54, PENCIL, "BOLD"), ("most of what's done", 54, PENCIL, "BOLD"), ("with a model", 54, PENCIL, "BOLD"), ("afterwards.", 54, PENCIL, "BOLD"))]; Q, OWN = Word("How would you measure a limit?", 56, CREAM), Word("in our words", 44, "#4A3024", "MEDIUM")
        def pic4(m, c, v):
            t = m.time; x = -3.45; c.save(); c.translate(-3.4, 0); wall(m, c, 1); c.restore(); e = 1 - v['k']; e > .01 and (gardener(c, 4.3, -.35, 1.35, t, ((-.95, -.75 + .05 * np.sin(2 * t)), (.75, -1.2)), look=-.7, a=e), can(c, 2.75, -1.55, .85, .28 + .06 * np.sin(1.3 * t), t, e), [cabbage(c, 1.0 + .95 * i, -3.35, .5) for i in range(2)]); paper(c, x, .62, 6.6, 6.0, PA, 1, .010 * np.sin(.8 * t), gap=.76, top=.80); OWN.draw(c, x, -2.02, .9); X = lerp(11, 3.45, v["k"]); paper(c, X, .62, 6.6, 6.0, KA, 1, -.010 * np.sin(.8 * t + 1), gap=.76, top=.80); OWN.draw(c, X, -2.02, .9); sign(c, Q, 0, -3.25, v["q"], .95, pad=.7)
        E = Painted(pic4, k=0., q=0.); self.on("e1", d=-.2); self.swap([D], [E]); self.cue(E, "e1", "kaplan", d=-.5, k=1, t=.7); self.cue(E, "e1", "how", d=-.3, q=1)
        A.set(a=0, o1=1, o3=1, w=1, ring=0, two=0, up=0, ru=0, rh=0, d=0, reach=0); self.on("e1", "keep", d=-.75); self.swap([E], [A]); self.play(*A.many(ru=1, rh=1), run_time=.9); self.close(END)
