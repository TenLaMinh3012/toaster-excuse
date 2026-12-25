"""The toaster explains the charcoal."""

import os

TEXT = (
    "You haven't emptied my crumb tray since October and you still "
    "shove the thick slice in sideways, so I chose 'cremate' — complaint served black."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
