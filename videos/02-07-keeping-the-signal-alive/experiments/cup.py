"""2.5's cup sent through 100 random tables, with its average and size restored after each one.   python experiments/cup.py   Writes data/cup.json."""
import json, pathlib
import numpy as np
here = pathlib.Path(__file__).resolve().parent.parent; cup = np.array(json.loads((here.parent / "02-05-the-residual-stream/data/scramble.json").read_text())["drawing"], float)
rng = np.random.default_rng(3); norm = lambda x: (x - x.mean()) / x.std(); x = norm(cup.ravel())
for _ in range(100): x = norm(rng.standard_normal((x.size, x.size)) @ x / x.size ** .5)
(here / "data/cup.json").write_text(json.dumps(dict(cup=np.round(norm(cup.ravel()), 2).reshape(cup.shape).tolist(), after=np.round(x, 2).reshape(cup.shape).tolist())))
