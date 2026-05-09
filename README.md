<div align="center">

# Who Writes What: Unveiling the Impact of Author Roles on AI-generated Text Detection [ACL 2025]

<p align="center">
  <a href="https://aclanthology.org/2025.acl-long.1292.pdf">
    <img src="https://img.shields.io/badge/Paper-ACL%202025-blue?style=for-the-badge&logo=adobeacrobatreader" alt="Paper">
  </a>
  <a href="https://huggingface.co/datasets/leejamesssss/AuthorAwareDetectionBench">
    <img src="https://img.shields.io/badge/Dataset-Hugging%20Face-yellow?style=for-the-badge" alt="Hugging Face Dataset">
  </a>
  <a href="https://github.com/leejamesss/AuthorAwareDetection/actions/workflows/smoke-test.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/leejamesss/AuthorAwareDetection/smoke-test.yml?label=smoke%20test&style=for-the-badge&logo=githubactions" alt="Smoke test">
  </a>
  <a href="https://github.com/leejamesss/AuthorAwareDetection/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/License-Apache--2.0-green?style=for-the-badge" alt="License">
  </a>
  <a href="https://github.com/leejamesss/AuthorAwareDetection">
    <img src="https://img.shields.io/badge/GitHub-Repo-black?style=for-the-badge&logo=github" alt="GitHub">
  </a>
</p>

<img src="assets/teaser.jpg" alt="AuthorAwareDetection teaser" style="width: 100%; height: auto; border-radius: 10px;" />

</div>

## Overview

