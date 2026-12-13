"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes one line to /output/entry.txt: a single exact Bitcoin USD price
for next Friday (18 December 2026) and the single reason behind it.

The call: $50,840. Spot was about $47,600 on 12 December; that Friday
morning roughly $1.5B of Deribit BTC options expire with max pain at
$52,000, so dealer hedging pulls spot up toward the strike without
fully pinning it there (spot ETFs still saw a $197.2M outflow on
11 December). Deterministic, no network, no dependencies.
"""

import os

ENTRY = (
    "Bitcoin ends Friday, Dec 18 at $50,840: dealer hedging into that "
    "morning's $1.5B Deribit expiry pulls spot up from $47,600 toward "
    "$52,000 max pain."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
