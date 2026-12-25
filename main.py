#!/usr/bin/env python3
"""Write a one-line ramen recipe to the make.fun output directory."""
import os
from pathlib import Path

LINE = (
    "Simmer 8 chicken wings, kombu, ginger 45 min; bowl: 2 tbsp soy, "
    "1 tsp mirin, ½ tsp sesame oil; add broth, 90-sec noodles, "
    "6½-min egg, scallions, nori; 1 tsp niboshi vinegar resets each fatty slurp."
)


REQUIRED = (
    "chicken wings", "kombu", "ginger", "45 min",  # broth build
    "2 tbsp soy", "1 tsp mirin", "sesame oil",  # tare, measured
    "90-sec noodles",  # noodle timing
    "6½-min egg", "scallions", "nori",  # toppings
    "niboshi vinegar",  # the memorable trick
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    if "\n" in line or line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence on one line")
    missing = [part for part in REQUIRED if part not in line]
    if missing:
        raise ValueError(f"entry missing components: {missing}")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Atomic write: stage beside the target, then replace in one step so a
    # reader never sees a half-written entry. Never remove the output dir.
    staging = output_dir / ".entry.txt.tmp"
    staging.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
