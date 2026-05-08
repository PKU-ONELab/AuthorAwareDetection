# Classical ML baselines

Classical TF-IDF and linguistic-feature baselines used for the AuthorAwareDetection experiments.

Train on a JSONL file with HC3-style fields:

```bash
python baselines/classical_ml/ml.py train --train_file data/detector/HC3.jsonl --data_name HC3
```

Predict from a JSON list of texts:

```bash
python baselines/classical_ml/ml.py predict \
  --input_file data/human/human_PTJ.json \
  --model LogisticRegression.pkl \
  --output_file outputs/baselines/human_PTJ_predictions.csv
```

Trained `.pkl` models and extracted feature caches are generated artifacts and are ignored by git.
