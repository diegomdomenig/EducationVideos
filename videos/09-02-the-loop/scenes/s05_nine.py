"""9.2, scene 5: the same loop with nine different models."""
from kit import *
from kit import _rain

T = dict(a1=0.5, b1=9.8, b2=17.9, c1=22.0, c2=29.2, d1=33.1, d2=39.8)
END = 44.2
MUSIC = [(0, .5), (9, .6), (18, .1), (20, .9), (30, .3)]
DATA = load("swebench_mini")["same_loop_v1.0.0"]; NAMES = {"Claude 4 Sonnet": "Sonnet", "Claude 4 Opus": "Opus", "Gemini 2.5 Flash": "Flash", "Gemini 2.5 Pro": "Pro", "GPT 4.1": "GPT 4.1", "o4-mini": "o4-mini", "o3": "o3", "Qwen2.5-Coder": "2.5", "Qwen3-Coder": "3"}
ROW = [(n, next(d for d in DATA if d["model"].startswith(n))["resolved"]) for n in NAMES]; XS = [-6.05, -4.69, -3.10, -1.76, -.14, 1.56, 3.04, 4.70, 6.06]; Y0, TALL, WIDE = -1.85, 4.9, 1.16
TONES = ["#F0C9A0", "#E8B4C0", "#BFE3C8", "#D9D2F0", "#F2E3A8", "#C9D2E6", "#E3C8E8", "#C8E0DC", "#F0D8D0"]; LABS = (("Claude 4", "Anthropic", 0, 1), ("Gemini 2.5", "Google", 2, 3), ("", "OpenAI", 4, 6), ("Qwen Coder", "Alibaba", 7, 8))


def one(m, c, v):
    """A single loop, its glass ball pulled out and another one put in. hot: how bright the ball is."""
    a, q, h = v["a"], v["swap"], v["hot"]; X, Y, R, z = LOOP; ring(c, X, Y, R, a, m.time, .3 * m.time + .01, lit=.5, size=z, stations=0.); p = RING_AT(X, Y, R, 1 / 3); s = RING_AT(X, Y, R, 2 / 3); b = RING_AT(X, Y, R, 0); r = z * R; sheets(c, b[0], b[1], .82 * r, a); screen(c, s[0], s[1], r, a, 0., m.time)
    k = int(q); u = sm(0, 1, q - k); r *= 1 + .16 * h; h > .01 and glow(c, p[0], p[1], 2.6 * r, GOLD, .5 * h * a)
    ball(c, p[0], p[1] + 4.2 * u, r, a, m.time, .3 + .7 * h, TONES[k % 9]); u > .01 and ball(c, p[0] - .5 * (1 - u), p[1] - 6.6 * (1 - u), r, a, m.time, .3 + .7 * h, TONES[(k + 1) % 9])
