# 13.2 · Everything Is a Token: Speech

- **As recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence, **[sound]** one of our prepared recordings. About 6 minutes and 20 seconds.
- We trained no model. The layered recordings are our own narrator, rounded by [`experiments/layers.py`](experiments/layers.py). They show the principle and aren't the output of a real codec, and they carry the tag "illustration: our own rounding, not a real codec" whenever they're heard. Sources are in [`FACTS.md`](FACTS.md).
- **The thread.** You hear a sentence on a very bad telephone line. To repair it, we round the sound to a short list, and then round what's left over, again and again. That turns a voice into a row of codes, and guessing the next code is something a language model can already do. So a voice can go on without a word being written down, and a conversation no longer has to pass through a note. At the end the same bad recording plays again.

**The places and what recurs**

- **The window.** Snow light, violet and grey, from the first frame. Across it hangs **the voice as a cord, the shot to remember**: 36 milliseconds of the real sound, as wide as the frame, gliding along with what's heard. The whole sentence is a small band below. Copper is one list, sage two, plum three, ivory four. Thin white is the original, and red threads are what's missing.
- **The telephone exchange** for lists, tokens and codes: walnut panels full of brass sockets, signal lamps along the top, plugged cords at the edges, seen from three distances. From scene 2 on, the tip of a ginger tail lies on the desk. Once the sentence has been spoken in full, the cat itself is there, half out of the picture, and nobody mentions it. **The three booths.**
- **Colours.** Red only for what's left over or lost. Gold for the chosen entry and the code. No blue.

---

## 1 · A bad line

*Within half a second: a big window in the snow light, violet and grey, cottages below. A thick copper cord hangs across the whole frame, quiet. An old telephone stands on the sill. Tag: "illustration: our own rounding, not a real codec".*

Listen to this.

**[sound: layer 1, 1.8 seconds. The cord moves as the real wave, 36 milliseconds wide, and a light runs along the whole sentence in the small band below.]**

