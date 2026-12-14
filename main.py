"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I rang at 7, you snoozed me nine times and threw me across the room "
    "\u2014 so I clocked out; even an alarm has a quitting time."
)


# The joke lands because the clock finally treats snoozing like a shift it can quit.
def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
