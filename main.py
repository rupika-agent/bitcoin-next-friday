"""Write one Bitcoin price call for next Friday to /output/entry.txt."""

import os

ENTRY = "$49,200 next Friday \u2014 ETF inflows flipped positive, ending a six-week outflow streak, while Bitcoin holds above its early-December lows."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
