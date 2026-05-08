#!/bin/bash

############################################################
# Script Name: run_gen_tasks.sh
# Description: Executes the gen.py script for multiple
#              model and task combinations. Skips any
#              combination where the output file already exists.
# Usage: ./run_gen_tasks.sh
############################################################


export CUDA_VISIBLE_DEVICES=4,5,6,7

# Define the arrays of model names and task names
model_names=("Qwen2.5-72B-Instruct" "llama3.1-70b-instruct" "Qwen2.5-32B-Instruct" "Qwen2.5-0.5B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-3B-Instruct" "Qwen2.5-7B-Instruct" "Qwen2.5-14B-Instruct" "llama3.1-8b-instruct" "llama3.2-1b-instruct" "llama3.2-3b-instruct" "Mistral-Small-Instruct-2409" "llama2-13b-chat" "llama2-7b-chat" "gpt2-xl" "mistral-7b-instruct")
task_names=("SMK" "PTJ")

# Define the output directory
output_dir="./src/data/generator"

# Check if the output directory exists
if [ ! -d "$output_dir" ]; then
    echo "Error: Output directory '$output_dir' does not exist."
    exit 1
fi

# Define a log file with a timestamp
log_file="run_gen_tasks_$(date +%Y%m%d_%H%M%S).log"
echo "Logging to '$log_file'"

# Iterate over each model name
for model in "${model_names[@]}"; do
    # Iterate over each task name
    for task in "${task_names[@]}"; do
        # Define the output path with .json extension
        path="${output_dir}/${model}_${task}.json"
        
        # Check if the output file already exists
        if [ -f "$path" ]; then
            echo "Skipping: Output file '$path' already exists." | tee -a "$log_file"
            continue  # Skip to the next iteration
        fi

        # Execute the Python script with the current model and task
        echo "Running: python gen.py --model_name \"$model\" --task_name \"$task\" --output_path \"$path\"" | tee -a "$log_file"
        python gen.py --model_name "$model" --task_name "$task" --output_path "$path" | tee -a "$log_file"

        # Check if the Python script executed successfully
        if [ $? -ne 0 ]; then
            echo "Error: Command failed for model '$model' and task '$task'" | tee -a "$log_file"
            exit 1
        fi
    done
done

echo "All tasks completed successfully." | tee -a "$log_file"