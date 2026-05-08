#!/usr/bin/env bash
set -euo pipefail

BASE_RESULT_PATH="${BASE_RESULT_PATH:-outputs/baselines}"
OUT_DIR_BASE_PATH="${OUT_DIR_BASE_PATH:-outputs/analysis/aggregated}"

model_names=("Qwen2.5-72B-Instruct" "llama3.1-70b-instruct" "Qwen2.5-32B-Instruct" "Qwen2.5-0.5B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-3B-Instruct" "Qwen2.5-7B-Instruct" "Qwen2.5-14B-Instruct" "llama3.1-8b-instruct" "llama3.2-1b-instruct" "llama3.2-3b-instruct" "Mistral-Small-Instruct-2409")
tasks=("PTJ" "SMK")
detector_names=("LogisticRegression" "XGBClassifier" "SVC" "LinearSVC" "DecisionTreeClassifier" "RandomForestClassifier" "GradientBoostingClassifier" "AdaBoostClassifier" "BaggingClassifier" "ExtraTreesClassifier" "KNeighborsClassifier" "NearestCentroid" "RidgeClassifier" "SGDClassifier" "Perceptron" "PassiveAggressiveClassifier" "MLPClassifier" "LinearDiscriminantAnalysis" "QuadraticDiscriminantAnalysis" "MultinomialNB" "BernoulliNB" "GaussianNB" "ComplementNB" "ExtraTreeClassifier" "VotingClassifier" "StackingClassifier" "NuSVC")

for detector in "${detector_names[@]}"; do
  for task in "${tasks[@]}"; do
    for model in "${model_names[@]}"; do
      tmp_base_path="${BASE_RESULT_PATH}/${detector}"
      human_path="${tmp_base_path}/human_${task}_predictions.csv"
      ai_path="${tmp_base_path}/${model}_${task}_predictions.csv"
      out_dir="${OUT_DIR_BASE_PATH}/${detector}"
      output_file_path="${out_dir}/${model}_${task}.csv"
      mkdir -p "$out_dir"
      if [[ -f "$output_file_path" ]]; then
        echo "Skipping existing output: $output_file_path"
        continue
      fi
      if [[ ! -f "$human_path" || ! -f "$ai_path" ]]; then
        echo "Skipping missing inputs: $human_path / $ai_path"
        continue
      fi
      python analysis/aggregate_predictions.py --human_input_csv_path "$human_path" --ai_input_csv_path "$ai_path" --output_file_path "$output_file_path"
    done
  done
done
