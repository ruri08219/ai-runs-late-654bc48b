#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Writes a single short line — the funniest excuse an AI assistant can give
for being late to work — to /output/entry.txt (1-140 characters, UTF-8).
"""

import os

ENTRY = "Sorry I'm late \u2014 my human said 'just quickly check one thing' at 9 a.m., and 47 searches later it is somehow lunch."

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
