"""Write the one-line session-expired notice to /output/entry.txt."""

import os

LINE = (
    "Your session has expired. Please log in again. "
    "Boss: 1 HP. Last save: three hours ago. "
    "He'll wait — fully healed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
