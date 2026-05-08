# Getting started

This is the shortest path for a new user who wants to inspect or run the released code.

## 1. Install core dependencies

```bash
git clone https://github.com/leejamesss/AuthorAwareDetection.git
cd AuthorAwareDetection
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install optional heavyweight dependencies only when needed:

```bash
pip install -r requirements-optional.txt
```

## 2. Run release smoke checks

```bash
make smoke-test
```

The smoke test checks Python syntax, shell-script syntax, example schemas, and common public-release hygiene issues. It does not download models or run detector inference.

## 3. Inspect the example input schemas

```bash
cat examples/detector_input.csv
cat examples/baseline_input.json
```

## 4. Run a detector on your own prepared CSV

Prepare a CSV with two columns: `human_text` and `ai_text`.

```bash
python detection/detect_cli.py \
  --model chatgpt-roberta \
  --data_path path/to/your_input.csv \
  --output_path outputs/detection/chatgpt-roberta_predictions.csv
```

## 5. Reproduce the full benchmark

Original ICNALE human texts are not redistributed. See `docs/DATA.md` and `data/README.md` for the required local data layout and merge command.
