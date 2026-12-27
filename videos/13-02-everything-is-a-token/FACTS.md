# 13.2 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDFs. **No model was trained or run for this film**, apart from the speech model that makes the series' narration.

## Our own sound and numbers (illustration)

| In the film | From |
|---|---|
| 84 → 100, leftover −16 → −20, leftover +4 → +4. Places 5, 1, 5 | By hand, checked by `python experiments/layers.py` |
| Three lists of five: 15 entries, 125 different heights | Same. All sums from −124 to 124 in steps of 2, each reached in one way. With this rule an odd number ends one away |
| "with every list, the most that can be left over gets smaller" | Between −124 and 124, at most 25, then 5, then 1. The leftover of a single number can stay as it is (when the entry is 0) |
| Layered recordings | `experiments/layers.py`. Rounding of MDCT strengths, not of heights, which the narration says |
| Fit to the original per layer | On the sentence in the film: 4.0, 13.3, 25.2 and 38.1 dB. Without rounding, the path gives the original back to 14 decimal places |
| "nearly everything thrown away" | In layer 1, about 2% of the strengths aren't zero |
| Bars in scene 3 | The real strengths of 18 bands at the loudest moment of the sentence, drawn on a curved scale, then rounded in the drawing. A picture of the principle, not the script's own numbers |
| "listen to the s in asleep" | Above 3.5 kHz, that "s" fits the original to 4 to 10 dB with two lists and 14 to 23 dB with three |
| The cord | 36 ms of the real waves, low-passed at 2.6 kHz for the picture only. Each frame starts where the wave looks most like the frame before, as on an oscilloscope, and quiet moments are enlarged |
| Is the riddle fair? | The speech recogniser (Whisper, base and small) reads layer 1 as "There's a cat this way, what is your turn?" and "There's a cat that's a!". Layers 2 to 4 are read fully right. **No person has listened yet** |
| Our layers save nothing | 512 strengths × 47 slivers a second × 4 lists is about 96,000 codes a second, more than 24,000 heights. Said in the description |

**Three strengths of rounding, for a person to choose from.** They're in `media/voice/13-02-everything-is-a-token/exhibit-choices/`, each with `layer_1.wav` to `layer_4.wav`:

| Folder | What the recogniser made of layer 1 |
|---|---|
| `loudest_1.6` (in the film, the clearest) | "There's a cat this way, what is your turn?" / "There's a cat that's a!" |
| `loudest_1.2` | "game. There's a cat that he wants to try." / "There's a cat that's in the monster's cage." |
| `loudest_0.9` (the hardest) | "Please try to keep on sitting on the bed." / "Please reach out if you want to." |

To swap, run `python videos/13-02-everything-is-a-token/experiments/place.py 1.2` (or `0.9`) from the root of the repository, then draw and mix scenes 1, 3 and 6 again, because their pictures come from the same data. All excerpts have the same length, so no timing changes.

**A file that stays on this computer.** `data/exhibit.npz` holds 1.8 seconds of the narrator's recording, so git ignores it, and `tools/cloud.py` refuses to send this video to the public render branch. `place.py` makes the file again from `media/voice`. To redraw scenes 1, 3 and 6, draw them on this computer, or get permission to publish the clip first.

## Zeghidour et al., *SoundStream*: [arXiv:2107.03312](https://arxiv.org/abs/2107.03312), July 2021

| Claim | Source |
|---|---|
| Layers of leftovers | "The unquantized input vector is passed through a first VQ and quantization residuals are computed. The residuals are then iteratively quantized by a sequence of additional Nq − 1 vector quantizers" (section III-C, p. 4, Algorithm 1) |
| 24,000 heights a second, 75 slivers, 8 lists of 1,024 | Section III-C, p. 4, the worked example at 6 kbps. 75 × 8 = 600 codes is our multiplication |
| One list would need 2^80 entries | "N = 2^80 vectors, which is obviously unfeasible" (same place). 2^80 = 1,208,925,819,614,629,174,706,176, 25 digits. Description only |
| Lists hold whole rows, and are learned | Section III-C, pp. 4–5: a codebook of vectors, trained with moving averages, started with k-means |
| "a network squeezes each sliver" | Loose. The network is a convolution, so each row of numbers also sees sound around its sliver |
| Google | The authors' group. AudioLM's page 1 says "Google Research", with several of the same authors |

SoundStream's network learns to make good sound even from the first list, so its first layer would sound far better than ours. The tag says that ours isn't a codec.

## Borsos et al., *AudioLM*: [arXiv:2209.03143](https://arxiv.org/abs/2209.03143), version 2, July 2023 (first version September 2022)

| Claim | Source |
|---|---|
| "some of the same people" | Zeghidour, Tagliasacchi and others are on both papers |
| Thousands of hours of speech, no written words | "unlab-60k train split of Libri-Light, consisting of 60k hours of English speech" (section IV-A, p. 5); "without any transcript or annotation" (abstract) |
| Sound codes alone: voice and room right, words near babble | "While both the recording conditions and the speaker identity from the prompt are preserved, the linguistic content is inconsistent, and often akin to babbling" (section III-B, p. 4). Prompts of 4 seconds |
| "I think that's because so many of these codes describe how somebody sounds" | **Our interpretation**, worded as one. It fits Table I (p. 4): the sound codes separate phonemes much less well than the second kind (ABX error 22.4 and 28.7 against 6.7 and 7.6 at the lowest rates) |
| The second row: from a network that filled in gaps | w2v-BERT, trained by predicting masked stretches and by contrast. Its inner numbers are sorted into K groups, "semantic tokens", 25 a second (section III-B, p. 3). The film leaves out the contrast part |
| First that row, then the sound | Section III-C and Figure 2. Really three stages: the row, coarse sound codes, fine sound codes |
| Three seconds of a stranger, same voice | "prompted with only 3 seconds of speech from an unseen speaker" (section III-D, p. 5). A classifier recognised the speaker in over 92% (section IV-F, Table III) |
| Sentences that hang together | "syntactically and semantically plausible speech continuations" (abstract). The authors' wording. Plausible isn't the same as true or sensible over minutes |
| No better than tossing a coin | 51.2% right, 1,000 ratings, 10 raters, p = 0.23 (section IV-G, p. 8). Continuations of 7 seconds. Real recordings went through SoundStream as well, so compression couldn't give the answer away |
| Misuse | "spoofing biometric identification or impersonating a specific speaker" (section VI, p. 9). A simple detector found 98.6% of AudioLM's own output (section IV-H). Not in the film |

