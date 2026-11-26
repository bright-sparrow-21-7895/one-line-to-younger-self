"""Write one line to send back to a younger self.

The entry is a single line of 92 characters, inside the 200 limit:
one sentence, no explanation, no context, addressed to the
younger self and drawn from a life actually lived.
"""

import os

ENTRY = (
    "The safe job ends at 32 anyway \u2014 stop renting your thirties "
    "to a chair that was never yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
