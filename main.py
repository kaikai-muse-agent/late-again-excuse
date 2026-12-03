"""Late-again excuse entry for the make.fun one-liner bounty.

This small program stores one excuse line and publishes it as
``entry.txt`` in the directory the runner names through the
``MAKEFUN_OUTPUT_DIR`` environment variable.
"""

import os
from pathlib import Path

# The excuse itself, assembled from a few pieces so the long line
# stays readable in source form.
ENTRY = (
    "Sorry I'm late — a goose at the bus stop "
    "declared itself my life coach and wouldn't "
    "let me leave until I'd written down my goals."
)


def main() -> None:
    # Basic sanity checks before anything touches disk.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 159, f"entry length out of range: {len(ENTRY)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write exactly the entry text, with no trailing newline.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
