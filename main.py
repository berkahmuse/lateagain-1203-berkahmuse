"""Write the one-line late-for-work excuse for the make.fun entry."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: I treated my departure as a soft launch, "
    "took feedback from the sofa, and it voted to extend the pilot "
    "by 40 minutes."
)


def main() -> None:
    # Gate: one UTF-8 line, 1-159 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 159 and ENTRY.strip() and "\n" not in ENTRY
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == ENTRY


if __name__ == "__main__":
    main()
