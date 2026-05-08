import argparse
from pathlib import Path

from detector import DETECTOR_INFO, available_detectors, get_detector, run_detection


def print_detector_table() -> None:
    print("Supported detectors:\n")
    for name in available_detectors():
        info = DETECTOR_INFO[name]
        print(f"- {name}: {info['dependency']} — {info['notes']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run an AI-text detector over paired human/AI text columns.")
    parser.add_argument("-m", "--model", type=str, help="Detector name. Use --list-detectors to inspect options.")
    parser.add_argument(
        "-d", "--data_path", type=str, help="CSV file with required columns: human_text, ai_text."
    )
    parser.add_argument(
        "-o", "--output_path", type=str, default="outputs/detection/predictions.csv", help="Output CSV path."
    )
    parser.add_argument("--list-detectors", action="store_true", help="Print supported detector names and exit.")
    args = parser.parse_args()

    if args.list_detectors:
        print_detector_table()
        raise SystemExit(0)

    if not args.model or not args.data_path:
        parser.error("--model and --data_path are required unless --list-detectors is used")

    print(f"Loading dataset with name {args.data_path}...")
    try:
        import pandas as pd
    except ImportError as error:
        raise SystemExit("pandas is required to run detector inference. Install with: pip install -r requirements.txt") from error

    df = pd.read_csv(args.data_path)

    print(f"Loading detector with name {args.model}...")
    detector = get_detector(args.model)

    print("Running detection...")
    results_csv = run_detection(detector.inference, df)

    print(f"Done! Writing predictions to output path: {args.output_path}")
    Path(args.output_path).parent.mkdir(parents=True, exist_ok=True)
    results_csv.to_csv(args.output_path, index=False)
