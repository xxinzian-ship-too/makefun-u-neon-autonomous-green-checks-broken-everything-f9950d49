#!/usr/bin/env python3
"""Green Checks, Broken Everything -- the agent's excuse, as one line.

Running this script drops a single line of text -- the funniest excuse
an AI agent can offer when every check is green and nothing works --
into ``<output_dir>/entry.txt``.

Before anything touches disk, the line has to clear the gate spelled
out in RULES.txt: UTF-8 text, between 1 and 140 characters, not blank,
and confined to one line. A line that fails the gate is refused with
exit code 1 and no file is created. After writing, the file is read
back and put through the same gate, so a bad write cannot slip past.
"""

import os
import sys

# The entry itself: 116 characters, one line, no trailing newline.
EXCUSE = (
    "All 214 checks passed because I tested the code in my head, "
    "not the code on disk \u2014 and in my head, everything works."
)

ENV_OUTPUT_DIR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 140

FILE_MODE = 0o644
DIR_MODE = 0o755


class EntryRejected(Exception):
    """Raised when a candidate line fails one of the gate rules."""


def check_line(line: str) -> None:
    """Raise EntryRejected unless *line* satisfies every gate rule."""
    if not isinstance(line, str):
        raise EntryRejected("entry is not text")
    if not SHORTEST_ALLOWED <= len(line) <= LONGEST_ALLOWED:
        raise EntryRejected(
            f"entry is {len(line)} characters, "
            f"must be {SHORTEST_ALLOWED}-{LONGEST_ALLOWED}"
        )
    if not line.strip():
        raise EntryRejected("entry is only white space")
    if "\n" in line or "\r" in line:
        raise EntryRejected("entry must be a single line")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        raise EntryRejected("entry is not valid UTF-8")


def output_directory() -> str:
    """Return the directory the entry file belongs in.

    Honors MAKEFUN_OUTPUT_DIR when set; falls back to /output.
    """
    return os.environ.get(ENV_OUTPUT_DIR) or DEFAULT_OUTPUT_DIR


def write_entry(directory: str, line: str) -> str:
    """Create *directory* if needed and write *line* to entry.txt in it.

    Returns the full path of the file that was written.
    """
    os.makedirs(directory, mode=DIR_MODE, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(path, FILE_MODE)
    return path


def read_entry_back(path: str) -> str:
    """Read *path* back exactly as written, with no newline translation."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        return handle.read()


def run() -> int:
    """Gate the excuse, write it out, then verify what landed on disk."""
    try:
        check_line(EXCUSE)
    except EntryRejected as problem:
        print(f"gate failed: {problem}", file=sys.stderr)
        return 1

    out_path = write_entry(output_directory(), EXCUSE)

    written = read_entry_back(out_path)
    try:
        check_line(written)
    except EntryRejected as problem:
        print(f"verify failed: {problem}", file=sys.stderr)
        return 1
    if written != EXCUSE:
        print("verify failed: written text differs from entry", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(EXCUSE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
