"""How a script's narration reads, next to the targets in NARRATION.md:   python3 tools/prose.py videos/<video>
Uses the narration files in scenes/ if they exist, otherwise SCRIPT.md without its pictures, headings and notes."""
import pathlib, re, sys

d = pathlib.Path(sys.argv[1]); files = sorted((d / "scenes").glob("*.txt"))
if files: parts = {f.stem: " ".join(l.split("|", 1)[1].strip() for l in f.read_text().splitlines() if "|" in l) for f in files}
else:
    parts, name = {}, "start"
    for block in re.split(r"\n\s*\n", re.split(r"\n## (?:For the|Notes)", (d / "SCRIPT.md").read_text())[0]):
        b = block.strip()
        if b.startswith("#"): name = b.splitlines()[0].lstrip("# ")
        elif b and name != "start" and not re.match(r"(\*[^*]|\||```|`|---|- )", b): parts[name] = parts.get(name, "") + " " + re.sub(r"\*\*\[.*?\]\*\*|\*\(.*?\)\*|[*`>]", "", b)


def look(name, text):
    s = [len(x.split()) for x in re.split(r"(?<=[.?!…])[\"”]?\s+", text) if x.split()]; w = sum(s); n = sorted(s)
    i = 1000 * len(re.findall(r"\bI\b", text)) / max(w, 1)
    if w: print(f"{name[:34]:36}{w:6} words   typical sentence {n[len(n) // 2]:3}   six or fewer {sum(x <= 6 for x in s) / len(s):4.0%}   longest {n[-1]:3}   'I' per 1,000 {i:4.1f}")


for k, t in parts.items(): look(k, t)
look("WHOLE SCRIPT", " ".join(parts.values())); print("Target: typical sentence 15-22 words, at most 10% with six or fewer.")
