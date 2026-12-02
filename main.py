"""Write the one-line late-for-work excuse for the make.fun entry."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: I treated my departure as a soft launch, "
    "took feedback from the sofa, and it voted to extend the pilot "
    "by 40 minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
