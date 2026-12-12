#!/usr/bin/env python3
"""Loading Screen Tip entry: writes one tip line to /output/entry.txt."""
import os

LINE = (
    "Tip: Carrying every grocery bag in one trip grants +10 strength, "
    "right until your keys hide in the pocket under the heaviest bag."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
