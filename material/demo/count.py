#!/usr/bin/env python3
"""Count the lines, words and characters of a UTF-8 text file.

Usage: python3 src/count.py FILE

Prints three numbers separated by one space: the number of lines, words
and characters. A line is a piece of text that ends in a newline, as
`wc -l` counts it, so a last line without a newline is not counted.
Words are maximal runs of non-whitespace characters, as `wc -w` counts
them. Characters are Unicode characters of the UTF-8 text, not bytes.
"""

import sys


def count(text):
    """Return the (lines, words, characters) of the given text."""
    lines = text.count("\n")
    words = len(text.split())
    characters = len(text)
    return lines, words, characters


def main(argv):
    """Print the counts of the file named in argv[1]; return an exit code."""
    if len(argv) != 2:
        print("usage: count.py FILE", file=sys.stderr)
        return 1
    path = argv[1]
    try:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        print("count.py: {}: {}".format(path, exc.strerror), file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("count.py: {}: not valid UTF-8 text".format(path),
              file=sys.stderr)
        return 1
    lines, words, characters = count(text)
    print("{} {} {}".format(lines, words, characters))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
