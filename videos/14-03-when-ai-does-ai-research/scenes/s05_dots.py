"""14.3, scene 5: what METR saw, what was blacked out, and four paths through the same dots."""
from kit import *

T = dict(a1=0.3, b1=19.8, c1=30.5, c2=43.0, d1=48.8, e1=61.8)
END = 74.2
MUSIC = [(0, .4), (19, .5), (30, .6), (48, .6), (62, .9)]
AE = json.loads((DATA / "aeci_paths.json").read_text())


class Dots(S):
    T, sid = T, "s05_dots"
    def construct(self):
        NW = [Word("11 weeks with", 46, "#4A2A22"), Word("Anthropic's internal data", 46, "#4A2A22")]; N0, N1 = [Word("this film was made", 46, "#4A2A22"), Word("with help from Claude", 46, "#4A2A22")], Word("about 2 × as fast", 70, "#4A2A22"); N2 = [Word(q, z, "#4A2A22") for q, z in (("1.9 ×", 84), ("its own past", 56), ("1.4 ×", 84), ("everyone's past", 56))]; AG = Word("compared with", 46, "#8A5A3C"); N3 = [Word("mostly from using AI:", 52, "#4A2A22"), Word("“we guess”", 60, "#4A2A22")]
        def card(c, a):
            if a > .01:
                with at(c, -3.4, .33, 1, .008): sheet(c, 0, 0, 6.7, 3.15, 0, a, pin=False); AG.draw(c, -.95, 1.12, .7, a, left=True); [w.draw(c, x, y, k, a, left=True) for w, x, y, k in zip(N2, (-3.12, -.95, -3.12, -.95), (.22, .22, -.88, -.88), (.68, .66, .68, .66))]
        def watch(m, c, v):
            """A telescope at the barn window, and a kite outside that climbs faster than it used to."""
            t = m.time; c.save(); z = lerp(1.9, 1.01, v["far"]) + .002 * t; c.scale(z, z); c.translate(-6.5 * (1 - 1.01 / z) * (1 - v["far"]) , -1.7 * (1 - 1.01 / z) * (1 - v["far"])); barn(m, c, .7 + .03 * t, at_=(1.25, 2.8)); c.save(); c.rectangle(3.3, -.8, 3.4, 3.7); c.clip(); u = t / 18; kx = 3.7 + 2.5 * u; ky = -.1 + (.75 * u if u < .4 else .30 + 3.0 * (u - .4)); P = [(3.7 + 2.5 * q, -.1 + (.75 * q if q < .4 else .30 + 3.0 * (q - .4))) for q in np.linspace(0, max(u, .01), 40)]; ribbon(c, P, "dark", .07); kite(c, kx, ky, .42, "dark", t, tail=.5); c.restore()
            for q in (-1, 0, 1): line(c, [(.9, -.75), (.9 + .85 * q, -3.6)], .13, "#5E3828")
            with at(c, .9, -.6, 1, .30 + .03 * np.sin(.8 * t)): box(c, .35, 0, 2.5, .52, .1, "#8A5A24"); box(c, 1.75, 0, .7, .72, .1, BRASS); box(c, -1.15, 0, .7, .34, .08, BRASS); line(c, [(-.8, .14), (2.0, .14)], .05, "#FFE9B8", .7)
            c.restore()
            note(c, NW, -3.4, 1.9, .92, v["w"], -.015); note(c, N0, -3.4, -.05, .92, v["d"], .02); note(c, N1, -3.4, 2.75, .80, v["aa"], -.015); card(c, v["b"]); note(c, N3, -3.4, -2.35, .80, v["g"], -.01)
        A = Painted(watch, far=0., w=0., d=0., aa=0., b=0., g=0.); s1 = src("METR, 5 November 2026"); self.add(A); self.on("a1", "group", d=0); self.play(A.to("far", 1), FadeIn(s1), run_time=max(.8, self.left("a1", "11", d=-.2))); self.on("a1", "11", d=-.2); self.play(A.to("w", 1), run_time=.3); self.on("a1", "whose", d=-.1); self.play(A.to("d", 1), run_time=.3); self.on("a1", "twice", d=-.65); self.play(A.to("d", 0), A.to("w", 0), run_time=.25); self.on("a1", "twice", d=-.3); self.play(A.to("aa", 1), run_time=.3); self.on("a1", "used", d=0); self.play(A.to("b", 1), run_time=.35); self.on("a1", "guess", d=-.1); self.play(A.to("g", 1), run_time=.35)
        QB = [Word("“Anthropic redacted a majority", 60, "#4A2A22"), Word("of the evidence we found", 60, "#4A2A22"), Word("most informative …”", 60, "#4A2A22")]
        def redact(m, c, v):
            """The sheet fills the frame. The bars are ours, the readable line is METR's."""
            t = m.time; barn(m, c, 1.3, window=False, at_=(6.2, 3.1)); c.save(); c.translate(0, -.10 * t); z = 1.0 + .008 * t; c.scale(z, z); c.rotate(-.012); sheet(c, 0, -.3, 12.4, 10.5, pin=False); r = np.random.default_rng(9)
            for i in range(13):
                Y = 4.2 - .72 * i
                if 4 <= i <= 7: continue
                X = -5.6
                while X < 5.2:
                    L = min(r.uniform(.6, 2.4), 5.6 - X); line(c, [(X + .1, Y), (X + L - .1, Y)], .10, "#B89A84"); f = clip(v["n"] * 16 - i - .25 * (X + 5.6)); r.random() < .78 and f > .01 and box(c, X + L * f / 2, Y, L * f + .12, .54, .05, "#2A1C22"); X += L + .2
            [w.draw(c, 0, 1.05 - .88 * i, 1, v["q"], room=11.4) for i, w in enumerate(QB)]; c.restore()
        B = Painted(redact, n=.05, q=0.); tb = tag("sheet: illustration"); s2 = src("METR, 5 November 2026"); self.on("b1", d=-.25); self.swap([A, s1], [B, tb, s2]); self.play(B.to("n", 1, rate_func=linear), run_time=1.3); self.play(B.to("q", 1), run_time=.4)
        AU = [Word("Anthropic, August:", 50, "#4A2A22"), Word("less than 2 ×", 76, "#4A2A22")]; MU = [Word("METR, November:", 50, "#4A2A22"), Word("“understates” it", 76, "#4A2A22")]
        def reports(m, c, v):
            t = m.time; barn(m, c, 1.3, at_=(-.2, 2.9), zoom=1.03)
            for i, (W_, a, tone) in enumerate(((AU, 1, "#F6E3C0"), (MU, v["b"], "#FBEFD6"))):
                X = (-3.45, 3.45)[i]; Y = -.15 + (0, .25)[i] + 1.6 * (1 - a) * i
                with at(c, X, Y, 1, (-.03, .025)[i] + .008 * np.sin(1.3 * t + i)): sheet(c, 0, 0, 6.5, 3.9, 0, a, tone); W_[0].draw(c, 0, .85, 1, a, room=5.5); W_[1].draw(c, 0, -.5, .98, a, room=5.9)
        C = Painted(reports, b=0.); s3 = src("METR review, 5 November 2026"); self.on("b1", "meters", d=-.3); self.swap([B, tb, s2], [C, s3]); self.on("b1", "sounds", d=-.2); self.play(C.to("b", 1), run_time=.4)
        FL = [Word(q, 50, CREAM) for q in ("minute 3", "minute 7", "minute 20")]; HD = Word("speed doubled", 58, "#4A242C")
        def flags(m, c, v):
            t = m.time; V = View(-5.9, .55, -3.0, .72); g = v["m"]; field(m, c, 1.55, 5.7, 1.0, 1.02, wind=.8); bales(c, V, 20, .95, 1, -3.12, 5)
            for n in ("green", "pale", "dark"):
                p = POW[n]; pts = V.path(lambda q: high(p, q), min(g, 9.98) if n == "dark" else g, 260); ribbon(c, pts, n, .18); pts[-1][1] < 4.6 and kite(c, *pts[-1], .72, n, t, -.1, tail=.55)
            for i, (n, q, h) in enumerate((("dark", 2.929, 2 ** .5), ("pale", 6.9315, 2.), ("green", 20., 4.))):
                a = v[("aa", "b", "c")[i]]; x, y = V.x(q), V.y(h); L = (4.0, 2.15, 1.35)[i]
                if a > .01: line(c, [(x, y), (x, y + L * a)], .08, "#4A242C", a); disc(c, x, y, .20, "#F2B632", a); disc(c, x, y, .10, "#4A242C", a); sign(c, FL[i], x + (0, -.95, -1.0)[i], y + L * a, a, .95, pad=.6)
            HD.draw(c, -4.15, 3.3, .76, v["h"])
        D = Painted(flags, m=.5, aa=0., b=0., c=0., h=0.); td = tag(); self.on("c1", d=-.25); self.swap([C, s3], [D, td]); self.play(D.to("m", 20.6, rate_func=linear), run_time=self.left("c1", "dark", 2, d=-.3)); self.play(D.to("aa", 1), D.to("h", 1), run_time=.4); self.on("c1", "pale", d=-.2); self.play(D.to("b", 1), run_time=.4); self.on("c1", "green", d=-.2); self.play(D.to("c", 1), run_time=.4)
        ONCE = Word("one good gust?", 62, "#4A242C")
        def shove(m, c, v):
            """A steady climb, one shove, and then the old slope again."""
            t = m.time; u = v["u"]; field(m, c, 1.3, 5.6, .6, 1.12, wind=.6 + 1.6 * v["g"]); f = lambda x: -1.5 + .16 * (x + 6.5) + 1.9 * ease(-1.6, .6, x); xs = np.linspace(-6.9, u, 90); P = [(x, f(x)) for x in xs]; ribbon(c, P, "pale", .19)
            for x in np.arange(-1.6, 7, .55): line(c, [(x, -1.5 + .16 * (x + 6.5)), (x + .28, -1.5 + .16 * (x + 6.78))], .05, "#8A5A3C", .8)
            kite(c, *P[-1], 1.15, "pale", t, -.35 * v["g"], tail=.6); g = v["g"]
            for i in range(12): q = (t * 1.6 + U[i][0]) % 1; X = -5.5 + 7 * q; Y = -2 + 4 * U[i][1] + 1.4 * q; line(c, [(X + .1 * w, Y + .10 * np.sin(w * .5)) for w in range(16)], .07, "#FFFBEA", g * np.sin(PI * q))
            ONCE.draw(c, -2.7, 2.9, 1, v["w"])
        E = Painted(shove, u=-4., g=0., w=0.); self.on("c2", d=-.25); self.swap([D], [E]); self.play(E.to("u", -1.7, rate_func=linear), E.to("w", 1), run_time=self.left("c2", "gust", d=-.1)); self.play(E.to("g", 1), E.to("u", .6), run_time=.6); self.play(E.to("g", 0), E.to("u", 4.6, rate_func=linear), run_time=self.left("d1", d=-.3))
        YR = [Word(str(y), 46, "#4A2A22") for y in range(2024, 2032)]; HN = [Word("Anthropic's models, one dot each", 50, "#4A242C"), Word("all four fit about equally well", 50, "#4A242C")]; QN = Word("?", 120, "#4A242C"); AS = [Word(q, 50, CREAM) for q in ("0.1", "0.25", "0.5", "1")]; IN = [Word(q, 50, "#4A2A22") for q in ("infinite: May 2028", "infinite: July 2029")]; ASN = Word("assumed", 46, "#4A242C")
        COL = [("#F2B632", "#8A5A12"), ("#E08A3C", "#7A3E14"), ("#5F8B4C", "#2F4A2B"), ("#8A5566", "#4A2430")]; CV = [AE["curves"][q] for q in ("0.1", "0.25", "0.5", "1")]; DT = AE["dots"]
        px = lambda y: -6.1 + 1.53 * (y - 2024); py = lambda a: -2.15 + .0197 * (a - 110)
        XS = np.array([d[0] for d in DT]); PF = np.polyfit(XS - 2025.5, [d[1] for d in DT], 2); PAST = [(px(x), py(np.polyval(PF, x - 2025.5))) for x in np.linspace(XS[0], 2026.858, 50)]
        def chart(m, c, v):
            t = m.time; g = v["g"]; field(m, c, 1.85, 6.2, 1.9, 1.02, wind=.6); z = lerp(1.62 + .10 * v["l"], 1, ease(0, .45, g)); c.save(); c.translate(-6.9, -3.0); c.scale(z, z); c.translate(6.9, 3.0); [line(c, [(px(2024.05 + i), -2.66), (px(2024.05 + i), -2.40)], .06, "#6E4230") or w.draw(c, px(2024.05 + i), -2.90, .74 / z ** .7, 1. if i < 4 else ease(0, .4, g)) for i, w in enumerate(YR)]
            line(c, PAST, .20, "#FFF8E4", .8 * v["l"]); line(c, PAST, .07, "#8A5A3C", .8 * v["l"])
            for i in (3, 2, 1, 0):
                P = [(px(x), py(y)) for x, y in CV[i]]; s_ = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.array(P), axis=0).T))]); L = (.55 * v["l"] + g * 7.5) if g < .999 else 99; Q = [q for q, d in zip(P, s_) if d <= L] or P[:1]
                if len(Q) < len(P): k = len(Q); w = (L - s_[k - 1]) / (s_[k] - s_[k - 1]); Q = Q + [(lerp(P[k - 1][0], P[k][0], w), lerp(P[k - 1][1], P[k][1], w))]
                if v["l"] > .01: line(c, Q, .22, COL[i][1], .8); line(c, Q, .15, COL[i][0])
                if i < 2 and g > .6: x, y = P[-1]; a = ease(.6, .9, g); d = P[-1][0] - P[-3][0]; line(c, [(x, y), (x + .3 * d, 5)], .22, COL[i][1], .8 * a); line(c, [(x, y), (x + .3 * d, 5)], .15, COL[i][0], a); glow(c, x, 3.4, 1.6, "#FFE9A0", .7 * a)
            for i, (x, y) in enumerate(DT): f = clip(v["n"] * 18 - i); q = 1 + .9 * np.sin(PI * f); f > .01 and (disc(c, px(x), py(y), .15 * q, "#FFF8E4", f), disc(c, px(x), py(y), .115 * q, "#37313A", f))
            c.restore(); HN[0].draw(c, -2.3, 2.9, 1, clip(6 * v["n"]) * (1 - v["l"]), room=8.6); HN[1].draw(c, -2.3, 2.9, 1, v["l"] * (1 - ease(0, .3, g)), room=8.6); q = v["q"]; q > .01 and QN.draw(c, 3.6 + .05 * np.sin(2 * t), 1.9, 1 + .05 * np.sin(3 * t), q)
            a = v["inf"]; [(box(c, -3.1, y_, 6.0, .92, .12, COL[i][0], a, COL[i][1], .05), IN[i].draw(c, -3.1, y_, .92, a, room=5.4)) for i, y_ in enumerate((1.95, 3.15)) if a > .01]; b = v["s"]
            if b > .01: ASN.draw(c, .75, -1.35, 1, b); [(box(c, 2.75 + 1.15 * i, -1.35, 1.08, .78, .14, COL[i][0], b, COL[i][1], .05), AS[i].draw(c, 2.75 + 1.15 * i, -1.35, .68, b, "#2E1A20" if i < 2 else CREAM)) for i in range(4)]
        F = Painted(chart, n=0., l=0., g=0., q=0., inf=0., s=0.); s5 = src("Jones et al. 2026, Figure 5, redrawn · line: ours").move_to([6.55, -3.52, 0], aligned_edge=RIGHT); self.on("d1", d=-.3); self.swap([E, td], [F, s5]); self.play(F.to("n", .25, rate_func=linear), run_time=1.0); self.on("d1", "dots", d=-.4); self.play(F.to("n", 1, rate_func=linear), run_time=1.6); self.on("d1", "four", d=-.3); self.play(F.to("l", 1), run_time=.5); self.on("d1", "where", d=-.1); self.play(F.to("q", 1), run_time=.3); self.on("e1", "two", d=-.2); self.play(F.to("q", 0), run_time=.2); self.play(F.to("g", 1, rate_func=linear), run_time=2.6); self.play(F.to("inf", 1), run_time=.3); self.on("e1", "number", d=-.3); self.play(F.to("s", 1), run_time=.4); self.close(END)
