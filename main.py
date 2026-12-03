"""One-star review of Earth by a disappointed alien tourist."""

import os

REVIEW = (
    "At dinner, staff set my birthday cake alight, sang at me until I blew "
    "out the flames, then applauded my breath. One star; on Earth, arson "
    "is how they say congratulations."
)


def main() -> None:
    # The gate reads exactly this file: UTF-8, 1-250 characters, two sentences.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
