"""The words on the small tiles of the page, as pictures, because the machines that draw the film don't have our font. Everything here is made up by us.
Run once on a Mac: python experiments/words_atlas.py  ->  data/words.npz (a mask for every word, 64 pixels high) and data/story.json (256 places)"""
import json, pathlib, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = pathlib.Path(__file__).resolve().parents[1]
STORY = """She poured water from the bottle into the cup until the cup was full. Then she sat down by the window and looked at the rain. It had been a long day and the house was quiet. The cat came in from the cold and lay down next to her on the old red chair. Far away a bell rang ten times. She drank a little and put the cup back on the table.
On the shelf stood a small blue boat. Her father had made it out of wood when she was six. They had taken it to the lake one summer and it had sailed all the way to the other side. A boy had found it there and brought it home the next day. He had walked round the whole lake with the boat under his arm.
She had not thought of him for years. Now she took the boat down and blew the dust off the sail. There was a name on it in white paint. It was not hers. She held it up to the light and read it twice. Then she put on her coat and her boots and took the lamp from its hook.
The rain had stopped. The path to the lake was soft and dark and the trees dripped. The cat went ahead with its tail in the air. When they got there the water was very still and the moon lay on it like a coin. She set the boat down and gave it a push. It went out slowly and did not turn round"""
JUNK = """apple chair seven green under river paper of walk spoon table and bird cloud sock three maybe the door jump lemon pencil a warm garden bread yellow often train the ladder sing button winter is basket soft hill plate twelve or sugar open rabbit window for blue carpet sleep never to piano grass kettle left in small orange hat tomato quick bridge with honey round behind letter stone he pocket early candle on dance wheel berry tall shoe market she inside clock salt feather up kitchen ten puddle by gentle map biscuit""".split()
T = STORY.replace("\n", " ").split(); print(len(T), "words"); assert len(T) >= 256; T = T[:256]; print("ends:", " ".join(T[-14:])); T[-1] = T[-1].rstrip(".") + "."
vocab = sorted(set(T) | set(JUNK)); font = ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", 46, index=2); out = {}
for i, w in enumerate(vocab):
    n = int(font.getlength(w)) + 6; im = Image.new("L", (n, 64), 0); ImageDraw.Draw(im).text((3, 47), w, font=font, fill=255, anchor="ls"); out[f"w{i}"] = np.asarray(im)
print(font.getname(), max((v.shape[1], w) for v, w in zip(out.values(), vocab)))
np.savez_compressed(HERE / "data/words.npz", **out); (HERE / "data/story.json").write_text(json.dumps(dict(vocab=vocab, story=[vocab.index(w) for w in T], junk=[vocab.index(w) for w in JUNK])))