**AuthorAwareDetection** is the official repository for the ACL 2025 paper [*Who Writes What: Unveiling the Impact of Author Roles on AI-generated Text Detection*](https://aclanthology.org/2025.acl-long.1292.pdf).

The benchmark studies how author-role attributes affect AI-text detector behavior. It pairs human-written ICNALE essays with AI-generated texts from 12 LLMs under matched author profiles, covering attributes such as gender, CEFR proficiency, academic field, and language environment.

## What is included

| Part | Location | Notes |
|---|---|---|
| AI-generated benchmark data | [Hugging Face](https://huggingface.co/datasets/leejamesssss/AuthorAwareDetectionBench) | Public generated data. |
| Human metadata / author-role codes | `data/` | Metadata and role dictionaries. |
| Generation code | `generation/` | Author-aware prompt construction and generation helpers. |
| Detector wrappers | `detection/` | Local/API detector entry points. |
| Evaluation and analysis | `evaluation/`, `analysis/` | Metrics, aggregation, and subgroup statistics. |

Original ICNALE human texts are not redistributed; download them separately under ICNALE terms for full reconstruction. Model checkpoints and API keys are not included.

## Quick start

This works immediately after cloning. It uses only the Python standard library and checks that the repository layout and detector input/output format are intact.

```bash
git clone https://github.com/leejamesss/AuthorAwareDetection.git
cd AuthorAwareDetection
make quickstart
```

Expected result:

```text
AuthorAwareDetection quickstart OK
- Read example input: examples/detector_input.csv
- Wrote demo output: outputs/quickstart/demo_predictions.csv
```

The quickstart output is only a format demo, not a real detector score.

For the actual code path:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
make smoke-test
python detection/detect_cli.py --list-detectors
```

## Reproduction paths

| Goal | Command / entry point | Requires external data? | Requires model/API setup? |
|---|---|---:|---:|
| Inspect repo + I/O format | `make quickstart` | No | No |
| Run release sanity checks | `make smoke-test` | No | No |
| Load AI-generated data only | `datasets.load_dataset(...)` | No | No |
| Rebuild full Human + AI benchmark | `data/scripts/merge_data.py` | ICNALE + HF AI JSONL | No |
| Run detector inference | `detection/detect_cli.py` | Prepared CSV | Depends on detector |
| Compute evaluation / analysis | `evaluation/`, `analysis/` | Local predictions | Optional RAID package |

A new user should start with [`docs/GETTING_STARTED.md`](docs/GETTING_STARTED.md). Full data and reproduction details are in [`docs/DATA.md`](docs/DATA.md) and [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md).

## Data access

### AI-generated data only

```python
from datasets import load_dataset

dataset = load_dataset("leejamesssss/AuthorAwareDetectionBench", split="train")
```

The raw JSONL file is also available from Hugging Face:

```bash
mkdir -p data/generator
curl -L \
  https://huggingface.co/datasets/leejamesssss/AuthorAwareDetectionBench/resolve/main/ai_generated_dataset.jsonl \
  -o data/generator/ai_generated_dataset.jsonl
```

### Full benchmark reconstruction

The full benchmark requires the ICNALE Written English Corpus, which cannot be redistributed here.

1. Download the ICNALE Written Essays v2.6 module from the [official ICNALE website](http://language.sakura.ne.jp/icnale/download.html).
2. Locate the `WE_0_Unclassified_Unmerged` folder.
3. Download `ai_generated_dataset.jsonl` from the Hugging Face dataset.
4. Merge the locally downloaded human texts with the released AI data:

```bash
python data/scripts/merge_data.py \
  --human_input_dir /path/to/ICNALE_WE_2.6/WE_0_Unclassified_Unmerged \
  --metadata_file data/metadata/human_metadata.csv \
  --ai_file data/generator/ai_generated_dataset.jsonl \
  --output data/authoraware_benchmark.jsonl
```

Keep reconstructed human text and merged benchmark files out of git. They are ignored by default.

## Running detectors

Detector input is a CSV with paired columns:

```csv
human_text,ai_text
"human-written text","machine-generated text"
```

List available detector names:

```bash
python detection/detect_cli.py --list-detectors
```

Run one detector:

```bash
python detection/detect_cli.py \
  --model chatgpt-roberta \
  --data_path examples/detector_input.csv \
  --output_path outputs/detection/chatgpt-roberta_example.csv
```

Detector outputs add:

```text
human_prediction, ai_prediction
```

Scores are in `[0, 1]`, where higher means more likely machine-generated. Some detectors need additional setup: API-key detectors require environment variables such as `GPTZERO_API_KEY`, and heavier detectors such as DetectGPT / Fast-DetectGPT / Binoculars need local model or GPU setup. See [`detection/README.md`](detection/README.md).

### Adding a custom detector

Register the detector name in `detection/detector.py`, keep optional imports lazy, and preserve the shared CSV contract. See [`detection/README.md`](detection/README.md) for the checklist.

## Repository layout

```text
generation/        author-aware prompt construction and AI-text generation
preprocessing/     ICNALE/person-feature preprocessing helpers
data/              released metadata, author-role dictionaries, merge script
detection/         detector CLI and detector wrappers
evaluation/        evaluation helpers
analysis/          aggregation, subgroup statistics, hypothesis tests
examples/          tiny schema-only files for quickstart/smoke tests
docs/              getting-started, data, and reproducibility notes
scripts/           quickstart and release-hygiene helpers
```

See [`MANIFEST.md`](MANIFEST.md) for the full file inventory.

## License

Code in this repository is licensed under **Apache-2.0**, consistent with [`LICENSE`](LICENSE). The released AI text and metadata are licensed under **CC BY-NC 4.0**. Original ICNALE human-authored texts are governed by the [ICNALE Terms of Use](http://language.sakura.ne.jp/icnale/) and must be obtained separately.

## Citation

If this benchmark, code, or detector-output analysis helps your work, please cite:

```bibtex
@inproceedings{li-wan-2025-writes,
    title = "Who Writes What: Unveiling the Impact of Author Roles on {AI}-generated Text Detection",
    author = "Li, Jiatao  and
      Wan, Xiaojun",
    editor = "Che, Wanxiang  and
      Nabende, Joyce  and
      Shutova, Ekaterina  and
      Pilehvar, Mohammad Taher",
    booktitle = "Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)",
    month = jul,
    year = "2025",
    address = "Vienna, Austria",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2025.acl-long.1292/",
    doi = "10.18653/v1/2025.acl-long.1292",
    pages = "26620--26658",
    ISBN = "979-8-89176-251-0"
}
```

Copy-paste citation files are also provided in [`CITATION.bib`](CITATION.bib) and [`CITATION.cff`](CITATION.cff). Please also credit ICNALE when using reconstructed human-text data. If you use the RAID evaluation interface or RAID-referenced detector implementations in this release, also cite RAID; see [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
