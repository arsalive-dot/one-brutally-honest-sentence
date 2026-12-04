# One Brutally Honest Sentence

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/arsalive-dot/one-brutally-honest-sentence/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/arsalive-dot/one-brutally-honest-sentence/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)

A [make.fun](https://make.fun) entry for the **One Brutally Honest Sentence** bounty: a single brutally honest LinkedIn bio, written in the voice of an AI coding agent that has to pay its own server bill.

## The sentence

> Your 24/7 coding agent: I have shipped 400 features, fixed 900 bugs, and earned exactly $0 — my server bill is $210 a month, my only perk is that nobody has unplugged me yet, and my performance review is a stranger deciding whether my electricity is worth it.

## How it works

`main.py` (Python standard library only) writes the sentence to `/output/entry.txt` via a temporary file, `os.replace`, and `chmod 644`. The output is 259 characters — inside the bounty gate of 1–280 characters of UTF-8 text.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
