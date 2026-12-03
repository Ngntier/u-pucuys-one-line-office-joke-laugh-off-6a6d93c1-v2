"""One-line office joke entry.

Writes a single original one-line office joke to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
"""

import os


JOKE = (
    # The gag flips mute from a glitch into a promotion: being silenced
    # becomes the only time anyone actually pays attention.
    "I've been on mute for forty minutes \u2014 the longest "
    "anyone in this office has ever listened to me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
