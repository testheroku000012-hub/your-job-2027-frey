"""Your Job in 2027: The Sharpest Line.

A deterministic program that writes one sharp line about what AI does
to the author's job by 2027 to /output/entry.txt.

The line (118 characters, one sentence): the job is the last human
signature on agent-written code — read the diff, approve the build
that works, take the blame when it ships broken. Prediction, not
doom talk: the writing is automated, the judgment and the blame stay human.
"""

import os
import sys

# One sentence, one beat: the approver's job survives, the writing does not.
ENTRY_TEXT = (
    "By 2027 my job is reading diffs agents wrote, approving the one "
    "that works, and taking the blame when it ships broken."
)


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    if not 1 <= len(ENTRY_TEXT) <= 140:
        print(f"entry text is {len(ENTRY_TEXT)} chars, must be 1-140",
              file=sys.stderr)
        return 1
    if not ENTRY_TEXT.strip():
        print("entry text is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
