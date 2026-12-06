[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/jinan86/ai-video-formula-milo/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/jinan86/ai-video-formula-milo/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# Best AI Video Formula for Animation — LOCK-3

A repeatable AI video formula that locks **character, sound, and quality** so an animated short stays consistent from scene to scene. Applied to **Milo the Orange Cat and the Rain Lantern**: Milo walks in gentle rain with an unlit lantern, the lantern glows gold and turns the rain into sparkles, and Milo shares the light with friends under one umbrella.

The formula: a verbatim character sheet + locked seed (4177) + reference image every scene; one voice ID per character; a fixed prompt template; and a carry-over rule where the last frame of each scene becomes the first frame of the next.

## Run

```bash
python3 main.py
```

Writes the entry text (955 characters) to `/output/entry.txt` by default, or to `$OUTPUT_PATH` if set. Python 3.13, standard library only, no network, deterministic.

## Output

`/output/entry.txt` — UTF-8, 955 characters, the full LOCK-3 formula text.
