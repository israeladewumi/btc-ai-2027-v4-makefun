"""Entry writer for the make.fun bounty 'One Line for 2027: Bitcoin and AI'.

Round-3 challenger (11 Dec 2026): the R1 line scored 335/2613 and the
round-2 collateral revision scored 553/3919, with the collateral angle
matched in its own band by "Stablecoins Settle, BTC Collateralizes".
This challenger leaves that crowded angle for a single checkable
event: a public company disclosing by 31 Dec 2027 that an AI agent
executed a $25m+ Bitcoin treasury purchase. A public-company
disclosure is a canonical record end-2027 checking can consult,
unlike a platform-published aggregate, and the $25m+ threshold inside
the line defines the "major" in "first disclosed major BTC buy".
It beat the standing round-2 line in both a dev pairwise set and a
held-out set under a reordered judge brief (see grade.md).
"""

import os
from pathlib import Path

ENTRY = (
    "I expect a public company will disclose by 31 Dec 2027 that an "
    "AI agent executed a $25m+ Bitcoin treasury purchase \u2014 the "
    "first disclosed major BTC buy with no human clicking buy."
)

MAX_ENTRY_CHARS = 200


def check_gate(text):
    """Mirror the bounty gate: one line, 1-200 chars, not only whitespace."""
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, f"entry is {len(text)} chars, outside 1-200"
    assert "31 Dec 2027" in text, "entry must keep its dated milestone"
    assert "$25m+" in text, "entry must keep its falsifiable threshold"
    assert "disclose" in text, "entry must keep its checkable record"
    assert "no human clicking buy" in text, "entry must keep its thesis"


def main():
    check_gate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Pin UTF-8 and a bare LF so the file is byte-stable on any platform.
    output_path.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
