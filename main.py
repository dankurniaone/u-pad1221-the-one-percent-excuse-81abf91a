"""The One Percent Excuse: the laptop's last line at 1% battery.

Writes one line to /output/entry.txt. The gate wants UTF-8 text of
1 to 200 characters, nothing but white space fails.
"""

import os

LINE = "I used my last 1% to autocorrect 'deadline' to 'dead line' in the report you are about to send."


def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} chars, outside the 1-200 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the line")
    print(LINE)


if __name__ == "__main__":
    main()
