"""Small files the scenes need: when each word is spoken, and ninety of the real test questions.   python3 experiments/scene_data.py <msr_q.txt> <msr_a.txt>   (from the video's folder)"""
import json, pathlib, random, sys
V = pathlib.Path("../../media/voice/01-06-king-man-woman"); out = {}
for f in sorted(V.glob("*-voxtral/timings.json")): out[f.parent.name[:3]] = {k: v["words"] for k, v in json.loads(f.read_text()).items()}
pathlib.Path("data/word_times.json").write_text(json.dumps(out, separators=(",", ":")))
q = [a.split() + [b.split()[1]] for a, b in zip(open(sys.argv[1]), open(sys.argv[2]))]; random.seed(4)
s = [x for x in random.sample(q, 1200) if sum(map(len, x)) < 22 and "'" not in "".join(x)][:90]; pathlib.Path("data/sample_questions.json").write_text(json.dumps(s, separators=(",", ":")))
