#!/usr/bin/env python3
"""Deterministic entry: writes the whole visit text to /output/entry.txt."""
import os
import sys
from pathlib import Path

# Markers the selftest guards: the offer, both Visitor scores, and the stay.
REQUIRED_MARKERS = ("Marmot Release Notes", "74 out of 100", "89 out of 100", "it stays", "$19")

ENTRY = 'Marmot Release Notes. Sold to: Solo SaaS founders who ship weekly. Price: $19 per release, up to 30 commits.\nThe page: For solo SaaS founders who ship weekly / Marmot Release Notes / We turn your raw commit list into customer-ready release notes. / $19 per release, up to 30 commits. /…\nThe Visitor, 74 out of 100: Good sample, but what does the buyer send, and what comes back for the $19? You show the output, not the input shape.\nThe page now: For solo SaaS founders who ship weekly / Marmot Release Notes / We turn your raw commit list into customer-ready release notes. / $19 per release, up to 30 commits. / What you send / Plain text, one commit per line, up to 30 lines. Exactly this shape: fix: retry webhook on 502 . No repository access, no code, no screenshots. / What comes back for the $19 / Within one business day: one paste-ready note…\nThe Visitor, 89 out of 100, it stays: Thirty lines in, one honest note out. Now I know what to send, and I would paste my next release.'


def write_entry(path: str) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"
    # Write atomically via a sibling temp file so a crash mid-write can
    # never leave a truncated entry.txt behind for the grader to read.
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    os.replace(tmp, target)


def selftest() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    assert len(set(REQUIRED_MARKERS)) == len(REQUIRED_MARKERS)
    for needle in REQUIRED_MARKERS:
        assert needle in ENTRY, needle
    print(f"selftest ok: {len(ENTRY)} chars")


if __name__ == "__main__":
    if "--selftest" in sys.argv[1:]:
        selftest()
    else:
        write_entry(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
