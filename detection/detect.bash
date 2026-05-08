#!/usr/bin/env bash
set -euo pipefail

# Runs the detector grid over prepared CSV files in data/predict by default.
# Set CUDA_VISIBLE_DEVICES before calling if desired.
BASE_DATA_PATH="${BASE_DATA_PATH:-data/predict}"
OUTPUT_DIR="${OUTPUT_DIR:-outputs/detection}"
mkdir -p "$OUTPUT_DIR"

DETECTORS=(
  "gpt2-base" "gpt2-large" "gltr" "chatgpt-roberta" "detectgpt"
  "llmdet" "radar" "binoculars" "fastdetectllm" "fastdetectgpt"
)
model_names=(
  "Mistral-Small-Instruct-2409" "llama3.2-3b-instruct" "llama3.2-1b-instruct"
  "llama3.1-8b-instruct" "Qwen2.5-14B-Instruct" "Qwen2.5-7B-Instruct"
  "Qwen2.5-3B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-0.5B-Instruct"
  "Qwen2.5-32B-Instruct" "llama3.1-70b-instruct" "Qwen2.5-72B-Instruct"
)

for detector in "${DETECTORS[@]}"; do
  for model in "${model_names[@]}"; do
    data_path="${BASE_DATA_PATH}/${model}.csv"
    output_path="${OUTPUT_DIR}/${detector}_predictions_${model}.csv"
    if [[ ! -f "$data_path" ]]; then
      echo "Skipping missing input: $data_path"
      continue
    fi
    if [[ -f "$output_path" ]]; then
      echo "Skipping existing output: $output_path"
      continue
    fi
    python detection/detect_cli.py --model "$detector" --data_path "$data_path" --output_path "$output_path"
  done
done
