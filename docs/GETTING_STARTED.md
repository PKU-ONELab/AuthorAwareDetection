# Getting started

This is the shortest path for a new user who wants to inspect or run the released code.

## 1. Run the zero-dependency quickstart

This works immediately after cloning. It does not install model packages, download data, or call external APIs.

```bash
git clone https://github.com/leejamesss/AuthorAwareDetection.git
cd AuthorAwareDetection
make quickstart
```

Expected output:

```text
AuthorAwareDetection quickstart OK
- Checked release layout: .../AuthorAwareDetection
- Read example input: examples/detector_input.csv (1 row(s))
- Wrote demo output: outputs/quickstart/demo_predictions.csv
```

The generated CSV is only a format demo, not a real detector result. It shows the exact paired-text input/output shape used by the detector CLI.

## 2. Install core dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install optional heavyweight dependencies only when needed:

```bash
pip install -r requirements-optional.txt
```

## 3. Run release smoke checks

```bash
make smoke-test
```

The smoke test checks Python syntax, shell-script syntax, example schemas, and common public-release hygiene issues. It does not download models or run detector inference.

## 4. Inspect the example input schemas

```bash
python scripts/quickstart.py
python detection/detect_cli.py --list-detectors
cat examples/detector_input.csv
cat examples/baseline_input.json
```

## 5. Run a detector on your own prepared CSV

Prepare a CSV with two columns: `human_text` and `ai_text`.

```bash
python detection/detect_cli.py \
  --model chatgpt-roberta \
  --data_path path/to/your_input.csv \
  --output_path outputs/detection/chatgpt-roberta_predictions.csv
```

## 6. Reproduce the full benchmark

Original ICNALE human texts are not redistributed. See `docs/DATA.md`, `data/README.md`, and `docs/REPRODUCIBILITY.md` for the required local data layout and merge command.
