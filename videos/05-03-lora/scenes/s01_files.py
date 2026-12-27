"""5.3, scene 1: two files. Sizes and scores: Hu et al. 2021, page 5 and Tables 4 and 6."""
from kit import *

T = dict(a1=0.5, a2=10.9, b1=16.8, c1=31.6, c2=46.7)
END = 51.0
MUSIC = [(0, .5), (10, .35), (16, .5), (30, .4), (40, .75), (47, .15), (49, .6)]


def files(m, c, v):          # zoom about the foot of the tower, where the cube lies
    z = v["zoom"]; fx, fy = 3.55, -2.55; c.save(); c.translate(mix(0, 1.6, ease(1, 4, z)), mix(0, 1.75, ease(1, 4, z))); c.translate(fx, fy); c.scale(z, z); c.translate(-fx, -fy)
    g = cairo.LinearGradient(0, -3.05, 0, -4.2); g.add_color_stop_rgba(0, *rgb("#2A3040"), .9); g.add_color_stop_rgba(1, *rgb(BG), 0); c.set_source(g); c.rectangle(-8, -4.4, 17, 1.62 if False else 1.35); c.fill()
    tower(c, -1.6, -3.05, 7.4, 12.5 * v["up"] + .01, 1., m.time, lit=.2); rect(c, -5.2, -.75, 7.2, 3.75, "#0B0D13", .66 * v["gb"]); grain(c, fx, fy - .32, .44, v["g"], m.time); c.restore()


def score(m, c, v):
    for y, k, val, col in ((1.35, v["one"], 73.8, SOFT), (-1.55, v["two"], 73.7, GOLD)):
        L = 11.2; x = -5.2; rect(c, x, y - .55, L, 1.1, "#1B1F2B", v["rail"]); bar(c, x, y, L * val / 100 * k, 1.1, col)
        for q in range(1, 10): stroke(c, [(x + L * q / 10, y - .55), (x + L * q / 10, y + .55)], .015, BG, .5 * v["rail"])
    tower(c, -6.2, .8, .62, 1.1, min(1, v["one"] * 3), m.time, floors=16); k = min(1, v["two"] * 3); tower(c, -6.2, -2.1, .62, 1.1, k, m.time, floors=16); grain(c, -5.72, -2.05, .3, k, m.time)
    if v["band"] > .01:
        for y, val in ((1.35, 73.8), (-1.55, 73.7)):
            w = .056 * 11.2 / 10; X = -5.2 + 11.2 * (val + .5 * np.sin(m.time * 3 + y)) / 100; glow(c, X, y, .9, HOT, .5 * v["band"]); stroke(c, [(X, y - .8), (X, y + .8)], .07, HOT, v["band"])


def many(m, c, v):
    tables(c, 1., v["gold"], m.time); shade(c, v["cush"], 0, 0, 18, 7.6); grain(c, -2.7, v["gy"], v["gs"], v["g"], m.time)


class Files(VoiceScene):
    T, sid = T, "s01_files"
    texts = [([f"{q},000,000,000" for q in range(30)], 98, INK, "BOLD")]
    def construct(self):
        S = Shot(files, a=1., up=.12, zoom=1., g=0., gb=0., mb=0., x=0.); self.show(S)
        S.say("GPT-3, trained further", -1.6, 2.05, 46, INK, "gb", z=21); S.say("350 GB", -1.6, .3, 130, INK, "gb", weight="BOLD", z=21); S.say("35 MB", 3.9, 1.75, 120, GOLD, "mb", weight="BOLD"); S.say("10,000 times less", 3.9, .75, 40, INK, "x"); S.cite(CITE)
        self.go(S, 5.0, up=1.); self.at("a1", 6.9); self.go(S, .6, gb=1.); self.at("a2", -.3); self.go(S, .4, g=1.); self.go(S, 1.7, zoom=4., gb=0.); self.go(S, .4, mb=1.); self.at("a2", 3.0); self.go(S, .4, x=1.)
        B = Shot(score, rail=0., one=0., two=0., n1=0., n2=0., band=0.); B.say("the big file", -5.2, 2.2, 38, SOFT, "rail", 1); B.say("GPT-3 + the small file", -5.2, -.7, 38, GOLD, "two", 1); B.say("73.8%", 4.72, 1.13, 52, INK, "n1", weight="BOLD"); B.say("73.7%", 4.72, -1.77, 52, INK, "n2", weight="BOLD"); B.say("questions turned into database commands", 0, 3.25, 32, SOFT, "rail"); B.say("moves by about half a point from run to run", 0, -3.2, 32, INK, "band"); B.cite("Hu et al. 2021, Tables 4 and 6: WikiSQL")
        self.at("b1", -.35); self.swap(S, B, .5); self.go(B, .4, rail=1.); self.go(B, 1.4, one=1.); self.go(B, .3, n1=1.); self.at("b1", 4.6); self.go(B, 2.4, two=1.); self.go(B, .3, n2=1.); self.at("b1", 10.6); self.go(B, .5, band=1.)
        M = Shot(many, gold=0., g=0., gy=0., gs=1.2, cush=0., n=0., ti=0., q=0.); M.cite(CITE); M.tag(on=lambda: 1 - M["ti"])
        M.say(lambda: f"{int(29 * M['gold'])},000,000,000", 0, .1, 98, INK, "n", weight="BOLD"); M.say("changes to GPT-3's weights", 0, -.95, 42, SOFT, "n"); M.say("35 MB", 1.7, -.4, 120, GOLD, "q", weight="BOLD", edge=0)
        self.at("c1", -.3); self.swap(B, M, .6); self.at("c1", 6.2); self.go(M, .5, cush=1., n=1.); self.go(M, 4.0, gold=1., rate=LIN); self.at("c1", 12.7); self.go(M, .5, n=0., g=1., gs=1.9, q=1.); M.set(gy=0.)
        self.at("c2", .1); self.wait(.1); M.say("LoRA", 0, .25, 150, INK, "ti", weight="BOLD", z=26); M.say("Fine-Tuning on a Budget", 0, -1.25, 58, GOLD, "ti", weight="BOLD", z=26); self.add(*M.texts[-2:])
        self.at("c2", 1.5); self.go(M, .5, g=0., q=0., ti=1.); self.finish(END, M)
