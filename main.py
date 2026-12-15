#!/usr/bin/env python3
"""Write one bathroom-mirror note to the entry file.

Revision: the draft pep talk could hang on any mirror in any house,
so it was replaced with a note that sounds like one specific person
leaving it for one specific housemate on one specific morning --
a sincere compliment first, then the household errand that actually
matters that day, then a short landing that ties the two together.
The gate wants UTF-8 text, 1-140 characters, not only white space,
so the note is kept to a single short line.
"""

import os


def note():
    # Warmth first: the reader is told, plainly, that they matter here.
    compliment = "Reminder: you're the best part of this house."
    # Then the real reason for the sticky note, in plain household terms.
    errand = "Also, we're out of toilet paper."
    # The landing insists both halves are equally sincere, which is
    # where the dry laugh comes from -- no teasing at anyone's expense.
    landing = "Both true."
    return compliment + " " + errand + " " + landing


def main():
    text = note()
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip(), "note must not be blank"
    assert "\n" not in text, "note must stay on one line"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
