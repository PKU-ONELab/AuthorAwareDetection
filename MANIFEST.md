# Release manifest

## Top-level files

- `README.md`: project overview, data access, code layout, license, citation.
- `LICENSE`: Apache-2.0 license for released code.
- `CITATION.cff` / `CITATION.bib`: citation metadata for GitHub and BibTeX users.
- `requirements.txt`: core dependencies.
- `requirements-optional.txt`: heavyweight or external optional dependencies.
- `pyproject.toml`: formatter/test-tool metadata for contributors; this release is not packaged as a PyPI library.
- `Makefile`: quickstart, smoke test, release hygiene check, and cleanup commands.
- `THIRD_PARTY_NOTICES.md`: attribution/license notes for reused detector code and external detector projects.
- `CONTRIBUTING.md`: public contribution, detector-wrapper, and data-boundary guidelines.
- `.github/`: smoke-test workflow plus issue and pull-request templates.
- `.gitignore` / `.gitattributes`: generated-artifact exclusions and line-ending rules.

## Source directories

- `generation/`: prompt construction, author-role prompt templates, and vLLM generation scripts.
- `detection/`: detector CLI and detector wrappers.
- `evaluation/`: evaluation CLI.
- `analysis/`: aggregation, statistics, and hypothesis tests.
- `preprocessing/`: ICNALE/person-feature preprocessing helper.
- `data/`: public metadata and merge helper only.
- `examples/`: tiny schema-only examples.
- `docs/`: getting-started, data, and reproducibility notes.
- `scripts/`: release hygiene helper scripts.

## Excluded from git

- Raw ICNALE text files.
- Large checkpoints and model caches.
- Generated detector outputs, analysis reports, logs, `.pkl` / `.joblib` models, and local data rebuilds.
- API keys and local environment files.
