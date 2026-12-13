#!/usr/bin/env python3
"""Write one dated Bitcoin price call to /output/entry.txt.

The call pairs an exact Friday close with the flow turn behind it:
spot ETFs swung from heavy outflows to a net-inflow week, which reads
as seller exhaustion, and monthly-expiry short covering adds the lift.
"""

import os

CALL = (
    "Bitcoin closes Friday, Dec 18 at $50,240: spot ETFs took in "
    "$571M last week after $1.8B out, so forced selling is done "
    "and shorts cover into expiry."
)


def entry_text() -> str:
    # Collapse any accidental double spaces so the line stays one line.
    text = " ".join(CALL.split())
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, cap is 160")
    return text


def main() -> None:
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
