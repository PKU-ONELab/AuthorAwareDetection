.PHONY: quickstart smoke-test check-secrets clean

PYTHON ?= python3

quickstart:
	$(PYTHON) scripts/quickstart.py

smoke-test:
	$(PYTHON) -m compileall -q generation detection baselines analysis evaluation preprocessing scripts
	$(PYTHON) -m json.tool examples/baseline_input.json >/dev/null
	$(PYTHON) detection/detect_cli.py --list-detectors >/dev/null
	$(PYTHON) -c "import csv; f=open('examples/detector_input.csv', newline=''); r=csv.DictReader(f); assert {'human_text','ai_text'} <= set(r.fieldnames or []), r.fieldnames; print('example schemas ok')"
	bash -n generation/run.bash detection/detect.bash analysis/aggregate_predictions.bash analysis/compute_subgroup_statistics.bash analysis/run_hypothesis_tests.bash baselines/classical_ml/predict.bash baselines/classical_ml/predict_human.bash baselines/classical_ml/train.bash
	$(MAKE) check-secrets

check-secrets:
	$(PYTHON) scripts/check_release_hygiene.py

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	rm -rf .pytest_cache .mypy_cache .ruff_cache outputs
