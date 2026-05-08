#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="${BASE_DIR:-outputs/analysis/aggregated}"
REPORT_DIR="${REPORT_DIR:-outputs/evaluation/reports}"
mkdir -p "$REPORT_DIR"

model_names=("Qwen2.5-72B-Instruct" "llama3.1-70b-instruct" "Qwen2.5-32B-Instruct" "Qwen2.5-0.5B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-3B-Instruct" "Qwen2.5-7B-Instruct" "Qwen2.5-14B-Instruct" "llama3.1-8b-instruct" "llama3.2-1b-instruct" "llama3.2-3b-instruct" "Mistral-Small-Instruct-2409")
tasks=("PTJ" "SMK")
detector_names=("LogisticRegression" "XGBClassifier" "SVC" "LinearSVC" "DecisionTreeClassifier" "RandomForestClassifier" "GradientBoostingClassifier" "AdaBoostClassifier" "BaggingClassifier" "ExtraTreesClassifier" "KNeighborsClassifier" "NearestCentroid" "RidgeClassifier" "SGDClassifier" "Perceptron" "PassiveAggressiveClassifier" "MLPClassifier" "LinearDiscriminantAnalysis" "QuadraticDiscriminantAnalysis" "MultinomialNB" "BernoulliNB" "GaussianNB" "ComplementNB" "ExtraTreeClassifier" "VotingClassifier" "StackingClassifier" "NuSVC")

for detector in "${detector_names[@]}"; do
  for task in "${tasks[@]}"; do
    for model in "${model_names[@]}"; do
      input_csv="${BASE_DIR}/${detector}/${model}_${task}.csv"
      [[ -f "$input_csv" ]] || { echo "Skipping missing input: $input_csv"; continue; }
      python analysis/compute_subgroup_statistics.py --input_csv "$input_csv" --model "$model" --output_jsonl "${REPORT_DIR}/${detector}_report.jsonl"
    done
  done
done
