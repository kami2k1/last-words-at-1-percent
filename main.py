#!/usr/bin/env python3
"""Last Words at 1 Percent.

The phone's final line, written to /output/entry.txt for the judge.

The joke: the phone has spent its life watching its owner lie about being
"5 minutes away" from the couch, and dies calling it out - with receipts,
saving the accusation for its very last words.
"""
import os

LINE = "You typed 'I'm 5 minutes away' from this couch 412 times. I kept the receipts. Goodbye, liar."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
