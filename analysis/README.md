# Analysis

Aggregation, per-subgroup statistics, and hypothesis-test scripts for detector outputs.

- `aggregate_predictions.py`: joins persona metadata with human/AI detector predictions.
- `compute_subgroup_statistics.py`: computes subgroup-level statistics.
- `run_hypothesis_tests.py`: runs t-tests/ANOVA across author-role groups.

The shell scripts are batch helpers around these Python entry points and write outputs under `outputs/analysis/` by default.
