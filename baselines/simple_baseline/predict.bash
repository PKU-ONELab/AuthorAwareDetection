#!/usr/bin/env bash
set -euo pipefail

# Define arrays of model names, tasks, and detectors
model_names=(
    "Qwen2.5-72B-Instruct"
    "llama3.1-70b-instruct"
    "Qwen2.5-32B-Instruct"
    "Qwen2.5-0.5B-Instruct"
    "Qwen2.5-1.5B-Instruct"
    "Qwen2.5-3B-Instruct"
    "Qwen2.5-7B-Instruct"
    "Qwen2.5-14B-Instruct"
    "llama3.1-8b-instruct"
    "llama3.2-1b-instruct"
    "llama3.2-3b-instruct"
    "Mistral-Small-Instruct-2409"
)

tasks=(
    "PTJ"
    "SMK"
)

detector_names=(
    "LogisticRegression" 
    "XGBClassifier" 
    "SVC" 
    "LinearSVC" 
    "DecisionTreeClassifier" 
    "RandomForestClassifier" 
    "GradientBoostingClassifier" 
    "AdaBoostClassifier" 
    "BaggingClassifier" 
    "ExtraTreesClassifier" 
    "KNeighborsClassifier" 
    "NearestCentroid"  
    "RidgeClassifier" 
    "SGDClassifier"  
    "Perceptron" 
    "PassiveAggressiveClassifier"
    "MLPClassifier" 
    "LinearDiscriminantAnalysis" 
    "QuadraticDiscriminantAnalysis" 
    "MultinomialNB" 
    "BernoulliNB"  
    "GaussianNB" 
    "ComplementNB" 
    "ExtraTreeClassifier"  
    "VotingClassifier" 
    "StackingClassifier" 
    "NuSVC" 
)

# Define base directories
BASE_DIR="."
DATA_DIR="${BASE_DIR}/src/data/generator"
RESULTS_DIR="./results"

# Create results directory if it doesn't exist
mkdir -p "${RESULTS_DIR}"

# Main processing loop
for model_name in "${model_names[@]}"; do
    for task in "${tasks[@]}"; do
        for detector_name in "${detector_names[@]}"; do
            input_file="${DATA_DIR}/${model_name}_${task}.json"
            
            mkdir -p "${RESULTS_DIR}/${detector_name}"
            output_file="${RESULTS_DIR}/${detector_name}/${model_name}_${task}_predictions.csv"

            # skip if the output file already exists
            if [[ -f "${output_file}" ]]; then
                echo "Output file already exists: ${output_file}"
                continue
            fi

            # Check if input file exists
            if [[ ! -f "${input_file}" ]]; then
                echo "Warning: Input file not found: ${input_file}"
                continue
            fi

            echo "Processing:"
            echo "  Model: ${model_name}"
            echo "  Task: ${task}"
            echo "  Detector: ${detector_name}"

            if ! python ml.py predict \
                --input_file "${input_file}" \
                --model "${detector_name}.pkl" \
                --output_file "${output_file}"; then
                echo "Error processing ${model_name} ${task} with detector ${detector_name}. Continuing..."
                echo "----------------------------------------"
                continue
            fi

            echo "Successfully processed ${output_file}"
            echo "----------------------------------------"
        done
    done
done

echo "All processing complete!"