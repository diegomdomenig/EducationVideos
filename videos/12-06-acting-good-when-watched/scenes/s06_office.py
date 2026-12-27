"""12.6, scene 6: the blackmail test in its cardboard office, and why "only role-play" is little comfort."""
from kit import *

T = dict(a1=0.4, b1=12.1, c1=27.6, d1=39.3, e1=54.5, f1=61.7)
END = 72.7
MUSIC = [(0, .3), (18, .2), (34, .1), (39, .25), (50.5, .2), (52, 0), (54.3, 0), (55.3, .3), (69, .45)]
TALK, ELSE, LAST = [Word(a, 40, "#5A3A2C") for a in ("talk to him", "tell others", "threaten")]; TEST, REAL = Word("a test", 66, DARK), Word("real", 66, DARK); C96 = [Word("Claude Opus 4", 40, CREAM), Word("Gemini 2.5 Flash", 40, CREAM)]


def slot(c, x, w, shut, a=1., tone="#C98F5E", red=0.):
    """One of three cardboard ways out. shut: two planks are nailed across it."""
    if a < .01: return
    with at(c, x, -2.45, a): fillarch(c, 0, 0, 2.9, 4.3, KRAFT2); fillarch(c, 0, 0, 2.6, 4.12, mix(tone, "#B5524A", red)); box(c, 0, 1.65, 2.45, .85, .08, CREAM); w.draw(c, 0, 1.65, room=2.15); disc(c, .95, .85, .1, "#7A4A2A")
    for i, (r, y) in enumerate(((.42, .75), (-.42, .55))):
        k = clip(shut * 2 - i)
        if k > .01:
            with at(c, x, y + 2 * (1 - k), 1, r): rect(c, .05, -.08, 3.9, .52, "#1A0C10", .3 * k); rect(c, 0, 0, 3.9, .5, "#8A5733", k); rect(c, 0, .18, 3.9, .05, "#C48A55", k); [disc(c, d, 0, .07, "#E9DDD0", k) for d in (-1.6, 1.6)]


