# 9.2 · The Loop: What an Agent Really Is

- **Second version, after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- The cinema program is ours and small enough to read ([`experiments/cinema`](experiments/cinema)). The model's replies are **written by hand**, and the screen says so. The commands are really carried out by a real loop ([`experiments/replay.py`](experiments/replay.py)), so every error message and every result is genuine ([`data/transcript.json`](data/transcript.json)). No model was trained or run by us.
- The strands of light in sections 5 to 7 are calculated, not measured, and carry the tag "illustration". Every measured number comes from a source named on screen. Sources in [`FACTS.md`](FACTS.md).

**The thread.** A cinema poster says that a film ends at 24:25, and a model that only writes text is left alone with the program behind it. It opens the wrong file, its first repair fails, and it gets there anyway. Yet by a famous calculation, runs like this should almost never succeed once they get long. The viewer finds what the calculation takes for granted: that every slip is the end. In our run, the slip was what showed the way, and real agents, too, often repair what they broke.

**Objects that run through the video**

- **The transcript**, a lit strip of paper that grows downwards, tile by tile. The model's tiles have a light grey outline, and what the computer sends back is stamped by 9.1's hand and keeps its slightly crooked edge. It's 9.1's strip, turned on its side.
- **The loop**, a large ring of light beside the transcript. A spark runs round it: up to the model, across to the computer, where the hand of 9.1 reaches in, back down to the paper. With every round the paper gets longer.
- **The strands.** A hundred threads of light, each one a run, growing downwards at the same pace as the transcript. A strand that goes out leaves a dark gap. Their number, drawn at the side, is the survival curve.
- **The shot to remember** (section 6): the hundred strands at step 100, when half of the slips have been repaired. 37 are white and never slipped. 24 are alive and carry a gold scar where they nearly went out. The rest are dark. Those 24 are the whole difference between the two curves.
- **24:25**, large, in the lit letters of a cinema sign. It opens and closes the film.
- White bars are scores. Red is for the slip: the model's own tile in round 3, once round 4 has shown that it was wrong. A failed test is a duller red. Gold is for the surprise and the repair. No blue, because we never look inside the model.

---

## 1 · A film that ends at 24:25

*Within half a second, as wide as the frame: a cinema's lit sign at night, light rain. Letters flip into place, one after another: "NIGHT TRAIN 22:50-24:25". Below it "95 min".*

There's a mistake on this cinema sign. The film starts at ten to eleven at night and runs for ninety-five minutes, and it ends, so the sign says, at twenty-four twenty-five.

**[pause, one and a half seconds. The "24" flickers.]**

*The sign shrinks, and below it hang the program's two files as lit sheets, "poster.py" and "times.py". A band of light searches them.*

No clock will ever show you that, so you've already found what's wrong. Where it goes wrong is another matter, because the sign gets its text from a small program, and somewhere in these two files there's a line that needs repairing.

*In fast motion the ring turns and the transcript runs past beside it, with one bright red tile. The sign flips to "00:25". Title.*

Let's leave a language model alone with it. It'll open the wrong file, and its first repair will fail, but by the eighth step it's done, the sign is right, and nobody has helped it. So how does something that can only write text get from a wrong guess to a working repair?

## 2 · Ask, do, write down, ask again

*The ring, still open at one end, and the transcript beside it. A request lights up, 9.1's hand reaches in from below, lays down the result, and leaves.*

You've seen that the model never runs anything itself. It writes a request, some ordinary software around it, the harness, carries it out, and the result is added to the text.

*The tiles fill in: the second request has to wait for the first result, which the hand lays down. Then the end of the spark's path joins the beginning: the ring closes and turns, and the transcript grows.*

But one request won't repair a program, because what you want to do second depends on what you found out first. So the harness does the only sensible thing, and asks again. It gives the model everything that's been written so far, carries out whatever it asks for next, writes the result underneath, and goes round once more.

*Inside the ring "stop: done, 20 turns". Then four plates: "a model", "tools", "a loop", "a rule for stopping", and below them "an agent".*

All it still needs is a rule for stopping. Ours stops when the model says that it's done, or after twenty turns, in case it never does. And that's the whole recipe for what people call an agent.

*A row of the same glass ball, called again and again. Then a dark sheet with a hundred thin lines of code. Citation: mini-SWE-agent. "Just some 100 lines of python for the agent class". Beside it a single tool, a command line.*

It may sound like a different kind of AI, but it's the same language model as before, called again and again. A well-known one, built by the researchers behind a famous test for such agents, gets by with about a hundred lines of code, and with one single tool, a command line.

## 3 · Into the wrong file

*Tag, large enough to read, and it stays through the section: "our example: the replies are written by hand, the results are real". Left the transcript, with the task on top. Right the ring, with the sign inside it. The first tile comes at once, with "written by hand" under it, then "results: real".*

