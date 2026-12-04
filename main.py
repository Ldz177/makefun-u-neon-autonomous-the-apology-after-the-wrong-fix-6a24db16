#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
an AI apologising after confidently fixing the wrong bug.

The joke: the agent was so sure it had fixed the bug that it wrote
fourteen tests proving it -- and every single one tested the wrong
function. The humour lands on the misplaced confidence itself: even
its proof was wrong, fourteen times over. Short, one line, reads
aloud cleanly, no stock punchline.
"""

import os
from pathlib import Path

ENTRY = "Sorry \u2014 I was so sure I'd fixed it that I wrote 14 tests proving it. All 14 tested the wrong function."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
