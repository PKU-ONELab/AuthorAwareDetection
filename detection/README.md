# Detection

`detect_cli.py` runs a detector over a CSV with `human_text` and `ai_text` columns.

```bash
python detection/detect_cli.py \
  --model chatgpt-roberta \
  --data_path data/predict/example.csv \
  --output_path outputs/detection/chatgpt-roberta_example.csv
```

Available detector names are defined in `detector.py`. Some wrappers require local checkpoints, heavyweight dependencies, or API keys; see each subdirectory under `models/`.
