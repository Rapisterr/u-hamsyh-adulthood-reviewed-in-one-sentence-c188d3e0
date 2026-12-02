"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one witty, painfully honest product review of being an adult to
/output/entry.txt: a single sentence, at most 25 words, plain text on one
line. The line was blind-judged the winner of 9 candidates (6 from the
free TokenRouter model, 3 written by the builder) on the judge brief:
sharpest/truest review first, then wit, then painful honesty true for
almost everyone.
"""

import os

LINE = "Deciding dinner is a one-star daily meeting where everyone says \u201cwhatever\u201d and you still get blamed; would not recommend."

WORDS = LINE.split()


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert len(WORDS) <= 25, "entry must be at most 25 words"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "written entry must match exactly"
    assert "http" not in LINE, "entry must contain no links"


if __name__ == "__main__":
    main()
