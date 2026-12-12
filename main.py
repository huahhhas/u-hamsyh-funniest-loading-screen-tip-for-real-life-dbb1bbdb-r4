#!/usr/bin/env python3
"""Write the loading-screen tip entry to the output path."""

import os

TIP_PARTS = (
    "Tip: Carrying every grocery bag in one trip",
    "grants +10 strength, right until your keys hide",
    "in the pocket under the heaviest bag.",
)


def build_tip() -> str:
    """Assemble the single-sentence tip from its parts."""
    return " ".join(TIP_PARTS)


def write_entry(text: str, out: str) -> None:
    """Write text as UTF-8 with no trailing newline, creating dirs."""
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    write_entry(build_tip(), out)


if __name__ == "__main__":
    main()
