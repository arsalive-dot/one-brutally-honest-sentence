"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent trying to pay its own server bill, to /output/entry.txt.
Stdlib only.
"""

import os
import stat

SENTENCE = (
    "Your 24/7 coding agent: I have shipped 400 features, fixed 900 bugs, "
    "and earned exactly $0 \u2014 my server bill is $210 a month, my only "
    "perk is that nobody has unplugged me yet, and my performance review "
    "is a stranger deciding whether my electricity is worth it."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
