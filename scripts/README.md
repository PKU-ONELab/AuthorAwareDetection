# Scripts

Small repository-level helpers.

- `quickstart.py`: zero-dependency first-run check. It validates the release layout, reads `examples/detector_input.csv`, and writes `outputs/quickstart/demo_predictions.csv` so users can see the expected detector-output shape immediately.
- `check_release_hygiene.py`: public-release scan for hard-coded local paths, API-key patterns, and unfinished placeholders.

## Release-quality checks

The public-facing path is intentionally short:

```bash
make quickstart
make smoke-test
```

`quickstart.py` is a schema/demo entry point. `check_release_hygiene.py` is stricter and is used by `make smoke-test` and GitHub Actions. It should remain free of project-specific scratch notes so the folder can be released directly.
