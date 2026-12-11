#!/usr/bin/env python3
"""Write this dog's one-line Yelp review of living with its owner."""
import os
from pathlib import Path

LINE = (
    "★★★★☆ Dave buries nothing, yet guards the fridge like a fresh "
    "kill—opens it nine times a night just to stare, then eats cheese "
    "over the sink and drops me one shred. Our secret. Would den here again."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
