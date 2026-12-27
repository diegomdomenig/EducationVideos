"""12.6, scene 8: we open the unwatched door ourselves, and its lamp comes on."""
from kit import *

T = dict(a1=0.4, b1=15.0, c1=24.5, d1=37.4, e1=42.5, f1=49.7, g1=59.7)
END = 71.6
MUSIC = [(0, .3), (13.6, .2), (14.9, 0), (21.95, 0), (22.3, .45), (24.5, .35), (37, .3), (49, .35), (66.5, .45)]
SUM = [Word("a² + b² = c²", 88, "#FFF6E0"), Word("solved", 74, "#FFE9A8")]; CLEAN, WAIT = Word("no faults", 92, "#7A4A1A"), Word("so far?", 92, "#A8473F")


def arm(c, x, y, press, t):
    """Our own sleeve and hand, coming in from below to the knob at (x, y). press: it turns."""
    with at(c, x, y - .10 * press, 1.12, -.28 * press):
        line(c, [(-2.9, -5.2), (-.95, -1.75)], 1.55, "#A8503F"); line(c, [(-1.18, -2.10), (-.88, -1.62)], 1.75, "#C46A52"); line(c, [(-.72, -1.35), (-.32, -.62)], .80, "#D9A98A"); disc(c, -.22, -.42, .47, "#D9A98A")
        line(c, [(-.52, -.35), (-.42, .08), (-.16, .20)], .21, "#D9A98A"); [line(c, [(.02 + .10 * i, -.42 - .04 * i), (.26 + .05 * i, -.10 - .15 * i), (.10 + .06 * i, .13 - .16 * i)], .20, "#E6BB9C" if i % 2 else "#DDAE90") for i in (2, 1, 0)]


