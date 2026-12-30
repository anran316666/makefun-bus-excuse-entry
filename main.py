"""One-sentence excuse, spoken by the bus itself."""

import os
from pathlib import Path

SENTENCE = (
    "I did see you sprinting in my side mirror, one shoe untied, but with forty passengers "
    "aboard, the light turning green, and a timetable that docks me "
    "for every late minute, stopping would have meant explaining "
    "myself to everyone already on board."
)


def main() -> None:
    print(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        dest = Path(out_dir) / "entry.txt"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