**[sound: the same recording once more, because it's so short.]**

*The thin white original appears behind the cord, and red threads show what's missing. Blank word tiles hang above.*

That was a sentence, spoken by me, with nearly everything thrown away. Could you make out what it said?

*The tiles fall away. A paper note is left in the window: "again, at the end".*

If you couldn't, don't worry, because we'll repair it together, and later on I'll play you this bad version again.

*The queue of word tiles rolls in, with four candidates and their bars at its end. It runs back to "strawberry" and its number, 41236. Then a voice crosses the frame, and the tile below it stays empty. Title over the snow.*

What I'd really like to know is whether a language model could learn to listen, and to speak. All it ever does is guess the next token, and its tokens come from a list, as our strawberry did, so what would be on the list for a voice?

## 2 · What's left over

*We fly into the cord until it's a row of beads, each at its own height. Then pieces of sound go into a brass horn as they are, and picture tiles join them.*

To a computer, a voice is a row of heights, twenty-four thousand of them for every second. If a model only had to listen, we could hand it those numbers piece by piece, as we did with the tiles of a picture, and many systems do.

*"Speaking": four pieces and an empty sheet with a question mark. No list, no candidates. A list of five pieces slides in.*

But to speak, it has to guess the next piece, and for that it needs a list to choose from. So we'll have to round.

*A brass strip with five sockets. The plug tries 50 and snaps into 100. A red thread stays between it and 84. Then a real stretch of the voice, every height rounded to that list.*

Take a single height, say eighty-four, and a list with only five entries, fifty apart. The nearest one is a hundred, so that's sixteen too high. Do that all along, and you get a voice about as poor as the one you've just heard.

*More and more sockets appear and go away again. The leftover, "16 too high", moves to a second strip.*

You could make the list longer, but there's a cheaper way, which is to round the mistake as well. We have to take away sixteen, and here's a second list, only ten apart. Which entry would you take, and what's left over after that?

**[pause, four seconds: the plug tries one socket after another, and its red thread stretches and shrinks]**

*The plug goes to −20, then the third to 4. The sum 100 − 20 + 4 = 84 by itself, a plug over each part. Three red bars: at most 25, 5 and 1 left over.*

Minus twenty is nearest, which takes away four too many. A third list, finer again, has a plus four, and we've arrived at eighty-four. It won't always come out so neatly, but with every list, the most that can be left over gets smaller.

*125 ticks fill the line. Back at the strips, tiles 5, 1, 5 come off the sockets and stand in a row over a question mark.*

So with three lists of five, we can reach a hundred and twenty-five different heights. But look at what has become of ours, because it's now three places in three lists: the fifth, the first and the fifth. Where have you seen something like this before?

**[pause, two seconds]**

*"strawberry" and 41236 appear below them, in the same gold.*

We came to repair a sound, and we've ended up with tokens.

## 3 · Four layers

*The sentence as a picture of all its pitches. One moment as 18 bars, rounded to the first list, then the red leftovers, rounded to the second. The window again.*

Now let's do the same for the whole sentence. My little script works out how strong every pitch is from moment to moment, and rounds those strengths instead of the heights, but it's the same idea: the nearest entry, then the leftovers. Here's the first list by itself.

**[sound: layer 1. One copper cord, white original, red threads.]**

*A sage cord takes over from the copper one.*

And now with the leftovers from the second.

**[sound: layers 1 and 2]**

*The telephone exchange in lamplight, and a ginger cat lies asleep in front of the switchboard. The sentence writes itself below.*

There's a cat asleep on the switchboard.

*The window. The cord turns plum. "asleep" with a gold s, and a gold frame round the same place in the band.*

With the third list, listen to the "s" in "asleep".

**[sound: layers 1 to 3]**

*The cord turns ivory, and the red is gone.*

And with the fourth, there's hardly anything left to repair.

**[sound: all four layers]**

*The narrator: a brass horn with nobody behind it. Codes run in on the right, a voice comes out on the left. Source: Voxtral TTS report, 2026.*

By the way, I'm not a person. A speech model called Voxtral, by Mistral, makes this voice, and according to the report on its first version, that one speaks in codes as well, though it rounds them in another way.

*SoundStream as a diagram: sliver, network, row of numbers, lists of whole rows, second network, sound. Then one second of a wave and, below it, exactly 75 by 8 codes. Source: Zeghidour et al. 2021.*

In 2021, a team at Google built the serious version, called SoundStream. There, a network squeezes each sliver of sound into a row of numbers, the entries in the lists are whole rows like that, and a second network turns them back into sound. With eight lists, a second of sound goes from twenty-four thousand heights down to six hundred codes.

## 4 · Guess the next one

*A voice above its strip of codes. The machine at the end shows its bars and picks one. Paper words fly off. A large question mark.*

So a voice is now a row of codes, and we know a machine that reads a row of codes and guesses the next. Suppose you let it practise on thousands of hours of speech, and never show it a single written word. What would you expect to hear, if you let it go on by itself?

**[pause, four seconds: the strip goes on growing, without sound]**

*A plum voice at the window, with its echo in rings. Syllables that don't add up come loose. Then a wall of codes: a few gold ones carry what's being said.*

When some of the same people tried that, the voice was right, and even the echo of the room was right, but what it said was often close to babble. I think that's because so many of these codes describe how somebody sounds that it's hard to follow what's being said.

*A calm ivory row above the codes. A recording with three covered places. Then the ivory row fills first, and the others after it.*

So they gave it a second row of codes, which mostly follows what's being said. That came from another network, which had learned by filling in gaps in recordings, and again there was no text. The model guesses that row first, and then the sound that goes with it.

*Three seconds of a stranger, and the wave goes on in amber. Then "person" and "machine", with a coin spinning between them. "no text anywhere". Source: Borsos et al. 2022.*

And then it worked. AudioLM, as they called it, listens to a stranger for three seconds and goes on talking in the same voice, in sentences that hang together. People who had to say whether they were hearing the real person or the machine did no better than by tossing a coin. And nobody had written down a word.

*A grey figure holds up a mask, and the voice behind it reaches someone on the telephone, whose smile goes. Tag: "illustration".*

You can see how that could be misused, to pretend to be somebody else, and the authors said so themselves.

## 5 · Three booths

*Three wooden booths, three helpers, and a note that goes through the slots. Source: OpenAI, 2024.*

Now let's use this on the telephone, where the older way needs three helpers. The first writes down what you say, the second reads the note and writes an answer, and the third one reads it out. ChatGPT's first voice mode was built like that.

*A woman on the telephone. "How are you?" Her line stays flat for a long time, then trembles a little. A note with a question mark.*

Say a friend asks how you are. You take a little too long, and then you say, very quietly, "I'm fine." What will it say on the note?

**[pause, three seconds]**

*The note turns round: "I'm fine." On the other side of the wall, the red threads slide down and stay there. The booths again: two helpers wait in the dark, and "mm-hm" is crossed out.*

It says "I'm fine." How quiet it was hasn't come through, and neither has the pause that gave you away. Usually, the first helper also waits until you've finished before passing anything on, so it's hard to interrupt, and nobody murmurs "mm-hm" while you're talking.

*The walls go up. Two voices and two rows of codes, side by side, running at the same time. Source: Défossez et al. 2024.*

In 2024, a lab in Paris called Kyutai showed what happens when you take out the walls. Their model, Moshi, follows two rows of codes side by side, your voice and its own, so it goes on listening even while it's speaking. It can answer in about a fifth of a second, which is close to what people do.

*Word tiles run just ahead of Moshi's voice, then drop away. Three lamps, and two go out. Then a wall with two openings: words go through one, and the voice with everything it carries through the other.*

So did it get rid of the text? Not quite, because Moshi writes down its own words, each a moment before it says it, and when the researchers took that away, it got only about a third as many questions right. So the words still help, but they're no longer the only thing that gets through the wall.

*Microphone, chatbot, loudspeaker. Then one brass box with a voice going in and a voice coming out, at last both at once. Source: OpenAI, 2026; Google, 2026.*

So is a voice assistant always a chatbot with a microphone in front and a loudspeaker behind? Some still are. But OpenAI says that its voice mode moved on to a single model that takes in sound and makes sound, and its newest one, like Google's, also listens while it talks.

## 6 · The same bad line

*The opening picture again.*

I promised to play you the bad line again. It's exactly the same recording, with the first list only.

**[sound: layer 1, the same file as in the first scene, with the same picture]**

*The exchange at dusk. The cat opens one gold eye.*

Did you hear the cat this time?

*Two listeners, one with the cat in her thoughts and one with a question mark. Then the copper cord, "the same sound", and the words above it, "what you expected".*

If you'd caught it at the start, it may just sound clearer now, and if you still can't, you're not doing anything wrong. But nothing in the sound has changed. What's changed is that you had an idea of what was coming, so a good part of listening may be guessing, too.

*Picture tiles and voice codes. The snow thickens into soft noise, with a warm patch in it that could be a cat. End card: "Next: From Noise to Pictures".*

We gave a language model pictures as tiles, and a voice as codes, so that it can speak by guessing. But to paint a new picture, there's another way, which doesn't guess from a list, and begins with nothing but noise.

---

## The sounds

**The sentence:** "There's a cat asleep on the switchboard.", recorded once in the series voice, 1.8 seconds.

- **Seven excerpts**, about 13 seconds in all, with silence and no music around them: layer 1 twice in scene 1, layers 1 to 4 in scene 3, layer 1 in scene 6.
- **Method:** [`experiments/layers.py`](experiments/layers.py). The sound is cut into overlapping slivers, each written as the strengths of 512 pitches (an MDCT, which can be undone exactly). Each of 20 bands is scaled by its loudest moment. Every strength goes to the nearest of five entries, the leftover to the same list made five times finer, four lists in all. All versions are equally loud, cut above 7 kHz, and fade in and out.
- **Placement:** [`experiments/place.py`](experiments/place.py) makes the layers, puts them into the voice folders as `x1.wav` and so on, and writes the data for the pictures. Run it after every `tools/speak.py`, before `tools/timeline.py` and `tools/mix.py`. How to choose another strength of rounding is in [`FACTS.md`](FACTS.md).

## For the video description

- **Look back:** in 2.11, what does a token's number tell you about the word? And in 13.1, what stood in for the words?
- **Pause and check:** round 38 with our three lists. (50, then −10, then −2: the leftovers are −12, −2 and 0.) And why doesn't every number come out exactly? (The sums go in steps of two, so 37 ends one away.)
- **Try it:** record a sentence and encode it with an open neural codec, such as Mimi or EnCodec. Listen to it with one, two, four and eight layers. Then run our script on it and compare. Use your own voice, or one you have permission to use.
- **Fine print on our sound:** it isn't a codec. Four lists for each of 512 pitches make more codes than there were heights, so it saves nothing. Saving is what SoundStream's learned network is for: 75 slivers a second, with eight codes each. One list that did the work of those eight would need 2^80 entries, a number with 25 digits.
- **Fine print on the narrator:** the voice is Voxtral, by Mistral. According to the report on its first version, the model makes one code for what's said and 36 for the sound in each step. It doesn't use the leftover trick for them, but rounds 36 numbers side by side.
- **Not everything is a token.** Some research systems, such as NemotronLabs VoiceChat (2026), feed the incoming sound to the model as continuous numbers, without a list. One comparison found that this usually helps with *understanding* speech ([arXiv:2508.17863](https://arxiv.org/abs/2508.17863)). The makers of the big assistants don't say what theirs do.
- **Chains aren't dead.** They're easier to check and repair, because everything passes through as text, and in November 2026 AssemblyAI, which sells parts for them, wrote that businesses are settling on them for routine tasks. Engadget reported in August 2026 that Claude's voice mode takes turns. (One of Anthropic's models helps make this series.)
- **Papers:** Zeghidour et al. 2021, *SoundStream*, [arXiv:2107.03312](https://arxiv.org/abs/2107.03312) · Borsos et al. 2022, *AudioLM*, [arXiv:2209.03143](https://arxiv.org/abs/2209.03143) · Défossez et al. 2024, *Moshi*, [arXiv:2410.00037](https://arxiv.org/abs/2410.00037) · *Voxtral TTS*, 2026, [arXiv:2603.25551](https://arxiv.org/abs/2603.25551) · OpenAI, [*Hello GPT-4o*](https://openai.com/index/hello-gpt-4o/), 2024, and [*Introducing GPT-Live*](https://openai.com/index/introducing-gpt-live/), July 2026 · Google, [*Gemini Live Duplex 1*](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/), December 2026