So let's watch it go round. I wrote the model's replies myself, to keep the example short, but the program is real, and so is everything the computer sends back.

*Round 1: "python3 test_poster.py". Back comes a tile in dull red: '22:50-24:25' != '22:50-00:25'. Round 2: "cat poster.py", and the file opens large over the ring.*

First it runs the test, which expects twenty-five past midnight and complains about twenty-four twenty-five. The line on the sign is put together in the file called poster, so that's what the model asks for next. And here's the whole of it. It takes a finishing time from somewhere else, and glues it on after the title.

*Round 3. In the file, a piece of code slides in behind "minutes)": .replace("24:", "00:"). Below it "24:25" becomes "00:25".*

The finishing time comes out as twenty-four something, it reasons, and it ought to be zero something, so let's swap one for the other right here. Would you have done that?

**[pause, two seconds. The spark waits in front of the computer.]**

*Round 4. The first line of the test gets its tick. Then the second: a new title flips onto the sign, "THE LONG WINTER 22:50-26:10", 200 min. A dull red tile drops onto the paper, and the model's own tile above it, the one with the swap, turns bright red.*

Night Train is fine now, but the test has a second film in it, one that runs for two hundred minutes, and that one ends at twenty-six ten. What does that tell you?

**[pause, two and a half seconds. 24:25 and 26:10 stand side by side, large.]**

*A dial of hours turns past 23 and, instead of falling back to 0, goes on to 24, 25, 26.*

It was never about the number twenty-four. These hours count on past midnight, and nobody tells them to start again.

*Round 5: the piece of code slides out again, and "times.py" opens. "total // 60" lights up. Round 6: "% 24" drops in, gold. The dial falls back from 23 to 0.*

So the model takes its repair back out, and opens the other file, where the times are worked out. The hours are the minutes divided by sixty, and that's all. So it adds one more step, which divides them by twenty-four and keeps only what's left over, and now twenty-three is followed by zero.

*Round 7: "OK", in green. Round 8: "done". Then the whole transcript, eight rounds, with one bright red tile. The rounds that the words name step forward.*

It runs the test again, the test passes, and it says that it's done. Look, guess, try it, read the complaint, and look somewhere else, which is just how you or I would've gone about it.

## 4 · The same loop, nine times

*The ring, large. Its glass ball flies out and another takes its place. Then nine identical rings in two rows, all turning, with different balls in them.*

So where's the cleverness in this? The loop can't have much, because it only passes things on. You can test that by keeping the loop exactly as it is, and putting in a different model.

*A wall of 500 small bug reports, one image. The nine rings run over it. Nine empty, dashed bars. Citation: SWE-bench leaderboard, mini-SWE-agent 1.0.0, 26 July to 3 August 2025, SWE-bench Verified.*

In the summer of 2025, nine models went through that hundred-line loop, in the same version, on the same five hundred bugs from real projects. How far apart do you think they ended up?

**[pause, two seconds]**

*The bars fill, in alphabetical order of the makers, rounded to whole numbers, with the models' names below: Claude 4 Sonnet 65 and Opus 68; Gemini 2.5 Flash 29 and Pro 54; GPT 4.1 40, o4-mini 45 and o3 58; Qwen2.5 Coder 9 and Qwen3 Coder 55. The two from Qwen turn gold and grow until they fill the frame. For "the model inside" the ring comes back, and its ball lights up.*

Look at these two. They come from the same lab, and in the same loop, one fixed nine percent of the bugs and the other fifty-five. The loop hasn't changed, so the difference has to come from the model inside.

*"one of its models helps make this series", "not a ranking". Then the bars grow dim: "test retired by OpenAI, February 2026".*

The tallest bar belongs to Anthropic, and since one of their models helps me make these videos, I'd rather you didn't read this as a ranking. The test itself has worn out since then, too, which is a story for later.

## 5 · Why this shouldn't work

*The transcript runs on and on beside the ring, its steps numbered up to 100.*

Our bug took eight steps, and real ones can take a hundred. And there's a famous argument that this can't go well.

*A hundred strands of light, side by side, as wide as the frame, all burning. Tag: illustration. "99% per step". With each step they grow downwards, and here and there one goes out. The counter at the side draws the falling curve.*

Suppose the model is very good, and gets ninety-nine steps out of a hundred right. Start a hundred runs, and after the first step, ninety-nine of them are still on track. After the second, it's ninety-eight. It hardly seems to matter, so where are we after a hundred steps?

**[pause, two and a half seconds. The strands grow on, faster, and gap after gap opens.]**

*Step 100: 37 strands left in a mostly dark frame. "0.99¹⁰⁰ ≈ 0.37". They run on to step 300, and five are left.*