## Défossez et al., *Moshi*: [arXiv:2410.00037](https://arxiv.org/abs/2410.00037), version 2, October 2024

| Claim | Source |
|---|---|
| What the old chain loses: tone, timing, interruption | Abstract and section 1, p. 2: latency of several seconds, non-written information ignored, turn-based |
| Kyutai, Paris | Name and e-mail addresses on p. 1. That it's in Paris is general knowledge, not in the paper |
| Two rows side by side, always listening | "it always listens and always generates sound, either speech or silence" (pp. 2–3); section 3.4.3 |
| A fifth of a second, close to what people do | "160ms, 200ms in practice" (abstract). People: 230 ms on average over 10 languages, cited there from Stivers et al., 2009. We didn't open Stivers |
| Writes down its own words, just ahead | "Inner Monologue", section 3.4.4. Only its own words, not the user's |
| About a third as many questions right without it | Table 8: 9.2 against 26.6, 21.0 against 62.3, 7.3 against 22.8. The paper: "almost tripling its accuracy" (section 5.5, p. 30) |

Moshi knew less than the plain text model it grew from (Table 8: 26.6 against 32.3, 62.3 against 75.0, 22.8 against 56.4). Left out for length.

## Assistants today

| Claim | Source |
|---|---|
| ChatGPT's first voice mode was a chain of three | OpenAI, [*Hello GPT-4o*](https://openai.com/index/hello-gpt-4o/), 2024: "a pipeline of three separate models"; it "can't directly observe tone, multiple speakers, or background noises". Read twice through an automatic reader |
| OpenAI: moved on to one model that takes in sound and makes sound | [*Introducing GPT-Live*](https://openai.com/index/introducing-gpt-live/), 8 July 2026: Advanced Voice Mode "processed and generated audio within a single model, reducing latency and making conversations smoother", but it "had to wait for the user to stop speaking before responding". The original "chained three models together" |
| OpenAI: listens while it talks | [*Introducing GPT-Live*](https://openai.com/index/introducing-gpt-live/), 8 July 2026: "it can listen and speak at the same time" |
| Google: the same | [*Gemini Live Duplex 1*](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/), 16 December 2026: "see, listen, and talk at once". Offered in AI Studio. The app got Gemini Live 1, which is a different model |
| "Some still are" (chains) | [AssemblyAI](https://www.assemblyai.com/blog/best-speech-to-speech-voice-agent-api), 18 November 2026, which sells parts for them: "converging on cascades for transactional work" |
| Claude's voice mode takes turns (description only) | [Engadget](https://www.engadget.com/2231293/how-to-use-claude-voice-mode/), 9 August 2026. The article doesn't say how it's built, and it changed again in December 2026, so check before publishing |

These are the makers' own statements. None of them publishes how the inside works, so the film claims only that they listen while they talk, not that they use codes. An open system with a paper: NemotronLabs VoiceChat, [arXiv:2609.21967](https://arxiv.org/abs/2609.21967), September 2026. It feeds in continuous numbers from a speech encoder, thinks in text codes and speaks through a codec, so it's one model *and* full of text.

## Later work that limits the title

- **"Everything is a token" is too strong.** [arXiv:2508.17863](https://arxiv.org/abs/2508.17863) finds that "continuous features generally outperform discrete tokens in various tasks" of understanding speech. [arXiv:2609.22851](https://arxiv.org/abs/2609.22851) calls the best form "debated" and stresses codes that carry meaning. [arXiv:2606.27627](https://arxiv.org/abs/2606.27627) mixes both. Read as abstracts only. The description says that some systems don't round what they hear.
- **Our narrator.** *Voxtral TTS*, [arXiv:2603.25551](https://arxiv.org/abs/2603.25551), March 2026: at 12.5 steps a second one code for what's said and 36 for the sound, each of the 36 rounded to 21 levels by itself, without leftovers. The series uses a later version (3.1), and we found no report on it, so the film speaks only of "the report on its first version" and says that it rounds in another way.

## Hearing it the second time

Davis et al., 2005, *Lexical information drives perceptual learning of distorted speech*, J. Exp. Psychol. General 134(2), 222–241, [abstract](https://www.mrc-cbu.cam.ac.uk/people/matt-davis/vocode/abstract): learning "was enhanced if listeners heard distorted sentences while they knew the identity of the undistorted target". Another kind of distortion than ours, and we read only the abstract. That's about *learning* to understand such speech, which isn't quite the same as hearing one sentence a second time. So the film asks, says "may just sound clearer" and "may be guessing", and leaves room for those who understood at once and those who still can't.

## Corrections to the curriculum entry

- "Speech models that continue a voice without ever writing down a word": right for AudioLM, but guessing the sound codes alone gave near-babble. It needed the second row.
- "Real-time conversation": the model that showed it best writes its own words down after all, and is much better for it.
- "Everything is a token" isn't the whole field any more (above).
- The narrator's voice opens the film, but as a bad line to be repaired, not as "could you hear the difference?".
