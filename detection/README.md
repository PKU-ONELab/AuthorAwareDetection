# Detection

`detect_cli.py` runs one detector over a CSV with paired `human_text` and `ai_text` columns and writes prediction scores back to CSV.

## Fastest discovery command

```bash
python detection/detect_cli.py --list-detectors
```

This command is dependency-light because detector implementations are imported lazily. Missing optional packages for one detector should not block listing or running another detector.

## Input and output schema

Input CSV:

```text
human_text,ai_text
"human-written text","machine-generated text"
```

Output CSV keeps the original columns and adds:

```text
human_prediction,ai_prediction
```

Scores are in `[0, 1]`: 0 means likely human-written, 1 means likely machine-generated.

## Run a detector

```bash
python detection/detect_cli.py \
  --model chatgpt-roberta \
  --data_path examples/detector_input.csv \
  --output_path outputs/detection/chatgpt-roberta_example.csv
```

For your own benchmark files, prepare the same two-column CSV and change `--data_path`.

## Supported detector names

| Name | Dependency level | Notes |
|---|---|---|
| `chatgpt-roberta` | lightweight Hugging Face detector | Downloads/loads the ChatGPT-RoBERTa detector from Hugging Face. |
| `gpt2-base` | local/Hugging Face weights | GPT-2 detector wrapper; can use `GPT2_DETECTOR_WEIGHTS_DIR`. |
| `gpt2-large` | local/Hugging Face weights | Larger GPT-2 detector wrapper; can use `GPT2_DETECTOR_WEIGHTS_DIR`. |
| `gltr` | `transformers` + `torch` | GLTR-style statistical detector. |
| `detectgpt` | heavy GPU/model setup | Perturbation-based detector; slower than classifier wrappers. |
| `fastdetectgpt` | heavy GPU/model setup | Fast-DetectGPT scoring wrapper with local reference statistics. |
| `fastdetectllm` | heavy GPU/model setup | Fast-DetectGPT wrapper using log-rank scoring. |
| `llmdet` | UniLM/tokenizer components | Requires upstream UniLM pieces; see `detection/models/llmdet/README.md`. |
| `radar` | model/checkpoint setup | RADAR detector wrapper. |
| `binoculars` | heavy GPU/model setup | Binoculars detector wrapper. |
| `gptzero` | API key | Requires `GPTZERO_API_KEY`. |
| `zerogpt` | API key | Requires `ZEROGPT_API_KEY`. |
| `originality_ai` | API key | Requires `ORIGINALITY_API_KEY`. |
| `winston_ai` | API key | Requires `WINSTON_API_KEY`. |

## Common failure modes

- Missing optional package: install the detector-specific dependency or choose a lighter detector.
- Missing commercial API key: export the required environment variable before running.
- Missing model/checkpoint: follow the wrapper README under `detection/models/<detector>/` and keep large weights outside git.
- Output directory does not exist: `detect_cli.py` creates parent directories automatically for `--output_path`.

## Adding a detector

To keep the repository usable like RAID-style detector benchmarks, new detectors should be small registered wrappers rather than one-off scripts.

1. Add the wrapper under `detection/models/<detector_name>/`.
2. Register the public name in `detection/detector.py`.
3. Keep heavy imports lazy so `--list-detectors` remains dependency-light.
4. Return scores in `[0, 1]`, with higher meaning more likely machine-generated.
5. Document API-key environment variables, checkpoint paths, or GPU assumptions here.
6. Update `THIRD_PARTY_NOTICES.md` when adapting upstream code.

## Third-party code and models

Some wrappers adapt upstream open-source detector implementations. See `THIRD_PARTY_NOTICES.md` for attribution and license notes. Model weights/checkpoints are not redistributed in this repository unless explicitly documented.
