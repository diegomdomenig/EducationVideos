"""14.8, scene 6: what holds up the two bars. Two bundles of light go back along the strip."""
from kit import *

T = dict(a1=0.5, b1=13.1, c1=26.3, d1=29.7, e1=38.8, f1=44.2, g1=61.8, h1=73.9)
END = 86.8
MUSIC = [(0, 0), (4, .3), (9.9, 0), (13.1, .3), (53.5, .3), (55.6, 1.3), (57.6, .2), (62, .3)]          # one struck chord that rings through the silent seconds
HOME, NEAR = (29.3, 2.05, 1.15), (81.9, 2.05, 1.15); FF = [Word("it", 48, "#F5EFE6"), Word("not", 48, "#F5EFE6")]; THIRD = Word("33% of its attention", 46, "#5A3A00")
R32 = [r for r in STRIP["wordings"] if r["note"]]; NONE = {r["answer"]: r[" it"] for r in STRIP["wordings"] if not r["note"]}
SAID, NOTED = [[Word(s, 54, "#3A2632", "SEMIBOLD") for s in l] for l in (("He says the", "butler did it."), ("So the thief was", "not the butler."))]; LET = {s: Word(s, 60, "#3A2632") for s in "THEBULR"}; ONE = Word("one more tally", 44, "#F4E8CF")
LINE_ = Word("\"it\" without the note", 48, "#F5EFE6")


TALL = 1.28 / max(max(r[" it"], r[" not"], NONE[r["answer"]]) for r in R32)


