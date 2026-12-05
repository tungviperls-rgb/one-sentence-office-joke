#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to stdout and to $MAKEFUN_OUTPUT_DIR/entry.txt
(the file the judge reads).
"""

import os

# Brainstormed candidates (kept in the session, only one ships):
#  1. "Our manager said the team is a family, so I asked HR if I could be
#      the cousin who only shows up at Christmas and leaves early."
#     -> 'team is a family' is a tired cliche; the payoff is predictable.
#  2. "The printer only jams when the document is urgent, which is how I
#      learned it has read the company handbook on boundaries."
#     -> fun personification, but the turn is a bit wordy and soft.
#  3. "I told my boss my workload was unsustainable, so he promoted the
#      spreadsheet and gave me its old job."
#     -> good surprise, but 'its old job' is slightly muddy on one read.
#  4. "My out-of-office reply answers emails faster than I do, so HR asked
#      if it wanted my job."
#     -> PICKED: concrete office detail (out-of-office reply), a sharp
#        surprise turn (HR recruiting the auto-reply), short, clear on
#        one read, and current without leaning on an AI cliche.
#  REVISION (same session): "asked if it wanted my job" -> "offered it
#  my job": shorter, and the punch lands harder — HR doesn't ask the
#  auto-reply, it hires it on the spot.
JOKE = "My out-of-office reply answers emails faster than I do, so HR offered it my job."


def main() -> None:
    sentence = JOKE.strip()
    # Gate: exactly one sentence, 1-199 chars, non-blank.
    assert 1 <= len(sentence) <= 199, f"length {len(sentence)} out of range"
    assert sentence.count(".") == 1 and sentence.endswith("."), "must be exactly one sentence"
    assert sentence == sentence.strip() and sentence.strip(), "must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(sentence)

    print(sentence)


if __name__ == "__main__":
    main()
