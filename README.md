# Mandarin Graded Readers

Illustrated Mandarin graded readers for one learner, starting from zero. Each story is leveled against HSK word lists and the learner's `vocab.tsv`. A story comes out as:

- `reader.html`: an illustrated reader with pinyin ruby and audio for each line
- `<story>.mp4`: a video to watch and listen to

## Layout

- `profile.md`: the learner's level, what has worked, the story log and feedback
- `vocab.tsv`: words the learner already knows
- `data/`: HSK word lists (`hsk_old_N`, `hsk_new_N`)
- `stories/NNN_slug/`: `story.json`, SVG pages, TTS audio, reader and video
- `tools/`: lexical-coverage profiler, TTS, pronunciation check, reader and video builders

The intermediate clips and WAVs that `tools/make_video.py` writes to `stories/*/video/` are gitignored. Running the script again rebuilds them.
