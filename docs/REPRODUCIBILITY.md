# Reproducibility notes

This code release is intended to make the experiment pipeline inspectable and reusable. Full benchmark reproduction also requires external data, model checkpoints, and API keys for some detectors.

## Reproducibility levels

Different users will have different access to ICNALE, GPUs, and commercial detector APIs. The repository is organized so each level can still be useful:

1. **Instant first run, no dependencies.** Run `make quickstart` immediately after cloning. It checks the release layout and writes a tiny demo prediction CSV so users see the input/output format in seconds.
2. **Repository sanity check, no external data or keys.** Run `make smoke-test` to verify that the released code parses, compiles, and has no obvious private-path/secret leftovers.
3. **Data reconstruction.** Download ICNALE separately, download the public AI-generated data from Hugging Face, then run `data/scripts/merge_data.py` to rebuild the full benchmark JSONL locally. See `docs/DATA.md` and `data/README.md`.
4. **Detector inference.** Run `detection/detect_cli.py` or `detection/detect.bash` on a prepared CSV. Lightweight Hugging Face detectors can run directly; API detectors need keys; DetectGPT/Fast-DetectGPT-style methods need local GPU/model setup.
5. **Baseline/evaluation/analysis.** Use `baselines/classical_ml/`, `evaluation/`, and `analysis/` to regenerate prediction summaries, subgroup metrics, and hypothesis-test tables from local outputs.

## No-key smoke test

```bash
make smoke-test
```

This verifies:

- Python files compile.
- Shell batch scripts parse.
- Tiny example files match the expected schemas.
- Common release blockers such as private paths and secret-like strings are absent.

## Minimal local workflow

```bash
# 1. Install core dependencies
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. Check the release itself
make smoke-test

# 3. Inspect input schemas
python - <<'PY'
import csv, json
print(next(csv.DictReader(open('examples/detector_input.csv'))))
print(json.load(open('examples/baseline_input.json'))[0])
PY
```

## Full benchmark reconstruction

The original human-written ICNALE essays cannot be redistributed. To rebuild the full benchmark locally:

```bash
python data/scripts/merge_data.py \
  --human_input_dir /path/to/ICNALE_WE_2.6/WE_0_Unclassified_Unmerged \
  --metadata_file data/metadata/human_metadata.csv \
  --ai_file /path/to/ai_generated_dataset.jsonl \
  --output data/authoraware_benchmark.jsonl
```

Keep the downloaded/reconstructed files outside git or under ignored local paths.

## Optional components

- vLLM generation requires GPU-compatible `torch` and `vllm` installs.
- API detectors require environment variables such as `GPTZERO_API_KEY`, `ZEROGPT_API_KEY`, `ORIGINALITY_API_KEY`, and `WINSTON_API_KEY`.
- LLMDet requires upstream UniLM/tokenizer components; see `detection/models/llmdet/README.md`.
- Original ICNALE texts must be downloaded separately.

## Generated artifacts

Generated outputs are intentionally excluded from git. Common output roots are:

```text
outputs/detection/
outputs/evaluation/
outputs/analysis/
data/human/
data/generator/
data/predict/
data/processed/
```

Use `make clean` to remove local caches and smoke-test artifacts.