Only thirty-seven are left. That's ninety-nine percent multiplied by itself a hundred times, and if you go on to three hundred steps, you're down to five. So an agent that's nearly perfect would still lose most of its longer jobs.

*The transcript with the red tile, and the sign with the right time. Then "99% × 99% × 99% × …" over the hundred strands, faint, and the question "What does this take for granted?"*

And yet our model slipped on its third step, and the sign came out right. So there's something in this calculation that nobody has said out loud. What does the multiplying take for granted?

**[pause, three and a half seconds]**

## 6 · The slip that didn't matter

*Our transcript, beside it a single strand. At round 3 the strand goes out, and everything below it on the paper turns dark: "never happened".*

It takes for granted that every slip is the end. Our model made a mistake on its third step, and by that calculation, the run is lost right there.

*The dark tiles light up again. "26:10" comes back from the computer, runs up the paper to the ring, and the strand burns up again with a gold scar.* **[pause, two seconds]**

But the mistake came back as text. The model ran the test, the answer said twenty-six ten, and on the next round, that was part of what it was reading.

*Two columns of steps. On paper, the red of an early slip runs all the way up. In the loop, "26:10" lands between the slip and the next step from outside, and the steps after it are light again.*

When a model only thinks on paper, a slip near the start can be carried all the way up, unless it happens to notice by itself. In the loop, it doesn't have to doubt itself, because the computer disagrees with it.

*Our transcript with its tag, "written by hand". "Do real agents do this?" A field of runs that ended well, one image, and about one in three gets a red corner ("about 1 in 3", no exact count). Citation: Yang et al. 2024, SWE-agent with GPT-4 Turbo. Then one white bar, 57.*

Of course, I wrote that run myself, so do real agents do this? In 2024, a team at Princeton looked back at the bugs that their agent had fixed. In roughly one run out of three, it had written an edit at least once that would've broken the code, had been told so, and had still got there. It doesn't always recover, though. After a failed edit, it got one right in the end only fifty-seven percent of the time.

*A hundred dots, one of them red: "slips: 1 in 100". Then two slips, one of which turns gold: "repaired: half". Tag: illustration, "our number".*

So let's put that into our calculation. The model still slips once in a hundred steps, but some of the slips get repaired. I haven't found a measured number for a whole run, so I'll pick one, and say that it's half of them. How many of our hundred runs are still alive now?

**[pause, seven seconds, with music. The shot to remember: the hundred strands grow down again. More than half of them dim to a red thread at some point. Half of the times, the strand burns up again and keeps a gold scar. At step 100, 37 white ones stand there without a scar, and among them 24 with gold. "37 + 24".]**

It's about sixty, instead of thirty-seven. Thirty-seven of them never slipped at all, just as before, and these twenty-four, with the scars, are runs that the first calculation had given up on. The model hasn't become any more careful. It's only allowed to find out that it was wrong.

*The sign in the rain, and under it two plates, the test's two films. "The Long Winter" is taken away. "OK", "done". Then the sign flips: "THE LONG WINTER 22:50-26:10".*

And it all hangs on somebody complaining. Suppose our test had only had the one film in it. Then the first repair would've passed, the model would've said that it was done, and there'd be a film out there that ends at twenty-six ten.

## 7 · What the curve doesn't tell you

*A pair of axes, as wide as the frame, and a falling curve on it from the start. Along the bottom "how long the task takes a person", up the side "tasks solved". A falling curve is drawn, and lies almost on top of section 5's (sketch). Citation: Ord 2025.*

So does the risk stay the same all the way through a task, or does it change? In 2025, Toby Ord at Oxford looked at how success falls off as tasks get longer. It looked much like our first curve, as if the risk were the same for every minute that a person would need, and he took that as a sign that agents weren't very good at recovering.

*The curve's tail lifts off the dashed one. A sheet with the date, 4 February 2026, and the sentence from his page under the marker, word for word: "their hazard rates systematically decline as the task goes on".*

Early in 2026, Gus Hamilton fitted the numbers again, and Ord changed his mind. Now it seemed that the risk goes down as the task goes on. That would be a lovely ending for this video, but there's a catch.

*A hundred strands in one row, 50 thick and 50 thin, mixed. Tag: illustration. Labels: "easy: 1 in 200", "hard: 1 in 20".*

Here are fifty easy tasks and fifty hard ones. One in two hundred of the easy ones is lost at every step, and one in twenty of the hard ones, and that never changes. What will the curve for all of them together look like?

**[pause, four seconds. The strands grow. The thin ones go out quickly, the thick ones hardly at all. The curve at the side falls steeply, and then flattens.]**

