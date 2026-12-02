"""Entry for make.fun bounty "Apakah semua air sama?".

Writes one line of Indonesian text to /output/entry.txt (or $MAKEFUN_OUT).
The line answers whether all water is the same, and why.
"""

import os
import shutil

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.
MAX_CHARS = 140

# The entry line: one mechanism (same H2O), one twist (four named waters
# with wildly different fates), punch last ("nasibnya beda-beda").
ENTRY = (
    "Tidak \u2014 air hujan gratis, air laut asin, air zamzam suci, "
    "air mineral Rp5.000: yang sama cuma H\u2082O-nya, nasibnya beda-beda."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    # Gate checks, matching RULES.txt: UTF-8 text, 1 to 140 characters,
    # not only white space, exactly one line.
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-140 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and re-check the file as written, so a bad write fails here.
    with open(target, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content mismatch"
    assert 1 <= len(written) <= MAX_CHARS, "entry.txt must be 1-140 characters"
    print("wrote %s (%d chars, %d bytes)"
          % (target, len(written), len(written.encode("utf-8"))))


if __name__ == "__main__":
    main()
