"""5.7, scene 4: the same game, played by someone who knows the ending. The credit moves."""
from kit import *

T = dict(a1=0.5, b1=17.7, c1=33.4)
END = 47.6
MUSIC = [(0, .4), (10, .5), (13.6, .1), (17.6, .9), (33.3, .6), (43, .7)]
KNOWS = np.full(27, 1 / 27); KNOWS[6:9] = (1 / 9, 0, 0)


class Player(VoiceScene):
    T, sid = T, "s04_player"
    def construct(self):
        t = Tree(gold=1.); L = t.labels(); self.play(FadeIn(t), *[FadeIn(m) for m in L], run_time=.4); [t.shoot(t.time + .3 * k, 1.0, j) for k, j in enumerate((3, 22, 8, 14))]
        self.on("a1", "15", d=-.4); self.play(t.policy(KNOWS), L[0][7].animate.set_opacity(.15), L[0][8].animate.set_opacity(.15), run_time=1.1); a = plate("15 and 7: always +", -4.4, -2.05, 38, COIN); self.go(FadeIn(a), t=.3)
        self.on("a1", "blind", d=-.4); b = plate("1st move: a guess", 4.4, -2.05, 42, INK); self.go(FadeIn(b), t=.3); [t.shoot(t.time + .22 * k, 1.0, j) for k, j in enumerate((26, 1, 16, 10))]
        self.on("a1", "plays", d=-.2); t.shoot(t.time, 2.1, WIN); self.on("a1", "wins", d=-.1); self.play(Flash(t.leaf(WIN) + UP * .55, color=COIN, flash_radius=.8, line_length=.4, num_lines=14), run_time=.5)
        self.on("a1", "who", d=-.2); q = VGroup(label("5 × 3 ?", -3.5, .9, 130, COIN, "BOLD"), label("+ 7 ?", 3.5, .9, 130, COIN, "BOLD")).set_z_index(9); self.play(t.to("a", .22), *[m.animate.set_opacity(.12) for m in L], FadeOut(a), FadeOut(b), FadeIn(q, scale=.8), run_time=.45)
        for k in range(3): self.play(Indicate(q[k % 2], color=INK, scale_factor=1.12), run_time=.8)
        # ---- the treads move
        self.until(self.T["b1"] - .1); F = Flight(a=0.); self.add(F); self.play(FadeOut(q), t.to("a", 0.), *[FadeOut(m) for m in L], F.to("a", 1.), FadeIn(F.text), run_time=.5); self.remove(t); w = plate("guessing", -4.1, 3.05, 54, INK); self.go(FadeIn(w), t=.3)
        self.on("b1", "always", d=-.2); k = VGroup(label("knows", -4.2, 2.95, 58, COIN, "BOLD"), label("the ending", -4.2, 2.2, 58, COIN, "BOLD")); self.play(FadeOut(w), FadeIn(k), run_time=.35); self.on("b1", "worth", d=-.4); self.play(F.to("v1", 27.), run_time=2.0); self.on("b1", "leads", d=-.1); self.play(F.to("v0", 3.), run_time=.9)
        self.on("b1", "24", d=-.3); self.go(Indicate(F.creds[0], color=INK, scale_factor=1.35), t=.8); self.on("b1", "nothing", d=-.3); self.go(Indicate(F.creds[1], color=INK, scale_factor=1.6), t=.8)
        # ---- both players
        self.until(self.T["c1"] - .1); G = Flight(x=-3.45, w=1.9, g=.18, a=0.); K = Flight((3, 27, 27), x=3.45, w=1.9, g=.18, a=0.); self.add(G, K)
        lo = VGroup(label("guessing", -5.05, 2.95, 48, INK, "BOLD"), label("knows", 1.30, 2.95, 40, COIN, "BOLD"), label("the end", 1.30, 2.42, 40, COIN, "BOLD")); self.play(F.to("a", 0.), FadeOut(F.text), FadeOut(k), run_time=.25); self.play(G.to("a", 1.), K.to("a", 1.), FadeIn(G.text), FadeIn(K.text), FadeIn(lo), run_time=.35); self.remove(F)
        self.on("c1", "whos", d=-.3); self.go(Indicate(lo[0], color=COIN), t=.7); self.go(Indicate(lo[1:], color=INK), t=.7); self.on("c1", "better", d=-.2); self.go(*[Indicate(m, color=INK, scale_factor=1.12) for m in (*G.creds, *K.creds)], t=.9)
        self.on("c1", "habit", d=-.6); self.go(Indicate(K.creds[1], color=INK, scale_factor=1.5), t=.8); self.on("c1", "back", d=-.2); self.go(Indicate(K.creds[0], color=INK, scale_factor=1.12), t=.8); self.finish(END)
