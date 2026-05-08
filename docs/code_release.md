# Code release structure

This release keeps generated/result artifacts out of git and includes the runnable code needed to reproduce the AuthorAwareDetection pipeline.

- `generation/`: prompt construction and vLLM-based AI text generation.
- `detection/`: detector runner plus detector wrappers used in the benchmark.
- `baselines/simple_baseline/`: TF-IDF + linguistic-feature classical ML baselines.
- `analysis/`: aggregation, statistics, and hypothesis-test scripts.
- `evaluation/`: evaluation CLI.
- `preprocessing/`: ICNALE/person-feature preprocessing helper.
- `data/`: public release data and metadata.

Large checkpoints, raw private/local paths, cached results, and vendor repositories are intentionally omitted. Use HuggingFace model IDs or set local path environment variables as needed.
