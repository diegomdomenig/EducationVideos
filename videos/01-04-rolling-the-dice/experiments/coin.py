"""The coin that lands heads 60% of the time, one hundred flips. Exact arithmetic, no simulation. Writes data/coin.json."""
import json, pathlib
from math import comb, log2

heads, n = .6, 100
chance = lambda k: comb(n, k) * heads**k * (1 - heads) ** (n - k)
out = {
    "all_heads": heads**n,
    "one_given_run_with_60_heads": heads**60 * (1 - heads) ** 40,
    "all_heads_is_likelier_by": 1.5**40,
    "runs_with_60_heads": comb(n, 60),
    "chance_of_exactly_60_heads": chance(60),
    "chance_of_50_to_70_heads": sum(map(chance, range(50, 71))),
    "years_at_a_billion_tries_a_second": 1 / heads**n / 1e9 / 3.156e7,
    "bits_all_heads": -n * log2(heads),
    "bits_typical_run": -60 * log2(heads) - 40 * log2(1 - heads),
    "chance_per_number_of_heads": [chance(k) for k in range(n + 1)],
    "log10_chance_of_one_run": [(k * log2(heads) + (n - k) * log2(1 - heads)) * 0.30103 for k in range(n + 1)],
}
(pathlib.Path(__file__).parents[1] / "data/coin.json").write_text(json.dumps(out, indent=1))
print({k: v for k, v in out.items() if not isinstance(v, list)})
