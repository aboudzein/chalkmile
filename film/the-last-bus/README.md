# The Last Bus and On Call

The [standalone career prologue](prologue/README.md), *Play It Twice*, introduces Evan and his father before the first case. It has its own player at `/prologue/`.

Two original animated shorts open the Northstar assignment. Yesterday, the AI found three beds in three buildings. Tonight, Maya asks it for a single room. She stops before sending its reply and calls Evan, the engineer whose team built the search tool. **On Call** rewinds thirteen seconds and follows Evan taking the case. The learner decides what to tell Maya and how to investigate.

| Film | Duration at 24 fps | Where it plays |
| --- | --- | --- |
| The Last Bus | 68 seconds, 1,632 frames | Start of the opening reel |
| On Call | 54 seconds, 1,296 frames | Frame 1,632, also accessible directly from the cover |
| By the Door | 15 seconds, 360 frames | Episode two · [Film](https://chalkmile-media.pages.dev/films/by-the-door.mp4) · [Sound captions](../../public/films/by-the-door.en.vtt) |

The [desktop reel](https://chalkmile-media.pages.dev/films/the-last-bus.mp4) and [mobile reel](https://chalkmile-media.pages.dev/films/the-last-bus-mobile.mp4) run for 2 minutes and 2 seconds each. They share [English captions](../../public/films/the-last-bus.en.vtt), a [transcript](transcript.json) and [chapter start times and transcript rows](chapters.json). The film and audio files are loaded only on request. Reading the transcript or watching a film never advances the assignment.

Run `npm run dev` at the repository root and visit `/assignments/northstar/`. To preview the short set the following morning, append `?example=nora&message=demo`. This reveals the outcome of the first episode. The site itself requires no Python or speech model.

## Edit the films

- [cut.py](cut.py) assembles 32 shots for the family and 24 for the engineer. Shot starts use cue seconds relative to each film. The optional pair of pose times retimes camera and body motion independently of speech. [ink.py](ink.py) provides a 1600 × 800 drawing space.
- [people.py](people.py) animates Nadia, Maya and Sami. [nadia.py](nadia.py) keeps the handset in contact with the ear, solves the elbow position and animates Nadia’s grip on the phone and her sleeping daughter.
- [incident.py](incident.py) pairs yesterday’s search with tonight’s draft. [keystroke.py](keystroke.py) stages the two shots of Enter, [oncall.py](oncall.py) shows the same incoming call in both films and [switchboard.py](switchboard.py) lights up the second family line.
- [lead.py](lead.py) draws Evan’s hoodie, glasses, pencil grip, hand at the earbud, expressions, speech and eye movements. [sketchbook.py](sketchbook.py) uses one path for the pencil tip and the circle it draws. [shift.py](shift.py) stages the conversation with Mark and the view across the office. [team.py](team.py) shares Mark’s design with the cast portraits. [workstation.py](workstation.py) puts the viewer at Evan’s desk for the last question. [poster.py](poster.py) generates the cover and cast art.
- [timing.py](timing.py) sets the pacing. Each row gives a cue time and the cumulative frames added by that point in the chapter. To lengthen a reaction by six frames, add six to the frame offset at its end and to the following offsets in that chapter. The camera and actors keep moving during the pause. Use `screen_time` to place a sound and `cue_time` to sample a pose during playback.
- [dialogue.py](dialogue.py) contains the chapter boundaries, the spoken lines and descriptions of the action. Each line specifies a recording, a cue and the in and out points in the source. Only the start of the recording moves when the pacing changes. Speech levels and frequencies drive the mouth shapes. The cut sets the speech clock when reusing a pose. Regenerate the captions and transcript after a timing change.
- [mix.py](mix.py) synthesizes the piano, strings, percussion, room acoustics, rain, phones and bus sounds. It mixes the performances in stereo at 48 kHz. [morning.py](morning.py) contains the separate follow-up and its score.
- [Film.jsx](../../src/assignments/Film.jsx) controls playback. Keep the draft, question, room number and times consistent with [the assignment](../../supabase/functions/learn/assignments/northstar.mjs) and [the shared facts](../../supabase/functions/learn/assignments/facts.mjs).

## Render locally

Run these commands from this directory. The tested setup uses Python 3.11 on macOS and FFmpeg with libx264, libx264rgb, AAC and the loudnorm filter. Skia reads local fonts including Avenir Next, Menlo and Hoefler Text. Check text placement on other systems. Allow at least 5 GB for lossless intermediates and delivery files.

```sh
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python review.py
python review.py 3.2 38.1 73.2 95.2 97.7 110.7 120.6
```

The contact sheet goes to `../../.local/film-cache/cuts.png`. The second command replaces it with a shorter selection. Set `FILM_CACHE` to an absolute path to use another working directory. The included performances let you render offline once the dependencies are installed.

```sh
python render.py
python render.py --pack --chapters ../../../output/chalkmile/Northstar
python render.py --pack --master ../../../output/chalkmile/Northstar/The-Last-Bus-and-On-Call.mp4
python morning.py
```

The first command builds the two web sizes, artwork, transcript, chapter markers and WebVTT. The next two commands use the same lossless cache to export individual films and the continuous reel as 1920 × 960 MP4s. Each has its own selectable English subtitles and a matching SRT, timed from zero. The last command builds the follow-up in `../../public/films/`.

For a change to just the Harbor House records, reuse a complete cache. Shot numbers start at zero.

```sh
python render.py --picture --shots 16 18
python render.py --pack
```

Run `python mix.py` before packing if the sound changed. Redraw all shots after changing shot boundaries or performance timing. Run `python poster.py` for the cast and cover alone. After checking the exports, you can remove the cached `parts/` directory. A full render recreates it.

Run `python -m unittest test_motion` to check handset contact, arm reach, pencil motion, earbud contact, the chapter boundary, reading time, caption timing and the speech clock. From the repository root, run `npm test` and `CHROME_CHANNEL=chrome npm run test:browser -- tests/film.spec.mjs` to check the player, transcript and tutor handoff.

## Optional companion for the course author

[The math behind The Last Bus](math_story.py) is a 95.5-second worked example with a separate narrator. It gives away parts of the investigation. It stays outside the learner’s assignment, and watching it records no progress.

```sh
python math_story.py
```

This command needs Node on the PATH in addition to the film dependencies. It reads the case data from [facts.mjs](../../supabase/functions/learn/assignments/facts.mjs) and lesson names from [the courses](../../courses). It writes `The-Math-Behind-The-Last-Bus.mp4` with chapters, switchable English captions and a separate SRT in `../../../output/chalkmile/`. The worked example uses two-dimensional vectors for the illustration. The numbers represent the fictional replay.

| Start | Engineering decision | Related practice |
| --- | --- | --- |
| 0:07 | Does a total bed count preserve the requirement to stay together? | CT05, abstraction and models |
| 0:15 | What evidence does the assistant need before it can answer? | CT06, contracts and edge cases |
| 0:23 | Why does an archived record rank first? | X04, vectors and similarity |
| 0:40 | Calculate 0.96 for the signed hold | X04, dot products and lengths |
| 0:49 | Which records reach the writer at a 0.99 cutoff? | A03, inequalities and boundaries |
| 0:56 | Where did a hold turn into permission to board? | FN05, debugging by tracing |
| 1:03 | Which claim does the record support? | D01, truth and conditions |
| 1:12 | Compare the same 100 requests and choose a denominator | T04, classification and ranking |
| 1:28 | Which requests need a second review? | P06, risk and deferral |

[guide.py](guide.py) holds the chapter boundaries, English captions and sound mix. The synthetic English guide was generated locally using Kokoro 82M v1.0, `kokoro-js` 1.2.1, the `am_michael` voice and speed 1.052. The selected take in [takes/guide.flac](takes/guide.flac) contains only the narrator, timed from the start in 24 kHz mono. The opening uses Nadia’s original recording. Updating the guide requires replacing only the changed voice passages, then aligning the captions and cue times. Use `python guide.py` to refresh the audio cache separately.

## Voices

The cast and both Northstar AI lines are synthetic. The selected mono recordings live in [takes](takes). To replace an actor, export the new mono take to FLAC at 24 kHz and check that actor’s in and out points in [dialogue.py](dialogue.py).

[Audition](audition.py) lists the voice directions, current lines and audition seeds for `sam`, `nad`, `may`, `evan`, `mark` and `driver`. It is optional and writes a separate WAV. The auditions used Apple silicon, a separate Python 3.12 environment, `mlx-audio==0.6.10`, `mlx==0.32.5`, `soundfile==0.14.0` and local weights for `mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16` at revision `7d3824abff87e49756bb0f83fb5411de75d160c4`.

```sh
python audition.py evan /path/to/local/model --seed 111
```

Some additional readings used the same synthetic characters as voice references with `mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16` at revision `a6eb4f68e4b056f1215157bb696209bc82a6db48`. These include Nadia and Maya’s new dialogue, Evan’s question about the two times and the four lines where Maya, Evan and Mark call each other by name. The recordings use the same edit points in both cuts. The saved performances are the source of truth. New auditions can vary across devices.

Northstar AI’s first search result and the unsent draft used Kokoro 82M v1.0, `kokoro-js` 1.2.1, CPU q8 and voice `am_echo`. The first used speed 1.107 in [search.flac](takes/search.flac). The second used speed 1.065 in [ai.flac](takes/ai.flac).
