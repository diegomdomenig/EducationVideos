"""Reads how red each word is in Thinking Machines' picture of a marked page (the ice cubes in the pan).
    curl -L -o kl.svg https://thinkingmachines.ai/blog/on-policy-distillation/svgs/example-kl-illustration.svg
    python3 experiments/read_ice_cubes.py kl.svg   ->  data/ice_cubes.json
The picture has boxes with a colour, but its letters are outlines, so the words below were typed by eye, box by box."""
import json, pathlib, re, sys

LINES = [
    "###| Step| |3|:| Total| ice| cubes| in| the| pan| **|at| the| end| of| the| third| minute|**",
    "This| means| all| ice| cubes| placed| **|by| the| end| of| minute| |3|**| —| that| is|,| minute| |1|,| |2|,| and| |3|.",
    "So|:",
    "4| (|min| |1|)| +| |5| (|min| |2|)| +| |1|1| (|min| |3|)| =| **|2|0|**",
    "Note|:| The| ice| cubes| are| not| removed| during| the| process| —| the| pan| is| \"|f|rying| a| crispy| egg|\",| but| we| are| only| counting| how| many| were| added|.| It| seems| the| ice| cubes| stay| in| the| pan| after| being| added|.",
    "Based| on| the| context|,| we| assume| that| ice| cubes| are| not| melted| or| removed| during| the| frying| process| —| otherwise|,| we| would| have| to| account| for| melting|,| which| is| not| mentioned|.",
    "Therefore|,| the| total| number| of| ice| cubes| **|in| the| pan| at| the| end| of| the| third| minute|**| is|:",
    "4| +| |5| +| |1|1| =| **|2|0|**", "###| Final| Answer|:", "**|C|.| |2|0|**", " **|Correct| answer|:| C|.| |2|0|**|<|im_end|>"]
LINES[-1] = LINES[-1].replace("<|im_end|>", "<end>")
rows = {}
for d, c in re.findall(r'<path id="patch_\d+" d="([^"]+)" clip-path="[^"]+" style="fill:(#[0-9a-f]+)', open(sys.argv[1]).read()):
    x, y, kind, w = re.match(r"M([\d.]+) ([\d.]+)([hH])([\d.]+)", d).groups()
    c = "#" + "".join(k * 2 for k in c[1:]) if len(c) == 4 else c
    rows.setdefault(round(float(y)), []).append((float(x), c))
page = []
for y, words in zip(sorted(rows), LINES):
    boxes = [c for _, c in sorted(rows[y])]; words = words.split("|")
    assert len(boxes) == len(words), (y, len(boxes), len(words), words)
    page.append([[w, round((255 - int(c[3:5], 16)) / (255 - 0x3D), 2)] for w, c in zip(words, boxes)])
assert len(rows) == len(LINES), len(rows)
out = pathlib.Path(__file__).parent.parent / "data" / "ice_cubes.json"
out.write_text("[\n" + ",\n".join(json.dumps(l, ensure_ascii=False) for l in page) + "\n]\n"); print(out.read_text())
