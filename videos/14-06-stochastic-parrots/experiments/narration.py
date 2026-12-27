"""From SCRIPT.md to the narration files.   python3 experiments/narration.py [P1 P3 ...]

Every paragraph gets a letter, long ones are cut at a full stop into a1, a2 ... While the paper hadn't been read, paragraphs with a (P..) mark waited (none do now):
they went to experiments/not_voiced.json, not to scenes/*.txt, so tools/speak.py couldn't speak them. Name the points that have been checked
(or "all") and their paragraphs move to scenes/*.txt, in their place. Then: tools/speak.py for that file (only new paragraphs are paid for), and experiments/clock.py.
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]; done = set(sys.argv[1:])
FILES = {1: "s01_grape", 2: "s02_claims", 3: "s03_accounts", 4: "s04_cost", 5: "s05_records", 6: "s06_bias", 7: "s07_twocards", 8: "s09_parrot", 9: "s10_banana"}
body = (ROOT / "SCRIPT.md").read_text().split("\n---\n")[1]; waiting, out = {}, {}
for n, part in enumerate(re.split(r"^## ", body, flags=re.M)[1:], 1):
    name, letter = FILES[n], 0
    for p in part.split("\n\n")[1:]:
        p = p.strip()
        if not p or p.startswith(("*", "#")) and not p.startswith("*(P"): continue
        if n == 7 and p.startswith("The strongest card"): name, letter = "s08_octopus", 0
        marks = re.findall(r"\(P(\d+)\)", p); p = re.sub(r"\s*\*\(P\d+\)\*", "", p); k = chr(97 + letter); letter += 1; bits = [""]
        for s in re.findall(r'.+?[.?!]"?(?=\s|$)', p):
            if len(bits[-1]) + len(s) > 400: bits.append("")
            bits[-1] = (bits[-1] + " " + s.strip()).strip()
        for i, b in enumerate(bits, 1):
            wait = marks and "all" not in done and not {"P" + m for m in marks} <= done; out.setdefault(name, {})[f"{k}{i}"] = b
            if wait: waiting.setdefault(name, {})[f"{k}{i}"] = dict(marks=["P" + m for m in marks], text=b)
for name, lines in out.items(): (ROOT / "scenes" / f"{name}.txt").write_text("".join(f"{k} | {t}\n" for k, t in lines.items() if k not in waiting.get(name, {})))
(ROOT / "experiments/not_voiced.json").write_text(json.dumps(dict(order={n: list(v) for n, v in out.items()}, waiting=waiting), indent=1))
print({n: [k + ("*" if k in waiting.get(n, {}) else "") for k in v] for n, v in out.items()}, "\n* waits for the paper")
