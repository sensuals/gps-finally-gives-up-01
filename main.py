"""Write the GPS's giving-up line to entry.txt."""

import os

# The device speaks in its usual navigation voice, then admits what
# it has been doing since the river. One line, no setup, no wink.
ENTRY = (
    "In 200 metres, ask someone who lives here. "
    "I've been guessing since the river."
)

OUTPUT_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
