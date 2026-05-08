#!/usr/bin/env python3
"""Zero-dependency quickstart for the public release.

This script is intentionally small and uses only the Python standard library. It
lets a new user verify the repository layout and see the expected detector-output
CSV shape immediately after cloning, before installing heavyweight model
packages or downloading external data.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

REQUIRED_PATHS = [
    "README.md",
    "THIRD_PARTY_NOTICES.md",
    "docs/GETTING_STARTED.md",
    "docs/DATA.md",
    "docs/REPRODUCIBILITY.md",
    "examples/detector_input.csv",
    "data/scripts/merge_data.py",
    "detection/detect_cli.py",
    "evaluation/evaluate_cli.py",
]


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def check_layout(root: Path) -> None:
    missing = [path for path in REQUIRED_PATHS if not (root / path).exists()]
    if missing:
        raise SystemExit("Missing expected release files:\n" + "\n".join(f"  - {path}" for path in missing))


def load_example_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"human_text", "ai_text"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"{path} is missing required columns: {sorted(missing)}")
        rows = list(reader)
    if not rows:
        raise SystemExit(f"{path} has a header but no rows")
    return rows


def demo_score(text: str) -> float:
    """Tiny deterministic score for demonstrating output format only.

    This is not a research detector. Real detector inference lives in
    detection/detect_cli.py and detection/models/.
    """

    words = [token for token in text.split() if token]
    if not words:
        return 0.0
    avg_word_len = sum(len(token.strip('.,;:!?"\'')) for token in words) / len(words)
    score = min(0.95, max(0.05, (avg_word_len - 3.0) / 8.0))
    return round(score, 4)


def write_demo_predictions(rows: list[dict[str, str]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) + ["human_prediction", "ai_prediction", "note"]
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            out = dict(row)
            out["human_prediction"] = demo_score(row["human_text"])
            out["ai_prediction"] = demo_score(row["ai_text"])
            out["note"] = "format demo only; run detection/detect_cli.py for real detectors"
            writer.writerow(out)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the zero-dependency AuthorAwareDetection quickstart.")
    parser.add_argument(
        "--output",
        default="outputs/quickstart/demo_predictions.csv",
        help="Where to write the demo detector-output CSV.",
    )
    args = parser.parse_args()

    root = repo_root()
    check_layout(root)
    rows = load_example_rows(root / "examples/detector_input.csv")
    output_path = root / args.output
    write_demo_predictions(rows, output_path)

    print("AuthorAwareDetection quickstart OK")
    print(f"- Checked release layout: {root}")
    print(f"- Read example input: examples/detector_input.csv ({len(rows)} row(s))")
    print(f"- Wrote demo output: {output_path.relative_to(root)}")
    print("\nNext commands:")
    print("  make smoke-test")
    print("  python detection/detect_cli.py --list-detectors")
    print("  python detection/detect_cli.py --model chatgpt-roberta --data_path examples/detector_input.csv --output_path outputs/detection/chatgpt-roberta_predictions.csv")
    print("\nFull reproduction path: docs/REPRODUCIBILITY.md")


if __name__ == "__main__":
    main()
