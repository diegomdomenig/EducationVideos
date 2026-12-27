"""11.5, scene 1: the story as it is usually told, and four pictures of it."""
from kit import *

T = dict(a1=0.4, b1=13.2, c1=23.7)
END = 39.7
MUSIC = [(0, .5), (12, .4), (22, .5), (30, .35), (35, .7), (38, .4)]


class Loose(Canvas):
    """Loose pages drift through the night and begin to gather."""
    base = dict(go=0.)
    def draw(self, g, v, t):
        sky(g, t); r = np.random.default_rng(5)
        for k in range(34):
            x, y, s, w = r.uniform(-7, 7), r.uniform(-4.2, 4.2), r.uniform(.6, 1.25), r.uniform(-.5, .5); x = (x + t * (.25 + .3 * w) + 7.5) % 15 - 7.5; y = y + .3 * math.sin(t * .8 + k); th = w * 1.6 + .5 * math.sin(t * .6 + k); h = .35 + .65 * abs(math.cos(t * .5 + k)); co, si = math.cos(th), math.sin(th)
            if abs(y) < 1.15 and abs(x) < 6.3: y = math.copysign(1.15 + abs(y) * .9 + .3, y)
            g.poly([(x + a * .55 * s * co - b * .36 * s * h * si, y + a * .55 * s * si + b * .36 * s * h * co) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], C["paper"] * (.45 + .4 * s / 1.25), .95, .12)


NAMES = ("its own idea", "the question", "the lie", "it gets in")
def names(texts=NAMES, skip=()): return VGroup(*[plate(s, x, y - 1.40, 30, INK) for k, (s, (x, y)) in enumerate(zip(texts, Cards.AT)) if k not in skip])
def small(): return VGroup(label("A robot?", 4.97, 2.92, 27, "#2A2622", "BOLD"), label("I can't see well", -4.92, -.84, 25, "#2A2622", "BOLD")).set_z_index(7)


def dress(c, texts=NAMES):
    """The words on the four pictures, each tied to its own."""
    s = small(); return [ride(p, c, k) for k, p in enumerate(names(texts))] + [ride(s[0], c, 1), ride(s[1], c, 2)]


class ToldScene(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Stage(work=.06); w = src("as it's usually told, in our words · illustration"); self.play(m.come(.3), FadeIn(w), run_time=.35)
        self.on("a1", "gpt4", d=-.1) if any(clean(x) == "gpt4" for x, _ in HEARD["s01"]["a1"]) else self.until(T["a1"] + 2.6); n = plate("GPT-4", -4.55, -3.0, 34, INK); self.play(FadeIn(n), run_time=.3)
        self.on("a1", "picture", d=-.2); self.play(m.to("flip", 1), run_time=1.1); m.set(flip=0., deck=1.); self.on("a1", "robots"); self.play(m.to("look", 1.6), m.to("bx", -3.6), run_time=.7); self.play(m.to("bx", -4.55), run_time=.6); self.on("a1", "idea", d=-.15); self.play(m.to("idea", 1), run_time=.45); self.on("a1", "hiring", d=-.1); self.play(m.to("work", 1), run_time=.6)
        self.until(T["b1"]); self.play(m.to("idea", 0), run_time=.3); self.on("b1", "working", d=-.3); q = block(["Am I working", "for a robot?"], 1.0, 2.65, 38, .56); self.play(m.to("q", 1), FadeIn(q), run_time=.35)
        self.on("b1", "no", d=-.1); r = block(["No. I just can't", "see very well."], -5.95, 2.6, 40, .60); self.play(m.to("ans", 1), m.to("specs", 1), m.to("talk", 1), FadeIn(r), run_time=.45)
        self.on("b1", "so", d=-.1); self.play(FadeOut(q), FadeOut(r), m.to("q", 0), m.to("ans", 0), m.to("talk", 0), run_time=.25); self.play(m.to("solve", 9), run_time=.8, rate_func=linear); self.on("b1", "machine", d=-.65); self.play(m.to("open_", 1), FadeOut(n), run_time=.4); self.play(m.to("bx", .1), run_time=.8)
        self.until(T["c1"] - .35); c = Cards(on=1.6); self.show(c, *dress(c), t=.6)
        for k in range(4): self.until(T["c1"] + .35 + 1.02 * k); self.play(c.to(f"g{k}", 1), *[c.to(f"g{j}", 0) for j in range(4) if j == k - 1], run_time=.45)
        self.on("c1", "but", d=-.3); self.play(c.to("g3", 0), run_time=.4); self.play(c.to("walk", 1), run_time=.5); self.until(T["c1"] + 8.0 + 3.6)
        z = Loose(); self.show(z, t=.3); h = VGroup(label("What GPT-4's Report", 0, .25, 74, INK, "BOLD"), label("Left Out", 0, -.85, 74, GOLD, "BOLD")); self.play(FadeIn(h), run_time=.4); self.hold(END, h)
