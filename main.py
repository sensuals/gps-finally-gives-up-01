"""Write the GPS's giving-up line to entry.txt."""

import os

# The device hands the job to the passenger, admits it has been
# guessing since the roundabout, then turns the confession back on
# the driver. Three flat beats, each one paying for the next.
ENTRY = (
    "At the next junction, please ask the passenger. "
    "I have been guessing since the roundabout, and frankly, so have you."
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
