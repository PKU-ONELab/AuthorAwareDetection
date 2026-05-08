#!/usr/bin/env bash
set -euo pipefail

REPORT_DIR="${REPORT_DIR:-outputs/evaluation/reports}"
features=("cefr" "Sex" "academic_genre" "language_env")
detector_names=("LogisticRegression" "XGBClassifier" "SVC" "LinearSVC" "DecisionTreeClassifier" "RandomForestClassifier" "GradientBoostingClassifier" "AdaBoostClassifier" "BaggingClassifier" "ExtraTreesClassifier" "KNeighborsClassifier" "NearestCentroid" "RidgeClassifier" "SGDClassifier" "Perceptron" "PassiveAggressiveClassifier" "MLPClassifier" "LinearDiscriminantAnalysis" "QuadraticDiscriminantAnalysis" "MultinomialNB" "BernoulliNB" "GaussianNB" "ComplementNB" "ExtraTreeClassifier" "VotingClassifier" "StackingClassifier" "NuSVC")

for feature in "${features[@]}"; do
  for detector in "${detector_names[@]}"; do
    report_csv="${REPORT_DIR}/${detector}_report.csv"
    [[ -f "$report_csv" ]] || { echo "Skipping missing report: $report_csv"; continue; }
    python analysis/run_hypothesis_tests.py --input_csv "$report_csv" --feature "$feature" --alpha 0.05 --detector "$detector"
  done
done
