#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.
The line must be 1-180 UTF-8 characters, not only whitespace.
"""

import os

ENTRY = (
    "Our codebase has 47 TODOs from Dave, and the oldest \u2014 "
    "'fix this before launch, 2019' \u2014 now has its own Jira ticket, "
    "a Slack channel, and a farewell party for when it ships."
)


def main() -> None:
    # Gate check: the sealed scorer requires 1-180 UTF-8 characters,
    # not only whitespace. Fail loudly here rather than shipping
    # an invalid entry.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
