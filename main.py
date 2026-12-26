"""Last words from a phone clinging to one percent battery."""

import os

ENTRY = (
    "At 1%, my last words: tell my charger I loved him, tell my 47 open "
    "tabs I never read them, and don't let autocorrect write my obituary."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
