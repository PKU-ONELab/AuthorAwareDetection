#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
DATA_DIR="${DATA_DIR:-$REPO_ROOT/data/human}"
RESULTS_DIR="${RESULTS_DIR:-$REPO_ROOT/outputs/baselines}"
mkdir -p "$RESULTS_DIR"

tasks=("PTJ" "SMK")
detector_names=(
  "LogisticRegression" "XGBClassifier" "SVC" "LinearSVC" "DecisionTreeClassifier"
  "RandomForestClassifier" "GradientBoostingClassifier" "AdaBoostClassifier" "BaggingClassifier"
  "ExtraTreesClassifier" "KNeighborsClassifier" "NearestCentroid" "RidgeClassifier"
  "SGDClassifier" "Perceptron" "PassiveAggressiveClassifier" "MLPClassifier"
  "LinearDiscriminantAnalysis" "QuadraticDiscriminantAnalysis" "MultinomialNB"
  "BernoulliNB" "GaussianNB" "ComplementNB" "ExtraTreeClassifier" "VotingClassifier"
  "StackingClassifier" "NuSVC"
)


pushd "$SCRIPT_DIR" >/dev/null
for task in "${tasks[@]}"; do
  for detector_name in "${detector_names[@]}"; do
    input_file="${DATA_DIR}/human_${task}.json"
    output_dir="${RESULTS_DIR}/${detector_name}"
    output_file="${output_dir}/human_${task}_predictions.csv"
    mkdir -p "$output_dir"
    [[ -f "$input_file" ]] || { echo "Skipping missing input: $input_file"; continue; }
    python ml.py predict --input_file "$input_file" --model "${detector_name}.pkl" --output_file "$output_file" || echo "Failed: human $task $detector_name"
  done
done
popd >/dev/null
