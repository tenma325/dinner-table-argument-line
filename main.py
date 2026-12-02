"""The Dinner Table Argument Line - one steak opinion, served well-done.

This program carries my entry for the make.fun bounty 'The
Dinner Table Argument Line' (hamsyh), which asks for one plain
sentence, at most 180 characters and about 25 words, stating an
unpopular food opinion that could start an argument at dinner.

The opinion I chose defends the most mocked order at any table:
a well-done steak with ketchup on it. Every family has a self
appointed steak judge who treats that plate like a crime scene,
and every table has quietly watched the same judge happily eat
a burger, which is well-done beef with ketchup already on it.

That contradiction is the whole joke. If the flavours are fine
inside a bun, the crime cannot be the flavours; the crime is
only that the burger stopped pretending to be French, dropped
the accent, and asked for the bottle like everybody else does.

The line therefore calls the steak a burger that gave up the
act, because an argument starter has to be recognisable first
and defensible second, and this one dares the table to explain
why the bun was doing all of the moral work all along.

Revised for the final push: the ketchup had to stay named in
the opening breath, not implied later, because the argument at
a real table always starts with the bottle hitting the plate,
and a line that hides its most unpopular detail argues nothing.
"""

from pathlib import Path

ENTRY = (
    "Well-done steak with ketchup is not ruined, it is just a "
    "burger that finally stopped pretending to be French."
)


def dinner_argument_still_lands(text: str) -> bool:
    """Check the entry still starts the right dinner argument.

    The line only works as a single sentence with no line break,
    it has to name the mocked order plainly (well-done steak and
    its ketchup), keep the burger comparison that defends it, and
    finish on the French punchline it is handing back to the
    table's steak judge.
    """
    return (
        "\n" not in text
        and "Well-done steak with ketchup" in text
        and "burger" in text
        and text.endswith("French.")
        and len(text) <= 180
    )


def entry_character_count() -> int:
    """Length of the bare entry, the way the 180 character gate counts it."""
    return len(ENTRY)


def main() -> None:
    assert dinner_argument_still_lands(ENTRY), "entry must stay a dinner argument"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