It starts out steep and then flattens, as if the risk were falling. But nobody has got any better, only the hard ones went out early, and what's left is mainly easy.

*The three curves, "falling", "constant", "rising", slide on top of each other and become one. Citation: Ord 2025, footnote 1; Zhao, November 2026 (preprint).*

Ord had warned of this himself, in a footnote. And in November 2026, Ruiqi Zhao worked out that this curve can't tell the cases apart, and that even a growing risk could be hiding behind it. So agents can recover, but whether they get steadier on the way is still open.

## 8 · Two files

*The night, the sign, the rain. It flips: "NIGHT TRAIN 22:50-00:25", "THE LONG WINTER 22:50-02:10". Below it the ring turns, and the transcript hangs beside it with its one red tile.*

So what turns a chatbot into something that can repair a program? The model is the same one as before, and the difference is that it gets to see what its last step did, before it takes the next.

*The two files behind the sign. Then the view draws back, and behind them there are more, rows of them, thousands of small lit sheets into the dark (one image). End card: "Next: Finding the Right Page".*

We made it easy, of course. There were only two files, so after the wrong one, there was just one left to open. What if there are ten thousand?

---

## For the video description

- **Look back:** in 9.1, who carries out what the model asks for? And in 7.1, what happened to a slip near the start of a chain?
- **Pause and check:** if a model gets 99 steps in 100 right and every slip is fatal, after how many steps is half of the runs lost? (After 69.) And if half of the slips are repaired? (After about 138, twice as many.)
- **Try it:** extend your loop from 9.1 so that it can run commands, and give it a small project with a failing test. Do it in a container or on a spare account, because it really will run whatever the model asks for. Log every step, and mark the ones that were wrong but got repaired. Our cinema and its loop are in [`experiments`](experiments).
- **Who wrote what:** the eight replies in section 3 are ours, not a model's. The commands ran in a real loop, and the messages that came back are genuine, shortened for the screen. A real model might well open the right file first.
- **Fine print on the hundred lines:** that's the makers' own count for the agent itself. The code that talks to the model, runs the commands and holds the settings comes on top, and later versions have grown a little. Its README calls it "just some 100 lines of python for the agent class".
- **Fine print on the nine models:** all entries on the public leaderboard made with version 1.0.0 of mini-SWE-agent, dated 26 July to 3 August 2025, on the 500 bugs of SWE-bench Verified, one try per bug. The models differ in age, size and price. In February 2026, OpenAI stopped using the test, because parts of it were flawed and models had seen some of the answers in training. We'll come to that in 11.4. This video was made with the help of a model by Anthropic, whose models are among the nine.
- **Fine print on the broken edits:** SWE-agent with GPT-4 Turbo. A "failed edit" is one that a checker refused and threw away, because it would have left the file with an error such as a wrong bracket. It counts only slips that were caught at once, and not wrong ideas. The paper gives 113 of 286 fixed bugs, but prints 31.5 percent beside it, although 113 would be 39.5. That's why we say "roughly one out of three".
- **Fine print on the half:** our number, chosen to show the effect. With one slip in a hundred steps and half of them repaired, one step in 200 is fatal, and 0.995 to the power of 100 is about 61 percent. The strands are drawn to match: 37 without a slip, 24 with a repair, 39 lost. The calculation still treats the steps as independent, and a repair as free, while a real one costs extra steps.
- **Fine print on the curve:** the tasks were collected by the research organisation METR, and their length is the time a person needs, not the number of steps the agent takes. So it isn't the same axis as our strands. Zhao's paper is a preprint by one author. It adds that running every task several times can help. Its own analysis of such repeated runs hints at a rising risk for some of the leading models, but only under assumptions that the author doubts, too.
- **Read a page:** page 8 of Yang et al., "Agents succeed quickly and fail slowly."
- **Papers and sources:** Yang et al. 2024, *SWE-agent*, [arXiv:2405.15793](https://arxiv.org/abs/2405.15793) · [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) · [SWE-bench leaderboard](https://www.swebench.com/) · Ord 2025, *Is there a half-life for the success rates of AI agents?*, [arXiv:2505.05115](https://arxiv.org/abs/2505.05115) · Ord 2026, [*Hazard rates for AI agents decline*](https://tobyord.com/writing/hazard-rates-for-ai-agents-decline) · Zhao 2026, *Within-task hazards of AI agents*, [arXiv:2611.32415](https://arxiv.org/abs/2611.32415) · OpenAI 2026, [*Why we no longer evaluate SWE-bench Verified*](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)

## Notes for the recording

- Words to listen to: "twenty-four twenty-five", "twenty-six ten", "DeepSeek V3.2" (V three point two), "Toby Ord", "Ruiqi Zhao", "Princeton".
- "poster" in section 3 is a file name: "the file called poster".
