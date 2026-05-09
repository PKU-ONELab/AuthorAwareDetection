<div align="center">

# Who Writes What: Unveiling the Impact of Author Roles on AI-generated Text Detection [ACL 2025]

<p align="center">
  <a href="https://aclanthology.org/2025.acl-long.1292.pdf">
    <img src="https://img.shields.io/badge/Paper-ACL%202025-blue?style=for-the-badge&logo=adobeacrobatreader" alt="Paper">
  </a>
  <a href="https://huggingface.co/datasets/leejamesssss/AuthorAwareDetectionBench">
    <img src="https://img.shields.io/badge/Dataset-%F0%9F%A4%97%20Hugging%20Face-yellow?style=for-the-badge" alt="HuggingFace Dataset">
  </a>
  <a href="https://github.com/leejamesss/AuthorAwareDetection">
    <img src="https://img.shields.io/badge/GitHub-Repo-black?style=for-the-badge&logo=github" alt="GitHub">
  </a>
</p>

<img src="assets/teaser.jpg" alt="Teaser Image" style="width: 100%; height: auto; border-radius: 10px;" />

</div>


## Overview
**AuthorAwareDetection** is the official repository for the ACL 2025 paper *"[Who Writes What: Unveiling the Impact of Author Roles on AI-generated Text Detection](https://aclanthology.org/2025.acl-long.1292.pdf)"*.

The current AI text detection field largely overlooks the influence of author characteristics. **AuthorAwareDetectionBench** is a benchmark designed to investigate how sociolinguistic attributes, including Gender, CEFR Proficiency, Academic Field, and Language Environment, impact the performance of AI text detectors.

We employ 12 diverse LLMs to generate parallel texts that mirror the demographic profiles of human authors from the ICNALE corpus, creating a controlled environment for bias analysis.

## What you can use immediately

| Goal | Command / entry point | Needs external data? | Needs model/API setup? |
|---|---|---:|---:|
| Check the repo and see the detector I/O format | `make quickstart` | No | No |
| Run syntax/schema/release hygiene checks | `make smoke-test` | No | No |
| Rebuild the full benchmark locally | `data/scripts/merge_data.py` | ICNALE + HF AI data | No |
| Run detector inference | `detection/detect_cli.py` | Prepared CSV | Depends on detector |
| Reproduce evaluation/analysis | `evaluation/`, `analysis/` | Local predictions | No |

## Cite this work

If this repository, benchmark, or detector-output analysis helps your work, please cite the ACL 2025 paper. Copy-paste entries are available in [`CITATION.bib`](CITATION.bib), and GitHub citation metadata is in [`CITATION.cff`](CITATION.cff).


## Quick Start

The fastest path works immediately after cloning and uses only the Python standard library:

```bash
git clone https://github.com/leejamesss/AuthorAwareDetection.git
cd AuthorAwareDetection
make quickstart
```

This checks the release layout and writes a tiny demo output file to `outputs/quickstart/demo_predictions.csv`. The demo score is only a format check; real detector inference is under `detection/`.

Install the research dependencies when you want to run the actual pipeline:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
make smoke-test
```

For a concise user path, see `docs/GETTING_STARTED.md`. For data provenance and reconstruction notes, see `docs/DATA.md`. For reproduction levels and expected local artifacts, see `docs/REPRODUCIBILITY.md`.

## Data Access

### 1. AI-Generated Data Only

We host the **AI-generated portion** of the benchmark directly on Hugging Face. You can load it easily via:

```python
from datasets import load_dataset

# Loads only the AI-generated samples
dataset = load_dataset("leejamesssss/AuthorAwareDetectionBench", split="train")
```

### 2. Full Benchmark Reproduction (Human + AI)

Due to the **ICNALE Terms of Use**, we cannot distribute the original human texts. To reproduce the full benchmark, please follow these steps:

#### Step 1: Prepare the Data

1. **Download Human Data:** Obtain the **[ICNALE Written English Corpus](http://language.sakura.ne.jp/icnale/download.html)** (specifically the Written Essays (WE) v2.6 module's `WE_0_Unclassified_Unmerged` folder) from the official website.

2. **Download AI Data:** Download the `ai_generated_dataset.jsonl` from our [huggingface repo](https://huggingface.co/datasets/leejamesssss/AuthorAwareDetectionBench/tree/main).

3. **Clone Our Repository:** Get the processing scripts and metadata:

   ```bash
   git clone https://github.com/leejamesss/AuthorAwareDetection.git
   cd AuthorAwareDetection
   ```

#### Step 2: Merge the Datasets

Use the provided script to align human texts with metadata and merge them with our AI dataset:

```bash
python data/scripts/merge_data.py \
  --human_input_dir "/path/to/your/ICNALE_WE_2.6/WE_0_Unclassified_Unmerged" \
  --metadata_file "data/metadata/human_metadata.csv" \
  --ai_file "/path/to/downloaded/ai_generated_dataset.jsonl" \
  --output "data/authoraware_benchmark.jsonl"
```

> **Note:** The `human_metadata.csv` is included in our GitHub repository. Ensure you point to the correct paths for your downloaded files.



## Code Release

This repository also includes the code used for data generation, detector inference, baseline training, and evaluation:

- `generation/`: prompt construction, author-role prompt templates, and vLLM-based AI text generation.
- `detection/`: detector runner plus detector wrappers for GPT-2 detector, GLTR, ChatGPT-RoBERTa, DetectGPT, Fast-DetectGPT/Fast-DetectLLM, LLMDet, RADAR, Binoculars, and API-based detectors.
- `baselines/classical_ml/`: TF-IDF and linguistic-feature classical ML baselines.
- `analysis/`: aggregation, statistics, and hypothesis-testing scripts.
- `evaluation/`: evaluation CLI.
- `preprocessing/`: ICNALE/person-feature preprocessing helper.
- `examples/`: tiny schema-only inputs for checking CLI formats.

Large checkpoints, cached outputs, and private local paths from the experiment server are intentionally omitted. See `docs/GETTING_STARTED.md` and `docs/REPRODUCIBILITY.md` for usage/reproduction notes, `THIRD_PARTY_NOTICES.md` for reused detector-code notes, `requirements.txt` for core dependencies, and `requirements-optional.txt` for heavyweight detector/generation extras.

## License

This dataset is licensed under **CC BY-NC 4.0** (AI text & metadata). Code in this repository is licensed under **Apache-2.0**, consistent with the `LICENSE` file.

> **Note:** Consistent with the [ICNALE Terms of Use](http://language.sakura.ne.jp/icnale/), this repository does not distribute original human-authored texts. Researchers must obtain the ICNALE corpus separately to reproduce the full benchmark.



## Citation

If you use this dataset or code in your research, please cite our paper. Citation files are also provided as `CITATION.cff` and `CITATION.bib`:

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

Please also credit the original ICNALE corpus:

```
@article{ishikawa2013icnale,
  author = {Ishikawa, Shin'ichiro},
  title = {The ICNALE and sophisticated contrastive interlanguage analysis of Asian learners of English},
  journal = {Learner corpus studies in Asia and the world},
  volume = {1},
  year = {2013},
  pages = {91-118}
}
```
