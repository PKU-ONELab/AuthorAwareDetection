#!/usr/bin/env bash
set -euo pipefail

# Runs generation for the full model/task grid. Set CUDA_VISIBLE_DEVICES before calling if desired.
OUTPUT_DIR="${OUTPUT_DIR:-data/generator}"
LOG_DIR="${LOG_DIR:-outputs/logs}"
mkdir -p "$OUTPUT_DIR" "$LOG_DIR"

model_names=(
  "Qwen2.5-72B-Instruct" "llama3.1-70b-instruct" "Qwen2.5-32B-Instruct"
  "Qwen2.5-0.5B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-3B-Instruct"
  "Qwen2.5-7B-Instruct" "Qwen2.5-14B-Instruct" "llama3.1-8b-instruct"
  "llama3.2-1b-instruct" "llama3.2-3b-instruct" "Mistral-Small-Instruct-2409"
  "llama2-13b-chat" "llama2-7b-chat" "gpt2-xl" "mistral-7b-instruct"
)
task_names=("SMK" "PTJ")

log_file="$LOG_DIR/run_generation_$(date +%Y%m%d_%H%M%S).log"
echo "Logging to $log_file"

for model in "${model_names[@]}"; do
  for task in "${task_names[@]}"; do
    output_path="${OUTPUT_DIR}/${model}_${task}.json"
    if [[ -f "$output_path" ]]; then
      echo "Skipping existing output: $output_path" | tee -a "$log_file"
      continue
    fi
    echo "Generating model=$model task=$task" | tee -a "$log_file"
    python generation/gen.py --model_name "$model" --task_name "$task" --output_path "$output_path" | tee -a "$log_file"
  done
done
