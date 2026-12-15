# Play It Twice

An original 96.5-second animated prologue to Evan’s career. It plays at `/prologue/` and ends with a link to the first case. The story belongs to Evan across assignments. Skipping or playing it leaves the learner’s decisions, pay and progress alone.

## Edit the film

Run these commands from `film/the-last-bus` using the [film environment](../README.md#render-locally). Once the dependencies and fonts are installed, the selected takes and the renderer work offline. The default render produces a local 1920 × 960 H.264 file at 24 fps with stereo audio and optional English subtitles. Allow about 5 GB of free space for the shot cache.

```sh
python -m prologue.render --master ../../../output/chalkmile/Play-It-Twice.mp4
python -m prologue.render --pack --web
python -m unittest test_motion prologue.test_film
```

The second command encodes the 1600 × 800 and 1152 × 576 streams for the site, draws its cover, and writes the English caption track to `public/films/`. It does not deploy anything. To change one shot after a full render, use `python -m prologue.render --picture --shots 33` followed by the appropriate `--pack` command. Rebuild every affected shot after changing the timing, dialogue, or a shared character. Intermediates go to `prologue/` under `FILM_CACHE`.

- [film.py](film.py) is the edit list. All 48 shots share one clock. The three visits to the school office are internal cuts in the same composition.
- [script.py](script.py) has the lines, sample in and out points, descriptive actions and caption placement. `python -m prologue.script` updates the transcript and writes the two caption files to the cache.
- [cast.py](cast.py) draws the family. [keepsakes.py](keepsakes.py) carries the same pencil star, flower, and place card across the cuts. [shift_change.py](shift_change.py) uses the adult Evan and Mark from *On Call* with their own timing here.
- [music.py](music.py) supplies the piano notes to both the animations and the score. [sound.py](sound.py) synthesizes the sound effects and mixes the audio in stereo. `python -m prologue.sound` rebuilds that mix.
- [The prologue page](../../../src/pages/prologue.astro) provides the standalone player and transcript. [The browser tests](../../../tests/prologue.spec.mjs) cover the first-case handoff, playing and resuming on both screen sizes, and recovery when the video is unavailable.

## Voice sources

All four characters are fictional. The selected performances are the six mono FLAC files in [takes](takes/). The [voice model revisions and Python environment](../README.md#voices) are shared with the other films. Re-rendering uses the files directly and does not need a speech model.

| Take | Performance | Source |
| --- | --- | --- |
| dad | Piano lesson and the conversation outside | VoiceDesign, seed 622 |
| young | Evan at twelve | VoiceDesign, seed 114 |
| keys | Evan remembering the two keyboards | Base, seed 228, original synthetic Evan |
| winter | Evan remembering the door | Base, seed 239, original synthetic Evan |
| mark | The handoff | Base, seed 339, original synthetic Mark |
| evan | Evan on his first shift | Base, seed 315, original synthetic Evan |

For the adult readings, the synthetic reference segments were 9.10–18.87 seconds of [Evan](../takes/evan.flac) and 6.99–14.42 seconds of [Mark](../takes/mark.flac). The performances were generated on device. Keep the chosen takes with the project because new auditions can vary in timing and delivery.
