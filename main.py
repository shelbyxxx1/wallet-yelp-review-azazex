"""Write a weary wallet's affectionate one-line spending review.

The review is 153 characters, excluding its terminating newline.
"""

import os


LINE = (
    "Two stars. I'm shedding stitches paying $7.99 a month for your sourdough app. "
    "The starter died in March. Love you, kid; that's child support for a ghost."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
