"""10.1, scene 8: who else is here? The windows are drawings."""
from kit import *

T = dict(a1=0.4, a2=18.3, b1=22.2)
END = 40.8
MUSIC = [(0, .5), (13, .5), (18, .7), (23, .6), (31, .4), (37, .3), (40.8, .4)]


class Glass(Canvas):
    """Your window, and what goes on behind it: a word appears whenever a river has reached the top. big: a larger model, with more floors and a slower climb."""
    base = dict(open=0., big=0., prog=0.)
    def draw(self, g, v, t):
        o = v["open"]; n = 6 if v["big"] < .5 else 12; x1 = 6.7 - 6.9 * o; window(g, -6.7, -3.55, x1, 3.7); p = v["prog"]; k = int(p); f = p - k; x, y = words_(g, -6.2, 2.75, x1 + 6.0, 9 + k, 6, .34, .66, C["ink"] * .86, 1., 1. if f < .5 else 0.)
        if (t * 1.6) % 1 < .6: g.rect(x + .02, y - .24, x + .10, y + .24, C["gold"], 1, .7, .02)
        if o > .3:
            a = (o - .3) / .7; h = float(climb(min(1., f * 1.08), n)); at = min(1., f * 1.08) * n; fl = np.exp(-((at - np.arange(n) - .55) / .3) ** 2); column(g, 1.35, -2.9, 3.3, 1.5, [(1., C["grey"], .35)], t, a); tower(g, (2.75, -2.75, 6.7, 3.2), t, n, a, [4.7], h, flash=fl, wide=.26, feet=.2); j = min(n - 1, int(at)); yy = -2.75 + (j + .75) * 5.95 / n; q = (np.arange(7) / 7 + t * 1.2) % 1; g.dots(2.1 + .75 * q, yy + .1 * np.sin(np.arange(7) * 2.4), C["pale"], a, 3.4, .8)


ROWS, COLS = 7, 11
class Crowd(Canvas):
    """A wall of windows. mess 0: all in step. mess 1: some come late, some leave after a word, some go on and on."""
    base = dict(mess=0., zoom=0.)
    def draw(self, g, v, t):
        r = np.random.default_rng(12); off, life = r.random((ROWS, COLS)) * 9, np.where(r.random((ROWS, COLS)) < .35, 1.2, np.where(r.random((ROWS, COLS)) < .5, 4., 30.)); z = 1.06 + .035 * np.sin(t * .32) + 4.6 * (1 - v["zoom"]) ** 2; dx, dy = .30 * np.sin(t * .27) * v["zoom"], .16 * np.sin(t * .39 + 1) * v["zoom"]; w, h = 13.9 / COLS, 7.5 / ROWS; beat = np.exp(-(((t * 1.25) % 1) / .22)); M = v["mess"]
        for i in range(ROWS):
            for j in range(COLS):
                x, y = (j - (COLS - 1) / 2) * w * z + dx, ((ROWS - 1) / 2 - i) * h * z + dy
                if abs(x) > 7.2 + w * z / 2 or abs(y) > 4.2 + h * z / 2: continue
                me = i == ROWS // 2 and j == COLS // 2; age = (t + off[i, j]) % (life[i, j] + 1.4); gone = M > .5 and not me and age > life[i, j]; b = beat if M < .5 or me else float(np.exp(-(((t * 1.25 + off[i, j]) % 1) / .22))); n = 1 + int(t * 1.25) % 6 if M < .5 else min(6, 1 + int(age * 1.25)); W, H = w * z * .45, h * z * .43
                if gone: g.rect(x - W, y - H, x + W, y + H, C["dark"], 1, 0, .06 * z, C["red"], .04, 1.); continue
                window(g, x - W, y - H, x + W, y + H, 1., C["gold"] if me else C["pale"] * .62, bar=False); s = W / 6.6; q, e = words_(g, x - W * .82, y + H * .55, W * 1.6, n, i * 11 + j, s, s * 1.8, C["ink"]); g.rect(q, e - s * .7, q + s * .35, e + s * .7, C["gold"], .35 + .65 * b, .9 * b, .01)


class CrowdScene(Sc):
    sid, T = "s08", T
    def construct(self):
        m = Glass(); self.play(m.come(.2), run_time=.3); self.play(m.to("prog", 5), run_time=self.left("a1", "each", d=-.2), rate_func=linear); self.play(m.to("open", 1), m.to("prog", 5.35, rate_func=linear), run_time=.9); self.play(m.to("prog", 9), run_time=self.left("a1", "ours", d=0), rate_func=linear); lab = label("our small model", 4.45, -3.65, 40, INK); self.play(FadeIn(lab), m.to("prog", 9.4, rate_func=linear), run_time=.5); self.play(m.to("prog", 10), run_time=self.left("a1", "ones", d=0), rate_func=linear); m.set(big=1.); l2 = label("a larger one", 4.7, -3.65, 40, GOLD); self.remove(lab); self.add(l2); self.play(m.to("prog", 11), run_time=self.left("a2", d=-.35), rate_func=linear)
        self.until(T["a2"] - .3); bye(self); c = Crowd(); self.play(c.come(.2), run_time=.3); self.play(c.to("zoom", 1), run_time=2.6, rate_func=smooth)
        self.on("b1", "reality", d=-.1); c.set(mess=1.); self.on("b1", "somebody", d=-.1); a = plate("just come in", -5.0, 3.35, 42, GOLD); self.play(FadeIn(a), run_time=.3); self.on("b1", "somebody", 1, -.1); b = plate("one word, and gone", .15, 3.35, 42, WRONG); self.play(FadeIn(b), run_time=.3); self.on("b1", "essay", d=-.3); d = plate("an essay", 4.85, 3.35, 42, INK); self.play(FadeIn(d), run_time=.3)
        self.until(T["b1"] + 15.0); bye(self); endcard(self, "Serving a Million Conversations", END)
