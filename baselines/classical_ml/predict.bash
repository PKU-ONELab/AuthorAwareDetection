#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
DATA_DIR="${DATA_DIR:-$REPO_ROOT/data/generator}"
RESULTS_DIR="${RESULTS_DIR:-$REPO_ROOT/outputs/baselines}"
mkdir -p "$RESULTS_DIR"

model_names=("Qwen2.5-72B-Instruct" "llama3.1-70b-instruct" "Qwen2.5-32B-Instruct" "Qwen2.5-0.5B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-3B-Instruct" "Qwen2.5-7B-Instruct" "Qwen2.5-14B-Instruct" "llama3.1-8b-instruct" "llama3.2-1b-instruct" "llama3.2-3b-instruct" "Mistral-Small-Instruct-2409")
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
for model_name in "${model_names[@]}"; do
  for task in "${tasks[@]}"; do
    for detector_name in "${detector_names[@]}"; do
      input_file="${DATA_DIR}/${model_name}_${task}.json"
      output_dir="${RESULTS_DIR}/${detector_name}"
      output_file="${output_dir}/${model_name}_${task}_predictions.csv"
      mkdir -p "$output_dir"
      [[ -f "$input_file" ]] || { echo "Skipping missing input: $input_file"; continue; }
      [[ ! -f "$output_file" ]] || { echo "Skipping existing output: $output_file"; continue; }
      python ml.py predict --input_file "$input_file" --model "${detector_name}.pkl" --output_file "$output_file" || echo "Failed: $model_name $task $detector_name"
    done
  done
done
popd >/dev/null
