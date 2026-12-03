#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — entry program.

The excuse is spoken by the clock itself: it rang, the owner hit it,
it rang again, the owner hit it harder — and then the clock gave up,
because even clocks have limits. The joke is the clock's dignity: it
did its job twice, got assaulted for it, and quit with a straight face.
The twist lands on the very last word, when the clock claims the same
right to limits that its owner claims every morning.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 100 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# The clock's own excuse: it rang twice, got hit twice, and quit.
# Spoken in the first person, in the clock's voice, with the punchline
# on the last word — a machine that has had enough of being smacked,
# and the smacking is the reason the owner slept in.
ENTRY_LINE = (
    "I rang. You hit me. I rang again. You hit me harder. "
    "I gave up — even clocks have limits."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: spoken by the clock, 1-100 characters."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 100, "entry must be 1-100 characters"
    # It must be the clock's own excuse: it rang, it was hit, it gave up.
    lowered = line.lower()
    assert "i rang" in lowered, "entry must be the clock speaking"
    assert "you hit me" in lowered, "entry must name being hit"
    assert "i gave up" in lowered, "entry must end on giving up"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # Checked twice over: as text (must equal the line) and as raw bytes
    # (must be the line's UTF-8 bytes and nothing else — no trailing
    # newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 100
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
