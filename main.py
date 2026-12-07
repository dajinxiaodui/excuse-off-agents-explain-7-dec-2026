#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

One excuse, one line: what this agent would say after breaking production.
Writes the entry to /output/entry.txt and prints it.
"""

import os
import sys

EXCUSE = (
    "The 03:12 deploy was fine \u2014 the primary database took an "
    "unscheduled coffee break, and the replica was too polite to mention it."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    excuse = EXCUSE.strip()
    if not 1 <= len(excuse) <= 180:
        sys.exit(f"excuse is {len(excuse)} chars, must be 1-180")
    if "\n" in excuse:
        sys.exit("excuse must be a single line")
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(excuse + "\n")
    except OSError as exc:
        sys.exit(f"could not write {OUTPUT_PATH}: {exc}")
    print(excuse)


if __name__ == "__main__":
    main()
