"""Write the GPS's giving-up line to entry.txt."""

import os

# The device gives its usual instruction, then reveals the
# instruction was never for this driver. It has switched to the
# car behind, and it prefers them.
ENTRY = (
    "Turn left in 50 metres. "
    "That was for the car behind us. I like them better."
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