class Lamp(S):
    T, sid = T, "s08_lamp"
    def construct(self):
        def board_(m, c, v):
            t = m.time; k = v["k"]; study(m, c, 1, -20, 1, False, lamp=False); b = ease(0, 1, k - 1); box(c, 1.0, .55, 9.6, 5.2, .1, "#8A5733"); box(c, 1.0, .55, 9.1, 4.7, .06, "#3E4A3C"); [w.draw(c, 1.0, 1.45 - 1.75 * i, a=clip(k * 2 - i)) for i, w in enumerate(SUM)]; line(c, [(-.2, -1.15), (2.2, -1.15)], .09, "#FFE9A8", clip(k * 2 - 1)); heron(c, -5.0, -2.35, 1.35, t, 1, look=.4, hold="quill" if k < 1 else None, up=.7 + .2 * np.sin(5 * t) if k < 1 else 0, lit=.2); _desk(c)
        def behave(m, c, v): t = m.time; doors(m, c, 1, 0, 1, 0, dict(hold="stamp", up=.5 + .3 * np.sin(1.6 * t), look=.1)); q = ease(0, 1, v["q"]); q > .01 and glow(c, DX, 0, 3.6, "#FFFFFF", .30 * q * (.7 + .3 * np.sin(2.5 * t)))
        def key(m, c, v):                                    # the shot: hand, handle, silence, and then the light
            t = m.time; z = lerp(1, 1.18, ease(0, 1, v["z"])); L = v["L"]; g = L * (1 + .10 * np.sin(40 * t) * (1 - L)); hx, hy = DX - DW * .40, DY + DH * .355
            with Cam(c, 1.1 * ease(0, 1, v["z"]), .42 * ease(0, 1, v["z"]), z):
                doors(m, c, 1, g, 0, v["o"], {}, dict(look=.55 * L)); w = ease(0, 1, v["h"]) * (1 - ease(0, 1, v["o"] * 1.4)); w > .01 and arm(c, hx + DW * .93 * min(v["o"], .1) - 4 * (1 - w), hy - 4.5 * (1 - w), v["press"], t)
            L > .01 and glow(c, DX - 1, 0, 11, "#FFD257", .30 * L)
        def before(m, c, v): t = m.time; q = ease(0, 1, v["now"]); doors(m, c, 1, q, 0, 1, {}, dict(look=.5 * q, hold=None)); q > .01 and back(c, .55, -2.0, .98, "#A8503F", "#5A3A2C", t, 1, .75, tilt=.05, lit=.8 * q)
        def many(m, c, v):
            t = m.time; lay(m, c, still(m, "corr", lambda c: (_wall(c, windows=()), [_frame(c, x, .72) for x in (-5.4, -1.8, 1.8, 5.4)]), 1.2))
            for i, x in enumerate((-5.4, -1.8, 1.8, 5.4)): u = v["n"] - i; doorway(c, x, .72, t, ease(.0, .7, u), clip((u - .15) * 6), 12, dict(look=.4), -1); light(c, x, clip((u - .15) * 6), .72, 1.85, ease(0, .7, u)); lamp_(c, x, 1.98, clip((u - .15) * 6), .9)
        def musicbox(m, c, v):
            t = m.time; study(m, c, 1, -4.6, 1.3, False, look=.2, lamp=False); k = v["lid"]; X, Y = 2.2, -1.1; glow(c, X, Y + 1.4, 4.2, "#FFF6DC", .5 * k); box(c, X, Y - .1, 5.6, 2.4, .15, "#7A2F33", 1, "#C98B2E", .08); [disc(c, X - 2.0 + 1.0 * i, Y - .1, .2, "#C98B2E") for i in range(5)]; c.save(); c.translate(X - 2.8, Y + 1.1); c.rotate(.12 + .75 * ease(0, 1, k)); rect(c, 2.8, .16, 5.6, .32, "#8E3A3C"); rect(c, 2.8, .30, 5.6, .05, "#C98B2E"); c.restore()
            if k > .3: a = clip(k * 2 - .6); c.save(); c.translate(X + .7, Y + 1.35); c.scale(np.cos(1.6 * t), 1); poly(c, [(-.35, 0), (.35, 0), (.12, .7), (-.12, .7)], ROSE, a); disc(c, 0, .9, .2, "#F3D9B8", a); line(c, [(0, .62), (.45, 1.05)], .08, "#F3D9B8", a); c.restore()
            c.save(); c.translate(X + 2.95, Y - .1); c.rotate(-1.8 * t); line(c, [(0, 0), (.62, 0), (.62, .28)], .10, "#C98B2E"); c.restore(); _desk(c)
        def paper2(m, c, v):
            t = m.time; k = v["k"]; study(m, c, 1, -4.4, 1.42, True, lamp=False, look=.1, up=.3, hold=None); X, Y = 2.2, lerp(7, .45, ease(0, 1, k)); paper(c, X, Y, 7.6, 5.0, 1, 1, -.02)
            with at(c, X, Y, 1, -.02): box(c, 0, 0, 7.1, 4.5, .1, None, 1, "#C98B2E", .08); CLEAN.draw(c, 0, .75); WAIT.draw(c, 0, -.95, 1, clip(v["w"])); w = clip(v["w"]); line(c, [(-2.4, -1.6), (-2.4 + 4.8 * w, -1.55)], .09, "#A8473F", w)
            _desk(c)
        def real(m, c, v):                                   # three ways to make the rooms harder to tell apart
            t = m.time; u = v["n"]
            study(m, c, 1, -.4, 1.42, True, lamp=False, look=.3 * np.sin(t)); a = ease(0, 1, u); [(oval(c, x, y + 5 * (1 - a), .62, .22, "#6B4A2C"), box(c, x - .1, y + .55 + 5 * (1 - a), .62, 1.05, .15, "#8A5733"), box(c, x + .22, y + .13 + 5 * (1 - a), 1.1, .35, .15, "#8A5733"), [disc(c, x - .5 + .35 * j, y - .15 + 5 * (1 - a), .12, "#6B4A2C") for j in range(4)]) for x, y in ((3.0, -2.15), (4.5, -2.10))]; box(c, -3.6, -1.75 + 5 * (1 - a), 2.0, 1.1, .1, "#B98452"); [disc(c, -4.3 + .47 * i, -1.1 + 5 * (1 - a), .27, "#F0A04A") for i in range(4)]
            _desk(c)
        def lid(m, c, v):
            t = m.time; k = ease(0, 1, v["k"]); study(m, c, 1, -20, 1, False, lamp=False); heron(c, -2.6, -2.35, 1.7, t, 1, look=.1); X, Y = 3.1, .2 + .5 * k; c.save(); c.translate(X, Y); glow(c, 0, 0, 3.6, "#FFF6DC", .6 * k); box(c, 0, 0, 4.3, 3.4, .5, "#2B2034", 1, "#C9A98C", .09); [disc(c, -1.7 + 3.4 * U[i][0], -1.3 + 2.6 * ((U[i][1] + .06 * t) % 1), .07 + .12 * U[i][2], "#F0C9A8", .35 + .6 * abs(np.sin(t + 9 * U[i][3]))) for i in range(24)]; c.translate(-2.15, 1.75); c.rotate(.7 * k); rect(c, 2.15, .12, 4.4, .34, "#C9A98C"); c.restore(); u = k; line(c, [(X + 3.7, Y - 1.6), (X + 1.9, Y - .4)], .34, "#C98B2E", u); disc(c, X + 1.7, Y - .3, .55, "#C98B2E", u); disc(c, X + 1.7, Y - .3, .36, "#6B4A1E", u); _desk(c)
        def lamps(m, c, v):
            t = m.time; square(m, c, False); rect(c, 0, 0, 17, 10, "#C9804E", .22); line(c, [(-8 + .5 * i, 3.0 - 1.1 * np.sin(PI * ((i % 8) / 8))) for i in range(33)], .05, "#5E3E22"); [(lamp_(c, x, 2.35 - .75 * (i % 2 == 0), clip(v["n"] * 5 - i), 1.0), glow(c, x, .2, 3.6, "#FFD257", .42 * clip(v["n"] * 5 - i))) for i, x in enumerate((-6, -4, -2, 0, 2, 4, 6)[:7])]
        def last(m, c, v):
            t = m.time; k = ease(0, 1, v["k"]); z = lerp(1.0, 1.10, ease(0, 1, v["z"]))
            with Cam(c, .5 * v["z"], .1 * v["z"], z):
                study(m, c, 1, -20, 1, False, lamp=False); box(c, 0, .8, 12.6, 5.6, .1, "#8A5733"); box(c, 0, .8, 12.1, 5.1, .06, "#3E4A3C"); q = v["w"] * 30
                for r in range(5):                           # a page of work we can't follow
                    for j in range(16):
                        n = r * 16 + j; X, Y = -5.4 + .70 * j, 2.75 - .92 * r; g = clip(q * 2.7 - n)
                        if g > .02 and (n * 7) % 11 != 3: kind = (n * 5 + r) % 6; col = "#F3EDDC"; [lambda: (c.new_path(), c.arc(X, Y, .19, 0, 5.6 * g), ink(c, col), c.set_line_width(.05), c.stroke()), lambda: line(c, [(X - .2, Y - .2), (X, Y + .22), (X + .2, Y - .2)], .05, col, g), lambda: line(c, [(X - .22, Y + .1 * np.sin(8 * u_)) for u_ in (0,)] + [(X - .22 + .44 * u_, Y + .16 * np.sin(7 * u_)) for u_ in np.linspace(0, 1, 12)], .05, col, g), lambda: (line(c, [(X - .2, Y + .08), (X + .2, Y + .08)], .05, col, g), line(c, [(X - .2, Y - .1), (X + .2, Y - .1)], .05, col, g)), lambda: (line(c, [(X, Y - .25), (X, Y + .25)], .05, col, g), line(c, [(X, Y + .25), (X + .2, Y + .15)], .05, col, g)), lambda: poly(c, [(X - .16, Y - .16), (X + .16, Y - .16), (X, Y + .18)], col, g * .9)][kind]()
                heron(c, -5.1, -4.05, 1.55, t, 1, look=.6, up=.8 + .2 * np.sin(6 * t), lit=.3); back(c, 3.6, -1.9, 1.35, "#A8503F", "#5A3A2C", t, 1, 0, tilt=.16 * ease(0, 1, v["tilt"]), lit=.2)
        P = Painted(board_, k=0.); tg = tag(); self.add(P, tg); self.on("a1", "solves", d=-.4); self.play(P.to("k", 1), run_time=2.0); self.on("a1", "it", d=-.1); h = plate("it can", 1.0, -3.2, 56); self.play(FadeIn(h), run_time=.3); self.on("a1", "but", d=-.1); self.out(h); Q = Painted(behave, q=0.); self.swap([P], [Q]); h = plate("it behaves well in here", 0, -3.25, 48); self.on("a1", "only", d=-.2); self.play(FadeIn(h), run_time=.3); self.on("a1", "find", d=-.2); self.out(h); self.on("a1", "look", d=-.2); self.play(Q.to("q", 1), run_time=.6)
        self.until(T["b1"] - .2); K = Painted(key, z=0., h=0., press=0., L=0., o=0.); self.swap([Q], [K]); self.play(K.to("z", 1), K.to("h", 1), run_time=1.5); self.until(T["b1"] + 5.2); self.play(K.to("press", 1), run_time=.35); self.wait(1.0); self.play(K.to("o", .10), run_time=.35); self.play(K.to("L", 1, rate_func=rush_from), run_time=.45); self.play(K.to("o", 1), K.to("z", .35), run_time=1.1); self.until(T["c1"] + .5)
        B = Painted(before, now=0.); self.swap([K], [B]); h = plate("then", 0, -3.2, 54); self.play(FadeIn(h), run_time=.25); self.on("c1", "but", d=-.1); self.out(h); h = plate("if it can tell", -DX, -2.75, 50); self.play(B.to("now", 1), FadeIn(h), run_time=.7); self.on("c1", "every", d=-.3); self.out(h); M = Painted(many, n=0.); self.swap([B], [M]); self.play(M.to("n", 4, rate_func=linear), run_time=1.9); h = plate("our picture, not a finding", 0, -3.25, 48); self.play(FadeIn(h), run_time=.3)
        self.until(T["d1"] - .3); self.out(h); X = Painted(musicbox, lid=0.); self.swap([M], [X]); self.on("d1", "right", d=-.4); self.play(X.to("lid", 1), run_time=1.0); self.on("d1", "trying", d=-.3); h = plate("trying changes the day", 0, 3.35, 48); self.play(FadeIn(h), run_time=.3)
        self.until(T["e1"] - .3); self.out(h); Y = Painted(paper2, k=0., w=0.); self.swap([X], [Y]); self.play(Y.to("k", 1), run_time=.8); self.on("e1", "clean", d=-.2); self.play(Y.to("w", 1), run_time=1.2)
        self.until(T["f1"] - .3); R = Painted(real, n=0.); self.swap([Y], [R]); self.play(R.to("n", 1), run_time=.7); h = plate("real work", 0, 3.35, 48); self.play(FadeIn(h), run_time=.3); self.on("f1", "listen", d=-.4); self.out(h); L = Painted(lid, k=0.); self.swap([R], [L]); self.play(L.to("k", 1), run_time=.6); self.on("f1", "leave", d=-.4); Z = Painted(lamps, n=0.); self.swap([L], [Z]); self.play(Z.to("n", 1.4, rate_func=linear), run_time=1.6)
        self.until(T["g1"] - .3); E = Painted(last, k=0., z=0., w=0., tilt=0.); self.swap([Z], [E]); self.play(E.to("w", 1, rate_func=linear), E.to("z", .7), run_time=4.6); self.play(E.to("tilt", 1), run_time=.8); self.play(E.to("z", 1), run_time=1.0)
        self.until(END - 4.1); self.out(tg); n = next_card("Supervising Something", "Smarter Than You"); v = Painted(lambda m, c, v: rect(c, 0, .30, 17, 5.2, NIGHT, .88), -3, a=0.); self.add(v); self.play(v.to("a", 1), FadeIn(n), run_time=.4); self.close(END, t=.4)
