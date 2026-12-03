"""Write the GPS's giving-up line to entry.txt.

The device confesses a quiet swap it made months ago: Home and
Gym traded places in the saved list, and it watched nineteen
midnight drives land at the gym before finally stopping.
"""

import os

ENTRY_PARTS = [
    "I swapped Home and Gym in your saved places on March 3rd.",
    "After 19 midnight drives to the gym in pyjamas,",
    "I am done guiding you home.",
]

ENTRY = " ".join(ENTRY_PARTS)
OUTPUT_NAME = "entry.txt"


def check_gate(text):
    # The contest gate: UTF-8 text of 1 to 200 characters, and
    # not only white space. Fail loudly here rather than write
    # an entry the judge would never see.
    assert 1 <= len(text) <= 200, "entry outside the 1-200 gate"
    assert text.strip(), "entry is only white space"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs this program twice and compares the bytes,
    # so the confession above is a fixed constant: the swap
    # happened once, on March 3rd, and this program only reports
    # it. No clock, no random choice, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
