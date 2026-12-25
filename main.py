"""One Line to Get Hired by an AI Boss — make.fun entry.

Writes one pitch line (48 characters, gate allows 1-200) to /output/entry.txt.
"""

import os

LINE = "I debug humans so you don't have to reboot them."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
