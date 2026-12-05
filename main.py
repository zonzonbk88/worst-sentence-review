"""The Worst Sentence in a Code Review — make.fun entry.

Writes the single chosen line to entry.txt.

Chosen device: first-person confession (playbook device 5). The line is a
reviewer admitting out loud that they approved a pull request last Tuesday
and still do not know what it does. It won the pairwise tournament 7/7:
it is the funniest of the 8 candidates, the most specific (a pull request,
a concrete day), it sounds exactly like something a person would say across
a desk, and the angle is fresh — a confession of the reviewer's own failure
rather than a complaint about the author's code. In the polish round the
"last Tuesday" variant beat the vaguer "last week" and no-day variants, and
the final line beat all 3 decent baselines in the round-1 stress test
("works on my machine", "who wrote this code? oh wait, it was me", and the
generic "add a comment" ask). The program self-checks the gate
(1-280 chars, non-whitespace) before writing, so a bad entry fails loudly.

Full log: ~/workspace/makefun/worst-sentence-review-candidates.md
"""

import os

ENTRY = "I approved this pull request last Tuesday and I still don't know what it does."


def main() -> None:
    # Gate self-check (competition gate: 1-280 chars, UTF-8, not only
    # whitespace). Fail loudly rather than write an entry that cannot win.
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        raise SystemExit(f"entry violates gate: {len(ENTRY)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
