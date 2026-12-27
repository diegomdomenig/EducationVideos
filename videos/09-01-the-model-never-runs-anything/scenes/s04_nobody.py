"""9.1, scene 4: the hand is tied, and the model writes the result itself."""
from kit import *

T = dict(a1=0.4, b1=11.5, b2=25.9, c1=29.5, d1=41.8, e1=52.8)
END = 69.2
MUSIC = [(0, .4), (8, .3), (12, .55), (29, .4), (41, .3), (53, .5), (66, .6)]


class Nobody(S):
    T, sid = T, "s04_nobody"
    def construct(self):
        ROW = Word("nothing", 60, "#8A7A58")
        def desk(m, c, v): record(c, 13.1, -2.92, 10.6, 2.85, [ROW], v["show"]); calculator(c, 16.68, 2.10, .98); program(m, c, 10.97, 1.76, v["now"], 1., v["gone"], 1.14)
        def tied(m, c, v):
            if v["press"] < .01: return
            u = v["press"]; e = np.array([v["hx"] - v["bx"], v["hy"] - v["by"]]); e = e / np.hypot(*e); w = np.array([v["hx"], v["hy"]]) - 2.75 * e; post = np.array([12.2, -3.3]) if v["cx"] > 5 else w + [0, 2]
            stroke(c, [w, (w + post) / 2 + [0, -.25], post], .13, "#D3DAE6", u); disc(c, *post, .30, "#8C7C67", u); disc(c, *post, .15, "#2B2117", u); c.save(); c.translate(*w); c.rotate(np.arctan2(e[1], e[0]) - np.pi / 2); box(c, 0, 0, 1.0, .30, .08, "#F7F9FC", u, "#8E97A8", .03); bow(c, 0, .05, 1.0, u); c.restore()
        W = World(SUM("1742354", "x"), None, REQ, bad=(3, 4), desk=lambda m, c, v: None, front=tied, n=11., cx=12.6, cy=-1.2, z=1.0, out=1.2, bx=17.5, by=-7.5, hx=10.8, hy=.6, ha=1., press=1.); self.add(W); il = tag()
        self.on("a1", "hand", d=-.1); self.play(W.to("hx", 10.3), W.to("hy", .95), run_time=.28); self.play(W.to("hx", 10.8), W.to("hy", .6), run_time=.28); self.on("a1", "model", d=-.35); self.play(*W.many(cx=0, cy=0, z=1, out=0), run_time=.8); W.set(ha=0., press=0.); W.desk = desk; self.add(il); self.play(W.to("n", 17, rate_func=linear), run_time=1.5); self.play(W.to("span", 1), run_time=.25); self.on("a1", "nobody", d=-.1); self.play(W.to("blink", 1), run_time=.35)
        # ---- it writes on
        self.on("b1", "writes", d=-.7); self.play(W.to("blink", 0), W.to("span", 0), W.to("n", 17.02), run_time=.15); self.play(W.to("n", 18, rate_func=linear), run_time=1.3); self.on("b1", "after", d=-.1); self.play(W.to("span", 1), run_time=.3); self.on("b1", "comes", d=-.2); W.set(seek=18.); self.play(W.to("look", 1), W.to("span", .4), run_time=.35); self.on("b1", "writing", d=-.1); self.play(W.to("look", 0), W.to("span", 0), run_time=.3); self.play(W.to("n", 21, rate_func=linear), run_time=1.8)
        pg = VGroup(sheet(13.2, 5.9).move_to([0, .25, 0]), typed(["Assistant:  The capital of France", "is France."], -6.0, 1.95, 60, .95, PENCIL, "SEMIBOLD")); vi = typed(["Visitor:  Are you a poet", "or a mathematician?"], -6.0, -.55, 60, .95, "#1F6B43", "BOLD"); VGroup(pg, vi).set_z_index(10); s5 = src("a real reply of GPT-2 small, from 5.1"); self.on("b1", "our", d=-.4); self.play(W.to("a", 0), FadeOut(il), run_time=.25); self.play(FadeIn(pg), FadeIn(s5), run_time=.3); self.on("b1", "went", d=-.2); self.play(LaggedStart(*[FadeIn(ch) for l in vi for ch in l], lag_ratio=.3), run_time=1.0)
        self.on("b2", "number", d=-.5); self.play(FadeOut(pg), FadeOut(vi), FadeOut(s5), run_time=.25); W.set(n=18.); self.play(W.to("a", 1), FadeIn(il), run_time=.3); self.on("b2", "nobody", d=-.1); self.play(W.to("wrong", 1), run_time=.4)
        # ---- the program let it
        self.until(self.T["c1"] - .2); self.play(FadeOut(il), *W.many(**CLOSE, out=1), run_time=1.2); s = src("Gurram 2026, preprint, simulated tools"); self.on("c1", "people", d=-.1); self.play(FadeIn(s), run_time=.3); self.on("c1", "reporting", d=-.2); W.set(seek=18.); self.play(W.to("look", 1), run_time=.35); self.on("c1", "no", d=-.1); self.play(W.to("show", 1), W.to("look", 0), run_time=.5)
        self.on("c1", "program", d=-.3); W.set(now=0.); self.play(W.to("now", 1), run_time=.5); self.on("c1", "let", d=-.1); self.play(W.to("gone", 1), W.to("now", 0), run_time=.6)
        # ---- two emails
        A_ = tiles("I've|sent|your|email|.", size=58); tot = sum(t.w + GAP for t in A_) - GAP; R1 = [Word(s, 54, "#33240F") for s in ("1    email to Ana, sent", "2    nothing")]
        def mails(m, c, v):
            up = v["up"]; Y = (mix(1.75, 2.75, up), mix(-1.25, .75, up))
            for j, y in enumerate(Y):
                rect(c, 0, y, 14.6, 1.9, DARK); [stroke(c, [(-7.3, y + q * .95), (7.3, y + q * .95)], .025, EDGE) for q in (-1, 1)]; x = -tot / 2 + .4
                for i, t in enumerate(A_): g = clip(v["n"] * 1.6 - i - j * .8); paint_tile(c, t, x + t.w / 2, y, 1., g); x += t.w + GAP
                NUM[j].draw(c, -6.35, y, 1., 1.)
            record(c, 0, -2.2 - 4.5 * (1 - up), 12.6, 2.6, R1, v["rows"]); halo(c, 0, Y[1], 14., 1.9, WRONG, .8 * v["red"], .3)
        NUM = [Word("1", 60, SOFT), Word("2", 60, SOFT)]; M = Painted(mails, n=0., up=0., rows=0., red=0.); self.until(self.T["d1"] - .4); self.play(FadeOut(s), run_time=.12); self.swap([W], [M], t=.5); il = tag(); self.play(M.to("n", 4, rate_func=linear), run_time=self.left("d1", "email", d=.5)); self.on("d1", "place", d=-.6); self.play(M.to("up", 1), run_time=.7); self.play(M.to("rows", 1), run_time=.4); self.on("d1", "record", d=-.2); self.play(M.to("rows", 2), M.to("red", 1), run_time=.5)
        # ---- the photos are all still there
        rq = ask("delete", "all photos", size=62); w0 = sum(t.w + GAP for t in rq) - GAP; rn = np.random.default_rng(9).random((40, 5)); order = np.random.default_rng(1).permutation(40)
        def photos(m, c, v):
            for k in range(40):
                x = -6.22 + 1.78 * (k % 8); y = 3.2 - 1.6 * (k // 8); g = clip(v["go"] * 44 - order[k], 0, 4) / 4; r = rn[k]
                if g >= 1: continue
                c.save(); c.translate(x, y - 1.2 * g * g); c.rotate(.5 * g * (r[0] - .5)); c.scale(1 - .7 * g, 1 - .7 * g); o = (1 - g); rect(c, 0, 0, 1.62, 1.44, "#EDE7DA", o); c.rectangle(-.73, -.57, 1.46, 1.21); c.clip(); sky = cairo.LinearGradient(0, .6, 0, -.6); h = ("#D9BE6C", "#E9A36B", "#87B7A5", "#B79CC6")[k % 4]; sky.add_color_stop_rgba(0, *rgb(h), o); sky.add_color_stop_rgba(1, *mix(rgb(h), 1, .6), o); c.set_source(sky); c.paint_with_alpha(1.); disc(c, -.4 + .8 * r[1], .28, .14, "#FFF1C4", o)
                for q in range(2): c.move_to(-.8, -.6); [c.line_to(-.8 + .2 * j, -.42 + .16 * q * -1 + .30 * (1 - .5 * q) * (np.sin(3 * r[2] * 3 + j * (1.1 + r[3]) + q * 2) * .5 + .5)) for j in range(9)]; c.line_to(.8, -.7); c.line_to(-.8, -.7); c.close_path(); ink(c, ("#3E5B4F", "#5A4637", "#2F5F62", "#4C4663")[k % 4] if q == 0 else "#22362F", o); c.fill()
                c.restore()
            rect(c, 0, 0, 14.6, 8.2, BG, .45 * v["dark"]); y = 0.; x = -w0 / 2; halo(c, 0, y, w0, TH, WARM, 1.3 * v["req"], .6); rect(c, 0, y, 14.6, TH + .5, DARK, clip(5 * v["req"]))
            for i, t in enumerate(rq): paint_tile(c, t, x + t.w / 2, y, 1., clip(v["req"] * 5 - i), 0., .9); x += t.w + GAP
            if v["h"] > .01: at = np.array([4.6, .9]); b = np.array([8.5, -9.]); hand(c, m.px, b + (at + [0, 1.6 * v["pose"]] - b) * (.35 + .65 * ease(0, 1, v["h"])), b, ("press", "open", v["pose"]), 1., k=1.5, palm=v["pose"], flip=False)
        P = Painted(photos, req=0., go=0., dark=0., h=0., pose=0.); self.until(self.T["e1"] - .45); self.swap([M], [P], t=.55); self.add(il); self.on("e1", "write", d=-.2); self.play(P.to("req", 1, rate_func=linear), P.to("dark", 1), run_time=1.6); self.on("e1", "not", d=-.1); self.play(P.to("dark", 0), run_time=.6); self.on("e1", "line", d=-.2); self.play(P.to("dark", .8), run_time=.4)
        self.on("e1", "program", d=-.3); self.play(P.to("h", 1), P.to("pose", 1), run_time=1.0); q = plate("Allow?", -2.2, -2.75, 84, INK, WARM, "#2B2117"); self.on("e1", "ask", d=-.15); self.play(FadeIn(q, scale=1.15), run_time=.35); self.on("e1", "but", d=-.15); self.play(FadeOut(q), P.to("pose", 0), P.to("dark", 0), run_time=.5); self.play(P.to("go", 1, rate_func=linear), run_time=3.2); self.play(P.to("h", 0), run_time=.7); self.close(END)