def nine(m, c, v):
    a, up = v["a"], sm(0, 1, v["up"])
    if v["wall"] > .01:
        for i in range(500):
            x, y = -6.5 + (i % 50) * .2653, .80 - (i // 50) * .40; o = clip01(v["wall"] * 1.8 - .8 * (i % 50) / 50); u = (m.time * .23 - (i % 50) / 50 - .08 * (i // 50)) % 1; hot = clip01(1 - u * 5); rect(c, x - .10, y - .14, .20, .28, blend("#8A8371", "#FFFBEA", hot), a * o * (.55 + .45 * hot)); [rect(c, x - .07, y + .07 - .08 * j, .10 + .04 * ((i + j) % 2), .025, "#4A4436", a * o) for j in range(3)]
    for k in range(9):
        u = clip01(v["n"] * 9 - k); lo = k > 4; x, y, R = mix(-5.4 + 2.7 * (k - 5 * lo) + 1.35 * lo, -5.68 + 1.42 * k, up), mix(-1.95 if lo else .85, 2.95, up), mix(1.15, .52, up) * sm(0, 1, u)
        if u > 0: ring(c, x, y, R, a * u, m.time, .45 * m.time + .11 * k + .01, lit=.6, stations=0.); ball(c, x, y, .56 * R, a * u, m.time + k, .4, TONES[k])
def bars(m, c, v):
    """zoom: the two from Qwen grow until they fill the frame, and the others go."""
    a, z = v["a"], v["zoom"]
    for k, (n, p) in enumerate(ROW):
        q = k >= 7; Z = sm(.3, 1, z) if q else 0.; o = a if q else a * clip01(1 - z / .3)          # the others have gone before the two move
        if o < .01: continue
        x = mix(XS[k], -2.9 if k == 7 else 2.9, Z); tall = mix(TALL, 8.0, Z); h = tall * p / 100 * v["up"]; w = mix(WIDE, 3.8, Z); ink(c, "#59617A", .8 * o * (1 - Z)); c.set_line_width(.03); c.set_dash([.12, .10]); c.rectangle(x - w / 2, Y0, w, TALL * .80); c.stroke(); c.set_dash([])
        gold = v["gold"] if q else 0.; dim = 1 - .62 * (v["gold"] if not q else 0) * (1 - (v["top"] if k == 1 else 0))
        if h > .02: glow(c, x, Y0 + h, w, blend_hex(INK, GOLD, gold), .22 * o * dim); rect(c, x - w / 2, Y0, w, h, blend(INK, GOLD, gold), o * dim); v["num"] > .01 and write(c, SCORES[k], x, Y0 + h + mix(.36, .62, Z), mix(.42, .84, Z), blend(INK, GOLD, gold), o * v["num"] * dim)
        elif v["num"] < .01: write(c, "?", x, Y0 + 2.0 + .12 * np.sin(2.5 * m.time - .6 * k), .8, SOFT, o * v["q"])
SCORES = [str(int(p + .5)) for _, p in ROW]
def blend_hex(a, b, t): return "#%02x%02x%02x" % tuple(int(255 * z + .5) for z in blend(a, b, t))
def two(a, b, color): return VGroup(big(a, -3.75, .75, 70, color), big(b, -3.75, -.45, 70, color))


class Nine(VoiceScene):
    T, sid = T, "s05_nine"
    def construct(self):
        O = Painted(one, a=1., swap=0., hot=0.); self.add(O); self.play(FadeIn(O), run_time=.35); self.on("a1", "cleverness", d=-.2); h0 = two("Where's the", "cleverness?", GOLD); self.go(FadeIn(h0)); self.on("a1", "only", d=-.5); self.go(FadeOut(h0), t=.2); h = two("the loop only", "passes things on", SOFT); self.go(FadeIn(h)); self.on("a1", "keeping", d=-.4); h2 = two("same loop,", "different model", GOLD); self.go(FadeOut(h), t=.2); self.go(FadeIn(h2), t=.3); self.on("a1", "putting", d=-.5); self.play(O.to("swap", 1., rate_func=linear), run_time=.9); self.play(O.to("swap", 2., rate_func=linear), run_time=.8)
        # ---- nine rings over five hundred bugs
        self.on("b1", d=-.2); W = Painted(nine, a=1., wall=0., n=0., up=0.); hd = big("one harness, nine models", 0, 3.1, 68, GOLD); self.play(FadeOut(O), FadeOut(h2), run_time=.25); self.remove(O); self.add(W); self.play(W.to("n", 1., rate_func=linear), FadeIn(hd), run_time=1.5); src = source("SWE-bench Verified, mini-SWE-agent 1.0.0, 26 July to 3 August 2025"); self.go(FadeIn(src)); self.on("b1", "500", d=-.7); self.play(FadeOut(hd), run_time=.2); self.play(W.to("up", 1.), run_time=.5); cp = big("500 real bugs", 0, 1.62, 56, INK); self.play(W.to("wall", 1., rate_func=linear), FadeIn(cp), run_time=1.1)
        # ---- how far apart?
        self.on("b2", d=-.1); B = Painted(bars, a=1., up=0., num=0., gold=0., top=0., q=1., zoom=0.); nm = VGroup(*[label(NAMES[n], x, -2.32, 30, INK) for x, n in zip(XS, NAMES)]); ls = VGroup()
        for f, s, i, j in LABS: X = (XS[i] + XS[j]) / 2; ls.add(VGroup(*([label(f, X, -2.80, 33, INK)] if f else []), label(s, X, -3.26, 31, SOFT)))
        self.play(FadeOut(W), FadeOut(cp), run_time=.25); self.remove(W); self.add(B); self.play(FadeIn(B), FadeIn(nm), FadeIn(ls), run_time=.35); hf = big("How far apart?", 0, 3.0, 72, GOLD); self.go(FadeIn(hf)); self.until(self.T["c1"] - 1.0); self.play(FadeOut(hf), run_time=.2); self.play(B.to("q", 0.), run_time=.2); self.play(B.to("up", 1., rate_func=rate_functions.ease_out_cubic), run_time=.7); yl = small("% of the bugs fixed", -6.7, -3.70); self.play(B.to("num", 1.), FadeIn(yl), run_time=.25)
        # ---- the two from one lab, as large as the frame
        self.on("c1", "2", d=-.1); self.play(B.to("gold", 1.), run_time=.35); self.play(FadeOut(nm), FadeOut(ls), run_time=.2); self.play(B.to("zoom", 1., rate_func=linear), run_time=1.0); q1, q2 = big("Qwen2.5 Coder", -2.9, -2.45, 50), big("Qwen3 Coder", 2.9, -2.45, 50); lab = big("same lab, same loop", 0, -3.12, 40, GOLD); self.go(FadeIn(q1), FadeIn(q2), FadeIn(lab))
        # ---- the ball
        self.on("c2", d=-.2); self.play(*[FadeOut(q) for q in (B, q1, q2, lab, yl, src)], run_time=.25); self.remove(B); O = Painted(one, a=1., swap=0., hot=0.); self.add(O); self.play(FadeIn(O), run_time=.3); self.on("c2", "difference", d=-.3); wd = two("what's inside", "the ball", GOLD); self.play(FadeIn(wd), O.to("hot", 1.), run_time=.4); self.play(O.to("swap", 1., rate_func=linear), run_time=.7)
        # ---- not a ranking
        self.on("d1", d=-.15); self.play(FadeOut(O), FadeOut(wd), run_time=.25); self.remove(O); B.set(zoom=0., gold=0., top=0., num=1., up=1., q=0.); B.k = 1.; self.add(B); self.play(FadeIn(B), FadeIn(nm), FadeIn(ls), FadeIn(yl), FadeIn(src), run_time=.35); self.on("d1", "belongs", d=-.4); self.play(B.to("gold", 1.), B.to("top", 1.), run_time=.4); self.play(ls[0].animate(rate_func=there_and_back).scale(1.12), run_time=.6); self.on("d1", "helps", d=-.4); hp = plate("one of its models helps make this series", -2.2, 3.0, 36); self.go(FadeIn(hp)); self.on("d1", "didnt", d=-.2); nr = plate("not a ranking", 4.7, 3.0, 40, GOLD); self.go(FadeIn(nr, scale=1.15)); self.play(B.to("gold", 0.), run_time=.5)
        self.on("d2", d=-.05); self.play(FadeOut(hp), FadeOut(nr), run_time=.2); old = plate("test retired by OpenAI, February 2026", 0, 3.0, 48, "#FFB3BB", RED); self.go(FadeIn(old)); self.play(B.to("a", .45), run_time=.8); self.finish(END)
