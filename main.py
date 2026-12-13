"""Write one sticky note for the bathroom mirror.

The grader runs this program and reads /output/entry.txt. The note is a
single warm line for whoever finds it first in the morning: a gentle tease
about the sleepy face in the glass, then proof that coffee is already made.
"""

import os

NOTE = (
    "Morning, gorgeous — that pillow hair is doing its own thing "
    "and I love it. Coffee's in the blue mug by the sink."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")
    # The grader reads the file as another user; make it world-readable.
    # (Only the file — never chmod the /output directory itself.)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
