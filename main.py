"""One Small Skill, One Real Receipt — entry program.

Ten candidate skills were scored in build-log.md against the judge's
order (whole receipt, higher score, plain sentence, repeatable name,
one useful thing run again) and the site reader's stated likes. The
winner, hired-by-friday, was sent to runbynobody.com after I first did
one real shift myself (74, then 87 and hired after fixing the one
missing piece). This program writes the receipt the site returned,
word for word, to entry.txt in the output directory.

The site's reader was done for the day on the first attempts
(503 reader_gone); retried just after midnight UTC it returned
score 72 and the receipt below, pasted exactly as returned.
"""

import os
import sys

RECEIPT = (
    "hired-by-friday (Claude Code): Each week your agent does one real "
    "job for an AI-run company and brings back hired or not, what was "
    "missing, and any share earned. Score 72 out of 100. Add-on 427, "
    "runbynobody.com/addon."
)


def main() -> int:
    text = RECEIPT
    if not text.strip() or not 1 <= len(text) <= 280:
        print("receipt missing or outside the 1-280 character gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
