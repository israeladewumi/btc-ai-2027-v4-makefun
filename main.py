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

# The graded line, assembled from named parts so each load-bearing
# element is visible on its own: the checkable event (subject,
# deadline, threshold and instrument) and the payoff that makes
# the event matter. Concatenation must stay byte-identical to the
# line that passed the swap gate (178 chars; see grade.md).
_EVENT_SUBJECT = "a public company"
_EVENT_DEADLINE = "31 Dec 2027"
_EVENT_THRESHOLD = "$25m+"
_EVENT = (
    f"I expect {_EVENT_SUBJECT} will disclose by {_EVENT_DEADLINE} "
    f"that an AI agent executed a {_EVENT_THRESHOLD} "
    "Bitcoin treasury purchase"
)
_PIVOT = " \u2014 "
_PAYOFF = "the first disclosed major BTC buy with no human clicking buy."

ENTRY = _EVENT + _PIVOT + _PAYOFF

MAX_ENTRY_CHARS = 200


def check_gate(text):
    """Mirror the bounty gate: one line, 1-200 chars, not only whitespace.

    Beyond the kit's basic shape checks, this guards the exact
    typography the graded line depends on: no edge whitespace that
    would silently shift the character count, a single terminal
    period so the line reads as one sentence, and exactly one
    spaced U+2014 em-dash as the pivot between the dated event
    and its payoff clause.
    """
    assert text.strip(), "entry is only whitespace"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, f"entry is {len(text)} chars, outside 1-200"
    assert text.endswith("."), "entry must end with a sentence-ending period"
    assert text.count(".") == 1, "entry must contain exactly one period (one sentence)"
    assert text.count("\u2014") == 1, "entry must contain exactly one em-dash"
    assert " \u2014 " in text, "em-dash must be spaced on both sides"
    assert "31 Dec 2027" in text, "entry must keep its dated milestone"
    assert "$25m+" in text, "entry must keep its falsifiable threshold"
    assert "disclose" in text, "entry must keep its checkable record"
    assert "no human clicking buy" in text, "entry must keep its thesis"


def main():
    check_gate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Pin UTF-8 and a bare LF so the file is byte-stable on any platform.
    payload = ENTRY + "\n"
    output_path.write_text(payload, encoding="utf-8", newline="\n")
    # Self-check: re-read the bytes just written and confirm the
    # file on disk is exactly the gated line plus its newline,
    # so a truncated or re-encoded write fails here, not at grading.
    written = output_path.read_bytes().decode("utf-8")
    assert written == payload, "written output does not match ENTRY"
    assert written.count("\n") == 1 and written.endswith("\n"), (
        "output must be a single line ending in one newline"
    )
    check_gate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