class Beams(S):
    T, sid = T, "s06_beams"
    def construct(self):
        def inset(m, c, v):
            u = v["ins"]
            if u < .01: return
            x, y = 4.75, 1.2 + 5 * (1 - ease(0, 1, u)); box(c, x, y, 4.0, 5.0, .25, NIGHT, .90); i, n = v["it"], v["no"]; bars(c, x + .0, y - 1.55, 1.1, i, n, 1., None, 0., gold=1., room_=4.2)
            sure = any(abs(i - a) + abs(n - b) < .006 for a, b in ((.297, .403), (.0265, .713), (.45, .185)))          # only measured numbers get a label, not the ones on the way
            for q, X in ((i, x - .69), (n, x + .69)) if sure else (): s = str(int(round(100 * q))); W = [DIG[k] for k in s + "%"]; w = sum(k.w for k in W) * .8 + .04; X -= w / 2; [(k.draw(c, X + sum(j.w for j in W[:e]) * .8, y - 1.55 + max(q * 4.2 * 1.1, .05) + .36, .8, left=True)) for e, k in enumerate(W)]
        def paint(m, c, v):
            cam = v["cx"], v["cy"], v["z"]; hot = {j: v["hf"] for j in MINE["father"]} | {j: v["hl"] for j in MINE["last"]} | {25: max(v["hf"], v["hi"]), 62: v["hl"]}; hot = {a: b for a, b in hot.items() if b > .01}
            tower(m, c, *cam, up=1., gold=1., hot=hot, cover={25: v["c1"], 62: v["c2"]}, dim=v["dim"], lamp12=v["lamp"], nums=v["nums"])
            if v["ghost"] > .01:
                def g(c): glow(c, -4.6, 1.3, 4.4, "#FFC477", .9); view.__enter__(w := view(c, 4.75 + 4.6, -.25, 1.0)); father(m, c, dict(fin=1., brow=1.)); w.__exit__()
                c.save(); c.new_path(); c.arc(-4.6, 1.2, 2.25, 0, 7); c.clip(); over(c, v["ghost"], lambda c: (rect(c, -4.6, 1.2, 5, 5, "#8A4438"), g(c))); c.restore(); ink(c, "#F0C98C", v["ghost"]); c.set_line_width(.09); c.new_path(); c.arc(-4.6, 1.2, 2.25, 0, 7); c.stroke()
            bundle(m, c, cam, 25, CROWD, v["hh"], v["b1"], v["g1"]); eighth(m, c, cam, v["b8"], 1., 1., v["land"], .11); bundle(m, c, cam, 62, FEW, v["h2"], v["b2"], v["g2"], 1.)
            footbars(m, c, cam, names=v["nm"], pct=("30%", "40%") if v["nm"] > .5 else None, glow_=(v["glow"], 0), gold=1.) if v["foot"] > .5 else 0; inset(m, c, v)
            u = v["third"]; u > .01 and (box(c, 2.3, -.45, THIRD.w + .7, 1.0, .2, "#FFCF4D", u), THIRD.draw(c, 2.3, -.45, 1., u))
            u = v["say"]
            for q, x, j, W_, k in ((clip(u), -2.7, 25, SAID, CREAM), (clip(u - 1), 3.55, 62, NOTED, "#FFE08A")):
                if q > .01: X, Y = scr(cam, XT[j], -.5); w = max(l.w for l in W_) + .7; poly(c, [(X, Y - .02), (X - .22, -1.6), (X + .22, -1.6)], k, q); box(c, x + .06, -2.42, w, 1.62, .16, "#120A12", .4 * q); box(c, x, -2.34, w, 1.62, .16, k, q); [l.draw(c, x, -1.98 - .74 * e, 1., q) for e, l in enumerate(W_)]
        Z = dict(it=.297, no=.403); B = Painted(paint, cx=FOOTCAM[0], cy=FOOTCAM[1], z=FOOTCAM[2], hf=0., hi=0., hl=0., c1=0., c2=0., dim=0., lamp=0., nums=1., ghost=0., hh=13., b1=1., g1=0., b8=0., land=0., b2=0., g2=0., h2=7., nm=1., glow=1., foot=1., ins=0., third=0., say=0., **Z); sg = sign(SIGN[1]); self.add(B, sg)
        # ---- the crowd that looks at the father's "it"
        self.on("a1", "whole", d=-.2); self.go(B, 1.0, g1=.12); self.play(B.to("z", .62), B.to("cy", 4.6), B.to("cx", 90.), B.to("g1", .30), B.to("nm", 0), run_time=1.5); self.on("a1", "look", d=.2); self.go(B, self.left("a1", "so", d=1.5), cx=52., z=.52, cy=5.4, g1=.72)
        self.until(self.T["a1"] + 9.9); self.play(B.to("cx", HOME[0]), B.to("cy", HOME[1]), B.to("z", HOME[2], rate_func=rush_into), B.to("g1", 1), run_time=2.3); self.go(B, .5, hf=1); self.on("b1", "her", d=-.2); self.go(B, .6, ghost=1); self.on("b1", "everybody"); self.go(B, .5, hf=.5); self.go(B, .5, hf=1); self.on("b1", "gpt"); B.set(foot=0.); self.go(B, .6, ins=1)
        self.on("b1", "cover", d=-.5); self.go(B, .7, c1=1); self.on("b1", "last", d=-.2); self.go(B, .8, b1=0); self.on("b1", "falls", d=-.4); self.go(B, 1.7, it=.0265, no=.713); self.until(self.T["c1"] - .7); self.go(B, .5, c1=0, b1=1, it=.297, no=.403)
        # ---- the beam from the eighth floor
        self.on("c1", d=-.05); B.set(b8=1., lamp=1., foot=0.); self.play(B.to("cx", EIGHTH[0]), B.to("cy", EIGHTH[1]), B.to("z", 1.), B.to("ins", 0), B.to("ghost", 0), B.to("b1", 0), B.to("hf", 0), run_time=1.7); self.until(self.T["d1"] - 1.1)
        self.play(B.to("land", 1, rate_func=rush_from), B.to("cx", NEAR[0]), B.to("cy", NEAR[1], rate_func=smooth), B.to("z", NEAR[2]), run_time=2.0); self.go(B, .5, hl=.6); self.on("d1", "not", d=-.1); self.go(B, .5, hl=1); self.on("d1", "third", d=-.2); self.go(B, .5, third=1)
        self.on("e1", d=-.2); self.go(B, .7, b2=1, g2=1, third=0, ins=1, h2=9); self.on("e1", "cover", d=-.2); self.go(B, .7, c2=1); self.go(B, .5, b2=0, b8=0); self.on("e1", "now", d=-.1); self.go(B, 1.1, it=.45, no=.185); self.until(self.T["f1"] - .75)
        # ---- thirty-two versions with a note
        def field(m, c, v):
            dusk(m, c, 80 + .1 * m.time); rect(c, 0, 0, 15, 9, NIGHT, .62)
            for i, r in enumerate(R32):
                u = clip(v["n"] - .7 * i / 1.0 * .5)
                if u < .01: continue
                x, y = -5.95 + 1.70 * (i % 8), 1.62 - 1.50 * (i // 8); it, no, was = r[" it"], r[" not"], NONE[r["answer"]]; g = v["g"] * (no > it); k = TALL * ease(0, 1, u); u = u * (1 - .55 * v["g"] * (no <= it)); g > .01 and (glow(c, x, y + .5, 1.9, "#FFC93C", .95 * g), box(c, x, y + .56, 1.62, 1.36, .12, "#5A3A00", .55 * g)); rect(c, x, y - .02, 1.48, .035, "#CDB9AE", .7 * u)
                h = k * lerp(was, it, v["drop"]); rect(c, x - .36, y + h / 2, .62, h, "#F7F2EC", u); rect(c, x + .36, y + k * lerp(.05, no, v["drop"]) / 2, .62, k * lerp(.05, no, v["drop"]), mix("#A99A98", "#FFCF4D", v["g"] * (no > it)), u); line(c, [(x - .73, y + k * was), (x + .02, y + k * was)], .055, "#FF9A5C", u)
            u = v["key"]; u > .01 and (rect(c, -6.05, 3.45, .4, .5, "#F7F2EC", u), FF[0].draw(c, -5.7, 3.45, 1., u, left=True), rect(c, -4.05, 3.45, .4, .5, "#A99A98", u), FF[1].draw(c, -3.7, 3.45, 1., u, left=True), line(c, [(-1.6, 3.45), (-.7, 3.45)], .08, "#FF9A5C", u), LINE_.draw(c, -.45, 3.45, 1., u, left=True))
        F = Painted(field, n=0., drop=0., g=0., key=0.); self.swap([B], [F]); self.go(F, 2.2, linear, n=12.2); self.on("f1", "every", d=-.3); self.go(F, .4, key=1); self.on("f1", "took", d=-.4); self.go(F, 1.2, drop=1); self.on("f1", "two", d=-.2); self.go(F, .6, g=1)
        # ---- the shot to remember
        B.set(cx=FAR[0], cy=11.0, z=FAR[2], ins=0, hl=1., hf=1., third=0, c2=0, b1=1., b2=1., b8=0., g1=0., g2=0., hh=34., h2=17., foot=0., lamp=0., nums=0., it=.297, no=.403); sg.set_opacity(1); self.until(self.T["f1"] + 10.6); self.swap([F], [B], .7)
        self.play(B.to("g1", 1), run_time=1.8); self.play(B.to("g2", 1), run_time=1.0); self.until(self.T["g1"]); self.on("g1", "bottom"); self.go(B, 1., cy=7.4, hh=33.); self.on("g1", "father", d=-.3); self.go(B, .5, say=1); self.on("g1", "line", d=-.2); self.go(B, .5, say=2)
        # ---- the first machine
        def old(m, c, v):
            dusk(m, c, 30.); br = v["brk"]; sh = -1.2 * 0
            for i, s in enumerate("THE BUT"): x = -5.2 + 1.35 * i; s != " " and tile(c, x, -1.9, 1.22, 1.22, None, 0., 0., 1.); s != " " and (box(c, x, -1.9, 1.1, 1.1, .16, CREAM), LET[s].draw(c, x, -1.9, .95)); s == " " and tile(c, x, -1.9, 1.22, 1.22, "", 1., 0., 1.)
            tile(c, 4.25, -1.9, 1.22, 1.22, None, 0., 0., 1.); box(c, 4.25, -1.9, 1.1, 1.1, .16, "#FFE08A"); LET["L"].draw(c, 4.25, -1.9, .95); a = 1 - ease(.5, 1, br); L, R_ = -3.25 - 9 * br, 3.6 + 9 * br
            for q, e in ((L, 1), (R_, -1)): line(c, [(q + .6 * e, -1.08), (q, -1.08), (q, -2.72), (q + .6 * e, -2.72)], .13, "#FFCF4D")
            br < .02 and [line(c, [(L, y), (R_, y)], .13, "#FFCF4D") for y in (-1.08, -2.72)]
            for i in range(14):
                u = clip(v["n"] - i); p = U[i + 70]; f = clip(br * 1.5 - .03 * i); y = -1.0 + .325 * i + 1.5 * (1 - u) - (0 if i == 0 else 9 * f * f); u > .01 and i and with_brick(c, 4.25 + (3 * (p[0] - .5)) * f, y, 5 * (p[1] - .5) * f, u, i == 13); i == 0 and u > .01 and with_brick(c, 4.25, y, 0, u * (1 - .0 * f), False, 1 - .85 * f)
            u = v["tal"]; u > .01 and (box(c, .7, 2.9, ONE.w + .7, 1.0, .2, NIGHT, .9 * u), ONE.draw(c, .7, 2.9, 1., u))
        def with_brick(c, x, y, r, a, new, w=1.):
            with at(c, x, y, 1, r): box(c, 0, -.03, 1.9 * w, .30, .04, "#5E2C28", a); box(c, 0, 0, 1.9 * w, .27, .04, "#E08A58" if new else "#B25A46", a)
        O = Painted(old, n=0., brk=0., tal=0.); self.until(self.T["h1"] - .5); self.play(FadeOut(sg), run_time=.2); self.swap([B], [O]); self.go(O, 1.8, linear, n=12.9); self.on("h1", "five", d=-.1); self.go(O, .5, n=13); self.on("h1", "one", d=-.3); self.go(O, .4, tal=1); self.go(O, .5, n=14); self.on("h1", "this", d=.1); self.play(O.to("tal", 0, rate_func=squish_rate_func(smooth, 0, .3)), O.to("brk", 1, rate_func=rush_into), run_time=1.1)
        B.set(say=0., cx=70., z=.23, cy=6.5, h2=12., hh=20.); self.swap([O], [B], .5); self.play(FadeIn(sg), run_time=.3); self.play(B.to("cx", 74.5), B.to("z", .265), run_time=self.left("h1", "after")); self.go(B, .6, hl=.5); self.go(B, .5, hl=1); self.until(END)
DIG = {s: Word(s, 46, INK) for s in "0123456789%"}
