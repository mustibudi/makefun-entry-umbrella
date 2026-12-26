#!/usr/bin/env python3
"""Write the umbrella's excuse to /output/entry.txt."""

import os

EXCUSE = (
    "You bought me for $4.99 in 2019 and ignored every wobble since; "
    "the 8:12 gust didn't break me — your job interview just gave me "
    "an audience."
)


def main() -> None:
    assert len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    assert EXCUSE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
