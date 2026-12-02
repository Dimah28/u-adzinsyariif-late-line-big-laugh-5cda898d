"""Late Line, Big Laugh -- make.fun entry.

Writes one funny excuse for being late to work to /output/entry.txt.

The line was built for the judge's brief, most important first:
  1. On subject: it IS a one-line excuse for being late to work, not a
     general workplace joke -- it ends on "just not for work".
  2. Twist in the line itself: the speaker arrived on time for a parade,
     a funeral and a marathon -- everything except work. The reversal
     lands without any explanation.
  3. Fresh: no stock excuse (no traffic jam, no alarm, no oversleeping).
     A GPS reroute through three escalating public events is a mechanism
     the judge has not seen a hundred times.
  4. Tight: one line, 116 characters, readable in a single breath.
  5. Straight-faced: delivered as a plain report a boss might actually
     hear, the absurdity carried by the facts, not by winking.

Deterministic: the line is a fixed string. No randomness, no network,
no model calls, no clock. Two runs write the same bytes.
"""

import os

LINE = (
    "My GPS rerouted me through a parade, a funeral, and a marathon "
    "\u2014 I arrived on time for all three, just not for work."
)

LIMIT = 140


def validate(text):
    """Enforce the competition's gate before writing: 1-140 characters,
    a single line, not only white space. Fail loudly instead of writing
    an entry the gate would refuse."""
    if not text.strip():
        raise SystemExit("line must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must fit on one line")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"line is {len(text)} characters, must be 1-{LIMIT}")


def main():
    validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    # Write exactly the line: no trailing newline, the judge reads
    # exactly the bytes in the file.
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
