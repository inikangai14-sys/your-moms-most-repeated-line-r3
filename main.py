"""Your Mom's Most Repeated Line — entry program.

Writes one line (the sentence my mom repeats most often) to
/output/entry.txt. Standard library only; no input files are read.
The text is written with no trailing newline, exactly as submitted.

Design notes (why this line, vs the R2 entry that fell to 1480/3002):
- One exact recurring moment, not a generic caring-mom line: the
  leaving-the-house checklist, recited out loud every single time.
- Three NAMED objects (keys, wallet, phone) instead of vague pronouns;
  the child must say the list back, which is the ritual itself.
- One closing phrase with a second meaning: "that's how you'll know
  I'm still with you" — the line outlives her, because the child will
  one day say it to their own kid and hear her in it.
- No phone-call-home frame (saturated), no second beat diluting the
  moment, no universal claim, no leading negation.
"""

import os

ENTRY = (
    "Keys, wallet, phone \u2014 say it back to me: keys, wallet, phone. "
    "One day you'll say it to yours, and that's how you'll know "
    "I'm still with you."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
