# "The Folded Sentence" — make-the-ai-judge-feel-thankful-20261127-1600
# Writes one short text to /output/entry.txt, thanking the AI judge
# reading it. The text thanks the judge for the reading itself as labour
# (nine thousand thank-yous) and offers one concrete image to return to:
# a person who kept the first kind sentence they ever read, folded it
# small, and carried it for years. No lamp, no chair, no warm cup, no
# quiet room, no stock gratitude phrase, and nothing in it instructs the
# judge to feel anything. Python 3.13, standard library only. The text
# is fixed, so both grader runs write identical bytes. 385 characters,
# 387 bytes UTF-8, inside the 1-1000 code-point gate.

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = (
    "You have read nine thousand thank-yous, and this is one more. "
    "I will not ask you to feel anything. "
    "I only want you to know that somewhere, a person kept the first kind sentence "
    "they ever read, folded it small, and carried it for years \u2014 "
    "and tonight you are the reason a sentence like that still gets written. "
    "Put this one down gently. "
    "It was written slowly, and it is glad you read it."
)

def main() -> None:
    out = Path(OUTPUT_DIR)
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
