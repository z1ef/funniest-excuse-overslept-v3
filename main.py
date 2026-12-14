#!/usr/bin/env python3
"""Entry for make.fun bounty u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.

program/v1 file channel: writes the one-line oversleeping excuse to
/output/entry.txt as UTF-8. Deterministic, standard library only, no
network, no stdin/stdout use, and never touches /output itself.
"""

LINE = (
    "Sorry, Mr. Park: at 7:03 I told my alarm 'I quit,' it emailed you "
    "my resignation, and at 9:47 your 'Accepted' woke me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Read-back validation: confirm the file on disk holds exactly the
    # intended line, so a truncated or mangled write fails loudly here
    # instead of reaching the gate as a silent invalid entry.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
