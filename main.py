#!/usr/bin/env python3
"""The Last Slice, One Line — writes a single funny line to /output/entry.txt.

One line, under 140 characters, spoken by the last slice of pizza left
in the box that nobody took.

Revision notes: the first draft ("too good to waste — then wasted me
anyway") had a good twist but no concrete detail. This final line keeps
the same twist — saved for later, then abandoned for a fresh pizza —
but puts the slice itself on stage ("I heard them say..."), adds the
box being opened and the sigh, and lands the punch at the very end.
"""

import os

ENTRY = "I heard them say 'save the last slice for later' — then later opened the box, sighed, and ordered a whole new pizza."

def main():
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
