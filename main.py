#!/usr/bin/env python3
"""Writes one line (<=160 chars): a Wi-Fi router's excuse for dropping a call."""

import os

# Revised: drop the apology (routers are never sorry), front-load the DHCP
# lease as the deadpan cause, and land the quoted punchline last.
LINE = (
    "Your DHCP lease expired at 9:14, Dave, and I renewed the printer first "
    "— it has waited since 2019 and never once asked me to 'circle back.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
