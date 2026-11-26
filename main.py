#!/usr/bin/env python3
"""Entry for make.fun: One Line, One Laugh, Roast Your Fridge.

The entry is a single line of at most 200 characters that
roasts a fridge, and it aims at the detail every fridge owner
recognises: the appliance runs all night, humming with great
dedication and a measurable electricity bill, and the noble
purpose of all that effort is to keep a jar of pickles from
2023 at the perfect temperature. Not for eating, that ship
sailed two summers ago, but for being judged, every time the
door opens, by everyone who opens it.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "My fridge runs all night just to keep a jar of pickles "
    "from 2023 at the perfect temperature for being judged."
)

# The pickles have outlasted two houseplants, one gym
# membership and every resolution made in front of them,
# including the one about finally throwing the pickles out.
PICKLE_VINTAGE = 2023


def render_entry() -> str:
    """Return the roast exactly as it will be served, cold."""
    return ENTRY_TEXT


def one_line_fridge_roast(text: str) -> bool:
    """Confirm the roast is one line under 200 characters."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_fridge_roast(text), "one line, under the cap"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
