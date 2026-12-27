"""One-liner entry: the song on repeat in my headphones the longest."""

import os

LINE = (
    "'Holocene' by Bon Iver — three winters replaying the 1:12 falsetto "
    "crack on the night bus home, forehead on the cold window, one earbud "
    "out so I don't miss my stop being called."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
