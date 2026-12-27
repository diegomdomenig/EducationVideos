"""GPT-2 small's own table of places (1,024 rows of 768 numbers), seen along its three widest directions.

    python3 experiments/places.py <wpe.bin>

wpe.bin holds the tensor "wpe.weight" of openai-community/gpt2, as raw 32-bit floats. It can be cut out of
model.safetensors with one range request, because the header of that file gives its position. Writes data/places.json.
"""
import json, pathlib, sys
import numpy as np

W = np.fromfile(sys.argv[1], "<f4").reshape(1024, 768).astype(float)
X = W - W.mean(0); u, s, _ = np.linalg.svd(X, full_matrices=False); P = u[:, :3] * s[:3]
share = (s**2 / (s**2).sum())[:3]; print("share of the spread in three directions", share.round(3), share.sum().round(3))
# How often does the path go round the third direction? The first rows bend away, so count from place 65 on too.
a = np.unwrap(np.arctan2(P[:, 1], P[:, 0]))
print("turns, all places:", round(abs(a[1022] - a[0]) / 2 / np.pi, 2), " from place 65:", round(abs(a[1022] - a[64]) / 2 / np.pi, 2))
print("length of the last rows (row 1,024 hardly ever got used):", np.linalg.norm(W, axis=1)[-3:].round(2))
out = pathlib.Path(__file__).parent.parent / "data" / "places.json"
out.write_text(json.dumps({"model": "GPT-2 small, wpe.weight", "share": share.round(4).tolist(), "points": P.round(3).tolist()}, separators=(",", ":")))

# The table itself, for the picture: 56 bands of 18 places each, every fourth of the first 512 columns, each column scaled to −1…1.
T = W[4:1012].reshape(56, 18, 768).mean(1); T = T / np.quantile(abs(T), .97, axis=0, keepdims=True); Z = np.clip(T[:, ::4][:, :128], -1, 1)
old = json.loads((out.parent / "table.json").read_text()) if (out.parent / "table.json").exists() else {}
(out.parent / "table.json").write_text(json.dumps({"what": old.get("what", "GPT-2 small, wpe.weight, in bands"), "rows": Z.round(2).tolist()}, separators=(",", ":")))
