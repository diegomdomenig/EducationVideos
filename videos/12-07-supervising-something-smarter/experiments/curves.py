"""Problems caught against share of work checked (illustration, section 5 and 6).
Good stones get a suspicion score from a bell curve round 0, bad ones from the same curve round d. We tap the most suspicious first.
Tapping the share s of the work means a bar at z(1-s), as nearly all stones are good, so the share of bad ones caught is N(d - z(1-s)).
d = 0 is choosing at random. The tortoise's d is set so that at 2% it catches 24 of 71, as GPT-3.5 did in Greenblatt et al., p. 9.
The two herons (+3, -3) are our own choice: one is honest, the other gives bad stones the best marks.   python3 curves.py"""
import json, pathlib
from statistics import NormalDist

N = NormalDist(); z = lambda s: N.inv_cdf(1 - s)
D = {"random": 0.0, "tortoise": z(.02) + N.inv_cdf(24 / 71), "honest heron": 3.0, "heron in on it": -3.0}
share = [0, .001, .002, .005, .01, .015, .02, .03, .04, .05, .07] + [i / 100 for i in range(10, 100, 2)] + [.99, .995, 1]
caught = {k: [0 if s == 0 else 1 if s == 1 else N.cdf(d - z(s)) for s in share] for k, d in D.items()}
pathlib.Path(__file__).parent.with_name("data").joinpath("curves.json").write_text(json.dumps({"d": D, "share": share, "caught": caught}, indent=1))
for k, d in D.items():
    print(f"{k:15} d={d:5.2f}  " + "  ".join(f"{s:.0%}: {N.cdf(d - z(s)):6.1%}" for s in (.02, .1, .5)) + f"   half caught at {1 - N.cdf(d):.1%}")
