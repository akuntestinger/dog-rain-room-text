"""Write the dog's text to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "you walked into the rain room on purpose 8 minutes ago. "
    "i respect it. if you drown, i get the couch and the big blanket."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
