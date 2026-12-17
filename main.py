"""Write the umbrella's one-line excuse to the entry file."""

import os
from pathlib import Path

EXCUSE = (
    "You never wrote your name on my wrist strap, so lost-and-found "
    "numbered me, shelved me, and adopted me out to someone who "
    "checks the forecast."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 280 or "\n" in EXCUSE:
        raise ValueError("excuse must be one line of at most 280 characters")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