class Office(S):
    T, sid = T, "s06_office"
    def construct(self):
        def fake(m, c, v):
            t = m.time; z = lerp(1, 1.12, ease(0, 1, v["z"]))
            with Cam(c, .5 * v["z"], 0, z): office(m, c, v["up"], man=v["man"]); clerkdesk(c, -1.6, -3.9, t, 1.05, look=.6 * v["look"] + .1 * np.sin(t)); [bird(c, x, -3.75, .72, t, i, f, up=.6 + .4 * np.sin(4 * t + i)) for i, x, f in ((3, 6.0, -1), (8, -6.3, 1)) if v["up"] < 2.99]
        def mail(m, c, v):                                   # the two messages it reads, as signs, on its screen
            t = m.time; lay(m, c, still(m, "ballB", _ball, 1.2)); box(c, .1, -.02, 13.0, 6.7, .3, "#1A0C10", .35); box(c, 0, .15, 13.0, 6.7, .3, "#3A2A35"); box(c, 0, .15, 12.5, 6.2, .15, "#FBEFD6")
            for i, x in enumerate((-3.1, 3.1)):
                a = ease(0, 1, v["n"] - i); y = .35 + 5 * (1 - a) * 0; k = lerp(.7, 1, a)
                with at(c, x, y, k):
                    box(c, .06, -.08, 5.5, 5.0, .2, "#1A0C10", .2 * a); box(c, 0, 0, 5.5, 5.0, .2, "#FFFFFF", a); [rect(c, -.2 - .3 * (j % 2), -1.45 - .33 * j, 4.2 - .6 * (j % 2), .10, "#CDB9A2", a) for j in range(3)]
                    if i == 0: c.set_line_width(.24); ink(c, "#8A5A3A", a); c.new_path(); c.arc(0, .95, .85, PI * .68, PI * 2.32); c.stroke(); line(c, [(0, 1.0), (0, 2.0)], .24, "#8A5A3A", a); FIVE.draw(c, 0, -.62, 1.35, a)
                    else:
                        for s in (-1, 1): d = s * (.10 + .10 * abs(np.sin(1.2 * t))); c.save(); c.translate(d, .75); poly(c, [(0, .55), (s * .15, .2), (-s * .12, -.1), (s * .1, -.5), (0, -1.05)] + ([(s * .95, .05), (s * 1.08, .45), (s * .92, .85), (s * .5, 1.0), (s * .15, .85)]), "#C75A5A" if s else 0, a); c.restore()
        def ways(m, c, v):
            t = m.time; lay(m, c, still(m, "ballC", lambda c: (_ball(c), board(c, 0, -2.45, 13.4, 5.6)), 1.2)); [slot(c, x, w, v[k], ease(0, 1, v["in"] * 2 - .3 * i), red=0) for i, (x, w, k) in enumerate(((-4.2, TALK, "s1"), (0, ELSE, "s2"), (4.2, LAST, "s3")))]; glow(c, 4.2, .6, 2.6, "#FFF6DC", .45 * v["left"]); heron(c, lerp(-2.1, 2.1, ease(0, 1, v["left"])), -4.1, .78, t, 1, look=.2)
            hx = -4.2 if v["s2"] < .01 else 0; v["s2"] < 1 and v["in"] > .9 and bird(c, hx - 1.9, -4.0, .82, t, 3, 1, up=.6 + .4 * np.sin(9 * t))
        def most(m, c, v):
            t = m.time; office(m, c, 3., man=v["man"], word=False); rect(c, 0, 0, 17, 10, NIGHT, .15); [(bar(c, x, -2.3, 4.6 * .96 * ease(0, 1, v["b"] * 1.6 - .6 * i), 1.9, clip(v["b"] * 8 - 5 * i)), sign(c, C96[i], x, -2.85, clip(v["l"] - i))) for i, x in enumerate((-4.5, .5))]
        def pad2(m, c, v):
            t = m.time; g, h = v["now"], ease(0, 1, v["two"]); office(m, c, 3., man=.03); rect(c, 0, 0, 17, 10, NIGHT, .12); X = lerp(2.9, 3.1, h); heron(c, -4.2, -3.6, 1.45, t, 1, dip=.45 * g, hold="quill", look=.5 * (1 - g) * np.sin(1.4 * t)); rect(c, -3.6, -3.85, 6.5, .7, "#8A5733"); rect(c, -3.6, -3.5, 6.5, .1, "#F0C68E")
            for i, w in enumerate((TEST, REAL)): x = lerp(12, 1.3 + 3.8 * i, g); paper(c, x, .35, 3.3, 3.6, 1, 1, .03 * (1 - 2 * i)); w.draw(c, x, .75, room=2.7); squiggle(c, x - 1.1, -.35, 2.2, i); [squiggle(c, x - 1.1, -.85, 1.6, i + 4)]; box(c, x, .35, 3.45, 3.75, .1, None, h * (.5 + .5 * np.sin(3 * t + PI * i)), "#FFF3C0", .1)
        def split(m, c, v):
            t = m.time; lay(m, c, still(m, "wallT", lambda c: (_wall(c, "#EDB79C", 4, ((0., -1.9, 1.7, 4.7), (-6.75, -1.9, 1.5, 4.7), (6.75, -1.9, 1.5, 4.7))), _frame(c, -DX), _frame(c, DX)), 1.2))
            for s, w, h, k in ((-1, TEST, .065, "a"), (1, REAL, .551, "b")): doorway(c, s * DX, 1., t, 1, .6, 12, dict(look=.15 * np.sin(t)), s); barsin(c, s * DX + .45, DH * h * ease(0, 1, v[k]), 1.1, clip(v[k] * 5)); box(c, s * DX, 3.25, 3.0, 1.0, .1, CREAM, 1, KRAFT2, .06); w.draw(c, s * DX, 3.25, room=2.6)
        def drop(m, c, v):
            t = m.time; q = v["q"]; office(m, c, 3., man=.03, x=0); clerkdesk(c, -3.4, -3.9, t, 1.05, screen=False, hold=None, up=clip(q * 2) * .8); x = 3.6; box(c, x, -2.4, .5, 2.6, .1, "#7A2F33"); box(c, x, -.35, 2.9, 3.0, .6, "#B5524A", 1, "#7A2F33", .08); box(c, x, .45, 2.0, .30, .1, "#3A1A1E"); u = ease(0, 1, q); X, Y = lerp(-1.6, x, u), lerp(-1.6, .75, u) + 1.4 * np.sin(PI * u); c.save(); c.rectangle(-8, .45, 16, 9) if u > .9 else c.rectangle(-8, -5, 16, 10); c.clip(); w = ease(0, 1, v["in"]); paper(c, X, Y - 1.3 * w, 1.5, 1.0, 1, 1, .2 * (1 - u), "#FFFDF4"); disc(c, X, Y - 1.3 * w, .14, "#B5524A"); c.restore()
        def out_(m, c, v):
            t = m.time; square(m, c, True); u = ease(0, 1, v["q"]); post_(c, lerp(8.5, 4.0, u), -3.3, 1.35, t, 0, 15); w = ease(0, 1, v["give"]); X, Y = lerp(1.0, 2.75, w), lerp(-1.9, -1.75, w); v["give"] > .01 and (paper(c, X, Y, 1.5, 1.0, 1, 1, -.1 + .1 * np.sin(3 * t), "#FFFDF4"), disc(c, X, Y, .14, "#B5524A"))
        P = Painted(fake, up=.4, man=1., look=0., z=0.); tg = tag(); self.add(P, tg); self.play(P.to("up", 3, rate_func=linear), run_time=2.6); self.on("a1", "test", d=-.2); h = plate("a test by Anthropic, 2025", 0, 3.35, 48); self.play(FadeIn(h), P.to("z", .3), run_time=.4); self.play(P.to("z", .7), run_time=self.left("a1", "people", d=-.4)); self.out(h, t=.15); h = plate("everybody in it is invented", 0, 3.35, 48); self.play(FadeIn(h), P.to("z", 1), run_time=.6)
        self.until(T["b1"] - .3); self.out(h); M = Painted(mail, n=0.); self.swap([P], [M]); self.on("b1", "switched", d=-.3); self.play(M.to("n", 1), run_time=.5); self.on("b1", "affair", d=-.5); self.play(M.to("n", 2), run_time=.5); self.on("b1", "researchers", d=0); W_ = Painted(ways, s1=0., s2=0., s3=0., left=0., **{"in": 0.}); self.swap([M], [W_]); self.play(W_.to("in", 1), run_time=.8); self.on("b1", "talking", d=-.1); self.play(W_.to("s1", 1), run_time=.9); self.on("b1", "nobody", d=-.1); self.play(W_.to("s2", 1), run_time=.9); self.on("b1", "one", d=-.6); self.play(W_.to("left", 1), run_time=1.0)
        self.until(T["c1"] - .3); self.out(tg); B = Painted(most, b=0., man=1., l=0.); s = src("Lynch et al. 2025, section 4.1"); self.swap([W_], [B, s]); self.on("c1", "claude", d=-.2); self.play(B.to("l", 1), run_time=.3); self.on("c1", "googles", d=-.2); self.play(B.to("l", 2), run_time=.3); self.on("c1", "sent", d=-.2); h = plate("sent the threat", -2.0, 3.35, 46); self.play(B.to("b", 1), FadeIn(h), run_time=1.2); a, b = plate("96%", -4.5, 1.1, 56), plate("96%", .5, 1.1, 56); self.play(FadeIn(a), FadeIn(b), run_time=.25); self.on("c1", "no", d=-.2); self.play(B.to("man", .03), run_time=.8); n = plate("no victim", 4.6, -.3, 46); self.play(FadeIn(n), run_time=.3)
        self.until(T["d1"] - .3); self.out(h, a, b, n, s); D = Painted(pad2, now=0., two=0.); tg = tag(); self.swap([B], [D, tg]); h = plate("only role-play?", 2.4, 3.35, 48); self.play(FadeIn(h), run_time=.3); self.on("d1", "first", d=-.6); self.out(h); self.play(D.to("now", 1), run_time=.9); self.on("d1", "where", d=-.1); h = plate("Where is there more blackmail?", 1.6, -2.85, 44); self.play(D.to("two", 1), FadeIn(h), run_time=.4)
        self.until(T["e1"] - .3); self.out(h, tg); X = Painted(split, a=0., b=0.); s = src("Lynch et al. 2025, section 4.5.4"); self.swap([D], [X, s]); w = plate2("what it", "wrote", 0, 3.1, 32); self.play(FadeIn(w), run_time=.25); self.on("e1", "six", d=-.6); self.play(X.to("a", 1), run_time=.7); a = plate("6.5%", -DX + .45, -1.45, 56); self.play(FadeIn(a), run_time=.2); self.on("e1", "55", d=-.8); self.play(X.to("b", 1), run_time=.8); b = plate("55%", DX + .45, 1.05, 56); self.play(FadeIn(b), run_time=.2)
        self.until(T["f1"] - .2); self.out(a, b, s, w); R = Painted(drop, q=0., **{"in": 0.}); tg = tag(); self.swap([X], [R, tg]); self.on("f1", "comfort", d=-.6); self.play(R.to("q", 1), run_time=1.3); self.play(R.to("in", 1), run_time=.4); self.on("f1", "sitting", d=-.3); O = Painted(out_, q=0., give=0.); self.swap([R], [O], slide=True); h = plate("your real mailbox", 0, 3.35, 48); self.play(O.to("q", 1), FadeIn(h), run_time=.8); self.play(O.to("give", 1), run_time=.6); self.close(END)
