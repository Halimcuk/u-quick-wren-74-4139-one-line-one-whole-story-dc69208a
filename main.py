"""Write one line holding a complete tiny story to entry.txt.

One line, one whole story: a character, a turn, and an ending that lands.
"""

import os
from pathlib import Path

LINE = (
    # The turn: the plant grows. The ending: he talks to the empty
    # chair, and her being right about the light is what keeps him watering.
    "I still water the plant she left by the window, and this morning "
    "it grew a new leaf, so I told the empty chair she was right "
    "about the light after all."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
