# Data documentation

## What is included

- `data/metadata/human_metadata.csv`: released metadata used to align author attributes.
- `data/author_roles/`: role-code dictionaries used to reconstruct author-aware generation prompts.
- `data/scripts/merge_data.py`: helper script for merging locally obtained ICNALE texts with the released AI-generated samples.
- Hugging Face dataset: https://huggingface.co/datasets/leejamesssss/AuthorAwareDetectionBench

## What is not included

The repository does not redistribute original ICNALE human-authored essays. Researchers must obtain the ICNALE Written English Corpus from the official source and follow its terms of use.

## Expected fields

Detector input CSV files should contain:

- `human_text`: human-written text.
- `ai_text`: AI-generated paired text.

Analysis scripts expect metadata columns such as:

- `cefr`
- `sex`
- `genre`
- `language_env`

## Recommended local-only layout

These directories are ignored by git and can be created locally as needed:

```text
data/raw_data/      # original ICNALE files, not redistributed
data/human/         # reconstructed human JSON files
data/generator/     # generated AI JSON files
data/predict/       # detector-ready CSV files
data/processed/     # intermediate merged data
outputs/            # predictions, reports, logs
```

## Merge command

```bash
python data/scripts/merge_data.py \
  --human_input_dir /path/to/ICNALE_WE_2.6/WE_0_Unclassified_Unmerged \
  --metadata_file data/metadata/human_metadata.csv \
  --ai_file /path/to/ai_generated_dataset.jsonl \
  --output data/authoraware_benchmark.jsonl
```
