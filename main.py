"""Cat's Out-of-Office: the auto-reply a cat leaves while its human vacations.

Deterministic, standard library only. Writes exactly one line (1-200
characters, UTF-8) to /output/entry.txt, or to $ENTRY_OUTPUT when set
(for local testing).
"""

import os
from pathlib import Path

LINE = (
    "My human is on vacation, so I'm handling their inbox the way I handle "
    "my name: hearing every email perfectly and doing absolutely nothing."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
