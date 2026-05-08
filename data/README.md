# Data

This repository does not redistribute original ICNALE human-written essays. To reproduce the full benchmark, download ICNALE separately and keep it outside git.

## Included files

- `metadata/human_metadata.csv`: public metadata used to align author attributes.
- `author_roles/`: derived role-code dictionaries used by the generation scripts.
- `scripts/merge_data.py`: merges local ICNALE texts with the released AI-generated samples.

## Expected local layout for reproduction

```text
data/
  metadata/human_metadata.csv
  scripts/merge_data.py
  raw_data/                         # ignored by git; local ICNALE files
  generator/                        # ignored by git; generated AI JSON files
  detector/                         # ignored by git; external baseline training JSONL files
  human/                            # ignored by git; reconstructed human JSON files
  predict/                          # ignored by git; detector input CSV files
  processed/                        # ignored by git; intermediate merged files
```

Example merge command:

```bash
python data/scripts/merge_data.py \
  --human_input_dir /path/to/ICNALE_WE_2.6/WE_0_Unclassified_Unmerged \
  --metadata_file data/metadata/human_metadata.csv \
  --ai_file /path/to/ai_generated_dataset.jsonl \
  --output data/authoraware_benchmark.jsonl
```

Generated outputs under `data/raw_data/`, `data/human/`, `data/generator/`, `data/detector/`, `data/predict/`, `data/processed/`, and `outputs/` are intentionally ignored.
