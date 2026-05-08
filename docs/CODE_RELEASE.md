# Code release guide

This release separates public source code from local experiment artifacts. Large checkpoints, cached predictions, trained classical-model `.pkl` files, raw ICNALE texts, and server-specific paths are intentionally omitted.

## Layout

```text
generation/                prompt construction, author-role prompt templates, and vLLM generation scripts
detection/                 detector CLI and detector wrappers
baselines/classical_ml/  classical ML baselines
evaluation/                evaluation CLI
analysis/                  aggregation, statistics, and hypothesis tests
preprocessing/             ICNALE/person-feature preprocessing helper
data/                      public metadata and merge script only
outputs/                   generated outputs; ignored by git
```

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# Optional, only for vLLM generation / external evaluation wrappers:
# pip install -r requirements-optional.txt
```

Some detector wrappers require optional heavyweight dependencies or external checkpoints. API detectors require environment variables:

```bash
export GPTZERO_API_KEY=...
export ZEROGPT_API_KEY=...
export ORIGINALITY_API_KEY=...
export WINSTON_API_KEY=...
```

## Typical commands

Run generation for one model/task:

```bash
python generation/gen.py \
  --model_name Qwen2.5-7B-Instruct \
  --task_name PTJ \
  --output_path data/generator/Qwen2.5-7B-Instruct_PTJ.json
```

Run one detector on a prepared CSV with `human_text` and `ai_text` columns:

```bash
python detection/detect_cli.py \
  --model chatgpt-roberta \
  --data_path data/predict/Qwen2.5-7B-Instruct.csv \
  --output_path outputs/detection/chatgpt-roberta_predictions_Qwen2.5-7B-Instruct.csv
```

Run evaluation:

```bash
python evaluation/evaluate_cli.py \
  --data_path data/predict/Qwen2.5-7B-Instruct.csv \
  --results_path outputs/detection/chatgpt-roberta_predictions_Qwen2.5-7B-Instruct.csv \
  --output_path outputs/evaluation/chatgpt-roberta_Qwen2.5-7B-Instruct.json
```

Run syntax smoke test:

```bash
python -m compileall -q generation detection baselines analysis evaluation preprocessing
```

## Tiny examples

Schema-only example inputs are included under `examples/`:

- `examples/detector_input.csv`: paired `human_text` / `ai_text` columns for detector CLI shape checks.
- `examples/baseline_input.json`: JSON list of texts for the simple baseline prediction interface.

These examples are intentionally tiny and are not benchmark data.

## Notes

- `generation/lm.py` maps experiment model nicknames to HuggingFace IDs. Override any entry with `MODEL_PATH_<model_name>` if you keep checkpoints locally.
- GPT-2 detector weights are downloaded by `detection/models/gpt2_detector/gpt2_detector.py` when missing, or can be supplied with `GPT2_DETECTOR_WEIGHTS_DIR`.
- LLMDet depends on upstream UniLM/tokenizer components; see `detection/models/llmdet/README.md`.
- Reused detector implementations and external project notices are summarized in `../THIRD_PARTY_NOTICES.md`.
