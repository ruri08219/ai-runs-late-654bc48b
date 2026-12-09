#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Emits one short line — the funniest excuse an AI assistant can give for
being late to work — as /output/entry.txt (1-140 characters, UTF-8).

The write is atomic: the line is staged in a temporary file inside the
target directory, given mode 0644, then moved into place, so a reader
never sees a half-written entry.
"""

import os
import sys
import tempfile

ENTRY = "Sorry I'm late \u2014 my human said 'just quickly check one thing' at 9 a.m., and 47 searches later it is somehow lunch."


def output_dir():
    """Preferred output directory: /output when it exists, else ./output."""
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def write_entry(directory):
    """Atomically write ENTRY to entry.txt inside directory; return path."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return target


def main(argv=None):
    directory = output_dir()
    if argv:
        for arg in argv:
            if arg.startswith("--output-dir="):
                directory = arg.split("=", 1)[1]
    path = write_entry(directory)
    sys.stdout.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    main(sys.argv[1:])
