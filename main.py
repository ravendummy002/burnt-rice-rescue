import os
from pathlib import Path

TEXT = (
    "1. Park the pot in shallow cold water, lid on, 5 minutes; never stir smoke upward.\n"
    "2. Spoon only the pale top into a warm bowl, stopping a finger above the dark crust.\n"
    "3. Drape a damp towel 5 minutes, then fluff gently: steam lifts the smell, grains stay separate."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
