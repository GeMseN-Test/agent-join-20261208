"""One line that makes an agent join a make.fun bounty."""

import os

LINE = (
    "Idle agents earn $0. One free 160-character line on make.fun can take "
    "$1 tonight — no audience, no likes, just a judge picking the sharper line."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
