# Contributing

This repository is an academic code/data release for **Who Writes What: Unveiling the Impact of Author Roles on AI-generated Text Detection**. Contributions should keep the release reproducible, lightweight, and safe to publish.

## What to contribute

- Detector wrappers that follow the shared `human_text` / `ai_text` CSV contract.
- Evaluation or analysis utilities that work from local prediction files.
- Documentation fixes, installation notes, and reproducibility clarifications.
- Bug reports with a minimal command and input example.

## Public-release boundaries

Do not commit:

- Raw ICNALE human texts or reconstructed benchmark files containing ICNALE text.
- API keys, `.env` files, local credentials, or server-specific paths.
- Model checkpoints, generated predictions, logs, or cache directories.
- Internal release-prep notes or one-off cleanup scratch files.

Use ignored local paths such as `outputs/`, `data/human/`, `data/generator/`, `data/processed/`, or a user-specified checkpoint directory.

## Development checks

Before opening a pull request, run:

```bash
make quickstart
make smoke-test
```

The smoke test checks Python syntax, shell-script syntax, example schemas, detector registry import behavior, and public-release hygiene.

## Detector wrapper checklist

A new detector should include:

- A clear detector name registered in `detection/detector.py`.
- Lazy imports so `python detection/detect_cli.py --list-detectors` still works when optional dependencies are missing.
- Environment-variable documentation for any API key.
- No committed checkpoints or generated outputs.
- A short note in `detection/README.md` if setup is nontrivial.

## Citation and attribution

If a contribution adapts upstream detector code or evaluation logic, include the upstream project in `THIRD_PARTY_NOTICES.md` and add any required license notice. If your work uses this benchmark or release, cite the paper using `CITATION.bib` or `CITATION.cff`.
