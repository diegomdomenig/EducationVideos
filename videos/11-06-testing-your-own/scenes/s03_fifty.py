"""11.6, scene 3: read fifty, write slips, and change your mind on the way."""
from kit import *

T = dict(a1=0.5, b1=19.2, c1=29.8, d1=46.0, e1=60.6)
END = 68.7
MUSIC = [(0, .3), (5, .6), (12, .3), (45, .4), (60, .5)]


class Fifty(S):
    T, sid = T, "s03_fifty"
    def construct(self):
        Q = Word("who found them?", 84, CREAM)
        def shop(m, c, v):
            rect(c, 0, 0, 15, 9, "#1A1220"); t = m.time
            for i in range(50): x, y = -6.12 + 1.36 * (i % 10), 3.1 - 1.55 * (i // 10); b = .75 + .25 * np.sin(2 * t + i); glow(c, x, y, 1.1, WRONG, .22 * b); box(c, x, y, 1.18, 1.34, .1, "#5A1F31", 1, WRONG, .05); [rect(c, x - .1 * (j == 3), y + .36 - .24 * j, .8 - .2 * (j == 3), .08, "#FFB3B8", .7) for j in range(4)]
            u = v["q"]; u > .01 and (rect(c, 0, 0, 15, 9, "#1A1220", .62 * u), Q.draw(c, 0, 0, .9 + .1 * u, u))
        P = Painted(shop, q=0.); tg = tag("the shoe shop of 9.6 · our own example"); self.add(P, tg); self.on("a1", "but", d=-.1); self.play(P.to("q", 1), run_time=.4)
        SL = [hand_("we don't have", 66), hand_("a rule like that", 66)]; x3, y3 = SPOT[2]
        def hang(m, c, v):
            z = 1 + .05 * v["z"]
            with at(c, 0, 0, z): wood(m, c); wall(m, c, v["h"], slips=0., drawn=v["d"])
            u = v["s"]; g = ease(0, 1, v["to"]); rect(c, 0, 0, 15, 9, "#150C16", .5 * u * (1 - g)); u > .01 and slip(c, "R", lerp(0, x3 + .12, g), lerp(-.1, y3 - .1, g), 6.6, 2.5, SL, k=lerp(1.25, .10, g), a=clip(3 * u), turn=lerp(-.04, -.12, g))
        W = Painted(hang, h=0., d=0., s=0., to=0., z=0.); self.on("a1", "so", d=-.3); t2 = tag(); self.swap([P, tg], [W, t2]); self.play(W.to("d", 1), run_time=.4); self.play(W.to("h", 50, rate_func=linear), run_time=self.left("a1", "good", d=.4)); self.on("a1", "if", d=-.1); self.play(W.to("z", 1), run_time=.6); self.on("a1", "slip", d=-.2); self.play(W.to("s", 1), run_time=.4); self.on("a1", "slip", 2, d=-.1); self.play(W.to("to", 1), run_time=.8)
        # ---- three to read
        def one(m, c, v): z = 1 + .004 * m.time; wood(m, c, .3); GAP_.draw(c, -.5, .55, 1.17 * z, 1, -.01, 99, {2: v["h"]}); u = v["s"]; slip(c, "G", 4.2, -2.55, 4.9, 1.95, NAME_, a=clip(3 * u), pop=1.4 - .4 * u)
        A = Painted(one, h=0., s=0.); self.until(self.T["b1"] - 1.75); self.swap([W], [A]); self.on("b1", "square", d=-.1); self.play(A.to("h", 1), run_time=.4); self.on("b1", "name", d=-.1); self.play(A.to("s", 1), run_time=.35)
        def two(m, c, v): wood(m, c, .3); ROOM.draw(c, -2.75, .35, .98 + .004 * m.time, 1, -.012, 99, {3: v["h"]}); u = ease(0, 1, v["c"]); calendar(c, 4.35 + 6 * (1 - u), .8, 1.12, 1, v["x"], v["x"]); u = v["s"]; slip(c, "F", 1.2, -2.75, 4.0, 1.75, TAKEN, a=clip(3 * u), pop=1.4 - .4 * u)
        B = Painted(two, h=0., c=1., x=0., s=0.); self.on("b1", "this", d=-.3); self.swap([A], [B], slide=True); self.on("b1", "garden", d=-.2); self.play(B.to("h", 1), run_time=.6); self.on("b1", "taken", d=-.2); self.play(B.to("x", 1), run_time=.3); self.play(B.to("s", 1), run_time=.3)
        def three(m, c, v): wood(m, c, .3); OURS.draw(c, -.7, .5, 1.08 + .004 * m.time, 1, -.01, 99, {3: v["h"]}); u = v["s"]; slip(c, "M", 3.7, -2.65, 6.0, 1.85, OUTSIDE, a=clip(3 * u), pop=1.4 - .4 * u)
        C = Painted(three, h=0., s=0.); self.on("b1", "and", 2, d=-.3); self.swap([B], [C], slide=True); self.on("b1", "might"); self.play(C.to("h", 1), run_time=.3); self.on("b1", "theyll"); self.play(C.to("s", 1), run_time=.4)
        # ---- too long?
        Q9, Q31 = [Word("Is there a bus", 46, "#6B3E63"), Word("from the station?", 46, "#6B3E63")], [Word("My daughter can't have", 46, "#6B3E63"), Word("milk or eggs. What", 46, "#6B3E63"), Word("could she eat?", 46, "#6B3E63")]; L9 = Word("...the 14, every half hour.", 40, PENCIL, "SEMIBOLD"); N9, N31 = Word("9", 90, CREAM), Word("31", 90, CREAM); TL, HD = [hand_("too long", 60)], [hand_("the answer's hidden", 46), hand_("in the last line", 46)]
        def page(c, x, top, w, h, qs, last=None, hot=0., a=1.):
            rect(c, x + .1, top - h / 2 - .12, w, h, "#1A0C10", .45 * a); rect(c, x, top - h / 2, w, h, CREAM, a); y = top - .55
            zq = min(1, (w - .75) / max(q.w for q in qs)); [q.draw(c, x - w / 2 + .40, y - .64 * i, zq, a, left=True) for i, q in enumerate(qs)]; y -= .64 * len(qs)
            y -= .02; end = top - h + (.85 if last else -.2); j = 0
            while y > end: j += 1; W_ = (w - .7) * (.62 if j % 5 == 0 else .90 + .1 * U[j, 0]); rect(c, x - w / 2 + .35 + W_ / 2, y, W_, .10, "#A39683", a); y -= .29
            if last: hot > .01 and box(c, x - w / 2 + .35 + last.w * min(1, (w - .7) / last.w) * hot / 2, top - h + .42, (w - .6) * hot, .62, .08, "#F6CE6A", a); last.draw(c, x - w / 2 + .35, top - h + .42, a=a, left=True, room=w - .7)
        def long_(m, c, v):
            g, d = ease(0, 1, v["cl"]), ease(0, 1, v["dn"]); wood(m, c, .25); c.save(); c.translate(5.35 * g, lerp(-1.75, 2.90, d) * g); c.scale(1 + .55 * g, 1 + .55 * g); t = m.time; u = ease(0, 1, v["b"]); page(c, lerp(-1.2, -3.4, u), 3.55, 5.5, 6.9, Q9, L9, v["l"]); X9 = lerp(-1.2, -3.4, u) - 3.12; disc(c, X9, 3.25, .56, "#6B3E63"); N9.draw(c, X9, 3.25, .62); Y31 = 2.6 * np.sin(PI * v["up"]); u > .01 and (page(c, 3.4 + 9 * (1 - u), 3.55 + Y31, 5.6, 10.4, Q31), disc(c, .23 + 9 * (1 - u), 3.25 + Y31, .56, "#6B3E63"), N31.draw(c, .23 + 9 * (1 - u), 3.25 + Y31, .52))
            s = v["s"]; w = v["w"]; k = 1.4 - .4 * s; X, Y = lerp(1.0, -2.75, u), lerp(-1.2, -1.35, u); s > .01 and slip(c, "B", X, Y, lerp(4.2, 5.0, w), lerp(1.4, 1.75, w), HD if w > .5 else TL, a=clip(3 * s), pop=k * (1 - .5 * np.sin(PI * w)))
            h = v["hv"]; h > .01 and slip(c, "B", 4.0 + 5 * (1 - np.sin(PI * h)), -1.0 + .15 * np.sin(5 * t), 3.2, 1.3, [], turn=.08); c.restore()
        D = Painted(long_, b=0., l=0., s=0., w=0., hv=0., up=0., cl=0., dn=0.); self.until(self.T["c1"] - .3); self.swap([C], [D], slide=True); self.on("c1", "too"); self.play(D.to("s", 1), run_time=.35); self.on("c1", "number", 2, d=-.4); self.play(D.to("b", 1), run_time=.6); self.play(D.to("up", 1), run_time=1.9); self.on("c1", "and", d=-.2); self.play(D.to("hv", 1, rate_func=linear), run_time=1.9); self.on("c1", "trouble", d=-.3); self.play(D.to("cl", 1), run_time=.9); self.play(D.to("dn", 1), run_time=self.left("c1", "hidden", d=0)); self.play(D.to("l", 1), run_time=.6); self.on("c1", "change", 2, d=-.1); self.play(D.to("w", 1), run_time=.5)
        # ---- nine people
        def nine(m, c, v):
            t = m.time; lay(m, c, still(m, "night", _night_)); rect(c, 0, 0, 15, 9, "#6B4A52", .9); g = v["q"]
            for i in range(9):
                x, y = -4.55 + 4.55 * (i % 3), 2.62 - 2.45 * (i // 3); on = clip(v["n"] - i); box(c, x, y, 3.7, 2.1, .1, mix("#2A1C33", "#FFD08A", on), 1, "#E8D3BC", .09); glow(c, x, y + .3, 2.0, "#FFF0C8", .35 * on)
                if on < .05: continue
                k0 = KINDS[(2 * i) % 5]; k1 = KINDS[(2 * i + 2) % 5]; f = ease(.1 * (i % 5), .1 * (i % 5) + .5, v["ch"]) if i in (0, 2, 3, 5, 7) else 0.
                nod = .03 * np.sin(1.7 * t + 2 * i); sk = ("#C99A7E", "#8A5B44", "#E3B99A")[i % 3]; hr = ("#3A2622", "#6B4A33", "#8C5F42", "#4A3A4C")[i % 4]; ct = ("#A6574F", "#5E7A66", "#8A6A8E", "#B98A4A")[(i + 1) % 4]; c.save(); c.rectangle(x - 1.8, y - 1.0, 3.6, 2.0); c.clip(); box(c, x - .98, y - 1.0, 1.35, 1.35, .5, ct, on); disc(c, x - .98, y + .30 + nod, .46, hr, on); disc(c, x - .95, y + .20 + nod, .38, sk, on); [disc(c, x - .95 + .13 + q * .13 , y + .22 + nod, .04, "#2B1A24", on) for q in (-1, 1)]; box(c, x + .20, y - .12, .95, 1.35, .05, CREAM, on); [rect(c, x + .20, y + .32 - .22 * j, .65, .07, "#A39683", on) for j in range(4)]; rect(c, x + 1.25, y + .1, .85, .74, mix(COL[k0], COL[k1], f), on); icon(c, k1 if f > .5 else k0, x + 1.25, y + .1, .48, on); c.restore()
            rect(c, 0, 0, 15, 9, "#150C16", .55 * g)
        from kit import _night as _night_
        E = Painted(nine, n=0., ch=0., q=0.); s1 = src("Shankar et al., 2024, nine practitioners"); self.until(self.T["d1"] - .3); self.swap([D, t2], [E, s1]); self.play(E.to("n", 9, rate_func=linear), run_time=self.left("d1", "people", d=.4)); self.on("d1", "changed", d=-.1); self.play(E.to("ch", 1, rate_func=linear), run_time=1.6); self.on("d1", "i", d=-.35); qt = VGroup(plate("“I think it's hard to know", 0, .62, 74, CREAM), plate("until you see it.”", 0, -.95, 74, CREAM)); self.play(E.to("q", 1), FadeIn(qt), run_time=.4)
        # ---- criteria drift
        CD = Word("criteria drift", 150, CREAM); IM = [Word("“it is impossible to completely determine", 50, CREAM, "SEMIBOLD"), Word("evaluation criteria prior to human judging", 50, CREAM, "SEMIBOLD"), Word("of LLM outputs”", 50, CREAM, "SEMIBOLD")]
        def drift(m, c, v):
            t = m.time; wood(m, c, .30)
            for i in range(22): q = U[i + 90]; x = ((q[0] * 17 + t * (.35 + .5 * q[1])) % 17) - 8.5; y = -3.9 + 7.8 * q[2] + .3 * np.sin(t + 6 * q[3]); slip(c, KINDS[i % 5], x, y, 1.1, .8, a=.30, turn=.5 * np.sin(.7 * t + 9 * q[4]))
            CD.draw(c, 0, 1.75, .94 + .06 * v["n"], v["n"]); [w.draw(c, 0, -.35 - .85 * i, a=clip(v["q"] * 2 - .4 * i)) for i, w in enumerate(IM)]
        F = Painted(drift, n=0., q=0.); self.until(self.T["e1"] - .3); self.swap([E, qt], [F]); self.on("e1", "criteria", d=-.2); self.play(F.to("n", 1), run_time=.4); self.on("e1", "if", d=-.2); self.play(F.to("q", 1), run_time=.8)
        G = Painted(lambda m, c, v: (wood(m, c), wall(m, c), rect(c, 0, 0, 15, 9, "#150C16", .42), glow(c, -6 + 12 * v["r"], 1.6 - 1.5 * np.sin(3 * v["r"]), 3.6, "#FFF1C8", .55)), r=0.); self.on("e1", "because", d=-.3); self.swap([F, s1], [G]); self.play(G.to("r", 1, rate_func=linear), run_time=max(.5, END - self.renderer.time - .4)); self.close(END)
