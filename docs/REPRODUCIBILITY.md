# Reproducibility notes

This code release is intended to make the experiment pipeline inspectable and reusable. Full benchmark reproduction also requires external data, model checkpoints, and API keys for some detectors.

## No-key smoke test

```bash
make smoke-test
```

This verifies:

- Python files compile.
- Shell batch scripts parse.
- Tiny example files match the expected schemas.
- Common release blockers such as private paths and secret-like strings are absent.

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
```

Use `make clean` to remove local caches and smoke-test artifacts.
