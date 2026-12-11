# -*- coding: utf-8 -*-
"""make.fun entry program (extra: 3-Ingredient Recipe).

Bounty: The 3-Ingredient Home Recipe That Tastes Expensive
(make.fun slug: u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

Writes the exact approved one-line entry to /output/entry.txt.
Approved 2026-12-12 by the authorized review subagent (Zhang delegated
approval; free entries may all be entered). Verified at 144 characters
(limit 160). Names three ingredients (butter, garlic, pasta) and the one
small trick (browned butter). No trailing newline is added, so the file
is byte-identical to the approved line.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of exactly one line, at most 160 characters. This program
asserts that bound before writing, so a miscounted draft fails loudly
here instead of at grading.
"""
import os

# The approved entry line, verbatim.
ENTRY = "Butter, garlic, pasta: brown the butter until it smells like hazelnuts, toss with pasta water, finish with flaky salt \u2014 tastes like a $40 plate."
MAX_CHARS = 160  # bounty gate: one line, at most 160 characters

def main():
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
