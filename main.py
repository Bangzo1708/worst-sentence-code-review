#!/usr/bin/env python3
"""Write the chosen worst-sentence-in-a-code-review entry to /output/entry.txt.

The bounty asks for exactly one sentence: the most painful thing someone can
hear in a code review, spoken as the sentence itself, with no setup or
explanation. The entry below is a single line, well within the 140-character
limit, anchored on a concrete review artefact (a 400-line diff) with two
beats: the reviewer read it twice, and still only understood the typo.
It stays fresh by dodging the banned cliches (no "doesn't compile", no
"works on my machine", no "just rewrite it") and by naming a real review
artefact instead of complaining in general terms.
"""

import os

ENTRY = "I read your whole 400-line diff twice and the only thing I understood was the typo in the comment."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
