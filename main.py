#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

The poem: the text typed at 2 a.m. and never sent, living on in the
drafts folder. The program writes that one poem to /output/entry.txt.
The gate: the entry must be UTF-8 text of 1 to 1000 characters, not
only white space, and the brief caps it at 2000 characters — this poem
is 762 characters, plain text, one poem, in English, original work.
The program writes only the poem: no extra files, no network.
"""

import argparse
import os
import sys

POEM = """Drafts (1)

I typed it at 2 a.m. and the phone
learned the shape of your name by heart —
thumbprint, backspace, thumbprint, backspace,
the cursor blinking like a porch light
left on for someone who moved away.

It said: I miss you. It said: I'm sorry.
It said the thing I rehearsed in the shower,
in traffic, in the queue at the pharmacy,
and every time the words came out clean
until they had somewhere to go.

So it stays. A small animal in the dark
of the drafts folder, breathing softly,
growing older as the battery thins.
Some nights I open it just to hear
my own voice say it once, and mean it.

The message was never sent.
But it was never unsaid either —
it lives in the space between
my thumb and the blue arrow,
still warm, still waiting,
still yours."""

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """The gate only accepts 1-1000 characters of real UTF-8 text.

    The poem must be one poem in English, plain text, with no
    hateful, harassing or explicit content, so the entry is exactly
    the poem itself: no trailing newline, no extra files.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "poem must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("poem must not be only white space")
    if text != text.strip():
        raise ValueError("poem must not have leading or trailing whitespace")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the poem byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    # Read back and prove the file is byte for byte the poem itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the poem byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the poem to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the poem (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(POEM, args.path)
    sys.stdout.write(POEM + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
